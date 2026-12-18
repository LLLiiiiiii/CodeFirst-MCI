"""Compare the main test run with a cascade that omits the aggregate claim score."""

import argparse
import json
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch

import run_review_repeatability as repeat
from mci_io_utils import write_json, write_jsonl
from mci_metrics import classification_metrics
from validate_minimal_method import make_case, runner, signature


OUTPUT = repeat.OUT / 'without_claim_score'
CLAIM_SCORE = 'claim_fulfillment_score'
SCORE_FIELDS = ('tri_source_coherence_score', 'change_coverage_score')


def experimental_module(name, edits, **dependencies):
    path = Path(__file__).with_name(f'{name}.py')
    source = path.read_text(encoding='utf-8')
    for original, replacement in edits:
        if source.count(original) != 1:
            raise ValueError(f'{path.name} no longer matches the ablation: {original.splitlines()[0]}')
        source = source.replace(original, replacement, 1)
    module = ModuleType(f'{name}_without_claim_score')
    module.__file__ = str(path)
    with patch.dict(sys.modules, {module.__name__: module}):
        exec(compile(source, str(path), 'exec'), vars(module))
    vars(module).update(dependencies)
    return module


def variant_components():
    base = experimental_module('mci_base_scoring_v2', [
        ('    weighted_scores: list[tuple[float, float]] = []\n', ''),
        ('    for claim, weight, source in claims:', '    for claim, _, source in claims:'),
        ('        weighted_scores.append((score, weight))\n', ''),
        ('''    if not ev.changed_tokens:
        claim_fulfillment = 0.0 if claims else 0.2
    elif weighted_scores:
        claim_fulfillment = sum(s * w for s, w in weighted_scores) / sum(w for _, w in weighted_scores)
    else:
        claim_fulfillment = 0.2
''', ''),
        ('        claim_fulfillment = min(claim_fulfillment, 0.25)\n', ''),
        ('        "claim_fulfillment_score": round(max(0.0, min(1.0, claim_fulfillment)), 6),\n', ''),
    ])
    intermediate = experimental_module('mci_base_scoring_v3', [
        ('    raw_claim = float(result["claim_fulfillment_score"])\n', ''),
        ('        result["claim_fulfillment_score"] = round(min(raw_claim, 0.25), 6)\n', ''),
        ('    result["evidence"]["v2_raw_claim_fulfillment"] = raw_claim\n', ''),
    ], _score_v2=base.score_record)
    inherited = experimental_module('mci_base_scoring_v302', [
        ('        result["claim_fulfillment_score"] = 0.8\n', ''),
    ], _score_v3_0_1=intermediate.score_record)
    scorer = experimental_module('mci_scoring', [
        ('''            result["claim_fulfillment_score"] = float(
                evidence.get("v2_raw_claim_fulfillment", result["claim_fulfillment_score"])
            )
''', ''),
        ('''        result["claim_fulfillment_score"] = round(
            min(float(result["claim_fulfillment_score"]), 0.20), 6
        )
''', ''),
        ('        old_claim = float(result["claim_fulfillment_score"])\n', ''),
        ('''        result["claim_fulfillment_score"] = round(
            max(old_claim, float(semantic_floors["claim_fulfillment_min"])), 6
        )
''', ''),
        ('if result["claim_fulfillment_score"] > old_claim or result["tri_source_coherence_score"] > old_coherence:',
         'if result["tri_source_coherence_score"] > old_coherence:'),
    ], _score_v3_0_2=inherited.score_record)
    router = experimental_module('mci_review_routing', [
        ('                "claim_fulfillment_score": result.get("claim_fulfillment_score"),\n', ''),
    ])
    return scorer.score_record, router.build_semantic_review_risk


def score_test_set(records, ids, thresholds):
    return {uid: runner._small_model_result(records[uid], thresholds) for uid in ids}


def request_without_total(case):
    if not case.get('request'):
        return None
    request = case['request']
    document = json.loads(request['messages'][1]['content'])
    document['review']['provisional_evidence'].pop(CLAIM_SCORE, None)
    messages = [request['messages'][0], {'role': 'user', 'content': json.dumps(document, ensure_ascii=False, separators=(',', ':'))}]
    return signature({**request, 'messages': messages})


def prepare():
    state, group, baseline, baseline_routed = repeat.load_experiment()
    records = state['records']
    ids = [row['id'] for row in baseline]
    thresholds = runner._load_thresholds(runner.DEFAULT_THRESHOLDS)
    if 'claim_pass_min' in thresholds or any(thresholds[key] != value for key, value in group['thresholds'].items()):
        raise ValueError('Current thresholds differ from the archived main experiment.')
    original = score_test_set(records, ids, thresholds)
    for row in baseline:
        uid = row['id']
        old_case = make_case(records[uid], original[uid])
        if old_case['code_label'] != row['code_label'] or old_case['request_key'] != row['request_key']:
            raise ValueError(f'Current baseline does not reproduce the archived label and review request for PR {uid}.')

    score, route = variant_components()
    with patch.object(runner, 'score_record', score), patch.object(runner, 'build_semantic_review_risk', route):
        altered = score_test_set(records, ids, thresholds)
    routed = {}
    comparisons = []
    for row in baseline:
        uid = row['id']
        small = altered[uid]
        if CLAIM_SCORE in small or 'v2_raw_claim_fulfillment' in small['evidence']:
            raise ValueError(f'The variant still computed an aggregate claim score for PR {uid}.')
        case = make_case(records[uid], small)
        if case['request_key']:
            review = json.loads(case['request']['messages'][1]['content'])['review']
            if CLAIM_SCORE in review['provisional_evidence']:
                raise ValueError(f'The review request for PR {uid} still includes an aggregate claim score.')
            routed[uid] = case
        comparisons.append({'id': uid, 'baseline_code_label': row['code_label'], 'code_label': case['code_label'],
                            'baseline_scores': {key: original[uid][key] for key in SCORE_FIELDS},
                            'scores': {key: small[key] for key in SCORE_FIELDS},
                            'baseline_review_requested': uid in baseline_routed, 'review_requested': uid in routed,
                            'baseline_final_label': row['predicted_label'], 'request_key': case['request_key']})
    extra_changes = [uid for uid in routed.keys() & baseline_routed.keys()
                     if routed[uid]['request_key'] != request_without_total(baseline_routed[uid])]
    return state, group, baseline, baseline_routed, routed, comparisons, sorted(extra_changes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', help='Send the remaining new review requests.')
    args = parser.parse_args()
    state, group, baseline, baseline_routed, routed, comparisons, extra_changes = prepare()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    write_jsonl(OUTPUT / 'code_comparison.jsonl', comparisons)
    truth = [state['gold'][row['id']] for row in comparisons]
    report = {
        'thresholds': group['thresholds'], 'test_prs': len(comparisons),
        'baseline': {'review_count': len(baseline_routed),
                     'code_only': classification_metrics(truth, [row['baseline_code_label'] for row in comparisons]),
                     'cascade': classification_metrics(truth, [row['baseline_final_label'] for row in comparisons])},
        'variant': {'review_count': len(routed),
                    'code_only': classification_metrics(truth, [row['code_label'] for row in comparisons])},
        'code_label_changed_ids': [row['id'] for row in comparisons if row['baseline_code_label'] != row['code_label']],
        'score_changed_ids': {key: [row['id'] for row in comparisons if row['baseline_scores'][key] != row['scores'][key]]
                              for key in SCORE_FIELDS},
        'review_added_ids': sorted(routed.keys() - baseline_routed.keys()),
        'review_removed_ids': sorted(baseline_routed.keys() - routed.keys()),
        'request_changes_beyond_removed_claim_score_ids': extra_changes,
    }
    variant_baseline = [{**row, 'code_label': new['code_label']} for row, new in zip(baseline, comparisons, strict=True)]
    report_path = OUTPUT / 'results.json'
    with patch.object(repeat, 'OUTPUT', OUTPUT):
        _, responses = repeat.round_responses(1, routed)
        report['pending_reviews'] = len(routed) - len(responses)
        print(f"Code labels changed: {len(report['code_label_changed_ids'])}. "
              f"Reviews: {len(baseline_routed)} -> {len(routed)}. Pending: {report['pending_reviews']}.", flush=True)
        if report['pending_reviews']:
            write_json(report_path, report)
            if not args.run:
                return
            repeat.request_rounds(1, routed)
            _, responses = repeat.round_responses(1, routed)
        rows = repeat.evaluate_round(state, variant_baseline, routed, responses)
    report['pending_reviews'] = 0
    report['variant']['cascade'] = classification_metrics(truth, [row['predicted_label'] for row in rows])
    report['final_label_changed_ids'] = [row['id'] for row, old in zip(rows, baseline, strict=True)
                                         if row['predicted_label'] != old['predicted_label']]
    write_jsonl(OUTPUT / 'predictions.jsonl', rows)
    write_json(report_path, report)
    print(f"Final labels changed: {len(report['final_label_changed_ids'])}. Results: {report_path}", flush=True)


if __name__ == '__main__':
    main()
