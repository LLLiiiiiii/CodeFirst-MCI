"""V3 scoring: audited v2 evidence plus explicit verifiable contradictions.

The code remains deterministic and model-free.  It reads only the five fields
allowed by ``scoring_view`` and never accesses labels or annotation notes.
"""

from __future__ import annotations

import re
from typing import Any

from mci_base_scoring_v2 import score_record as _score_v2


METHOD_VERSION = "deterministic-mci-v3.0.1"

_EXTENSIONS = (
    "json|yaml|yml|toml|tsx|jsx|java|html|lock|xml|cpp|rst|txt|md|py|js|ts|"
    "go|rs|kt|cs|css|sh|ps1|c|h"
)
_ADDED_FILE_CLAIM = re.compile(
    rf"\b(?:add|adds|added|create|creates|created)(?:\s+\w+){{0,3}}\s+"
    rf"([\w.-]+\.(?:{_EXTENSIONS}))\b",
    re.IGNORECASE,
)
_EXCLUDED_PATH_CLAIM = re.compile(
    r"\b(?:exclude|excluded|excluding)\s+[`*]*([\w./@-]+)", re.IGNORECASE
)
_STRICT_ASCII_CLAIM = re.compile(
    r"\b(?:"
    r"ascii[- ]only|strict(?:ly)?\s+ascii|ascii\s+characters?\s+only|"
    r"(?:restrict|restricts|restricted|restricting|limit|limits|limited|limiting)"
    r"\b[^\n.;]{0,80}\b(?:to\s+)?ascii|"
    r"(?:validate|validates|validated|validating|enforce|enforces|enforced|"
    r"enforcing|ensure|ensures|ensured|ensuring|check|checks|checked|checking)"
    r"\b[^\n.;]{0,80}\bascii"
    r")\b",
    re.IGNORECASE,
)
_COMMENT_PREFIXES = (
    "//", "#", "/*", "*/", "*", "///", "//!", "<!--", "-->", '"""', "'''",
)


def _paths(files_changed: str) -> list[str]:
    return [
        value.strip().lower()
        for value in re.split(r"[|\r\n,]+", files_changed or "")
        if value.strip() and value.strip() != "---"
    ]


def _added_executable_text(diff: str) -> str:
    """Return only added, non-comment diff lines for directional checks."""
    added: list[str] = []
    for raw in (diff or "").splitlines():
        if not raw.startswith("+") or raw.startswith("+++"):
            continue
        line = raw[1:].strip()
        if not line or line.startswith(_COMMENT_PREFIXES):
            continue
        added.append(line)
    return "\n".join(added)


def _explicit_conflicts(record: dict[str, Any]) -> tuple[list[str], dict[str, Any]]:
    title = str(record.get("title") or "")
    description = str(record.get("description") or "")
    message = f"{title}\n{description}"
    diff = str(record.get("diff") or "")
    paths = _paths(str(record.get("files_changed") or ""))
    basenames = {path.rsplit("/", 1)[-1] for path in paths}
    reasons: list[str] = []

    # High-precision rule: if the title explicitly says a concrete file is
    # added/created, that filename must be present in files_changed.
    added_file_claims = sorted({match.lower() for match in _ADDED_FILE_CLAIM.findall(title)})
    missing_added_files = [name for name in added_file_claims if name not in basenames]
    if missing_added_files:
        reasons.append("claimed_added_file_missing")

    # "Excluded X" means X must not be part of the submitted change set.
    excluded_claims = sorted(
        {
            match.lower().strip("`*/.,")
            for match in _EXCLUDED_PATH_CLAIM.findall(message)
            if len(match.lower().strip("`*/.,")) >= 4
        }
    )
    changed_excluded_paths = [
        target for target in excluded_claims if any(target in path for path in paths)
    ]
    if changed_excluded_paths:
        reasons.append("claimed_excluded_path_was_changed")

    # A strict ASCII constraint conflicts with newly added executable Latin-1
    # handling.  Removed lines, context and comments are deliberately excluded:
    # deleting Latin-1 support in favour of ASCII must not be treated as a conflict.
    strict_ascii_claim = bool(_STRICT_ASCII_CLAIM.search(message))
    added_executable = _added_executable_text(diff).lower()
    latin1_in_added_code = any(
        token in added_executable for token in ("latin-1", "latin1", "iso-8859")
    )
    ascii_latin1_conflict = strict_ascii_claim and latin1_in_added_code
    if ascii_latin1_conflict:
        reasons.append("claimed_ascii_but_diff_uses_latin1")

    return reasons, {
        "claimed_added_files": added_file_claims,
        "missing_added_files": missing_added_files,
        "claimed_excluded_paths": excluded_claims,
        "changed_excluded_paths": changed_excluded_paths,
        "strict_ascii_claim": strict_ascii_claim,
        "latin1_in_added_executable_code": latin1_in_added_code,
        "ascii_latin1_conflict": ascii_latin1_conflict,
    }


def score_record(record: dict[str, Any]) -> dict[str, Any]:
    """Return the three v3 scores and auditable conflict evidence."""
    result = _score_v2(record)
    raw_claim = float(result["claim_fulfillment_score"])
    raw_coherence = float(result["tri_source_coherence_score"])
    extra_reasons, extra_evidence = _explicit_conflicts(record)
    all_reasons = list(dict.fromkeys([*result.get("conflict_reasons", []), *extra_reasons]))

    result["method_version"] = METHOD_VERSION
    result["conflict_reasons"] = all_reasons
    result["core_conflict"] = bool(all_reasons)
    if extra_reasons:
        result["claim_fulfillment_score"] = round(min(raw_claim, 0.25), 6)
        result["tri_source_coherence_score"] = round(min(raw_coherence, 0.20), 6)
    result["evidence"]["v2_raw_claim_fulfillment"] = raw_claim
    result["evidence"]["v2_raw_tri_source_coherence"] = raw_coherence
    result["evidence"]["v3_explicit_conflict_checks"] = extra_evidence
    return result
