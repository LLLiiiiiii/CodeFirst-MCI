"""Fixed, model-free approximations of the three MCI dimensions.

Only ``title``, ``description``, ``files_changed`` and ``diff`` are read from a
record.  Labels and annotation fields are intentionally inaccessible to the
scoring functions.  The method uses lexical, structural and diff-direction
features; it does not call an LLM, embedding model, API or CLI.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import math
import re
from typing import Any, Iterable


METHOD_VERSION = "deterministic-mci-v2.0.0"

_TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_.$-]*|\d+(?:\.\d+)?")
_CAMEL_RE = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")
_SENTENCE_RE = re.compile(r"(?:\r?\n)+|(?<=[.!?;])\s+")

_STOPWORDS = {
    "a", "about", "after", "all", "also", "an", "and", "any", "are", "as",
    "at", "be", "because", "been", "before", "being", "but", "by", "can",
    "change", "changes", "code", "commit", "could", "description", "did", "do",
    "does", "done", "each", "ensure", "for", "from", "had", "has", "have",
    "how", "if", "in", "into", "is", "it", "its", "may", "more", "new", "no",
    "not", "of", "on", "only", "or", "our", "out", "please", "pr", "pull",
    "request", "same", "should", "so", "some", "such", "than", "that", "the",
    "their", "then", "there", "these", "this", "those", "to", "up", "use",
    "used", "using", "was", "we", "were", "when", "which", "while", "will",
    "with", "without", "would", "you", "your", "type", "summary", "note", "notes",
    "testing", "test", "tests", "true", "false", "none", "null", "return", "self",
    "const", "let", "var", "public", "private", "protected", "static", "void",
    "string", "int", "bool", "boolean", "object", "class", "function", "def",
    "import", "export", "default", "src", "main", "value", "values",
}

_CANONICAL = {
    "adds": "add", "added": "add", "adding": "add", "create": "add",
    "creates": "add", "created": "add", "introduce": "add", "introduced": "add",
    "implement": "add", "implements": "add", "implemented": "add",
    "delete": "remove", "deletes": "remove", "deleted": "remove", "removes": "remove",
    "removed": "remove", "dropping": "remove", "drop": "remove",
    "fixes": "fix", "fixed": "fix", "resolve": "fix", "resolved": "fix",
    "correct": "fix", "corrected": "fix", "repair": "fix",
    "updates": "update", "updated": "update", "modify": "update", "modified": "update",
    "changes": "update", "changed": "update", "adjust": "update", "adjusted": "update",
    "renamed": "rename", "renames": "rename", "moving": "move", "moved": "move",
    "enables": "enable", "enabled": "enable", "disables": "disable", "disabled": "disable",
    "increases": "increase", "increased": "increase", "decreases": "decrease",
    "decreased": "decrease", "merges": "merge", "merged": "merge", "splits": "split",
    "split": "split", "refactors": "refactor", "refactored": "refactor",
    "documents": "docs", "documentation": "docs", "readme": "docs",
    "configs": "config", "configuration": "config", "configurations": "config",
    "spec": "test", "specs": "test", "coverage": "test",
    "bugs": "bug", "errors": "error", "failures": "failure",
    "compatible": "compatibility", "compat": "compatibility",
}

_ACTION_TERMS = {
    "add", "remove", "fix", "update", "rename", "move", "enable", "disable",
    "increase", "decrease", "merge", "split", "refactor", "support", "prevent",
    "allow", "restrict", "replace", "deprecate", "revert", "test", "docs", "config",
}

_OPPOSITES = {
    frozenset(("add", "remove")), frozenset(("enable", "disable")),
    frozenset(("increase", "decrease")), frozenset(("merge", "split")),
    frozenset(("allow", "restrict")),
}

_FILE_CATEGORY_PATTERNS = {
    "test": ("test", "tests", "spec", "specs", "e2e", "fixture"),
    "docs": ("doc", "docs", "readme", "documentation", "changelog", "comment", "comments"),
    "config": ("config", "configuration", "yaml", "yml", "toml", "ini", "workflow", "ci"),
    "dependency": ("dependency", "dependencies", "deps", "package", "lockfile"),
}

_GENERIC_HEADINGS = {
    "description", "summary", "changes", "testing", "test plan", "tests", "checklist", "notes",
    "note", "type of change", "related issue", "screenshots", "additional context",
}

_TASK_KEYWORDS = {
    "feat": ("add", "feature", "implement", "create", "support", "introduce"),
    "fix": ("fix", "bug", "error", "issue", "resolve", "patch", "correct"),
    "docs": ("doc", "readme", "comment", "documentation", "changelog"),
    "test": ("test", "spec", "coverage", "unit", "integration", "e2e"),
    "refactor": ("refactor", "cleanup", "reorganize", "optimize", "simplify"),
    "chore": ("chore", "update", "bump", "version", "dependency", "ci", "cd"),
}


def _split_identifier(token: str) -> list[str]:
    parts: list[str] = []
    for piece in re.split(r"[_.$/\\:-]+", token):
        parts.extend(_CAMEL_RE.sub(" ", piece).split())
    return parts


def _canonicalize(token: str) -> str:
    token = token.lower().strip("-.")
    token = _CANONICAL.get(token, token)
    if token not in _CANONICAL.values() and len(token) > 5:
        if token.endswith("ies"):
            token = token[:-3] + "y"
        elif token.endswith("ing") and len(token) > 7:
            token = token[:-3]
        elif token.endswith("ed") and len(token) > 6:
            token = token[:-2]
        elif token.endswith("s") and not token.endswith("ss"):
            token = token[:-1]
    return _CANONICAL.get(token, token)


def tokenize(text: str, *, keep_stopwords: bool = False) -> list[str]:
    result: list[str] = []
    for raw in _TOKEN_RE.findall(text or ""):
        pieces = _split_identifier(raw)
        if len(pieces) > 1:
            pieces.append(raw)
        for piece in pieces:
            token = _canonicalize(piece)
            if len(token) < 2 and not token.isdigit():
                continue
            if not keep_stopwords and token in _STOPWORDS:
                continue
            result.append(token)
    return result


def _clean_message(text: str) -> str:
    kept: list[str] = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line or re.fullmatch(r"https?://\S+", line):
            continue
        plain = re.sub(r"^[#>*\-\s]+", "", line).strip()
        plain = re.sub(r"^\[[ xX]\]\s*", "", plain).strip()
        if plain.lower().rstrip(":") in _GENERIC_HEADINGS:
            continue
        if re.match(r"^(link to (devin )?run|issue link|related issue)\s*:", plain, re.I):
            continue
        plain = re.sub(r"https?://\S+", " ", plain)
        plain = re.sub(r"[`*_]", "", plain).strip()
        if plain:
            kept.append(plain)
    return "\n".join(kept)


def _action_set(text: str) -> set[str]:
    return {token for token in tokenize(text, keep_stopwords=True) if token in _ACTION_TERMS}


def _explicit_file_categories(text: str) -> set[str]:
    lower = (text or "").lower()
    found: set[str] = set()
    for category, terms in _FILE_CATEGORY_PATTERNS.items():
        if any(re.search(rf"\b{re.escape(term)}\b", lower) for term in terms):
            found.add(category)
    return found


def _path_category(path: str) -> str:
    lower = path.lower().replace("\\", "/")
    name = lower.rsplit("/", 1)[-1]
    if re.search(r"(^|/)(test|tests|spec|specs|__tests__)(/|$)", lower) or re.search(r"(^|[._-])(test|spec)\.", name):
        return "test"
    if name.startswith("readme") or name.startswith("changelog") or re.search(r"(^|/)(doc|docs)(/|$)", lower):
        return "docs"
    if name.endswith((".yml", ".yaml", ".toml", ".ini", ".cfg")) or "/.github/" in f"/{lower}" or "config" in name:
        return "config"
    if name in {"package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "requirements.txt", "poetry.lock", "cargo.lock", "go.sum"}:
        return "dependency"
    return "source"


def _infer_task_type(title: str) -> str:
    """Infer the conventional PR task type without using any dataset label."""
    lower = (title or "").lower().strip()
    prefix = lower.split(":", 1)[0].split("(", 1)[0].strip()
    if prefix in _TASK_KEYWORDS:
        return prefix
    for task, terms in _TASK_KEYWORDS.items():
        if any(re.search(rf"\b{re.escape(term)}\w*\b", lower) for term in terms):
            return task
    return ""


def _legacy_scope_adequacy(message: str, churn: int, task_type: str) -> float:
    """The useful scope signal from the paper's original 30/40/30 rule.

    It is retained as a small component, not used as a stand-alone decision.
    """
    if churn <= 0:
        return 0.5
    message_words = len((message or "").split())
    expected_words = int(min(50, max(10, churn / 20)))
    ratio = min(1.0, message_words / max(1, expected_words))
    if message_words < 10 and churn > 100:
        return min(0.6, ratio) if task_type in {"refactor", "chore", "docs"} else 0.2
    return float(ratio)


def _file_type_consistency(message: str, categories: set[str]) -> float:
    """Asymmetric old-method signal: false claims cost more than omissions."""
    mentioned = _explicit_file_categories(message)
    values: list[float] = []
    for category in ("test", "docs", "config", "dependency"):
        changed = category in categories
        claimed = category in mentioned
        if changed and claimed:
            values.append(1.0)
        elif changed:
            values.append(0.55)
        elif claimed:
            values.append(0.15)
        else:
            values.append(0.85)
    return sum(values) / len(values)


@dataclass(frozen=True)
class DiffUnit:
    """One changed file, aligned by position with the cleaned diff segments."""

    path: str
    category: str
    signature: tuple[str, ...]
    changed_lines: int


@dataclass(frozen=True)
class DiffEvidence:
    added_tokens: frozenset[str]
    removed_tokens: frozenset[str]
    context_tokens: frozenset[str]
    path_tokens: frozenset[str]
    paths: tuple[str, ...]
    categories: frozenset[str]
    hunks: tuple[tuple[str, ...], ...]
    units: tuple[DiffUnit, ...]
    diff_segment_count: int
    path_mapping_reliable: bool
    unmapped_segment_count: int
    added_lines: int
    removed_lines: int
    comment_changed_lines: int
    code_changed_lines: int

    @property
    def changed_tokens(self) -> frozenset[str]:
        return self.added_tokens | self.removed_tokens

    @property
    def all_tokens(self) -> frozenset[str]:
        return self.changed_tokens | self.context_tokens | self.path_tokens


def parse_diff(files_changed: str, diff: str) -> DiffEvidence:
    # The annotation export joins file paths with ``|``.  V1 did not split that
    # delimiter, so almost every PR incorrectly appeared to touch one giant file.
    raw_paths = [
        p.strip(" `\t")
        for p in re.split(r"[|\r\n,]+", files_changed or "")
        if p.strip(" `\t") and p.strip() != "---"
    ]
    paths = tuple(dict.fromkeys(raw_paths))
    added: list[str] = []
    removed: list[str] = []
    context: list[str] = []
    hunks: list[list[str]] = []
    current: list[str] = []
    added_lines = removed_lines = 0
    comment_changed_lines = code_changed_lines = 0

    def count_line_kind(line: str) -> None:
        nonlocal comment_changed_lines, code_changed_lines
        stripped = line.strip()
        if not stripped:
            return
        if stripped.startswith(("//", "#", "/*", "*/", "*", "///", "//!", "<!--", "-->", '\"\"\"', "'''")):
            comment_changed_lines += 1
        else:
            code_changed_lines += 1

    def finish_hunk() -> None:
        nonlocal current
        if current:
            hunks.append(current)
            current = []

    for raw in (diff or "").splitlines():
        if raw == "---FILE---" or raw.startswith("@@"):
            finish_hunk()
            continue
        if raw.startswith("+++") or raw.startswith("---") or raw.startswith("diff --git"):
            continue
        if raw.startswith("+"):
            line_tokens = tokenize(raw[1:])
            added.extend(line_tokens)
            current.extend(line_tokens)
            added_lines += 1
            count_line_kind(raw[1:])
        elif raw.startswith("-"):
            line_tokens = tokenize(raw[1:])
            removed.extend(line_tokens)
            current.extend(line_tokens)
            removed_lines += 1
            count_line_kind(raw[1:])
        else:
            context.extend(tokenize(raw[1:] if raw.startswith(" ") else raw))
    finish_hunk()

    path_tokens = tokenize(" ".join(paths))
    categories = {_path_category(path) for path in paths}
    compact_hunks: list[tuple[str, ...]] = []
    for hunk in hunks:
        counts = Counter(hunk)
        signature = sorted(counts, key=lambda t: (-counts[t], -len(t), t))[:12]
        if signature:
            compact_hunks.append(tuple(signature))

    segments = re.split(r"(?m)^---FILE---\s*$", diff or "")
    nonempty_segments = [
        segment
        for segment in segments
        if any(
            (raw.startswith("+") and not raw.startswith("+++"))
            or (raw.startswith("-") and not raw.startswith("---"))
            for raw in segment.splitlines()
        )
    ]
    # The dataset can concatenate several revisions of the same file.  In that
    # case positional alignment between ---FILE--- blocks and files_changed is
    # not trustworthy.  Keep legacy units for the numeric scorer, but expose an
    # explicit reliability flag so scope/omission rules cannot treat synthetic
    # unknown_file_N entries as real independent files.
    mapping_reliable = bool(
        len(paths) == 1 or len(nonempty_segments) <= len(paths)
    )
    unmapped_segment_count = max(0, len(nonempty_segments) - len(paths))
    units: list[DiffUnit] = []
    for index, segment in enumerate(nonempty_segments):
        changed_tokens: list[str] = []
        changed_lines = 0
        for raw in segment.splitlines():
            if raw.startswith("+++") or raw.startswith("---") or raw.startswith("@@"):
                continue
            if raw.startswith("+") or raw.startswith("-"):
                changed_tokens.extend(tokenize(raw[1:]))
                changed_lines += 1
        if not changed_tokens and not changed_lines:
            continue
        if len(paths) == 1:
            path = paths[0]
        else:
            path = paths[index] if index < len(paths) else f"unknown_file_{index + 1}"
        counts = Counter(changed_tokens)
        signature = tuple(
            sorted(
                counts,
                key=lambda token: (-(1.0 + math.log1p(counts[token])) * _token_weight(token), token),
            )[:16]
        )
        units.append(
            DiffUnit(
                path=path,
                category=_path_category(path),
                signature=signature,
                changed_lines=changed_lines,
            )
        )

    return DiffEvidence(
        added_tokens=frozenset(added), removed_tokens=frozenset(removed),
        context_tokens=frozenset(context), path_tokens=frozenset(path_tokens),
        paths=paths, categories=frozenset(categories), hunks=tuple(compact_hunks),
        units=tuple(units),
        diff_segment_count=len(nonempty_segments),
        path_mapping_reliable=mapping_reliable,
        unmapped_segment_count=unmapped_segment_count,
        added_lines=added_lines, removed_lines=removed_lines,
        comment_changed_lines=comment_changed_lines,
        code_changed_lines=code_changed_lines,
    )


def _token_weight(token: str) -> float:
    if token.isdigit():
        return 2.0
    return 1.0 + min(len(token), 12) / 12.0


def _weighted_recall(source: Iterable[str], evidence: Iterable[str]) -> float:
    source_set = set(source)
    evidence_set = set(evidence)
    if not source_set:
        return 0.5
    total = sum(_token_weight(t) for t in source_set)
    hit = sum(_token_weight(t) for t in source_set if t in evidence_set)
    return hit / total if total else 0.5


def _weighted_f1(left: Iterable[str], right: Iterable[str]) -> float:
    a, b = set(left), set(right)
    if not a and not b:
        return 0.5
    if not a or not b:
        return 0.0
    recall_ab = _weighted_recall(a, b)
    recall_ba = _weighted_recall(b, a)
    return 2 * recall_ab * recall_ba / (recall_ab + recall_ba) if recall_ab + recall_ba else 0.0


def _diff_actions(ev: DiffEvidence) -> set[str]:
    actions: set[str] = set()
    if ev.added_lines and not ev.removed_lines:
        actions.add("add")
    elif ev.removed_lines and not ev.added_lines:
        actions.add("remove")
    elif ev.added_lines or ev.removed_lines:
        actions.add("update")
        if ev.added_lines > ev.removed_lines * 1.5:
            actions.add("add")
        if ev.removed_lines > ev.added_lines * 1.5:
            actions.add("remove")
    actions |= {t for t in ev.changed_tokens if t in _ACTION_TERMS}
    if "test" in ev.categories:
        actions.add("test")
    if "docs" in ev.categories:
        actions.add("docs")
    if "config" in ev.categories:
        actions.add("config")
    return actions


def _has_opposition(left: set[str], right: set[str]) -> bool:
    if left & right:
        return False
    for pair in _OPPOSITES:
        first, second = tuple(pair)
        if (first in left and second in right) or (second in left and first in right):
            return True
    return False


def _action_agreement(claim_actions: set[str], evidence_actions: set[str]) -> float:
    if not claim_actions:
        return 0.6
    if claim_actions & evidence_actions:
        return 1.0
    if _has_opposition(claim_actions, evidence_actions):
        return 0.0
    if claim_actions <= {"fix", "support", "prevent", "allow", "replace", "refactor"} and evidence_actions:
        return 0.55
    return 0.25


def _extract_claims(title: str, description: str) -> list[tuple[str, float, str]]:
    claims: list[tuple[str, float, str]] = []
    seen: set[str] = set()
    clean_title = _clean_message(title)
    if tokenize(clean_title):
        claims.append((clean_title, 2.0, "title"))
        seen.add(" ".join(tokenize(clean_title)))
    for part in _SENTENCE_RE.split(_clean_message(description)):
        part = part.strip(" -*\t")
        signature = " ".join(tokenize(part))
        if not signature or signature in seen:
            continue
        part_tokens = tokenize(part)
        if len(part_tokens) >= 3 or (len(part_tokens) >= 2 and _action_set(part)):
            claims.append((part, 1.0, "body"))
            seen.add(signature)
        if len(claims) >= 16:
            break
    return claims


def _claim_support(claim: str, ev: DiffEvidence) -> tuple[float, dict[str, Any]]:
    claim_tokens = tokenize(claim)
    actions = _action_set(claim)
    if actions & {"remove", "disable", "decrease"}:
        evidence = ev.removed_tokens | ev.context_tokens | ev.path_tokens
    elif actions & {"add", "enable", "increase"}:
        evidence = ev.added_tokens | ev.context_tokens | ev.path_tokens
    else:
        evidence = ev.all_tokens
    lexical = _weighted_recall(claim_tokens, evidence)
    action = _action_agreement(actions, _diff_actions(ev))
    file_claims = _explicit_file_categories(claim)
    if file_claims:
        file_score = len(file_claims & set(ev.categories)) / len(file_claims)
        score = 0.65 * lexical + 0.20 * action + 0.15 * file_score
    else:
        file_score = None
        score = 0.78 * lexical + 0.22 * action
    return max(0.0, min(1.0, score)), {
        "lexical_support": round(lexical, 6), "action_support": round(action, 6),
        "file_claim_support": None if file_score is None else round(file_score, 6),
    }


def _core_conflicts(title: str, body: str, ev: DiffEvidence) -> list[str]:
    reasons: list[str] = []
    title_actions = _action_set(title)
    body_actions = _action_set(body)
    title_targets = set(tokenize(title)) - title_actions
    body_targets = set(tokenize(body)) - body_actions
    if (
        title_actions and body_actions
        and _has_opposition(title_actions, body_actions)
        and bool(title_targets & body_targets)
    ):
        reasons.append("title_body_opposite_actions")

    # A number is a claim only when syntax marks it as the target value.  Merely
    # mentioning issue numbers, old values or test counts must not cause conflict.
    target_number_patterns = (
        r"\b(?:set|sets|setting|default|limit|value|version|year)\s+(?:to\s+)?(\d+(?:\.\d+)?)\b",
        r"\b(?:increase|decrease|update|change|bump|from)\b[^\n.;]{0,60}?\bto\s+(\d+(?:\.\d+)?)\b",
        r"\b[A-Za-z_][A-Za-z0-9_]*\s*=\s*(\d+(?:\.\d+)?)\b",
    )
    message_text = f"{title}\n{body}"
    target_numbers = {
        match.group(1)
        for pattern in target_number_patterns
        for match in re.finditer(pattern, message_text, re.I)
    }
    if target_numbers:
        added_numbers = {t for t in ev.added_tokens | ev.context_tokens if t.isdigit()}
        removed_numbers = {t for t in ev.removed_tokens if t.isdigit()}
        contradicted = (target_numbers & removed_numbers) - added_numbers
        if contradicted:
            reasons.append("claimed_numeric_value_removed")

    # A functional claim cannot be fulfilled by a comment-only patch.  Explicit
    # documentation/comment claims are exempt, which keeps documentation PRs valid.
    title_actions = _action_set(title)
    title_categories = _explicit_file_categories(title)
    functional_actions = {"add", "fix", "enable", "support", "prevent", "allow", "replace"}
    if (
        ev.comment_changed_lines > 0
        and ev.code_changed_lines == 0
        and bool(title_actions & functional_actions)
        and "docs" not in title_categories
    ):
        reasons.append("functional_claim_but_comment_only_diff")
    return reasons


def score_record(record: dict[str, Any]) -> dict[str, Any]:
    """Compute all three scores from the four allowed PR fields."""
    title = str(record.get("title") or "")
    description = str(record.get("description") or "")
    files_changed = str(record.get("files_changed") or "")
    diff = str(record.get("diff") or "")
    clean_body = _clean_message(description)
    ev = parse_diff(files_changed, diff)
    claims = _extract_claims(title, description)

    claim_details: list[dict[str, Any]] = []
    weighted_scores: list[tuple[float, float]] = []
    for claim, weight, source in claims:
        score, details = _claim_support(claim, ev)
        weighted_scores.append((score, weight))
        claim_details.append({"source": source, "text": claim[:300], "score": round(score, 6), **details})
    if not ev.changed_tokens:
        claim_fulfillment = 0.0 if claims else 0.2
    elif weighted_scores:
        claim_fulfillment = sum(s * w for s, w in weighted_scores) / sum(w for _, w in weighted_scores)
    else:
        claim_fulfillment = 0.2

    message_tokens = set(tokenize(f"{title}\n{clean_body}"))
    hunk_scores: list[float] = []
    for signature in ev.hunks:
        hunk_scores.append(_weighted_recall(signature, message_tokens))
    hunk_coverage = sum(hunk_scores) / len(hunk_scores) if hunk_scores else (0.0 if ev.changed_tokens else 0.5)

    unit_scores: list[tuple[float, float]] = []
    mentioned_categories = _explicit_file_categories(f"{title}\n{clean_body}")
    for unit in ev.units:
        lexical = _weighted_recall(unit.signature, message_tokens)
        path_support = _weighted_recall(tokenize(unit.path), message_tokens)
        if unit.category == "source":
            category_support = 0.65
        else:
            category_support = 1.0 if unit.category in mentioned_categories else 0.25
        support = 0.65 * lexical + 0.20 * path_support + 0.15 * category_support
        unit_scores.append((support, 1.0 + math.log1p(unit.changed_lines)))
    if unit_scores:
        unit_coverage = sum(score * weight for score, weight in unit_scores) / sum(
            weight for _, weight in unit_scores
        )
    else:
        unit_coverage = 0.0 if ev.changed_tokens else 0.5

    important_categories = set(ev.categories) & {"test", "docs", "config", "dependency"}
    if important_categories:
        category_coverage = sum(
            1.0 if category in mentioned_categories else 0.25
            for category in important_categories
        ) / len(important_categories)
    else:
        category_coverage = 0.75

    file_count = max(1, len(ev.paths))
    hunk_count = len(ev.hunks)
    changed_line_count = ev.added_lines + ev.removed_lines
    informative_message_words = len(message_tokens)
    expected_detail = (
        8.0
        + 3.0 * math.sqrt(file_count)
        + 2.0 * math.sqrt(hunk_count)
        + 0.30 * math.sqrt(changed_line_count)
    )
    detail_ratio = informative_message_words / expected_detail if expected_detail else 1.0
    detail_adequacy = min(1.0, detail_ratio / 1.40)
    if len(tokenize(clean_body)) < 5 and (file_count > 2 or hunk_count > 3):
        detail_adequacy = min(detail_adequacy, 0.20)

    legacy_scope_adequacy = _legacy_scope_adequacy(
        f"{title}\n{clean_body}", changed_line_count, _infer_task_type(title)
    )
    file_type_consistency = _file_type_consistency(
        f"{title}\n{clean_body}", set(ev.categories)
    )

    # Coverage is deliberately bottleneck-aware.  A long message with weak
    # diff support, or a lexically similar message that omits most of a broad
    # patch, cannot compensate for its weak side through a simple average.
    coverage_core = (
        0.25 * unit_coverage
        + 0.15 * hunk_coverage
        + 0.25 * detail_adequacy
        + 0.25 * min(unit_coverage, detail_adequacy)
        + 0.10 * category_coverage
    )
    change_coverage = 0.90 * coverage_core + 0.10 * legacy_scope_adequacy
    if not ev.changed_tokens:
        change_coverage = 0.0
    scope_omission_signal = (1.0 - detail_adequacy) * (1.0 - unit_coverage)

    title_tokens = tokenize(_clean_message(title))
    body_tokens = tokenize(clean_body)
    title_body_lexical = _weighted_f1(title_tokens, body_tokens) if body_tokens else 0.5
    title_body_action = _action_agreement(_action_set(title), _action_set(clean_body)) if body_tokens else 0.5
    title_body = 0.7 * title_body_lexical + 0.3 * title_body_action
    title_diff, _ = _claim_support(title, ev) if title_tokens else (0.2, {})
    body_claim_scores = [d["score"] for d in claim_details if d["source"] == "body"]
    body_diff = sum(body_claim_scores) / len(body_claim_scores) if body_claim_scores else 0.5
    coherence = 0.30 * title_body + 0.35 * title_diff + 0.35 * body_diff

    conflicts = _core_conflicts(title, clean_body, ev)
    if conflicts:
        coherence = min(coherence, 0.20)
        claim_fulfillment = min(claim_fulfillment, 0.25)
    if not ev.changed_tokens:
        coherence = 0.0

    return {
        "id": str(record.get("id") or ""),
        "method_version": METHOD_VERSION,
        "claim_fulfillment_score": round(max(0.0, min(1.0, claim_fulfillment)), 6),
        "change_coverage_score": round(max(0.0, min(1.0, change_coverage)), 6),
        "tri_source_coherence_score": round(max(0.0, min(1.0, coherence)), 6),
        "core_conflict": bool(conflicts),
        "conflict_reasons": conflicts,
        "evidence": {
            "claim_count": len(claims), "claims": claim_details,
            "changed_files": len(ev.paths), "changed_file_categories": sorted(ev.categories),
            "added_lines": ev.added_lines, "removed_lines": ev.removed_lines,
            "comment_changed_lines": ev.comment_changed_lines,
            "code_changed_lines": ev.code_changed_lines,
            "hunk_count": len(ev.hunks), "hunk_coverage": round(hunk_coverage, 6),
            "unit_count": len(ev.units), "unit_coverage": round(unit_coverage, 6),
            "category_coverage": round(category_coverage, 6),
            "file_type_consistency": round(file_type_consistency, 6),
            "detail_ratio": round(detail_ratio, 6),
            "detail_adequacy": round(detail_adequacy, 6),
            "legacy_scope_adequacy": round(legacy_scope_adequacy, 6),
            "scope_omission_signal": round(scope_omission_signal, 6),
            "title_body_coherence": round(title_body, 6),
            "title_diff_coherence": round(title_diff, 6),
            "body_diff_coherence": round(body_diff, 6),
        },
    }
