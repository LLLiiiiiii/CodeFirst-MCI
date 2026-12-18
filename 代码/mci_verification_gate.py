"""Evidence gates shared by the router and final deterministic fusion.

Distinct families and distinct diff hunks are a conservative independence proxy,
not a proof that two model answers are semantically independent.
"""

from __future__ import annotations

from typing import Any
from mci_core_scope_proof import VERSION as CORE_SCOPE_VERSION


INDICATOR_FAMILIES = {
    "description_claim_fulfillment": "claims",
    "overall_change_coverage": "coverage",
    "conditional_and_logical_scope": "conditions",
    "function_completeness_and_effect": "execution",
    "specific_fact_consistency": "facts",
    "evidence_and_language_quality": "language",
    "unmentioned_additional_changes": "coverage",
    "major_scope_omission": "coverage",
    "title_and_body_sufficiency": "coverage",
    "mechanical_or_derived_change": "coverage",
    "systematic_task_aggregation": "coverage",
    "supporting_change_relationship": "coverage",
}
CORE_INDICATORS = {
    "conditional_and_logical_scope",
    "function_completeness_and_effect",
    "specific_fact_consistency",
}


def distinct_task_pair(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Choose at most two questions from different risk families."""
    selected: list[dict[str, Any]] = []
    families: set[str] = set()
    for task in tasks:
        family = INDICATOR_FAMILIES.get(str(task.get("indicator")))
        if family and family not in families:
            selected.append(task)
            families.add(family)
        if len(selected) == 2:
            break
    return selected


def _independent_evidence(left: dict[str, Any], right: dict[str, Any]) -> bool:
    lf = INDICATOR_FAMILIES.get(str(left.get("indicator")))
    rf = INDICATOR_FAMILIES.get(str(right.get("indicator")))
    if not lf or not rf or lf == rf:
        return False
    for task in (left, right):
        if not (
            task.get("evidence_verified")
            and task.get("relation_verified")
            and task.get("evidence_quote")
            and task.get("evidence_regions")
        ):
            return False
    # Multiple indicators quoting the same hunk do not supply a second vote.
    if set(left["evidence_regions"]) & set(right["evidence_regions"]):
        return False
    lq = " ".join(str(left["evidence_quote"]).split())
    rq = " ".join(str(right["evidence_quote"]).split())
    return not (lq in rq or rq in lq)


def fusion_decision(small_label: str, review: dict[str, Any]) -> dict[str, Any]:
    """One evidenced issue permits partial; severe/recovery changes stay strict."""
    def result(label: str, reason: str) -> dict[str, Any]:
        return {"label": label, "reason": reason, "overridden": label != small_label}

    if small_label == "misaligned":
        return result(small_label, "code_misaligned_protected")
    tasks = list(review.get("tasks") or [])
    context = review.get("gate_context") or {}
    expected = context.get("expected_indicators") or []
    if (
        not 1 <= len(tasks) <= 2 or len(set(expected)) != len(tasks)
        or sorted(str(t.get("indicator")) for t in tasks) != sorted(expected)
    ):
        return result('partial' if context.get('confirmed_omission') else small_label, "requested_relations_must_match")

    actionable = [t for t in tasks if t.get('evidence_verified') and t.get('relation_verified')
                  and t.get('evidence_quote') and t.get('evidence_regions')]
    issues = [t for t in actionable if t.get('effect') in {'partial', 'misaligned'}]
    if issues:
        for task in issues:
            proof = task.get('core_scope_certificate') or {}
            if (task.get('indicator') == 'conditional_and_logical_scope'
                    and task.get('answer') == 'reversed_or_opposite' and task.get('effect') == 'misaligned'
                    and task.get('file_binding_verified') and context.get('full_diff_supplied')
                    and proof.get('version') == CORE_SCOPE_VERSION
                    and proof.get('kind') == 'core_error_filter_replaced_by_unconditional_return'
                    and proof.get('block_id') and proof.get('path') and proof.get('restriction_quote')
                    and proof.get('scope') == 'one_supplied_revision' and proof.get('final_state_inferred') is False
                    and proof.get('path') == task.get('evidence_path')
                    and proof.get('block_id') == task.get('evidence_block')
                    and proof.get('block_id') in task.get('evidence_regions', [])):
                return result('misaligned', 'explicit_core_condition_opposite_with_code_certificate')
        if any(t.get('answer') == 'dominant_or_misleading' and t.get('major_evidence_verified')
               and t.get('indicator') in {'unmentioned_additional_changes', 'major_scope_omission'} for t in issues
               ) and (context.get('full_diff_supplied') or context.get('major_scope_candidate')):
            return result('misaligned', 'dominant_omission_with_two_verified_file_evidence')
        if len(issues) == 2 and _independent_evidence(issues[0], issues[1]) and all(
            t.get('effect') == 'misaligned' and t.get('indicator') in CORE_INDICATORS for t in issues
        ):
            return result('misaligned', 'two_independent_core_conflicts')
        return result('partial', 'one_explicit_evidenced_local_issue')

    if context.get('confirmed_omission'):
        return result('partial', 'confirmed_omission_cannot_be_averaged_away')
    certificate = context.get('targeted_recovery_certificate') or {}
    if small_label == 'partial' and expected == ['supporting_change_relationship'] and len(actionable) == 1:
        main = set(certificate.get('main_block_ids') or [])
        flagged = set(certificate.get('flagged_block_ids') or [])
        all_ids = set(certificate.get('all_block_ids') or [])
        task = actionable[0]
        if (certificate.get('coverage_only_failure') and certificate.get('other_code_checks_passed')
                and certificate.get('all_blocks_accounted') and main and flagged
                and main.isdisjoint(flagged) and main | flagged == all_ids
                and context.get('full_diff_supplied') and task.get('answer') == 'supporting'
                and task.get('effect') == 'none'
                and set(task.get('verified_supporting_blocks') or []) == flagged):
            return result('aligned', 'enumerated_companions_verified_after_other_code_checks_passed')
    effects = [task.get("effect") for task in tasks]
    if (
        small_label == "partial"
        and effects == ["none", "none"]
        and set(expected) == {'description_claim_fulfillment', 'overall_change_coverage'}
        and len(actionable) == 2
        and _independent_evidence(tasks[0], tasks[1])
        and context.get("allow_aligned_recovery")
        and context.get("all_unresolved_tasks_covered")
        and context.get("full_diff_supplied")
        and not context.get('unresolved_omission_concerns')
    ):
        return result("aligned", "all_unresolved_relations_supported_with_full_evidence")
    return result(small_label, "mixed_uncertain_or_incomplete_review_preserves_code")
