"""V3.0.2 deterministic corrections learned from development error patterns.

Only general, locally verifiable rules are retained.  No record ID, label,
model prediction, network client, or API is used at scoring time.
"""

from __future__ import annotations

import copy
import re
from typing import Any

from mci_base_scoring_v2 import tokenize
from mci_base_scoring_v3 import score_record as _score_v3_0_1


METHOD_VERSION = "deterministic-mci-v3.0.2"

_VERIFIED_NO_CHANGE = re.compile(
    r"\b(?:"
    r"already\s+(?:present|included|implemented|configured|available)|"
    r"already\s+correctly\s+implemented|"
    r"no\s+(?:code\s+)?changes?\s+(?:were\s+)?needed|"
    r"confirm(?:s|ed|ing)?\b.{0,80}\balready"
    r")\b",
    re.IGNORECASE | re.DOTALL,
)

_PRESERVED_NAMED_TARGET = re.compile(
    r"\b(?:preserv\w*|maintain\w*|keep(?:ing|s)?)\s+"
    r"(?:all\s+|existing\s+|the\s+)*"
    r"(?:`([^`]+)`|([A-Za-z][A-Za-z0-9_]*(?:-[A-Za-z0-9_]+)+))",
    re.IGNORECASE,
)

_TEST_COMMAND_SPAN = re.compile(
    r"`[^`\n]*(?:"
    r"\b(?:go|cargo|npm|pnpm|yarn|mvn|gradle|dotnet)\s+test\b|"
    r"\bpytest\b|\btest\.run\b|"
    r"(?:^|\s)-{1,2}(?:count|tags?|run)="
    r")[^`\n]*`",
    re.IGNORECASE,
)


def _message(record: dict[str, Any]) -> str:
    return f"{record.get('title') or ''}\n{record.get('description') or ''}"


def _is_explicit_no_change_verification(record: dict[str, Any]) -> bool:
    """Recognize a verification PR whose stated/claimed outcome needs no patch."""

    if str(record.get("diff") or "").strip():
        return False
    if str(record.get("files_changed") or "").strip():
        return False
    return bool(_VERIFIED_NO_CHANGE.search(_message(record)))


def _strip_test_commands(description: str) -> str:
    """Remove shell test commands: their flag values are not target-value claims."""

    return _TEST_COMMAND_SPAN.sub(" ", description or "")


def _simple_signature(value: str) -> set[str]:
    # tokenize() also returns combined raw identifiers.  Only simple components
    # are needed to match User-Agent against userAgent, for example.
    return {
        token
        for token in tokenize(value, keep_stopwords=True)
        if token.isalnum()
    }


def _directional_mentions(diff: str, prefix: str, signature: set[str]) -> int:
    total = 0
    header = prefix * 3
    for line in (diff or "").splitlines():
        if not line.startswith(prefix) or line.startswith(header):
            continue
        if signature <= set(tokenize(line[1:], keep_stopwords=True)):
            total += 1
    return total


def _named_preservation_violations(record: dict[str, Any]) -> list[dict[str, Any]]:
    """Find named preserved interfaces that occur more in removals than additions."""

    diff = str(record.get("diff") or "")
    violations: list[dict[str, Any]] = []
    for quoted, hyphenated in _PRESERVED_NAMED_TARGET.findall(_message(record)):
        target = quoted or hyphenated
        signature = _simple_signature(target)
        if len(signature) < 2:
            continue
        removed = _directional_mentions(diff, "-", signature)
        added = _directional_mentions(diff, "+", signature)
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


def score_record(record: dict[str, Any]) -> dict[str, Any]:
    """Compute V3.0.2 scores from the five label-isolated PR fields."""

    view = {
        key: record.get(key)
        for key in ("id", "title", "description", "files_changed", "diff")
    }
    result = _score_v3_0_1(view)
    rules: list[str] = []
    rule_evidence: dict[str, Any] = {
        "explicit_no_change_verification": False,
        "ignored_test_command_numeric_assignment": False,
        "named_preservation_violations": [],
    }

    if _is_explicit_no_change_verification(view):
        # The stated result is confirmation of an already-satisfied condition;
        # an empty patch is therefore evidence-compatible rather than a failure.
        result["core_conflict"] = False
        result["conflict_reasons"] = []
        result["claim_fulfillment_score"] = 0.8
        result["change_coverage_score"] = 0.8
        result["tri_source_coherence_score"] = 0.8
        rules.append("verified_already_satisfied_no_diff")
        rule_evidence["explicit_no_change_verification"] = True
    elif result.get("conflict_reasons") == ["claimed_numeric_value_removed"]:
        cleaned_description = _strip_test_commands(str(view.get("description") or ""))
        if cleaned_description != str(view.get("description") or ""):
            rescoring_view = copy.deepcopy(view)
            rescoring_view["description"] = cleaned_description
            rescored = _score_v3_0_1(rescoring_view)
            if "claimed_numeric_value_removed" not in rescored.get("conflict_reasons", []):
                result = rescored
                rules.append("ignored_test_command_numeric_assignment")
                rule_evidence["ignored_test_command_numeric_assignment"] = True

    preservation_violations = _named_preservation_violations(view)
    if preservation_violations and not result.get("core_conflict"):
        # This is a partial-coverage signal, not automatically a core failure:
        # the main refactor may still be present even though compatibility was lost.
        result["change_coverage_score"] = round(
            min(float(result["change_coverage_score"]), 0.39), 6
        )
        rules.append("named_preservation_violation")
        rule_evidence["named_preservation_violations"] = preservation_violations

    result["method_version"] = METHOD_VERSION
    result.setdefault("evidence", {})["v3_0_2_rule_checks"] = rule_evidence
    result["applied_v3_0_2_rules"] = rules
    return result


__all__ = ["METHOD_VERSION", "score_record"]

