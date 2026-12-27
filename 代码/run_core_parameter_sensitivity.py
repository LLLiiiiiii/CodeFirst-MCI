"""Run one-at-a-time sensitivity analysis for the paper's 15 core parameters."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from unittest.mock import patch

import mci_paper_scoring
import run_recalibrated_test as experiment
from mci_metrics import classification_metrics


OUTPUT = experiment.OUTPUT / "core_parameter_sensitivity"
REVIEW_SOURCE = "core_parameter_sensitivity_test"
TEST_INPUT = experiment.ablation.INPUT
ABSOLUTE_STEPS = (-0.05, 0.05)
BASE = "mci_base_scoring_v2"
SCORING = "mci_scoring"
STATIC = "mci_static_subindicators"
ROUTING = "mci_review_routing"
THRESHOLD_PARAMS = ("coherence_pass_min", "coverage_pass_min")
WEIGHT_PARAMS = {
    "coherence_title_body_weight": (BASE, ("0.30", "0.35", "0.35"), "{} * title_body + {} * title_diff + {} * body_diff"),
    "title_body_lexical_weight": (BASE, ("0.7", "0.3"), "{} * title_body_lexical + {} * title_body_action"),
    "coverage_blend_weight": (SCORING, ("0.70", "0.20", "0.10"),
                              "{} * coverage_before_blend\n        + {} * detail_adequacy\n        + {} * category_coverage"),
    "claim_lexical_weight": (BASE, ("0.78", "0.22"), "{} * lexical + {} * action"),
    "categorized_claim_lexical_weight": (BASE, ("0.65", "0.20", "0.15"),
                                         "{} * lexical + {} * action + {} * file_score"),
    "coverage_core_weight": (BASE, ("0.90", "0.10"), "{} * coverage_core + {} * legacy_scope_adequacy"),
}
CUTOFF_PARAMS = {
    "secondary_omission_weight_ratio": (STATIC, "0.10", "_SECONDARY_PARTIAL_RATIO = {}", 1),
    "derived_recovery_file_ratio": (STATIC, "0.80", 'derived_context["derived_or_supporting_file_ratio"] >= {}', 1),
    "secondary_title_diff_min": (STATIC, "0.85", "_SECONDARY_TITLE_COHERENCE_MIN = {}", 1),
    "secondary_detail_min": (STATIC, "0.70", "_SECONDARY_DETAIL_ADEQUACY_MIN = {}", 1),
    "major_omission_review_ratio_min": (ROUTING, "0.5", 'scope.get("unmentioned_substantive_effective_ratio", 0) >= {}', 2),
    "incomplete_coverage_cap": (SCORING, "0.39", 'min(float(result["change_coverage_score"]), {})', 4),
    "core_conflict_coherence_cap": (SCORING, "0.18", 'min(float(result["tri_source_coherence_score"]), {})', 1),
}
PARAMETERS = (*THRESHOLD_PARAMS, *WEIGHT_PARAMS, *CUTOFF_PARAMS)
WORKER_DATA = None


def configurations():
    return [(None, 0.0)] + [(parameter, step) for parameter in PARAMETERS for step in ABSOLUTE_STEPS]


def perturb(value, step):
    return round(min(1.0, max(0.0, value + step)), 6)


def build_components(module, edits):
    """Apply a verified source edit to a private copy of a paper-method module."""
    build = mci_paper_scoring.experimental_module

    def edited_module(name, standard_edits, **dependencies):
        if name == SCORING and module == STATIC:
            static = edited_module(STATIC, [])
            dependencies["analyze_static_subindicators"] = static.analyze_static_subindicators
        if name != module:
            return build(name, standard_edits, **dependencies)

        path = Path(__file__).with_name(f"{name}.py")
        source = path.read_text(encoding="utf-8")
        updated = source
        for old, new, expected in [*((old, new, 1) for old, new in standard_edits), *edits]:
            matches = updated.count(old)
            if matches != expected:
                raise ValueError(f"{path.name}: expected {expected} matches for {old!r}, found {matches}")
            updated = updated.replace(old, new)
        return build(name, [(source, updated)], **dependencies)

    with patch.object(mci_paper_scoring, "experimental_module", edited_module):
        return mci_paper_scoring.variant_components()


def prepare_configuration(thresholds, parameter, step):
    if parameter is None or parameter in THRESHOLD_PARAMS:
        scorer, router = mci_paper_scoring.variant_components()
        if parameter is None:
            return thresholds, scorer, router, None, None
        original = thresholds[parameter]
        updated = perturb(original, step)
        return {**thresholds, parameter: updated}, scorer, router, original, updated

    if parameter in WEIGHT_PARAMS:
        module, literals, template = WEIGHT_PARAMS[parameter]
        original = tuple(map(float, literals))
        primary = perturb(original[0], step)
        updated = (primary, *(weight * (1 - primary) / (1 - original[0]) for weight in original[1:]))
        edits = [(template.format(*literals), template.format(*updated), 1)]
        if parameter == "coverage_blend_weight":
            fields = ("coverage_before_blend", "detail_adequacy", "category_coverage")
            edits.extend((f'"{field}": {before},', f'"{field}": {after},', 1)
                         for field, before, after in zip(fields, literals, updated, strict=True))
    else:
        module, literal, template, occurrences = CUTOFF_PARAMS[parameter]
        original = float(literal)
        updated = perturb(original, step)
        edits = [(template.format(literal), template.format(updated), occurrences)]

    scorer, router = build_components(module, edits)
    return thresholds, scorer, router, original, updated


def read_split(path):
    rows = experiment.load_records(path)
    records = {str(row["id"]): experiment.scoring_view(row) for row in rows}
    if not records or len(rows) != len(records):
        raise ValueError(f"Expected nonempty, unique PR IDs in {path.name}")
    return records


def evaluate(records, scored, cache, *, missing_cases=None):
    rows = {}
    for uid, record in records.items():
        case = experiment.ablation.make_case(experiment.BASELINE, record, small=scored[uid])
        key = case["request_key"]
        label, _ = experiment.ablation.predict(experiment.BASELINE, record, case, cache.get(key),
                                              validator=experiment.validate_reply)
        rows[uid] = {"code_label": scored[uid]["predicted_label"], "request_key": key, "final_label": label}
        if missing_cases is not None and label is None:
            missing_cases[uid] = case
    return rows


def load_review_cache():
    cache = experiment.load_cache(experiment.OUTPUT / "new_reviews.jsonl")
    checkpoint = OUTPUT / "test_model_reviews.jsonl"
    if checkpoint.is_file():
        cache.update({row["request_key"]: row for row in experiment.load_jsonl(checkpoint)
                      if row.get("source") == REVIEW_SOURCE and "raw_response" in row})
    return cache


def init_worker(train_path, thresholds):
    global WORKER_DATA
    train = read_split(train_path) if train_path is not None else {}
    test = read_split(TEST_INPUT)
    cache = load_review_cache()
    WORKER_DATA = train, test, {**train, **test}, thresholds, cache


def run_configuration(spec):
    parameter, step = spec
    assert WORKER_DATA is not None
    train, test, records, thresholds, cache = WORKER_DATA
    active_thresholds, scorer, router, original, updated = prepare_configuration(thresholds, parameter, step)
    scored = experiment.score_cases(experiment.BASELINE, records, active_thresholds, scorer, router)
    return original, updated, active_thresholds, evaluate(train, scored, cache), evaluate(test, scored, cache)


def prepare_remaining_reviews(spec):
    assert WORKER_DATA is not None
    _, test, _, thresholds, cache = WORKER_DATA
    active_thresholds, scorer, router, _, _ = prepare_configuration(thresholds, *spec)
    scored = experiment.score_cases(experiment.BASELINE, test, active_thresholds, scorer, router)
    missing = {}
    rows = evaluate(test, scored, cache, missing_cases=missing)
    return rows, missing


def summarize(rows, baseline, gold):
    labels = [gold[uid] for uid in rows]
    pending = [uid for uid, row in rows.items() if row["final_label"] is None]
    routed = {uid for uid, row in rows.items() if row["request_key"]}
    baseline_routed = {uid for uid, row in baseline.items() if row["request_key"]}
    return {
        "code_metrics": classification_metrics(labels, [row["code_label"] for row in rows.values()]),
        "code_label_changes": sum(row["code_label"] != baseline[uid]["code_label"] for uid, row in rows.items()),
        "review_requested": len(routed),
        "review_added": len(routed - baseline_routed),
        "review_removed": len(baseline_routed - routed),
        "changed_review_requests": sum(rows[uid]["request_key"] != baseline[uid]["request_key"]
                                       for uid in routed & baseline_routed),
        "pending_review_ids": pending,
        "full_metrics": None if pending else classification_metrics(labels, [row["final_label"] for row in rows.values()]),
    }


def save_report(destination, report):
    temporary = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=destination.parent, delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(report, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(destination, flush=True)


def supplement_test_reviews(thresholds, test, test_hash, *, send):
    destination = OUTPUT / "full_results.json"
    if not destination.is_file():
        raise ValueError("Run the sensitivity experiment first to generate full_results.json.")
    report = json.loads(destination.read_text(encoding="utf-8"))
    configs = report["configurations"]
    if (report["test_input_sha256"] != test_hash or report["base_thresholds"] != thresholds
            or [(cfg["parameter"], cfg["absolute_change"]) for cfg in configs] != configurations()):
        raise ValueError("The report does not match the current test data or sensitivity configurations.")
    incomplete = [cfg for cfg in configs if cfg["test_split"]["full_metrics"] is None]
    if not incomplete:
        print("All test configurations already have complete cascade results.", flush=True)
        return

    print(f"Checking missing test reviews for {len(incomplete)} configurations.", flush=True)
    specs = [(cfg["parameter"], cfg["absolute_change"]) for cfg in incomplete]
    gold = experiment.ablation.load_gold(test)
    requests = {}
    prepared = []
    with ProcessPoolExecutor(max_workers=min(8, len(specs), os.cpu_count() or 1), initializer=init_worker,
                             initargs=(None, thresholds)) as pool:
        for config, (rows, missing) in zip(incomplete, pool.map(prepare_remaining_reviews, specs), strict=True):
            summary = config["test_split"]
            metrics = classification_metrics([gold[uid] for uid in rows], [row["code_label"] for row in rows.values()])
            if metrics != summary["code_metrics"] or not missing.keys() <= set(summary["pending_review_ids"]):
                raise ValueError(f"Test predictions no longer match the report for {config['parameter']}.")
            for case in missing.values():
                requests[case["request_key"]] = case["request"]
            prepared.append((summary, rows, missing))

    uses = sum(len(missing) for _, _, missing in prepared)
    unique_prs = len({uid for _, _, missing in prepared for uid in missing})
    print(f"{uses} missing review uses across configurations, {unique_prs} distinct PRs, "
          f"{len(requests)} unique model requests.", flush=True)
    if not send:
        return

    checkpoint = OUTPUT / "test_model_reviews.jsonl"
    cache = load_review_cache()
    new_requests = {key: request for key, request in requests.items() if key not in cache}
    if new_requests:
        experiment.request_missing(new_requests, cache, checkpoint, source=REVIEW_SOURCE)
    for summary, rows, missing in prepared:
        for uid, case in missing.items():
            label, _ = experiment.ablation.predict(experiment.BASELINE, test[uid], case, cache[case["request_key"]],
                                                  validator=experiment.validate_reply)
            rows[uid]["final_label"] = label
        summary["pending_review_ids"] = []
        summary["full_metrics"] = classification_metrics([gold[uid] for uid in rows],
                                                        [row["final_label"] for row in rows.values()])
    report["new_api_calls"] = sum(row.get("source") == REVIEW_SOURCE for row in cache.values())
    save_report(destination, report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify input files and all edits without scoring PRs.")
    mode.add_argument("--plan-missing", action="store_true", help="Count unique missing model requests on the test split.")
    mode.add_argument("--run-missing", action="store_true", help="Request missing test model reviews and update the report.")
    args = parser.parse_args()
    thresholds = experiment.load_thresholds()
    calibration = json.loads(experiment.CALIBRATION.read_text(encoding="utf-8"))
    archived = json.loads((experiment.OUTPUT / "results.json").read_text(encoding="utf-8"))
    test_hash = experiment.sha256(TEST_INPUT)
    if archived["thresholds"] != thresholds or archived["input_sha256"] != test_hash:
        raise ValueError("Test data or thresholds differ from the paper run.")
    if args.plan_missing or args.run_missing:
        test = read_split(TEST_INPUT)
        if args.plan_missing:
            supplement_test_reviews(thresholds, test, test_hash, send=False)
            return
        if not (OUTPUT / "full_results.json").is_file():
            parser.error("Run the sensitivity experiment first to generate full_results.json.")
        lock = OUTPUT / "test_model_reviews.lock"
        try:
            lock.touch(exist_ok=False)
        except FileExistsError:
            parser.error(f"A model supplement is already running (lock file: {lock}).")
        try:
            supplement_test_reviews(thresholds, test, test_hash, send=True)
        finally:
            lock.unlink()
        return
    train_path = experiment.ablation.ROOT / calibration["training_input"]
    train, test = read_split(train_path), read_split(TEST_INPUT)
    if train.keys() & test.keys():
        raise ValueError("A PR may not appear in both splits.")
    train_gold, test_gold = experiment.ablation.load_gold(train), experiment.ablation.load_gold(test)
    archived_rows = {row["id"]: row for row in experiment.load_jsonl(experiment.OUTPUT / "test_100.predictions.jsonl")}
    if archived_rows.keys() != test.keys():
        raise ValueError("The archive does not match the test PR IDs.")

    specs = configurations()
    print(f"Checking {len(specs)} configurations.", flush=True)
    for parameter, step in specs:
        try:
            prepare_configuration(thresholds, parameter, step)
        except ValueError as error:
            raise ValueError(f"Invalid configuration {parameter!r}, step {step:+.2f}: {error}") from error
    if args.check:
        print(f"All {len(specs)} configurations passed preflight.", flush=True)
        return

    results = []
    workers = min(8, len(specs), os.cpu_count() or 1)
    print(f"Scoring with {workers} workers.", flush=True)
    with ProcessPoolExecutor(max_workers=workers, initializer=init_worker, initargs=(train_path, thresholds)) as pool:
        for index, ((parameter, step), result) in enumerate(zip(specs, pool.map(run_configuration, specs), strict=True), 1):
            original, updated, active_thresholds, train_rows, test_rows = result
            if parameter is None:
                for uid, row in test_rows.items():
                    prior = archived_rows[uid]
                    if (row["code_label"], row["request_key"], row["final_label"]) != (
                        prior["code_label"], prior["request_key"], prior["predicted_label"],
                    ):
                        raise ValueError(f"Baseline differs from the archived prediction for PR {uid}.")
                baseline_train, baseline_test = train_rows, test_rows
            test_summary = summarize(test_rows, baseline_test, test_gold)
            results.append({"parameter": parameter, "absolute_change": step, "original_value": original,
                            "perturbed_value": updated, "thresholds": active_thresholds,
                            "train_split": summarize(train_rows, baseline_train, train_gold), "test_split": test_summary})
            print(f"[{index}/{len(specs)}] {parameter or 'baseline'} {step:+.2f}, "
                  f"test code accuracy {test_summary['code_metrics']['accuracy']:.1%}, "
                  f"pending reviews {len(test_summary['pending_review_ids'])}", flush=True)

    OUTPUT.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT / "full_results.json"
    report = {
        "protocol": "Retrospective one-at-a-time sensitivity on disjoint train/test PR IDs",
        "absolute_steps": ABSOLUTE_STEPS, "score_limits": [0, 1], "base_thresholds": thresholds,
        "parameter_count": len(PARAMETERS), "configuration_count": len(specs),
        "train_pr_count": len(train), "test_pr_count": len(test),
        "train_input_sha256": calibration["training_sha256"], "test_input_sha256": test_hash,
        "new_api_calls": sum(row.get("source") == REVIEW_SOURCE for row in load_review_cache().values()),
        "configurations": results,
    }
    save_report(destination, report)


if __name__ == "__main__":
    main()
