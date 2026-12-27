"""Deterministic semantic-review routing for V3.0.3 V18 results.

This module does not call a model and does not alter the three-way prediction.
It converts label-free static audit signals into an explicit review decision so
that a later cascade can call a semantic model only for unresolved records.
"""

from __future__ import annotations

from mci_method_config import DISABLED_STATIC_INDICATORS

from typing import Any, Iterable

from mci_review_value import local_review_options
from mci_diff_evidence import diff_blocks
from mci_omission_policy import changed_paths
from mci_targeted_recovery import recovery_option
from mci_claim_review_focus import retarget_coverage_question


ROUTER_VERSION = "v18-claim-focused-source-review-router-v10"

_INDICATOR_PRIORITY = {
    "conditional_and_logical_scope": 0,
    "function_completeness_and_effect": 1,
    "unmentioned_additional_changes": 2,
    "specific_fact_consistency": 3,
    "title_and_body_sufficiency": 4,
    "evidence_and_language_quality": 5,
    "mechanical_or_derived_change": 6,
    "systematic_task_aggregation": 7,
    "major_scope_omission": 8,
}

_INDICATOR_DECISION_CRITERIA = {
    "conditional_and_logical_scope": {
        "aligned": "The implemented condition has the same effective scope as the description.",
        "partial": "The same claimed condition has a verified local edge-case mismatch, but the main behavior still matches.",
        "misaligned": "The same claimed condition is verified as reversed or materially broader/narrower in the relevant code path.",
    },
    "function_completeness_and_effect": {
        "aligned": "The feature is wired into an execution path; any marker is moved/pre-existing, abstract, test-only, generated, supporting, or unrelated to the claimed feature.",
        "partial": "A marker in production code is directly tied to the claimed feature and verifies a local wiring or completion gap, while the core feature exists.",
        "misaligned": "Verified production-code evidence shows the core claimed effect is absent or opposite; an unrelated TODO, stub, placeholder, test, config, or omitted secondary change is never enough.",
    },
    "unmentioned_additional_changes": {
        "aligned": "The edits are genuinely necessary companions, direct derived output, mechanical repetitions or nonbehavioral cleanup; file role alone never establishes this.",
        "partial": "A verified independent secondary change or substantial restructuring (including existing tests) is omitted, while the described main task is implemented.",
        "misaligned": "The omitted change is dominant, changes the PR's purpose, or makes the description clearly misleading.",
    },
    "specific_fact_consistency": {
        "aligned": "The claimed mechanism, type, position, order, source, or result shape is accurate.",
        "partial": "The core behavior is correct but one non-core concrete detail is imprecise.",
        "misaligned": "A core concrete fact or implementation mechanism is absent, opposite, or materially different.",
    },
    "title_and_body_sufficiency": {
        "aligned": "The short message still covers every material behavior in the diff.",
        "partial": "It covers the main task but omits a material secondary behavior.",
        "misaligned": "It is generic or omits the dominant behavior so that it is clearly misleading.",
    },
    "evidence_and_language_quality": {
        "aligned": "The non-English description accurately expresses the changed behavior.",
        "partial": "The main meaning matches but a material detail is lost or ambiguous.",
        "misaligned": "The translated meaning conflicts with or fails to describe the dominant code change.",
    },
    "mechanical_or_derived_change": {
        "aligned": "The flagged files are mechanical/generated consequences of the stated task.",
        "partial": "Most are mechanical, but at least one material independent change is mixed in.",
        "misaligned": "The supposedly mechanical group contains a dominant independent behavior change.",
    },
    "systematic_task_aggregation": {
        "aligned": "All changed groups consistently implement the same stated task.",
        "partial": "The common task is implemented, but one material group has a secondary purpose.",
        "misaligned": "The groups implement materially different tasks and the description hides the dominant one.",
    },
}


def build_semantic_review_risk(
    result: dict[str, Any],
    predicted_label: str | None,
    input_warnings: Iterable[str] = (),
    *,
    record: dict[str, Any] | None = None,
    full_diff_available: bool = False,
    thresholds: dict[str, Any] | None = None,
    disabled_static_indicators=DISABLED_STATIC_INDICATORS,
) -> dict[str, Any]:
    """Admit only localized questions capable of changing the current label.

    full_diff_available is a compatibility argument, NOT an admission reason.
    Neither input length nor a quota nor human annotations influence this gate.
    """
    checks = result.get("evidence", {}).get("v3_0_3_rule_checks", {}).get("static_subindicators", {})
    candidates = checks.get("semantic_review_candidates", {})
    tasks = sorted(checks.get("nine_indicator_code_checks", {}).get("unresolved_semantic_tasks", []),
                   key=lambda t: _INDICATOR_PRIORITY.get(str(t.get("indicator")), 99))
    high = list(candidates.get("high_risk_reasons", []))
    medium = list(candidates.get("medium_risk_reasons", []))
    label = str(predicted_label or "")
    gate = result.get("classification_gate") or {}
    automatic = result.get("automatic_classification_gate") or {}
    omission = result.get("omission_policy") or {}
    concerns = list(omission.get("unresolved_concerns") or [])
    reverse_codes = {c["code"] for c in omission.get("alignment_reverse_audit", {}).get("unresolved_concerns", [])}
    localized_concerns = [{**c, "reverse_audit": c["code"] in reverse_codes} for c in concerns]
    warnings = list(input_warnings)
    missing = "missing_diff" in warnings or (record is not None and not str(record.get("diff") or "").strip())
    hard = label == "misaligned" or bool(result.get("core_conflict")) or gate.get("decision") == "misaligned"
    scope_protected = (gate.get("decision") == "partial"
                       or (result.get('code_prediction_proof') or {}).get('kind') == 'documented_command_framework_conflict')
    automatic_partial = automatic.get("decision") == "partial"
    options = []
    if label in {"aligned", "partial"} and not (hard or scope_protected or automatic_partial or missing):
        options = local_review_options(record, tasks, localized_concerns, result.get("_source_blocks"))
        options = [option for option in options
                   if option['task']['indicator'] not in disabled_static_indicators]
    options.sort(key=lambda o: -o["priority"])
    # Multiple descriptions of one indicator do not become independent votes.
    unique = {}
    for option in options:
        unique.setdefault(option["task"]["indicator"], option)
    options = list(unique.values())
    selected = []
    recovery = None
    recovery_audit = {}
    rejection = None
    core = {"conditional_and_logical_scope", "function_completeness_and_effect", "specific_fact_consistency"}

    def independent(a, b):
        return (a["task"]["indicator"] != b["task"]["indicator"]
                and set(a["block_ids"]).isdisjoint(b["block_ids"]))

    if label == "aligned" and options:
        selected = options[:1]
        # A second execution/condition question must have separate changed
        # evidence. Do not expand a local request into a full PR reclassification.
        if selected[0]["task"]["indicator"] in {"conditional_and_logical_scope", "function_completeness_and_effect"}:
            other = next((o for o in options[1:]
                          if o["task"]["indicator"] in {"conditional_and_logical_scope", "function_completeness_and_effect"}
                          and independent(selected[0], o)), None)
            if other:
                selected.append(other)
    elif label == "partial" and options:
        # Under the unchanged fusion policy, one ordinary local answer cannot
        # recover partial to aligned, or establish a core misalignment. Avoid
        # paying for an answer that cannot change this PR's classification.
        core_options = [o for o in options if o["task"]["indicator"] in core]
        for i, first in enumerate(core_options):
            other = next((o for o in core_options[i + 1:] if independent(first, o)), None)
            if other:
                selected = [first, other]
                break
        if not selected:
            # A dominant omission is actionable only with the existing major
            # scope gate and traceable changed evidence in two different files.
            scope = checks.get("unmentioned_secondary_change_gate") or {}
            major = (scope.get("scope_evidence_reliable")
                     and scope.get("unmentioned_substantive_effective_ratio", 0) >= 0.5
                     and scope.get("unmentioned_substantive_family_count", 0) >= 2)
            blocks = result.get("_source_blocks")
            if major:
                if blocks is None and record is not None:
                    blocks = diff_blocks(str(record.get("diff") or ""), changed_paths(str(record.get("files_changed") or "")))
                by_id = {b["id"]: b for b in blocks or []}
                for option in options:
                    paths = {by_id[bid]["path"] for bid in option["block_ids"] if bid in by_id and by_id[bid]["path"]}
                    if option["task"]["indicator"] == "unmentioned_additional_changes" and len(paths) >= 2:
                        selected = [option]
                        break
        if not selected:
            rejection = "local_answers_cannot_change_partial_under_existing_fusion_gate"
    if label == 'partial' and not selected and not (hard or scope_protected or automatic_partial or missing) and record is not None:
        blocks = result.get('_source_blocks')
        if blocks is None:
            blocks = diff_blocks(str(record.get('diff') or ''), changed_paths(str(record.get('files_changed') or '')))
        recovery = recovery_option(record, result, options, thresholds, blocks, audit=recovery_audit)
        if recovery:
            selected = [recovery]
            rejection = None
    if not selected and rejection is None:
        rejection = ("missing_diff" if missing else "protected_code_decision" if hard or scope_protected or automatic_partial
                     else "no_localized_unresolved_relation")
    # Retarget only an ALREADY admitted request. Never widen the PR queue or
    # add a second question solely because a configuration-key risk is weak.
    if selected and record is not None:
        blocks = result.get('_source_blocks')
        if blocks is None:
            blocks = diff_blocks(str(record.get('diff') or ''), changed_paths(str(record.get('files_changed') or '')))
        retargeted = [retarget_coverage_question(record, option, blocks) for option in selected]
        selected = [original if changed['task']['indicator'] in disabled_static_indicators else changed
                    for original, changed in zip(selected, retargeted)]
    reasons = [o["reason"] for o in selected]
    packet_tasks = []
    for option in selected:
        task = option["task"]
        packet_tasks.append({**task, "risk_signal_is_not_established_fact": True,
                             "decision_criteria": _INDICATOR_DECISION_CRITERIA.get(task["indicator"], {})})
    scope = checks.get("unmentioned_secondary_change_gate") or {}
    packet = None
    if selected:
        packet = {
            "instruction": "Resolve only the located unresolved relation(s); do not reclassify the whole PR.",
            "provisional_label": predicted_label,
            "provisional_evidence": {
                "claim_fulfillment_score": result.get("claim_fulfillment_score"),
                "change_coverage_score": result.get("change_coverage_score"),
                "tri_source_coherence_score": result.get("tri_source_coherence_score"),
                "code_resolved_indicator_codes": list(candidates.get("code_resolved_indicator_codes", [])),
                "evidence_limitations": list(checks.get("evidence_limitations", [])),
            },
            "task_count": len(packet_tasks), "tasks": packet_tasks,
            "gate_context": {
                "expected_indicators": [t["indicator"] for t in packet_tasks],
                "all_unresolved_tasks_covered": False,
                "allow_aligned_recovery": False,
                "targeted_recovery_certificate": recovery['recovery_certificate'] if recovery else None,
                "confirmed_omission": bool(omission.get("confirmed_issues")),
                "unresolved_omission_concerns": [c["code"] for c in concerns],
                "reviewed_concern_codes": reasons,
                "major_scope_candidate": bool(scope.get("scope_evidence_reliable")
                    and scope.get("unmentioned_substantive_effective_ratio", 0) >= 0.5
                    and scope.get("unmentioned_substantive_family_count", 0) >= 2),
            },
        }
    return {
        "router_version": ROUTER_VERSION, "provisional_label": predicted_label,
        "needs_semantic_review": bool(selected),
        "risk_level": ("high" if high or concerns else "medium") if selected else "none",
        "review_priority": selected[0]["priority"] if selected else 0,
        "routing_mode": "value_gated_local_relation" if selected else "code_direct",
        "reason_codes": reasons, "high_risk_reasons": high, "medium_risk_reasons": medium,
        "broad_risk_detected": bool(high or medium or tasks or concerns),
        "localized_option_count": len(options),
        "review_value_rejection": rejection,
        "targeted_recovery_audit": recovery_audit,
        "classification_change_possible": bool(selected),
        "code_resolved_indicator_codes": list(candidates.get("code_resolved_indicator_codes", [])),
        "hard_decision_protected": hard,
        "code_decision_protected": automatic_partial or (automatic.get("decision") == "aligned" and not selected),
        "scope_partial_protected": scope_protected, "missing_evidence_protected": missing,
        "deepseek_review_packet": packet, "prediction_changed": False,
    }


__all__ = ["ROUTER_VERSION", "build_semantic_review_risk"]
