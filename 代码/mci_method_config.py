"""Shared configuration for the five-check paper method."""

DISABLED_STATIC_INDICATORS = frozenset({
    "systematic_task_aggregation",
    "title_and_body_sufficiency",
    "evidence_and_language_quality",
    "major_scope_omission",
})
ACTIVE_STATIC_INDICATORS = (
    "mechanical_or_derived_change",
    "unmentioned_additional_changes",
    "specific_fact_consistency",
    "function_completeness_and_effect",
    "conditional_and_logical_scope",
)
THRESHOLD_KEYS = ("coherence_pass_min", "coverage_pass_min")
METHOD_VERSION = "code-first-five-check-selective-cascade"
