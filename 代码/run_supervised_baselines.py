"""Evaluate three supervised baselines and the existing cascade with learned initial labels."""

import argparse
from functools import partial
import json
from pathlib import Path

import lightgbm
import sklearn
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

import run_recalibrated_test as experiment
from mci_api_support import load_jsonl
from mci_io_utils import load_records, scoring_view, sha256
from mci_method_config import ACTIVE_STATIC_INDICATORS, DISABLED_STATIC_INDICATORS
from mci_metrics import classification_metrics


OUTPUT = experiment.OUTPUT / 'supervised_baselines'
SEED = 42
MODELS = ('logistic_regression', 'decision_tree', 'lightgbm')
SCORES = ('tri_source_coherence_score', 'change_coverage_score')


def load_split(path, expected_count):
    rows = load_records(path)
    records = {str(row['id']): scoring_view(row) for row in rows}
    if len(rows) != expected_count or len(records) != expected_count or '' in records:
        raise ValueError(f'Invalid fixed dataset: {path}')
    return records


def features(result):
    """Use static scores and check conclusions, without the rule-based label."""
    checks = result['evidence']['v3_0_3_rule_checks']['static_subindicators']
    indicators = checks['nine_indicator_code_checks']['indicators']
    vector = {score: float(result[score]) for score in SCORES}
    vector.update({name: indicators[name]['code_conclusion'] for name in ACTIVE_STATIC_INDICATORS})
    vector['missing_diff'] = 'missing_diff' in result['input_warnings']
    vector['missing_files_changed'] = 'missing_files_changed' in result['input_warnings']
    return vector


def classifiers():
    return dict(zip(MODELS, (
        make_pipeline(DictVectorizer(), StandardScaler(with_mean=False),
                      LogisticRegression(class_weight='balanced', max_iter=2000, random_state=SEED)),
        make_pipeline(DictVectorizer(), DecisionTreeClassifier(
            class_weight='balanced', min_samples_leaf=5, random_state=SEED)),
        make_pipeline(DictVectorizer(sparse=False), lightgbm.LGBMClassifier(
            class_weight='balanced', n_estimators=100, num_leaves=15,
            random_state=SEED, n_jobs=1, verbosity=-1)),
    )))


def train_models(train, gold):
    matrix = [features(row) for row in train.values()]
    labels = [gold[uid] for uid in train]
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    fitted, scores = {}, {}
    for name, pipe in classifiers().items():
        scores[name] = cross_val_score(pipe, matrix, labels, cv=folds, scoring='f1_macro').tolist()
        fitted[name] = pipe.fit(matrix, labels)
    # In a tie, keep the first model in MODELS. The test labels are not used.
    selected = max(MODELS, key=lambda name: sum(scores[name]))
    return fitted, scores, selected


def review_cases(records, scores, learned_labels, router, thresholds):
    route = partial(router, disabled_static_indicators=(
        DISABLED_STATIC_INDICATORS | experiment.BASELINE.disabled_indicators))
    cases = {}
    for uid, record in records.items():
        label = learned_labels[uid]
        initial = {**scores[uid], 'predicted_label': label}
        initial['semantic_review_risk'] = route(
            initial, label, initial['input_warnings'], record=record, thresholds=thresholds)
        cases[uid] = experiment.ablation.make_case(experiment.BASELINE, record, small=initial)
    return cases


def load_responses(checkpoint):
    cached = experiment.load_cache(checkpoint)
    main_responses = experiment.OUTPUT / 'new_reviews.jsonl'
    if main_responses.is_file():
        for row in load_jsonl(main_responses):
            if 'raw_response' in row:
                cached.setdefault(row['request_key'], row)
    for directory in ('review_repeatability', 'repeatability_rerun_2', 'fresh_full_review'):
        for path in sorted((experiment.OUTPUT / directory).glob('*responses.jsonl')):
            for row in load_jsonl(path):
                if 'raw_response' in row:
                    cached.setdefault(row['request_key'], row)
    if checkpoint.is_file():
        cached.update({row['request_key']: row for row in load_jsonl(checkpoint)})
    return cached


def run_experiment(output, use_api):
    threshold_report = json.loads(experiment.CALIBRATION.read_text(encoding='utf-8'))
    train_path = experiment.ablation.ROOT / threshold_report['training_input']
    test_path = experiment.ablation.INPUT
    test_hash = sha256(test_path)
    main = json.loads((experiment.OUTPUT / 'results.json').read_text(encoding='utf-8'))
    if test_hash != main['input_sha256']:
        raise ValueError('Test data differ from the published experiment archive.')
    thresholds = experiment.load_thresholds()
    train = load_split(train_path, 500)
    test = load_split(test_path, 100)
    if train.keys() & test.keys():
        raise ValueError('Train and test PR IDs overlap.')

    scorer, router = experiment.variant_components()
    print('Scoring the fixed training and test PRs...', flush=True)
    train_scores = experiment.score_cases(experiment.BASELINE, train, thresholds, scorer, router)
    test_scores = experiment.score_cases(experiment.BASELINE, test, thresholds, scorer, router)
    archive = {row['id']: row['code_label'] for row in load_jsonl(
        experiment.OUTPUT / 'test_100.predictions.jsonl')}
    if archive != {uid: row['predicted_label'] for uid, row in test_scores.items()}:
        raise ValueError('The rule-based settings did not reproduce the archived initial labels.')
    fitted, cv, selected = train_models(train_scores, experiment.ablation.load_gold(train))
    matrix = [features(row) for row in test_scores.values()]
    predictions = {name: dict(zip(test, pipe.predict(matrix).tolist()))
                   for name, pipe in fitted.items()}
    gold = experiment.ablation.load_gold(test)
    truth = [gold[uid] for uid in test]
    metrics = {name: classification_metrics(truth, labels.values())
               for name, labels in predictions.items()}

    cases = review_cases(test, test_scores, predictions[selected], router, thresholds)
    checkpoint = output / 'responses.jsonl'
    cached = load_responses(checkpoint)
    missing = {c['request_key']: c['request'] for c in cases.values()
               if c['request_key'] and c['request_key'] not in cached}
    print(f'Selected {selected} by training CV. {len(missing)} distinct requests pending.', flush=True)

    def export():
        rows = []
        for uid, case in cases.items():
            key = case['request_key']
            final, status = experiment.ablation.predict(
                experiment.BASELINE, test[uid], case, cached.get(key),
                validator=experiment.validate_reply)
            rows.append({'id': uid, 'gold_label': gold[uid],
                         **{name: labels[uid] for name, labels in predictions.items()},
                         'review_request_key': key, 'review_status': status,
                         'supervised_selective_review': final})
        pending = sum(row['review_status'] == 'pending_api' for row in rows)
        report = {
            'train_sha256': sha256(train_path), 'test_sha256': test_hash,
            'feature_names': list(matrix[0]), 'train_cv_seed': SEED,
            'scikit_learn_version': sklearn.__version__, 'lightgbm_version': lightgbm.__version__,
            'train_cv_macro_f1_by_fold': cv,
            'selected_initial_model': selected, 'test_metrics': metrics,
            'supervised_selective_review': {
                'routed': sum(case['request_key'] is not None for case in cases.values()),
                'pending': pending,
                'metrics': None if pending else classification_metrics(
                    truth, [row['supervised_selective_review'] for row in rows]),
            },
        }
        experiment.ablation.save_predictions(output / 'predictions.jsonl', rows)
        experiment.ablation.write_json(output / 'results.json', report)

    try:
        if use_api and missing:
            experiment.request_missing(missing, cached, checkpoint, source='supervised_initial_review')
    finally:
        export()
    print(f'Results: {output}', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Request only reviews missing from the saved replies.')
    parser.add_argument('--output-dir', type=Path, default=OUTPUT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    lock = args.output_dir / 'running.lock'
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f'Result directory already in use: {args.output_dir}') from None
    try:
        run_experiment(args.output_dir, args.run)
    finally:
        lock.unlink()


if __name__ == '__main__':
    main()
