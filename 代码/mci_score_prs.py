"""Score PR CSV/JSON/JSONL with deterministic V3.0.3, without a model or API."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from mci_calibration import predict_label
from mci_io_utils import load_records, scoring_view, write_jsonl
from mci_review_routing import build_semantic_review_risk
from mci_deterministic_proofs import PROOF_VERSION, exact_edit_proof, exact_scope_counterproof, exact_command_counterproof, prediction_proof
from mci_scoring import METHOD_VERSION, THRESHOLD_COMPATIBLE_METHOD_VERSIONS, score_record


def _predict_with_input_evidence(result, view, threshold_document):
    """Predict while refusing a false semantic verdict when the patch is absent."""

    if not threshold_document:
        return None, None
    label = predict_label(
        result,
        threshold_document.get("claim_pass_min"),
        float(threshold_document["coherence_pass_min"]),
        float(threshold_document["coverage_pass_min"]),
    )
    if (
        not str(view.get("diff") or "").strip()
        and str(view.get("files_changed") or "").strip()
    ):
        # The data proves that files changed but provides no code evidence. In a
        # forced three-way task, "partial" is the honest uncertainty bucket.
        return "partial", "changed_paths_present_but_diff_missing"
    gate = result.get("classification_gate") or {}
    if gate.get("decision") == "misaligned":
        return "misaligned", gate.get("reason")
    if gate.get("decision") == "partial":
        return "partial", gate.get("reason")
    automatic_gate = result.get("automatic_classification_gate") or {}
    policy = result.get('omission_policy') or {}
    if label == 'aligned' and exact_command_counterproof(view, result):
        return 'partial', 'documented_command_framework_conflict'
    if label == 'aligned' and exact_scope_counterproof(view, result):
        return 'partial', 'exact_url_rename_has_unmentioned_editor_behavior'
    if automatic_gate.get("decision") == "partial" and label == "aligned":
        return "partial", automatic_gate.get("reason")
    if automatic_gate.get("decision") == "aligned" and label == "partial":
        if policy.get('confirmed_issues') or policy.get('unresolved_concerns'):
            # Do not erase the coverage penalty while a concrete countercheck
            # remains open. Risk alone does not downgrade a raw aligned label.
            return label, 'automatic_aligned_recovery_blocked_by_counterevidence'
        return "aligned", automatic_gate.get("reason")
    proof = policy.get('code_counterevidence', {}).get('mechanical_replacement_proof')
    if label == 'partial' and proof and not result.get('core_conflict') and not policy.get('confirmed_issues') and not policy.get('unresolved_concerns'):
        # Every supplied hunk is exactly the transformation named in the PR.
        # No score threshold is loosened, and extra edits invalidate the proof.
        return 'aligned', 'all_changed_hunks_are_explicit_mechanical_replacement'
    if label == 'partial' and exact_edit_proof(view, result, threshold_document):
        return 'aligned', 'all_edits_proven_by_exact_structural_removal'
    return label, None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--thresholds", type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        raise ValueError("input and output must be different files")
    if args.output.exists():
        raise FileExistsError("refusing to overwrite an existing score file")
    threshold_document = (
        json.loads(args.thresholds.read_text(encoding="utf-8"))
        if args.thresholds
        else None
    )
    if (
        threshold_document
        and threshold_document.get("method_version")
        not in THRESHOLD_COMPATIBLE_METHOD_VERSIONS
    ):
        raise ValueError(
            "threshold method_version does not match the active scorer: "
            f"{threshold_document.get('method_version')!r} != {METHOD_VERSION!r}"
    )
    results = []
    missing_diff_count = 0
    for record in load_records(args.input):
        view = scoring_view(record)
        result = score_record(view)
        input_warnings = []
        if not str(view.get("diff") or "").strip():
            input_warnings.append("missing_diff")
            missing_diff_count += 1
        if not str(view.get("files_changed") or "").strip():
            input_warnings.append("missing_files_changed")
        result["input_warnings"] = input_warnings
        predicted_label, prediction_override = _predict_with_input_evidence(
            result, view, threshold_document
        )
        result["predicted_label"] = predicted_label
        result["prediction_override"] = prediction_override
        result['code_prediction_policy_version'] = PROOF_VERSION
        result['code_prediction_proof'] = prediction_proof(view, result, threshold_document, prediction_override)
        result["semantic_review_risk"] = build_semantic_review_risk(
            result, predicted_label, input_warnings, record=view, thresholds=threshold_document,
        )
        results.append(result)
    write_jsonl(args.output, results)
    print(f"V3.0.3 scored {len(results)} PR(s): {args.output}")
    if missing_diff_count:
        print(
            f"Warning: {missing_diff_count} record(s) had no diff; "
            "their output includes input_warnings=['missing_diff']."
        )


if __name__ == "__main__":
    main()
