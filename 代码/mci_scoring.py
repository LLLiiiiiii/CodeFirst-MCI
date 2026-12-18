"""V3.0.3 deterministic PR-message/code consistency scoring.

This version keeps the V3.0.2 lexical and structural scores, then performs
target-aware and sub-indicator checks that can be verified directly in PR text,
changed paths, and diff lines.  It never uses labels, annotation notes, a
language model, a network client, or a CLI.

The aggregation audit is deliberately observational: repeated added/removed
lines are reported but never cancelled automatically.  The source dataset can
contain several revisions of one PR, so blanket cancellation would invent a
final ordering that the exported data does not guarantee.
"""

from __future__ import annotations

from mci_method_config import DISABLED_STATIC_INDICATORS, METHOD_VERSION

from collections import Counter
import re
from typing import Any, Iterable

from mci_base_scoring_v2 import tokenize
from mci_base_scoring_v302 import score_record as _score_v3_0_2
from mci_static_subindicators import analyze_static_subindicators
from mci_omission_policy import analyze_omission_policy


THRESHOLD_COMPATIBLE_METHOD_VERSIONS = frozenset(
    {
        METHOD_VERSION,
        "deterministic-mci-v3.0.3-v17-code-counterevidence-routing",
        "deterministic-mci-v3.0.3-v16-material-omission-boundaries",
        "deterministic-mci-v3.0.3-v15-block-evidence-correction",
        "deterministic-mci-v3.0.3-v14-two-evidence-budget-review",
        # V17 adds code counterevidence and bidirectional review selection;
        # numeric scores and their existing calibrated thresholds are unchanged.
        "deterministic-mci-v3.0.3-v12-bidirectional-verified-review",
        "deterministic-mci-v3.0.3-v13-high-precision-fast-review",
        "deterministic-mci-v3.0.3-v9-context-aware-verified-review",
        "deterministic-mci-v3.0.3-v8-code-first-nine-indicators",
    }
)

_PRESERVE_CLAUSE = re.compile(
    r"\b(?:preserv\w*|maintain\w*|keep(?:ing|s)?)\b([^\n.;]{0,140})",
    re.IGNORECASE,
)
_RENAME = re.compile(
    r"\brenam(?:e|es|ed|ing)\s+`?([A-Za-z][A-Za-z0-9_.-]*)`?"
    r"\s+(?:to|as)\s+`?([A-Za-z][A-Za-z0-9_.-]*)`?",
    re.IGNORECASE,
)
_BACKTICK = re.compile(r"`([^`\n]{1,100})`")
_CODE_IDENTIFIER = re.compile(
    r"\b(?:[A-Za-z]+[A-Z][A-Za-z0-9]*|[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+|"
    r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+)\b"
)
_PUBLIC_API = re.compile(r"\bpublic\s+(?:api|class|method|interface|utility|utilities)\b", re.I)
_NONPUBLIC_DECLARATION = re.compile(
    r"\b(?:internal|private|protected)\s+(?:static\s+|sealed\s+|abstract\s+|async\s+)*"
    r"(?:class|interface|struct|enum)?\s*([A-Za-z_][A-Za-z0-9_]*)",
    re.IGNORECASE,
)
_PUBLIC_DECLARATION = re.compile(
    r"\bpublic\s+(?:static\s+|sealed\s+|abstract\s+|async\s+|partial\s+)*"
    r"(?:class|interface|struct|enum)?\s*([A-Za-z_][A-Za-z0-9_]*)",
    re.IGNORECASE,
)
_MAINTAINER_ONLY = re.compile(r"\bmaintainer[- ]only\b|\bonly\s+(?:repository\s+)?maintainers\b", re.I)
_COLLABORATOR_CHECK = re.compile(r"/collaborators/|repos/.+?/collaborators", re.I)
_PERMISSION_LEVEL_CHECK = re.compile(
    r"permission(?:s)?\.(?:admin|maintain|push)|role_name|"
    r"['\"]permission['\"]\s*[:=]|['\"]role_name['\"]\s*[:=]",
    re.I,
)

_GENERIC_TARGETS = {
    "all", "behavior", "behaviour", "code", "compatibility", "data", "existing",
    "feature", "functionality", "implementation", "original", "support", "value",
}


def _message(record: dict[str, Any]) -> str:
    return f"{record.get('title') or ''}\n{record.get('description') or ''}"


def _changed_lines(diff: str, prefix: str) -> Iterable[str]:
    header = prefix * 3
    for raw in (diff or "").splitlines():
        if raw.startswith(prefix) and not raw.startswith(header):
            text = raw[1:].strip()
            if text:
                yield text


def _target_signature(target: str) -> set[str]:
    # Match components rather than the combined raw identifier.  For example,
    # ``skipBalance`` must also match ``tx.skipBalance`` in a diff line.
    expanded = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", target or "")
    expanded = re.sub(r"[_.$/\\:-]+", " ", expanded)
    return {
        token
        for token in tokenize(expanded, keep_stopwords=True)
        if token not in _GENERIC_TARGETS and (len(token) >= 2 or token.isdigit())
    }


def _mentions(lines: Iterable[str], signature: set[str]) -> int:
    if not signature:
        return 0
    return sum(
        1
        for line in lines
        if signature <= set(tokenize(line, keep_stopwords=True))
    )


def _direction_counts(diff: str, target: str) -> tuple[int, int]:
    signature = _target_signature(target)
    removed = _mentions(_changed_lines(diff, "-"), signature)
    added = _mentions(_changed_lines(diff, "+"), signature)
    return removed, added


def _named_targets(text: str) -> list[str]:
    """Extract explicit code-like targets, excluding ordinary prose words."""

    values: list[str] = []
    for quoted in _BACKTICK.findall(text or ""):
        # Commands and long prose are not stable identifiers.
        if not re.search(r"\s", quoted.strip()) and len(quoted.strip()) >= 2:
            values.append(quoted.strip())
    for identifier in _CODE_IDENTIFIER.findall(text or ""):
        # Reject ordinary words and all-caps prose such as README.  A bare
        # identifier must visibly use camelCase, snake_case, or kebab-case.
        if "_" in identifier or "-" in identifier or re.search(r"[a-z][A-Z]", identifier):
            values.append(identifier)
    return list(dict.fromkeys(values))


def _expanded_preservation_violations(
    record: dict[str, Any], prior_result: dict[str, Any]
) -> list[dict[str, Any]]:
    """Check preserved camelCase/snake_case/quoted targets omitted by V3.0.2."""

    message = _message(record)
    diff = str(record.get("diff") or "")
    violations: list[dict[str, Any]] = []
    already_checked = {
        item.get("target", "").lower()
        for item in (
            prior_result.get("evidence", {})
            .get("v3_0_2_rule_checks", {})
            .get("named_preservation_violations", [])
        )
    }
    for clause in _PRESERVE_CLAUSE.findall(message):
        for target in _named_targets(clause):
            if target.lower() in already_checked:
                continue
            signature = _target_signature(target)
            if not signature:
                continue
            removed, added = _direction_counts(diff, target)
            if removed > added:
                violations.append(
                    {
                        "target": target,
                        "signature": sorted(signature),
                        "removed_mentions": removed,
                        "added_mentions": added,
                    }
                )
    return violations


def _rename_checks(record: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return reversed and incomplete explicit rename operations."""

    message = _message(record)
    diff = str(record.get("diff") or "")
    reversed_renames: list[dict[str, Any]] = []
    incomplete_renames: list[dict[str, Any]] = []
    for old, new in _RENAME.findall(message):
        old_removed, old_added = _direction_counts(diff, old)
        new_removed, new_added = _direction_counts(diff, new)
        evidence = {
            "old": old,
            "new": new,
            "old_removed": old_removed,
            "old_added": old_added,
            "new_removed": new_removed,
            "new_added": new_added,
        }
        if old_added > old_removed and new_removed > new_added:
            reversed_renames.append(evidence)
        elif old_removed > old_added and new_added == 0:
            incomplete_renames.append(evidence)
    return reversed_renames, incomplete_renames


def _public_api_conflicts(record: dict[str, Any]) -> list[dict[str, Any]]:
    """Match explicitly named public-API targets to non-public declarations."""

    # Template checklists often contain an unchecked "public API" item.  It is
    # metadata, not a claim, so remove unchecked checklist lines first.
    message = "\n".join(
        line
        for line in _message(record).splitlines()
        if not re.match(r"^\s*[-*]?\s*\[\s\]\s*", line)
    )
    if not _PUBLIC_API.search(message):
        return []
    targets = {
        part.rsplit(".", 1)[-1].removesuffix("()")
        for part in _named_targets(message)
    }
    targets = {target.lower() for target in targets if target}
    diff = str(record.get("diff") or "")
    paths = [
        item.strip().replace("\\", "/")
        for item in re.split(r"[|\r\n,]+", str(record.get("files_changed") or ""))
        if item.strip() and item.strip() != "---"
    ]
    segments = re.split(r"(?m)^---FILE---\s*$", diff)
    added_by_path: list[tuple[str, str]] = []
    for index, segment in enumerate(segments):
        path = paths[index] if index < len(paths) else ""
        added_by_path.extend((path, line) for line in _changed_lines(segment, "+"))
    added_lines = [line for _, line in added_by_path]
    public_targets = {
        match.group(1).lower()
        for path, line in added_by_path
        for match in [_PUBLIC_DECLARATION.search(line)]
        if match
        # PublicAPI text manifests describe API surface but are not executable
        # declarations. Treating them as source hid a real internal-class mismatch.
        and not re.search(r"(?:^|/)PublicAPI\.(?:Shipped|Unshipped)\.txt$", path, re.I)
    }
    conflicts: list[dict[str, Any]] = []
    for line in added_lines:
        match = _NONPUBLIC_DECLARATION.search(line)
        if not match:
            continue
        declared = match.group(1)
        if declared.lower() in targets and declared.lower() not in public_targets:
            conflicts.append({"target": declared, "declaration": line[:240]})
    return conflicts


def _refine_inherited_conflicts(
    record: dict[str, Any], result: dict[str, Any], static_checks: dict[str, Any]
) -> list[str]:
    """Suppress inherited conflicts only with stricter, object-bound evidence."""

    suppressed: list[str] = []
    reasons = list(result.get("conflict_reasons", []))
    if "claimed_added_file_missing" in reasons:
        strict_missing = any(
            item["source"] == "title" and item["status"] == "contradicted"
            for item in static_checks["explicit_file_claims"]
        )
        if not strict_missing:
            reasons.remove("claimed_added_file_missing")
            suppressed.append("ambiguous_added_file_phrase")

    if "claimed_excluded_path_was_changed" in reasons:
        message = _message(record)
        build_or_runtime_exclusion = bool(
            re.search(
                r"\bexclud\w*\b[^\n.;]{0,100}\b(?:builds?|compilation|runtime|"
                r"tests?|workflows?|packages?|coverage|scans?|lint(?:ing)?)\b",
                message,
                re.IGNORECASE,
            )
        )
        if build_or_runtime_exclusion:
            reasons.remove("claimed_excluded_path_was_changed")
            suppressed.append("exclusion_refers_to_runtime_or_build_scope")

    if suppressed:
        result["conflict_reasons"] = reasons
        result["core_conflict"] = bool(reasons)
        if not reasons:
            evidence = result.get("evidence", {})
            result["claim_fulfillment_score"] = float(
                evidence.get("v2_raw_claim_fulfillment", result["claim_fulfillment_score"])
            )
            result["tri_source_coherence_score"] = float(
                evidence.get("v2_raw_tri_source_coherence", result["tri_source_coherence_score"])
            )
    return suppressed


def _maintainer_authorization_conflict(record: dict[str, Any]) -> bool:
    """A collaborator lookup alone does not prove maintainer-level permission."""

    message = _message(record)
    added = "\n".join(_changed_lines(str(record.get("diff") or ""), "+"))
    return bool(
        _MAINTAINER_ONLY.search(message)
        and _COLLABORATOR_CHECK.search(added)
        and not _PERMISSION_LEVEL_CHECK.search(added)
    )


def _aggregation_audit(diff: str) -> dict[str, Any]:
    """Describe repeated churn without assuming the segments are chronological."""

    added = Counter(re.sub(r"\s+", " ", line).strip() for line in _changed_lines(diff, "+"))
    removed = Counter(re.sub(r"\s+", " ", line).strip() for line in _changed_lines(diff, "-"))
    overlap = sum(min(count, removed.get(line, 0)) for line, count in added.items())
    total = sum(added.values()) + sum(removed.values())
    return {
        "patch_block_count": 0 if not (diff or "").strip() else (diff.count("---FILE---") + 1),
        "added_changed_lines": sum(added.values()),
        "removed_changed_lines": sum(removed.values()),
        "identical_add_remove_pairs": overlap,
        "repeated_churn_ratio": round((2.0 * overlap / total) if total else 0.0, 6),
        "automatic_cancellation_applied": False,
    }


def score_record(record: dict[str, Any], *, source_blocks=None,
                 disabled_static_indicators=DISABLED_STATIC_INDICATORS) -> dict[str, Any]:
    """Compute V3.0.3 scores using only the five label-isolated PR fields."""

    view = {
        key: record.get(key)
        for key in ("id", "title", "description", "files_changed", "diff")
    }
    result = _score_v3_0_2(view)
    rules: list[str] = []

    preservation = _expanded_preservation_violations(view, result)
    reversed_renames, incomplete_renames = _rename_checks(view)
    public_conflicts = _public_api_conflicts(view)
    maintainer_conflict = _maintainer_authorization_conflict(view)
    static_checks = analyze_static_subindicators(view, result, disabled=disabled_static_indicators)
    suppressed_inherited_conflicts = _refine_inherited_conflicts(
        view, result, static_checks
    )

    if preservation and "named_preservation_violation" not in result.get(
        "applied_v3_0_2_rules", []
    ):
        result["change_coverage_score"] = round(
            min(float(result["change_coverage_score"]), 0.39), 6
        )
        rules.append("expanded_named_preservation_violation")

    if incomplete_renames and not result.get("core_conflict"):
        result["change_coverage_score"] = round(
            min(float(result["change_coverage_score"]), 0.39), 6
        )
        rules.append("explicit_rename_incomplete")

    if (
        static_checks["wip_unchecked_core_task"]
        and not static_checks["incomplete_test_only_claim"]
        and not result.get("core_conflict")
    ):
        result["change_coverage_score"] = round(
            min(float(result["change_coverage_score"]), 0.39), 6
        )
        rules.append("wip_with_unchecked_core_task")

    if (
        any(
            item["status"] == "incomplete"
            for item in static_checks["explicit_implementation_transitions"]
        )
        and not result.get("core_conflict")
    ):
        # A concrete "replace A with B" claim where A is removed but B is not
        # statically present is an omission signal, not automatically a hard
        # contradiction.  Cap it at partial and preserve the evidence for review.
        result["change_coverage_score"] = round(
            min(float(result["change_coverage_score"]), 0.39), 6
        )
        rules.append("explicit_implementation_transition_incomplete")

    new_conflicts: list[str] = []
    if reversed_renames:
        new_conflicts.append("explicit_rename_direction_reversed")
    if public_conflicts:
        new_conflicts.append("claimed_public_api_but_target_is_nonpublic")
    if maintainer_conflict:
        new_conflicts.append("maintainer_only_claim_checks_membership_not_permission")
    if static_checks["exclusive_docs_only_conflict"]:
        new_conflicts.append("exclusive_docs_only_claim_but_executable_changes_found")
    if static_checks["incomplete_test_only_claim"]:
        new_conflicts.append("incomplete_implementation_claim_with_supporting_files_only")
    if static_checks["title_body_operation_conflict"]["conflict"]:
        new_conflicts.append("title_body_function_set_conflict")
    if static_checks["generic_or_placeholder_message"]:
        new_conflicts.append("generic_or_placeholder_message")
    if any(
        item["source"] == "title" and item["status"] == "contradicted"
        for item in static_checks["explicit_file_claims"]
    ):
        new_conflicts.append("explicit_title_file_claim_missing")
    if any(
        item["status"] == "reversed"
        for item in static_checks["directional_target_claims"]
    ):
        new_conflicts.append("explicit_directional_target_reversed")
    if any(
        item["status"] == "reversed" and item["hard_verifiable"]
        for item in static_checks["explicit_value_claims"]
    ):
        new_conflicts.append("explicit_target_value_reversed")
    if any(
        item["status"] in {"reversed", "contradicted"}
        for item in static_checks["explicit_version_claims"]
    ):
        new_conflicts.append("explicit_version_claim_reversed_or_different")
    if any(
        item["status"] == "contradicted"
        for item in static_checks["explicit_location_claims"]
    ):
        new_conflicts.append("explicit_path_location_mismatch")
    if any(
        item["status"] == "reversed"
        for item in static_checks["explicit_data_source_claims"]
    ):
        new_conflicts.append("explicit_data_source_reversed")
    if any(
        item["status"] == "reversed"
        for item in static_checks["explicit_naming_claims"]
    ):
        new_conflicts.append("explicit_name_reversed")
    if any(
        item["status"] == "reversed"
        for item in static_checks["explicit_implementation_transitions"]
    ):
        new_conflicts.append("explicit_implementation_transition_reversed")
    if any(
        item["status"] == "contradicted"
        for item in static_checks["explicit_dependency_sections"]
    ):
        new_conflicts.append("explicit_dependency_section_mismatch")

    # File-category and body-only file gaps are useful audit signals, but static
    # patches cannot always distinguish an omitted implementation from a test or
    # documentation change embedded in another file.  They therefore do not
    # alter scores without stronger contradictory evidence.
    audited_coverage_gaps: list[str] = []
    if any(
        item["source"] == "body" and item["status"] == "contradicted"
        for item in static_checks["explicit_file_claims"]
    ):
        audited_coverage_gaps.append("explicit_body_file_claim_missing")
    if any(
        item["status"] == "contradicted"
        for item in static_checks["explicit_category_claims"]
    ):
        audited_coverage_gaps.append("explicit_file_category_claim_missing")

    if new_conflicts:
        result["conflict_reasons"] = list(
            dict.fromkeys([*result.get("conflict_reasons", []), *new_conflicts])
        )
        result["core_conflict"] = True
        result["claim_fulfillment_score"] = round(
            min(float(result["claim_fulfillment_score"]), 0.20), 6
        )
        result["tri_source_coherence_score"] = round(
            min(float(result["tri_source_coherence_score"]), 0.18), 6
        )
        rules.extend(new_conflicts)

    if not result.get("core_conflict"):
        semantic_floors = static_checks["semantic_recovery_floors"]
        old_claim = float(result["claim_fulfillment_score"])
        old_coherence = float(result["tri_source_coherence_score"])
        result["claim_fulfillment_score"] = round(
            max(old_claim, float(semantic_floors["claim_fulfillment_min"])), 6
        )
        result["tri_source_coherence_score"] = round(
            max(old_coherence, float(semantic_floors["tri_source_coherence_min"])), 6
        )
        if result["claim_fulfillment_score"] > old_claim or result["tri_source_coherence_score"] > old_coherence:
            rules.extend(static_checks["semantic_recovery_reasons"])

    recovered_coverage = float(static_checks["coverage_recovery_score"])
    if (
        not result.get("core_conflict")
        and not static_checks["coverage_problem"]
        and not rules
        and not result.get("applied_v3_0_2_rules")
    ):
        current_coverage = float(result["change_coverage_score"])
        if recovered_coverage > current_coverage:
            result["change_coverage_score"] = round(recovered_coverage, 6)
            rules.extend(static_checks["coverage_recovery_reasons"])

    # The original coverage score already combines unit, hunk, length and file
    # evidence.  Development-only repeated cross-validation showed that a
    # conservative second-stage blend is more stable than a learned classifier:
    # it keeps 70% of the original signal while restoring explicit message
    # adequacy and changed-file-category evidence.  Existing high-confidence
    # coverage penalties remain upper bounds and cannot be averaged away.
    coverage_before_blend = float(result["change_coverage_score"])
    detail_adequacy = float(result.get("evidence", {}).get("detail_adequacy", 0.0))
    category_coverage = float(result.get("evidence", {}).get("category_coverage", 0.0))
    blended_coverage = (
        0.70 * coverage_before_blend
        + 0.20 * detail_adequacy
        + 0.10 * category_coverage
    )
    protected_coverage_penalty = bool(result.get("applied_v3_0_2_rules")) or any(
        rule in {
            "expanded_named_preservation_violation",
            "explicit_rename_incomplete",
            "wip_with_unchecked_core_task",
            "explicit_implementation_transition_incomplete",
        }
        for rule in rules
    )
    if protected_coverage_penalty:
        blended_coverage = min(coverage_before_blend, blended_coverage)
    result["change_coverage_score"] = round(
        max(0.0, min(1.0, blended_coverage)), 6
    )

    # Classification gates are intentionally applied after score aggregation.
    # They preserve the diagnostic scores while preventing strong main-change
    # evidence from averaging away an omitted independent change family.
    secondary_gate = static_checks["unmentioned_secondary_change_gate"]
    result["classification_gate"] = {
        "decision": secondary_gate["decision"],
        "reason": secondary_gate["reason"],
    }
    result["automatic_classification_gate"] = static_checks[
        "automatic_classification_gate"
    ]
    result["nine_indicator_code_checks"] = static_checks[
        "nine_indicator_code_checks"
    ]
    result["omission_policy"] = analyze_omission_policy(
        view, static_checks, source_blocks=source_blocks,
        disabled_static_indicators=disabled_static_indicators,
    )
    if result['omission_policy']['decision'] == 'partial' and result['classification_gate']['decision'] == 'none':
        result['classification_gate'] = {'decision': 'partial', 'reason': result['omission_policy']['confirmed_issues'][0]['code']}
        rules.append(result['classification_gate']['reason'])
    if secondary_gate["decision"] != "none":
        rules.append(str(secondary_gate["reason"]))

    result["method_version"] = METHOD_VERSION
    result.setdefault("evidence", {})["v3_0_3_rule_checks"] = {
        "expanded_preservation_violations": preservation,
        "reversed_renames": reversed_renames,
        "incomplete_renames": incomplete_renames,
        "public_api_nonpublic_declarations": public_conflicts,
        "maintainer_authorization_conflict": maintainer_conflict,
        "suppressed_inherited_conflicts": suppressed_inherited_conflicts,
        "aggregation_audit": _aggregation_audit(str(view.get("diff") or "")),
        "static_subindicators": static_checks,
        "audited_coverage_gaps": audited_coverage_gaps,
        "coverage_blend": {
            "coverage_before_blend": round(coverage_before_blend, 6),
            "detail_adequacy": round(detail_adequacy, 6),
            "category_coverage": round(category_coverage, 6),
            "weights": {
                "coverage_before_blend": 0.70,
                "detail_adequacy": 0.20,
                "category_coverage": 0.10,
            },
            "protected_coverage_penalty": protected_coverage_penalty,
            "coverage_after_blend": result["change_coverage_score"],
        },
    }
    result["applied_v3_0_3_rules"] = rules
    return result


__all__ = [
    "METHOD_VERSION",
    "THRESHOLD_COMPATIBLE_METHOD_VERSIONS",
    "score_record",
]
