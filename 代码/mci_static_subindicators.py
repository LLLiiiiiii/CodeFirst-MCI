"""Deterministic sub-indicators that are verifiable from PR text and a static diff.

The checks in this module deliberately use only ``title``, ``description``,
``files_changed`` and ``diff``.  They do not infer runtime success, test
execution, production behaviour, performance, or facts that require repository
history.  Missing static evidence is reported as ``unknown`` rather than turned
into a contradiction.
"""

from __future__ import annotations

from mci_method_config import DISABLED_STATIC_INDICATORS

from itertools import combinations
import re
import unicodedata
from typing import Any, Iterable

from mci_base_scoring_v2 import parse_diff, tokenize


_EXTENSIONS = (
    "json|yaml|yml|toml|tsx|jsx|java|html|lock|xml|cpp|rst|txt|md|py|js|ts|"
    "go|rs|kt|cs|css|sh|ps1|c|h|gradle|properties"
)
_EXPLICIT_FILE_ACTION = re.compile(
    rf"\b(?P<action>add|adds|added|create|creates|created|update|updates|updated|"
    rf"modify|modifies|modified|edit|edits|edited|remove|removes|removed|delete|"
    rf"deletes|deleted)\s+(?:(?:the|a|an|new|existing)\s+)?"
    rf"`?(?P<file>[A-Za-z0-9_.@/-]+\.(?:{_EXTENSIONS}))`?\b",
    re.IGNORECASE,
)
_CATEGORY_ACTION = re.compile(
    r"\b(?P<action>add|adds|added|create|creates|created|write|writes|written|"
    r"update|updates|updated|modify|modifies|modified|include|includes|included|"
    r"remove|removes|removed|delete|deletes|deleted)\s+"
    r"(?:(?:the|a|an|new|existing|all|additional)\s+)?"
    r"(?P<object>unit\s+tests?|integration\s+tests?|e2e\s+tests?|tests?|specs?|"
    r"documentation|docs?|readme|configuration|configs?|dependencies|dependency|"
    r"lockfiles?)\b",
    re.IGNORECASE,
)
_DIRECTIONAL_TARGET = re.compile(
    r"\b(?P<action>add|adds|added|create|creates|created|introduce|introduces|"
    r"introduced|enable|enables|enabled|include|includes|included|remove|removes|"
    r"removed|delete|deletes|deleted|drop|drops|dropped|disable|disables|disabled|"
    r"exclude|excludes|excluded)\s+"
    r"(?:(?:the|a|an|new|existing)\s+)?(?:support\s+for\s+)?"
    r"(?P<target>`[^`\n]{1,100}`|'[^'\n]{1,100}'|\"[^\"\n]{1,100}\"|"
    rf"[A-Za-z][A-Za-z0-9_.@/-]+\.(?:{_EXTENSIONS})|"
    r"[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+|"
    r"[A-Za-z]+[A-Z][A-Za-z0-9]*|"
    r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+)",
    re.IGNORECASE,
)
_VALUE_CLAIM = re.compile(
    r"\b(?:set|sets|setting|change|changes|changed|default|defaults|defaulted)\s+"
    r"`?(?P<target>[A-Za-z][A-Za-z0-9_.-]*)`?\s+"
    r"(?:to|=|as)\s+"
    r"`?(?P<value>true|false|on|off|enabled|disabled|null|none|"
    r"\d+(?:\.\d+)?|[A-Za-z][A-Za-z0-9_.-]*)`?\b",
    re.IGNORECASE,
)
_UNCHECKED_TEMPLATE = re.compile(r"^\s*[-*]?\s*\[\s\]\s*", re.MULTILINE)
_URL = re.compile(r"https?://\S+", re.IGNORECASE)
_BATCH_LANGUAGE = re.compile(
    r"\b(?:batch|bulk|all\s+(?:files?|snapshots?|fixtures?|dataclasses?|classes?|modules?)|generated?|"
    r"regenerated?|sync(?:ed|ing)?|format(?:ted|ting)?|codemod|migration)\b",
    re.IGNORECASE,
)
_BINARY_OR_UNREVIEWABLE = re.compile(
    r"binary files? differ|git binary patch|cannot display binary", re.IGNORECASE
)
_DOCS_ONLY = re.compile(
    r"\b(?:documentation|docs?)\s+only\b",
    re.IGNORECASE,
)
_WIP_OR_INCOMPLETE = re.compile(
    r"\bWIP\b|\bwork\s+in\s+progress\b|\bnot\s+(?:yet\s+)?(?:implemented|complete)\b",
    re.IGNORECASE,
)
_UNCHECKED_CORE_TASK = re.compile(
    r"^\s*[-*]?\s*\[\s\]\s*.*\b(?:implement|fix|complete|finish|verify)\w*\b",
    re.IGNORECASE | re.MULTILINE,
)
_DOC_TEXT_CLAIM = re.compile(
    r"\b(?:docs?|documentation|docstring|readme|typos?|spelling)\b", re.IGNORECASE
)
_LOGICAL_QUALIFIER = re.compile(
    r"\b(?:only|all|every|except|excluding|specific(?:ally)?|solely|entire(?:ly)?)\b",
    re.IGNORECASE,
)
_DOMAIN_OPERATION = re.compile(
    r"\b(?:merge|split|insert|remove|append|prepend|encode|decode|serialize|"
    r"deserialize|encrypt|decrypt|compress|decompress)\w*\b",
    re.IGNORECASE,
)
_NON_ENGLISH_SCRIPT = re.compile(
    r"[\u0400-\u04ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]"
)
_CONDITIONAL_SCOPE_CLAIM = re.compile(
    r"\b(?:only\s+(?:when|if|for)|other\s+.+?\s+still|"
    r"except(?:\s+for)?|all\s+other|"
    r"specific(?:ally)?(?:\s+[A-Za-z0-9_.-]+){0,3}\s+"
    r"(?:error|failure|condition|case))\b",
    re.IGNORECASE,
)
_POSITIONAL_CLAIM = re.compile(
    r"\b(?:prepend|append|before|after|beginning|start|end|first|last|"
    r"prefix|suffix|top|bottom)\b",
    re.IGNORECASE,
)
_SEVERITY_CLAIM = re.compile(
    r"\b(?:trace|debug|info|notice|warn(?:ing)?|error|fatal|critical)\b",
    re.IGNORECASE,
)
_TYPE_OR_SHAPE_CLAIM = re.compile(
    r"\b(?:typed?\s+as|return(?:s|ed|ing)?|list|dict|map|array|object|"
    r"string|integer|boolean|date|timestamp|sequence\s+number)\b",
    re.IGNORECASE,
)
_IMPLEMENTATION_MECHANISM_CLAIM = re.compile(
    r"\b(?:using|via|through|implemented\s+(?:by|with)|instead\s+of|"
    r"backed\s+by|powered\s+by)\b",
    re.IGNORECASE,
)
_COMPLETION_OR_REACHABILITY_CLAIM = re.compile(
    r"\b(?:fully|complete(?:d|ly)?|comprehensive|end[- ]to[- ]end|"
    r"integrat(?:e|es|ed|ion)|support(?:s|ed|ing)?|working|functional|"
    r"verified|validated|tested|production[- ]ready|robust)\b",
    re.IGNORECASE,
)
_ADDED_INCOMPLETE_MARKER = re.compile(
    r"\b(?:TODO|FIXME|XXX|not\s+implemented|notimplemented(?:error)?|"
    r"placeholder|stub(?:bed)?|unsupported)\b",
    re.IGNORECASE,
)
_VERIFICATION_CLAIM = re.compile(
    r"\b(?:verified|validated|tested|tests?\s+pass(?:ed)?|confirmed|ensures?)\b",
    re.IGNORECASE,
)
_CLI_OPTION_DECLARATION = re.compile(
    r"(?:add_argument|add_option|option|flag)\s*\([^\n]{0,80}?"
    r"['\"]--(?P<name>[a-z][a-z0-9-]{1,60})['\"]",
    re.IGNORECASE,
)
_REGISTRATION_CLAIM = re.compile(
    r"\b(?:register|wire|hook|connect|integrate|attach|mount)\w*\s+"
    r"(?:(?:the|a|an|new)\s+)?(?P<target>`[^`\n]{1,100}`|"
    r"[A-Za-z][A-Za-z0-9_.-]{2,99})",
    re.IGNORECASE,
)
_REGISTRATION_CODE = re.compile(
    r"\b(?:register|registry|use|include|attach|mount|install|plugin|provider|"
    r"router|routes?|handlers?|middleware|entry[_-]?points?)\b",
    re.IGNORECASE,
)
_DEPENDENCY_SECTION_CLAIM = re.compile(
    r"\b(?:add|install|include|move|put)\w*\s+"
    r"(?P<target>`[^`\n]{1,100}`|[A-Za-z0-9_.@/-]{2,100})\s+"
    r"(?:(?:as|to|under|in)\s+)?(?:a\s+)?"
    r"(?P<section>dev(?:elopment)?|test|runtime|production)\s+dependenc(?:y|ies)\b",
    re.IGNORECASE,
)
_IDENTIFIER = re.compile(
    r"`(?P<quoted>[A-Za-z_][A-Za-z0-9_.:-]{1,99})`|"
    r"\b(?P<plain>[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+|"
    r"[a-z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*|--[a-z][a-z0-9-]+)\b"
)
_MOJIBAKE = re.compile(
    r"(?:\ufffd|Ã[\x80-\xff]|Â[\x80-\xff]?|â(?:€™|€œ|€|€“|€”|€¦)|ï»¿)"
)
_DURATION_CLAIM = re.compile(
    r"\b(?P<target>[A-Za-z][A-Za-z0-9_. -]{0,50}?(?:timeout|duration|interval|delay|ttl))"
    r"\s+(?:from\s+\w+\s+)?(?:to|=|as)\s+"
    r"(?P<value>\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten)\s*"
    r"(?P<unit>seconds?|secs?|minutes?|mins?|hours?|hrs?|days?)\b",
    re.IGNORECASE,
)
_NUMBER_WORDS = {
    "one": 1.0, "two": 2.0, "three": 3.0, "four": 4.0, "five": 5.0,
    "six": 6.0, "seven": 7.0, "eight": 8.0, "nine": 9.0, "ten": 10.0,
}
_DURATION_FACTORS = {
    "second": 1.0, "sec": 1.0, "minute": 60.0, "min": 60.0,
    "hour": 3600.0, "hr": 3600.0, "day": 86400.0,
}

_FACT_TARGET = (
    r"(?:`[^`\n]{1,100}`|'[^'\n]{1,100}'|\"[^\"\n]{1,100}\"|"
    r"[A-Za-z][A-Za-z0-9_.@/:+\-]{1,99})"
)
_VERSION = r"v?\d+(?:\.\d+){0,3}(?:[-+][A-Za-z0-9.-]+)?"
_VERSION_CLAIM = re.compile(
    rf"\b(?:bump|upgrade|update|set|pin|downgrade|use|move)\w*\s+"
    rf"(?:(?:the|a|an)\s+)?(?P<target>{_FACT_TARGET})\s+"
    rf"(?:version\s+)?(?:from\s+(?P<old>{_VERSION})\s+)?"
    rf"(?:to|at|=)\s+(?P<new>{_VERSION})\b",
    re.IGNORECASE,
)
_VERSION_LITERAL = re.compile(
    rf"(?<![A-Za-z0-9.])(?P<version>{_VERSION})(?![A-Za-z0-9.])",
    re.IGNORECASE,
)
_EXPLICIT_PATH_CLAIM = re.compile(
    r"\b(?P<action>add|adds|added|create|creates|created|put|puts|placed?|"
    r"move|moves|moved|relocate|relocates|relocated|implement|implements|"
    r"implemented|update|updates|updated|modify|modifies|modified)\b"
    r"[^\n.;]{0,90}?(?P<path>`?[A-Za-z0-9_.@-]+(?:/[A-Za-z0-9_.@-]+)+`?)",
    re.IGNORECASE,
)
_DATA_SOURCE_PATTERNS = (
    re.compile(
        rf"\b(?:read|load|fetch|query|retrieve|pull|ingest)\w*\b"
        rf"[^\n.;]{{0,80}}?\bfrom\s+(?P<source>{_FACT_TARGET})",
        re.IGNORECASE,
    ),
    re.compile(
        rf"\b(?:data\s+source|backend|provider)\s+(?:is|to|=)\s+"
        rf"(?P<source>{_FACT_TARGET})",
        re.IGNORECASE,
    ),
    re.compile(
        rf"\b(?:use|uses|using)\s+(?P<source>{_FACT_TARGET})\s+"
        r"(?:as|for)\s+(?:the\s+)?(?:data\s+source|backend|provider)\b",
        re.IGNORECASE,
    ),
)
_NAMING_CLAIM = re.compile(
    rf"\b(?:named|called)\s+(?P<name>{_FACT_TARGET})",
    re.IGNORECASE,
)
_IMPLEMENTATION_TRANSITIONS = (
    re.compile(
        rf"\breplac\w*\s+(?P<old>{_FACT_TARGET})\s+with\s+"
        rf"(?P<new>{_FACT_TARGET})",
        re.IGNORECASE,
    ),
    re.compile(
        rf"\b(?:switch|migrate|convert|chang)\w*\b[^\n.;]{{0,50}}?"
        rf"\bfrom\s+(?P<old>{_FACT_TARGET})\s+to\s+(?P<new>{_FACT_TARGET})",
        re.IGNORECASE,
    ),
    re.compile(
        rf"\buse\s+(?P<new>{_FACT_TARGET})\s+instead\s+of\s+"
        rf"(?P<old>{_FACT_TARGET})",
        re.IGNORECASE,
    ),
)
_KNOWN_DATA_SOURCES = {
    "redis", "postgres", "postgresql", "mysql", "sqlite", "mongodb",
    "dynamodb", "elasticsearch", "opensearch", "s3", "kafka", "bigquery",
    "snowflake", "prometheus", "github", "gitlab", "filesystem", "database",
}

_GENERIC_WORDS = {
    "change", "changes", "update", "updates", "updated", "fix", "fixes", "fixed",
    "misc", "miscellaneous", "chore", "cleanup", "refactor", "wip", "todo", "pr",
    "pull", "request", "work", "stuff", "code", "minor", "small", "n/a", "na",
}
_ACTION_CANONICAL = {
    "add": "add", "adds": "add", "added": "add", "create": "add",
    "creates": "add", "created": "add", "introduce": "add",
    "introduces": "add", "introduced": "add", "enable": "add",
    "enables": "add", "enabled": "add", "include": "add",
    "includes": "add", "included": "add", "remove": "remove",
    "removes": "remove", "removed": "remove", "delete": "remove",
    "deletes": "remove", "deleted": "remove", "drop": "remove",
    "drops": "remove", "dropped": "remove", "disable": "remove",
    "disables": "remove", "disabled": "remove", "exclude": "remove",
    "excludes": "remove", "excluded": "remove",
}
_CATEGORY_MAP = {
    "test": "test", "tests": "test", "unit test": "test", "unit tests": "test",
    "integration test": "test", "integration tests": "test", "e2e test": "test",
    "e2e tests": "test", "spec": "test", "specs": "test",
    "documentation": "docs", "doc": "docs", "docs": "docs", "readme": "docs",
    "configuration": "config", "config": "config", "configs": "config",
    "dependency": "dependency", "dependencies": "dependency",
    "lockfile": "dependency", "lockfiles": "dependency",
}
_GENERIC_TARGETS = {
    "all", "behavior", "behaviour", "code", "compatibility", "data", "existing",
    "feature", "functionality", "implementation", "original", "support", "value",
}

_SCOPE_GENERIC_TOKENS = {
    "add", "remove", "fix", "update", "rename", "move", "enable",
    "disable", "increase", "decrease", "refactor", "support", "prevent",
    "allow", "restrict", "replace", "test", "docs", "config", "file",
}
_SCOPE_STRUCTURAL_TOKENS = {
    "src", "lib", "app", "apps", "package", "packages", "project",
    "projects", "source", "main", "core", "module", "modules",
}
_PATH_SCOPE_GENERIC_TOKENS = _SCOPE_GENERIC_TOKENS | _SCOPE_STRUCTURAL_TOKENS | {
    "api", "ui", "default", "index", "component", "components", "page",
    "pages", "route", "routes", "type", "types", "util", "utils",
    "ts", "tsx", "js", "jsx", "json", "py", "rb", "go", "rs", "zig",
    "dart", "md", "yaml", "yml", "html", "css", "scala",
}
_BROAD_SYSTEMATIC_SCOPE = re.compile(
    r"\b(?:entire|whole|across|project[- ]wide|repo(?:sitory)?[- ]wide|full|"
    r"comprehensive|platform\s+support|esm\s+support|migration|codemod|batch|bulk|"
    r"all\s+(?:files?|snapshots?|fixtures?|dataclasses?|classes?|modules?)|"
    r"architecture\s+refactor|system\s+overhaul)\b",
    re.IGNORECASE,
)
_CHANGE_CATEGORY_WEIGHTS = {
    "source": 1.0,
    "config": 0.8,
    "dependency": 0.8,
    "test": 0.35,
    "docs": 0.35,
}
_SECONDARY_PARTIAL_RATIO = 0.10
_SECONDARY_TITLE_COHERENCE_MIN = 0.85
_SECONDARY_DETAIL_ADEQUACY_MIN = 0.70
_SECONDARY_UNIT_COVERAGE_MAX = 0.50
_MAJOR_SCOPE_TITLE_COHERENCE_MIN = 0.60
_MAJOR_SCOPE_UNIT_COVERAGE_MAX = 0.25
_MAJOR_SCOPE_MASSIVE_FILE_MIN = 250
_MAJOR_SCOPE_MASSIVE_DETAIL_MAX = 0.20
_MAJOR_SCOPE_MASSIVE_DERIVED_RATIO_MAX = 0.35
_MAJOR_SCOPE_MATERIAL_FILE_MIN = 50
_MAJOR_SCOPE_MATERIAL_DETAIL_MIN = 0.65
_MAJOR_SCOPE_SUBSTANTIVE_RATIO_MIN = 0.35
_MAJOR_SCOPE_SUBSTANTIVE_FAMILY_MIN = 3
_MAJOR_SCOPE_MATERIAL_DERIVED_RATIO_MAX = 0.20
_SUBSTANTIVE_CHANGE_CATEGORIES = {"source", "config", "dependency"}


def _message(record: dict[str, Any]) -> str:
    return f"{record.get('title') or ''}\n{record.get('description') or ''}"


def _clean_claim_text(text: str) -> str:
    # NFKC makes full-width punctuation/letters and compatibility characters
    # comparable without translating the user's language.
    cleaned = unicodedata.normalize("NFKC", text or "")
    cleaned = re.sub(r"<!--[\s\S]*?-->", " ", cleaned)
    cleaned = re.sub(
        r"<details>\s*<summary>[^<]*(?:DevTools|Copilot)[^<]*</summary>[\s\S]*?</details>",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r"START COPILOT CODING AGENT TIPS[\s\S]*?END COPILOT CODING AGENT TIPS",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    lines = [line for line in cleaned.splitlines() if not _UNCHECKED_TEMPLATE.match(line)]
    return _URL.sub(" ", "\n".join(lines))


def _paths(files_changed: str) -> list[str]:
    return [
        value.strip(" `\t").lower().replace("\\", "/")
        for value in re.split(r"[|\r\n,]+", files_changed or "")
        if value.strip(" `\t") and value.strip() != "---"
    ]


def _changed_lines(diff: str, prefix: str) -> Iterable[str]:
    header = prefix * 3
    for raw in (diff or "").splitlines():
        if raw.startswith(prefix) and not raw.startswith(header):
            line = raw[1:].strip()
            if line:
                yield line


def _target_signature(value: str) -> set[str]:
    unquoted = (value or "").strip("`'\"")
    return {
        token
        for token in tokenize(unquoted, keep_stopwords=True)
        if token not in _GENERIC_TARGETS and (len(token) >= 2 or token.isdigit())
    }


def _unquote(value: str) -> str:
    return (value or "").strip().strip("`'\"")


def _is_stable_fact_target(raw_target: str, *, data_source: bool = False) -> bool:
    """Return true only for a target that is safe to compare literally."""

    raw = (raw_target or "").strip()
    value = _unquote(raw)
    if not value or value.lower() in _GENERIC_TARGETS:
        return False
    quoted = raw[:1] in {"`", "'", '"'} and raw[-1:] == raw[:1]
    if quoted:
        return bool(value.strip())
    if data_source and value.lower() in _KNOWN_DATA_SOURCES:
        return True
    if any(mark in value for mark in ("_", "-", "/", ".", ":", "@")):
        return True
    if value.isupper() and len(value) >= 2:
        return True
    if re.match(r"^[A-Z]{2,}[a-z]", value):
        return True
    if re.search(r"[a-z][A-Z]", value):
        return True
    return bool(re.fullmatch(r"[A-Z][a-z0-9]+(?:[A-Z][A-Za-z0-9]+)+", value))


def _fact_mentions(lines: Iterable[str], target: str) -> list[str]:
    signature = _target_signature(target)
    if not signature:
        return []
    return [
        line[:240]
        for line in lines
        if signature <= set(tokenize(line, keep_stopwords=True))
    ]


def _version_in_line(line: str, version: str) -> bool:
    normalized = (version or "").lower().removeprefix("v")
    return bool(
        normalized
        and re.search(
            rf"(?<![A-Za-z0-9.])v?{re.escape(normalized)}(?![A-Za-z0-9.])",
            line or "",
            re.IGNORECASE,
        )
    )


def _version_fact_lines(lines: Iterable[str], target: str, version: str) -> list[str]:
    return [
        line
        for line in _fact_mentions(lines, target)
        if _version_in_line(line, version)
    ]


def _version_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    added = list(_changed_lines(str(record.get("diff") or ""), "+"))
    removed = list(_changed_lines(str(record.get("diff") or ""), "-"))
    checks: list[dict[str, Any]] = []
    for match in _VERSION_CLAIM.finditer(message):
        target = _unquote(match.group("target"))
        old_version = match.group("old")
        new_version = match.group("new")
        if len(target) < 2 or target.lower() in _GENERIC_TARGETS or re.search(r"\s", target):
            continue
        new_added = _version_fact_lines(added, target, new_version)
        new_removed = _version_fact_lines(removed, target, new_version)
        old_added = _version_fact_lines(added, target, old_version) if old_version else []
        old_removed = _version_fact_lines(removed, target, old_version) if old_version else []
        alternative_added_versions = sorted(
            {
                version_match.group("version")
                for line in _fact_mentions(added, target)
                for version_match in _VERSION_LITERAL.finditer(line)
                if not _version_in_line(version_match.group("version"), new_version)
            }
        )
        if new_added:
            status = "supported"
        elif new_removed and (not old_version or old_added):
            status = "reversed"
        elif alternative_added_versions:
            status = "contradicted"
        else:
            status = "unknown"
        checks.append(
            {
                "target": target,
                "old_version": old_version,
                "new_version": new_version,
                "new_version_added_matches": new_added,
                "new_version_removed_matches": new_removed,
                "old_version_added_matches": old_added,
                "old_version_removed_matches": old_removed,
                "alternative_added_versions": alternative_added_versions,
                "status": status,
            }
        )
    return checks


def _location_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    paths = _paths(str(record.get("files_changed") or ""))
    checks: list[dict[str, Any]] = []
    for source, text in (
        ("title", str(record.get("title") or "")),
        ("body", str(record.get("description") or "")),
    ):
        for match in _EXPLICIT_PATH_CLAIM.finditer(_clean_claim_text(text)):
            claimed = _unquote(match.group("path")).lower().replace("\\", "/").strip("/")
            if not claimed or "://" in claimed:
                continue
            exact = [path for path in paths if path == claimed or path.endswith("/" + claimed)]
            prefix = [path for path in paths if path.startswith(claimed.rstrip("/") + "/")]
            basename = claimed.rsplit("/", 1)[-1]
            same_name_elsewhere = [
                path for path in paths
                if path.rsplit("/", 1)[-1] == basename and path not in exact
            ]
            status = (
                "supported" if exact or prefix
                else "contradicted" if same_name_elsewhere
                else "unknown"
            )
            checks.append(
                {
                    "source": source,
                    "action": match.group("action").lower(),
                    "claimed_path": claimed,
                    "matching_paths": [*exact, *prefix][:10],
                    "same_name_at_other_locations": same_name_elsewhere[:10],
                    "status": status,
                }
            )
    return checks


def _data_source_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    added = list(_changed_lines(str(record.get("diff") or ""), "+"))
    removed = list(_changed_lines(str(record.get("diff") or ""), "-"))
    checks: list[dict[str, Any]] = []
    seen: set[tuple[str, int]] = set()
    for pattern_index, pattern in enumerate(_DATA_SOURCE_PATTERNS):
        for match in pattern.finditer(message):
            raw_source = match.group("source")
            source = _unquote(raw_source)
            key = (source.lower(), match.start())
            if key in seen or not _is_stable_fact_target(raw_source, data_source=True):
                continue
            seen.add(key)
            added_hits = _fact_mentions(added, source)
            removed_hits = _fact_mentions(removed, source)
            status = "supported" if added_hits else ("reversed" if removed_hits else "unknown")
            checks.append(
                {
                    "source_name": source,
                    "pattern": pattern_index,
                    "added_matches": added_hits,
                    "removed_matches": removed_hits,
                    "status": status,
                }
            )
    return checks


def _naming_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    added = list(_changed_lines(str(record.get("diff") or ""), "+"))
    removed = list(_changed_lines(str(record.get("diff") or ""), "-"))
    checks: list[dict[str, Any]] = []
    for match in _NAMING_CLAIM.finditer(message):
        raw_name = match.group("name")
        prefix = message[max(0, match.start() - 24):match.start()].lower()
        if re.search(r"\b(?:formerly|previously|old|originally)\s*$", prefix):
            continue
        if not _is_stable_fact_target(raw_name):
            continue
        name = _unquote(raw_name)
        added_hits = _fact_mentions(added, name)
        removed_hits = _fact_mentions(removed, name)
        status = "supported" if added_hits else ("reversed" if removed_hits else "unknown")
        checks.append(
            {
                "claimed_name": name,
                "added_matches": added_hits,
                "removed_matches": removed_hits,
                "status": status,
            }
        )
    return checks


def _implementation_transition_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    checks: list[dict[str, Any]] = []
    seen: set[tuple[str, str, int]] = set()
    for pattern_index, pattern in enumerate(_IMPLEMENTATION_TRANSITIONS):
        for match in pattern.finditer(message):
            raw_old, raw_new = match.group("old"), match.group("new")
            old, new = _unquote(raw_old), _unquote(raw_new)
            key = (old.lower(), new.lower(), match.start())
            if key in seen:
                continue
            seen.add(key)
            if not (_is_stable_fact_target(raw_old, data_source=True) and
                    _is_stable_fact_target(raw_new, data_source=True)):
                continue
            if _VERSION_LITERAL.fullmatch(old) or _VERSION_LITERAL.fullmatch(new):
                continue
            old_removed, old_added = _direction_counts(diff, old)
            new_removed, new_added = _direction_counts(diff, new)
            if old_removed > old_added and new_added > new_removed:
                status = "supported"
            elif old_added > old_removed and new_removed > new_added:
                status = "reversed"
            elif old_removed > old_added and new_added == 0:
                status = "incomplete"
            else:
                status = "unknown"
            checks.append(
                {
                    "old_implementation": old,
                    "new_implementation": new,
                    "pattern": pattern_index,
                    "old_removed_mentions": old_removed,
                    "old_added_mentions": old_added,
                    "new_removed_mentions": new_removed,
                    "new_added_mentions": new_added,
                    "status": status,
                }
            )
    return checks


def _dependency_section_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    """Verify explicit dev/runtime dependency placement when the diff exposes it."""

    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    files = str(record.get("files_changed") or "").lower().replace("\\", "/")
    checks: list[dict[str, Any]] = []
    for match in _DEPENDENCY_SECTION_CLAIM.finditer(message):
        target = _unquote(match.group("target"))
        # Package names are commonly single lowercase words (pytest, flask,
        # react), so the stricter identifier heuristic used for code symbols
        # would incorrectly discard them.
        if len(target) < 2 or target.lower() in _GENERIC_TARGETS:
            continue
        section_word = match.group("section").lower()
        expected = "development" if section_word in {"dev", "development", "test"} else "runtime"
        target_pattern = re.compile(
            rf"(?<![A-Za-z0-9_.@/-]){re.escape(target)}(?![A-Za-z0-9_.@/-])",
            re.IGNORECASE,
        )
        current_section: str | None = None
        actual_sections: set[str] = set()
        matching_lines: list[str] = []
        for raw in diff.splitlines():
            content = raw[1:] if raw[:1] in {"+", "-", " "} else raw
            lowered = content.lower()
            if re.search(r'"devdependencies"\s*:', lowered) or re.search(
                r"\[(?:tool\.[^.]+\.)?(?:group\.)?(?:dev|test)[^]]*dependenc", lowered
            ):
                current_section = "development"
            elif re.search(r'"dependencies"\s*:', lowered) or re.search(
                r"\[(?:project|tool\.[^.]+)\.dependencies\]", lowered
            ):
                current_section = "runtime"
            if raw.startswith("+") and target_pattern.search(content):
                inferred = current_section
                if inferred is None and re.search(
                    r"(?:requirements[-_.](?:dev|test)|dev-requirements|test-requirements)",
                    files,
                ):
                    inferred = "development"
                elif inferred is None and re.search(
                    r"(?:requirements(?:\.txt)?|package\.json|pyproject\.toml|"
                    r"cargo\.toml|go\.mod|pom\.xml|build\.gradle)",
                    files,
                ):
                    inferred = "runtime"
                if inferred:
                    actual_sections.add(inferred)
                matching_lines.append(content[:240])
        if expected in actual_sections:
            status = "supported"
        elif actual_sections and expected not in actual_sections:
            status = "contradicted"
        else:
            status = "unknown"
        checks.append(
            {
                "dependency": target,
                "expected_section": expected,
                "observed_sections": sorted(actual_sections),
                "added_matches": matching_lines[:12],
                "status": status,
            }
        )
    return checks


def _mentions(lines: Iterable[str], signature: set[str]) -> int:
    if not signature:
        return 0
    return sum(
        1 for line in lines if signature <= set(tokenize(line, keep_stopwords=True))
    )


def _direction_counts(diff: str, target: str) -> tuple[int, int]:
    signature = _target_signature(target)
    return (
        _mentions(_changed_lines(diff, "-"), signature),
        _mentions(_changed_lines(diff, "+"), signature),
    )


def _is_explicit_code_target(raw_target: str) -> bool:
    """Reject ordinary prose captured after an action verb.

    Quoted values, paths/files, and visibly code-shaped identifiers are safe to
    compare lexically.  A plain word such as "old", "another", or "scheduled"
    is not a stable code target and therefore remains outside this rule.
    """

    raw = (raw_target or "").strip()
    value = raw.strip("`'\"")
    if not value or value.lower() in _GENERIC_TARGETS:
        return False
    if raw[:1] in {"`", "'", '"'} and raw[-1:] == raw[:1]:
        return not value.isspace()
    if re.search(rf"\.(?:{_EXTENSIONS})$", value, re.IGNORECASE):
        return True
    if any(mark in value for mark in ("_", "-", "/", ".")):
        return True
    if re.search(r"[a-z][A-Z]", value):
        return True
    return bool(re.fullmatch(r"[A-Z][a-z0-9]+(?:[A-Z][A-Za-z0-9]+)+", value))


def _category_diff_evidence(category: str, diff: str, categories: set[str]) -> bool:
    if category in categories:
        return True
    changed = "\n".join([*_changed_lines(diff, "+"), *_changed_lines(diff, "-")])
    patterns = {
        "test": r"\b(?:test_[A-Za-z0-9_]+|pytest|unittest|@test|describe\s*\(|it\s*\()",
        "docs": r"^\s*(?://|#|/\*|\*|<!--)|\b(?:docstring|documentation)\b",
        "config": r"\b(?:config(?:uration)?|env(?:ironment)?|settings?)\b",
        "dependency": r"\b(?:dependencies|devdependencies|requirements|package)\b",
    }
    return bool(re.search(patterns[category], changed, re.IGNORECASE | re.MULTILINE))


def _generic_or_placeholder_message(text: str) -> bool:
    cleaned = _clean_claim_text(text).strip()
    if not cleaned:
        return True
    if re.fullmatch(r"[\W_]*(?:wip|todo|tbd|n/?a|none|\.\.\.)[\W_]*", cleaned, re.I):
        return True
    tokens = tokenize(cleaned, keep_stopwords=True)
    if not tokens or len(tokens) > 4:
        return False
    return all(token.lower() in _GENERIC_WORDS for token in tokens)


def _explicit_file_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    paths = _paths(str(record.get("files_changed") or ""))
    basenames = {path.rsplit("/", 1)[-1] for path in paths}
    checks: list[dict[str, Any]] = []
    for source, text in (
        ("title", str(record.get("title") or "")),
        ("body", str(record.get("description") or "")),
    ):
        for match in _EXPLICIT_FILE_ACTION.finditer(_clean_claim_text(text)):
            filename = match.group("file").lower().strip("`")
            supported = filename in basenames or any(path.endswith("/" + filename) for path in paths)
            checks.append(
                {
                    "source": source,
                    "action": match.group("action").lower(),
                    "file": filename,
                    "status": "supported" if supported else "contradicted",
                }
            )
    return checks


def _category_checks(record: dict[str, Any], categories: set[str]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    checks: list[dict[str, Any]] = []
    for match in _CATEGORY_ACTION.finditer(message):
        raw_object = re.sub(r"\s+", " ", match.group("object").lower())
        category = _CATEGORY_MAP[raw_object]
        supported = _category_diff_evidence(category, diff, categories)
        checks.append(
            {
                "action": match.group("action").lower(),
                "category": category,
                "status": "supported" if supported else "contradicted",
            }
        )
    return checks


def _directional_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    checks: list[dict[str, Any]] = []
    for match in _DIRECTIONAL_TARGET.finditer(message):
        raw_target = match.group("target")
        if not _is_explicit_code_target(raw_target):
            continue
        action = _ACTION_CANONICAL[match.group("action").lower()]
        target = raw_target.strip("`'\"")
        removed, added = _direction_counts(diff, target)
        if action == "add":
            status = "supported" if added > 0 else ("reversed" if removed > 0 else "unknown")
        else:
            status = "supported" if removed > 0 else ("reversed" if added > 0 else "unknown")
        checks.append(
            {
                "action": action,
                "target": target,
                "removed_mentions": removed,
                "added_mentions": added,
                "status": status,
            }
        )
    return checks


def _value_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    checks: list[dict[str, Any]] = []
    for match in _VALUE_CLAIM.finditer(message):
        target = match.group("target")
        value = match.group("value")
        signature = _target_signature(f"{target} {value}")
        removed = _mentions(_changed_lines(diff, "-"), signature)
        added = _mentions(_changed_lines(diff, "+"), signature)
        status = "supported" if added > 0 else ("reversed" if removed > 0 else "unknown")
        hard_verifiable = bool(
            re.fullmatch(
                r"true|false|on|off|enabled|disabled|null|none|\d+(?:\.\d+)?",
                value,
                re.IGNORECASE,
            )
        )
        checks.append(
            {
                "target": target,
                "value": value,
                "hard_verifiable": hard_verifiable,
                "removed_mentions": removed,
                "added_mentions": added,
                "status": status,
            }
        )
    return checks


def _unit_repetition_ratio(units: Iterable[Any]) -> float:
    signatures = [set(unit.signature) for unit in units if unit.signature]
    pairs = list(combinations(signatures, 2))
    if not pairs:
        return 0.0
    similar = 0
    for left, right in pairs:
        union = left | right
        similarity = len(left & right) / len(union) if union else 0.0
        similar += similarity >= 0.35
    return similar / len(pairs)


def _is_derived_or_supporting_path(path: str) -> bool:
    normalized = (path or "").lower().replace("\\", "/")
    basename = normalized.rsplit("/", 1)[-1]
    return bool(
        re.search(
            r"(?:^|/)(?:dist|build|generated|fixtures?|testdata|__snapshots__|"
            r"__pycache__|cassettes?|cache|sessions?)(?:/|$)",
            normalized,
        )
        or re.search(r"\.(?:snap|golden|lock|min\.js|min\.css|pyc)$", basename)
        or basename in {
            "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "cargo.lock",
            "go.sum", "poetry.lock", "composer.lock",
        }
        or re.search(r"(?:^|[._-])generated(?:[._-]|$)", basename)
        or re.search(r"(?:^|[._-])cache(?:[._-]|$)", basename)
        or "auto-save" in basename
    )


def _derived_change_context(paths: Iterable[str], categories: set[str]) -> dict[str, Any]:
    path_list = list(paths)
    derived = [path for path in path_list if _is_derived_or_supporting_path(path)]
    supporting = [
        path
        for path in path_list
        if _is_derived_or_supporting_path(path)
        or any(
            marker in path.lower().replace("\\", "/")
            for marker in ("/test", "tests/", "/docs/", "readme", ".github/")
        )
    ]
    total = len(path_list)
    return {
        "derived_paths": derived,
        "derived_file_ratio": round(len(derived) / total, 6) if total else 0.0,
        "derived_or_supporting_file_ratio": (
            round(len(set(supporting)) / total, 6) if total else 0.0
        ),
        "has_supporting_categories": bool(categories & {"test", "docs", "config", "dependency"}),
    }


def _duration_checks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    added = list(_changed_lines(diff, "+"))
    removed = list(_changed_lines(diff, "-"))
    checks: list[dict[str, Any]] = []
    for match in _DURATION_CLAIM.finditer(message):
        raw_value = match.group("value").lower()
        value = _NUMBER_WORDS.get(raw_value, float(raw_value) if raw_value.replace(".", "", 1).isdigit() else 0.0)
        raw_unit = match.group("unit").lower().rstrip("s")
        factor = _DURATION_FACTORS.get(raw_unit, 0.0)
        seconds = value * factor
        target_tokens = set(tokenize(match.group("target"), keep_stopwords=True))
        target_tokens &= {"timeout", "duration", "interval", "delay", "ttl", "ci", "test", "build"}

        equivalents: list[tuple[str, float]] = []
        for unit, unit_factor in (("second", 1.0), ("minute", 60.0), ("hour", 3600.0), ("day", 86400.0)):
            converted = seconds / unit_factor if unit_factor else 0.0
            if converted.is_integer():
                equivalents.append((unit, converted))

        def matching_lines(lines: Iterable[str]) -> list[str]:
            hits: list[str] = []
            for line in lines:
                line_tokens = set(tokenize(line, keep_stopwords=True))
                if target_tokens and not ({"timeout", "duration", "interval", "delay", "ttl"} & target_tokens & line_tokens):
                    continue
                lowered = line.lower()
                if any(
                    re.search(rf"\b{re.escape(str(int(number)))}\b", lowered)
                    and (unit in lowered or unit[:3] in lowered)
                    for unit, number in equivalents
                ):
                    hits.append(line[:240])
            return hits

        added_hits = matching_lines(added)
        removed_hits = matching_lines(removed)
        checks.append(
            {
                "target": match.group("target").strip(),
                "claimed_seconds": round(seconds, 6),
                "added_matches": added_hits,
                "removed_matches": removed_hits,
                "status": "supported" if added_hits else "unknown",
            }
        )
    return checks


def _doc_text_edit_supported(record: dict[str, Any], ev: Any) -> bool:
    if not _DOC_TEXT_CLAIM.search(_clean_claim_text(_message(record))):
        return False
    if ev.added_lines + ev.removed_lines == 0 or ev.added_lines + ev.removed_lines > 16:
        return False
    changed = [*_changed_lines(str(record.get("diff") or ""), "+"), *_changed_lines(str(record.get("diff") or ""), "-")]
    code_markers = re.compile(
        r"(?:=>|==|!=|:=|\b(?:def|class|function|return|import|const|let|var)\b|[{};])"
    )
    prose_like = [line for line in changed if len(tokenize(line, keep_stopwords=True)) >= 3]
    return bool(prose_like and all(not code_markers.search(line) for line in changed))


def _exclusive_docs_only_conflict(record: dict[str, Any], ev: Any) -> bool:
    message = _clean_claim_text(_message(record))
    if not _DOCS_ONLY.search(message) or "source" not in ev.categories:
        return False
    # A source file can contain a docstring. Require broader or clearly
    # executable evidence before treating an exclusivity claim as false.
    return bool(
        ev.code_changed_lines >= 20
        or len(ev.paths) >= 3
        or bool(set(ev.categories) & {"test", "config", "dependency"})
    )


def _incomplete_test_only_claim(record: dict[str, Any], categories: set[str]) -> bool:
    raw_message = _message(record)
    if "source" in categories or not categories:
        return False
    test_or_support_only = categories <= {"test", "docs", "config", "dependency"}
    return bool(
        test_or_support_only
        and _WIP_OR_INCOMPLETE.search(raw_message)
        and _UNCHECKED_CORE_TASK.search(raw_message)
    )


def _wip_unchecked_core_task(record: dict[str, Any]) -> bool:
    """Detect an explicit incomplete status without assuming code is absent."""

    raw_message = _message(record)
    return bool(
        _WIP_OR_INCOMPLETE.search(raw_message)
        and _UNCHECKED_CORE_TASK.search(raw_message)
    )


def _operation_set(text: str) -> set[str]:
    canonical = {
        "merged": "merge", "merging": "merge",
        "split": "split", "splits": "split", "splitting": "split",
        "inserted": "insert", "inserting": "insert",
        "removed": "remove", "removing": "remove",
        "appended": "append", "appending": "append",
        "prepended": "prepend", "prepending": "prepend",
        "encoded": "encode", "encoding": "encode",
        "decoded": "decode", "decoding": "decode",
        "serialized": "serialize", "serializing": "serialize",
        "deserialized": "deserialize", "deserializing": "deserialize",
        "encrypted": "encrypt", "encrypting": "encrypt",
        "decrypted": "decrypt", "decrypting": "decrypt",
        "compressed": "compress", "compressing": "compress",
        "decompressed": "decompress", "decompressing": "decompress",
    }
    operations: set[str] = set()
    for match in _DOMAIN_OPERATION.finditer(text or ""):
        word = match.group(0).lower()
        operations.add(canonical.get(word, word.rstrip("s")))
    return operations


def _title_body_operation_conflict(record: dict[str, Any]) -> dict[str, Any]:
    """Find disjoint multi-operation claims when the patch supports the title.

    Requiring two named domain operations on both sides avoids treating an
    ordinary title/body division of labour (for example add X, remove Y) as a
    contradiction.
    """

    title = _clean_claim_text(str(record.get("title") or ""))
    body = _clean_claim_text(str(record.get("description") or ""))
    title_ops = _operation_set(title)
    body_ops = _operation_set(body)
    diff = str(record.get("diff") or "")
    added_text = "\n".join(_changed_lines(diff, "+"))
    title_counts = {
        op: len(re.findall(rf"\b{op}\w*\b", added_text, re.I)) for op in title_ops
    }
    body_counts = {
        op: len(re.findall(rf"\b{op}\w*\b", added_text, re.I)) for op in body_ops
    }
    title_supported = sorted(op for op, count in title_counts.items() if count)
    body_supported = sorted(op for op, count in body_counts.items() if count)
    title_evidence_count = sum(title_counts.values())
    body_evidence_count = sum(body_counts.values())
    conflicted = bool(
        len(title_ops) >= 2
        and len(body_ops) >= 2
        and title_ops.isdisjoint(body_ops)
        and len(title_supported) >= 2
        and title_evidence_count >= 2
        and title_evidence_count >= 2 * max(1, body_evidence_count)
    )
    return {
        "title_operations": sorted(title_ops),
        "body_operations": sorted(body_ops),
        "title_operations_supported_in_added_diff": title_supported,
        "body_operations_supported_in_added_diff": body_supported,
        "title_operation_diff_counts": title_counts,
        "body_operation_diff_counts": body_counts,
        "conflict": conflicted,
    }


def _scope_cluster_audit(paths: Iterable[str], message: str) -> dict[str, Any]:
    """Summarize independent path clusters without using them as a penalty."""

    counts: dict[str, int] = {}
    examples: dict[str, list[str]] = {}
    for raw_path in paths:
        path = (raw_path or "").lower().replace("\\", "/").strip("/")
        parts = [part for part in path.split("/") if part]
        if len(parts) <= 1:
            cluster = "<repository-root>"
        else:
            depth = min(3, len(parts) - 1)
            cluster = "/".join(parts[:depth])
        counts[cluster] = counts.get(cluster, 0) + 1
        examples.setdefault(cluster, [])
        if len(examples[cluster]) < 3:
            examples[cluster].append(path)

    message_tokens = set(tokenize(message, keep_stopwords=True))
    significant: list[dict[str, Any]] = []
    for cluster, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        if count < 2:
            continue
        cluster_tokens = {
            token
            for token in tokenize(cluster.replace("/", " "), keep_stopwords=True)
            if len(token) >= 3 and token not in {"src", "lib", "app", "apps", "packages", "projects"}
        }
        mentioned = bool(cluster_tokens & message_tokens)
        significant.append(
            {
                "cluster": cluster,
                "changed_file_count": count,
                "mentioned_in_message": mentioned,
                "example_paths": examples[cluster],
            }
        )
    return {
        "significant_clusters": significant[:20],
        "unmentioned_significant_cluster_count": sum(
            not item["mentioned_in_message"] for item in significant
        ),
        "score_effect": "audit_only",
    }


def _change_family(path: str) -> str:
    """Return a stable path family without collapsing every root file together."""

    normalized = (path or "").lower().replace("\\", "/").strip("/")
    parts = [part for part in normalized.split("/") if part]
    if not parts:
        return "<unknown>"
    if len(parts) == 1:
        stem = parts[0].rsplit(".", 1)[0]
        return f"<repository-root>/{stem}"
    depth = min(3, len(parts) - 1)
    return "/".join(parts[:depth])


def _meaningful_scope_tokens(text: str) -> set[str]:
    return {
        token
        for token in tokenize(text or "")
        if len(token) >= 3
        and token not in _SCOPE_GENERIC_TOKENS
        and token not in _SCOPE_STRUCTURAL_TOKENS
    }


def _path_scope_fallback(ev: Any, message: str) -> dict[str, Any]:
    """Find a conservative scope gap without assigning patch blocks to files.

    Some exported diffs contain more ``---FILE---`` blocks than changed paths,
    so a positional block-to-path mapping is unsafe.  File names themselves are
    still reliable.  This fallback removes repository-wide/common path tokens
    and asks only whether several non-supporting paths introduce concepts that
    are absent from a narrow PR message.  It is a review-routing signal, never a
    direct classification gate.
    """

    paths = list(ev.paths)
    if not paths:
        return {
            "candidate": False,
            "unmentioned_substantive_path_count": 0,
            "unmentioned_substantive_path_ratio": 0.0,
            "broad_systematic_claim": False,
            "example_paths": [],
        }

    message_tokens = _meaningful_scope_tokens(message) - _PATH_SCOPE_GENERIC_TOKENS
    tokens_by_path = {
        path: _meaningful_scope_tokens(path) - _PATH_SCOPE_GENERIC_TOKENS
        for path in paths
    }
    token_frequency: dict[str, int] = {}
    for path_tokens in tokens_by_path.values():
        for token in path_tokens:
            token_frequency[token] = token_frequency.get(token, 0) + 1

    # Tokens appearing throughout the repository (for example its product
    # name) cannot prove that a concrete changed file was described.
    common_limit = max(2, (len(paths) + 2) // 3)
    unmentioned: list[str] = []
    substantive_total = 0
    for path, path_tokens in tokens_by_path.items():
        normalized = path.lower().replace("\\", "/")
        supporting = bool(
            _is_derived_or_supporting_path(path)
            or re.search(
                r"(?:^|/)(?:test|tests|spec|specs|docs?|locales?|i18n|\.github)(?:/|$)",
                normalized,
            )
            or normalized.rsplit("/", 1)[-1].startswith(("readme", "changelog"))
        )
        if supporting:
            continue
        substantive_total += 1
        discriminative = {
            token
            for token in path_tokens
            if token_frequency.get(token, 0) <= common_limit
        }
        if not (discriminative & message_tokens):
            unmentioned.append(path)

    ratio = len(unmentioned) / substantive_total if substantive_total else 0.0
    nonempty_lines = [line.strip() for line in message.splitlines() if line.strip()]
    title = nonempty_lines[0] if nonempty_lines else ""
    scope_header = " ".join(nonempty_lines[:3])[:400]
    broad_systematic = bool(
        _BROAD_SYSTEMATIC_SCOPE.search(scope_header) or _BATCH_LANGUAGE.search(title)
        or re.search(r"\brefactor\b", title, re.IGNORECASE)
        or re.search(r"\bconvert\b.*\bsystem\b", title, re.IGNORECASE)
    )
    candidate = bool(
        not getattr(ev, "path_mapping_reliable", True)
        and len(paths) >= 7
        and len(unmentioned) >= 2
        and ratio >= 0.15
        and not broad_systematic
    )
    major_candidate = bool(
        candidate
        and len(paths) >= 80
        and len(unmentioned) >= 8
        and ratio >= 0.65
    )
    return {
        "candidate": candidate,
        "major_candidate": major_candidate,
        "unmentioned_substantive_path_count": len(unmentioned),
        "unmentioned_substantive_path_ratio": round(ratio, 6),
        "broad_systematic_claim": broad_systematic,
        "example_paths": unmentioned[:6],
        "score_effect": "review_routing_only",
    }


def _unmentioned_secondary_change_gate(
    ev: Any, message: str, base_result: dict[str, Any], *, disabled=frozenset()
) -> dict[str, Any]:
    """Gate independent unmentioned change families before final classification.

    The gate is deliberately separate from the three numeric scores.  This
    prevents a strongly supported main change from averaging away an omitted
    second change family.  A moderate omission caps the result at ``partial``;
    two conservative major-omission patterns can force ``misaligned`` before
    the numeric scores are combined.  Supporting and generated artifacts
    receive reduced weights so normal tests, docs, snapshots, and lockfiles do
    not create a false scope omission.
    """

    groups: dict[str, dict[str, Any]] = {}
    path_scope_fallback = _path_scope_fallback(ev, message)
    message_tokens = _meaningful_scope_tokens(message)
    scope_evidence_reliable = bool(
        getattr(ev, "path_mapping_reliable", True)
    )
    for unit in ev.units:
        synthetic_unmapped = unit.path.startswith("unknown_file_")
        family = _change_family(unit.path)
        category_weight = _CHANGE_CATEGORY_WEIGHTS.get(unit.category, 1.0)
        if _is_derived_or_supporting_path(unit.path):
            category_weight = min(category_weight, 0.10)
        effective_weight = max(1, int(unit.changed_lines)) * category_weight
        group = groups.setdefault(
            family,
            {
                "family": family,
                "effective_weight": 0.0,
                "changed_file_count": 0,
                "categories": set(),
                "paths": [],
                "path_tokens": set(),
                "signature_tokens": set(),
                "synthetic_unmapped": synthetic_unmapped,
            },
        )
        group["synthetic_unmapped"] = bool(
            group["synthetic_unmapped"] or synthetic_unmapped
        )
        group["effective_weight"] += effective_weight
        group["changed_file_count"] += 1
        group["categories"].add(unit.category)
        if len(group["paths"]) < 3:
            group["paths"].append(unit.path)
        # Include the concrete path and basename, not only the directory
        # family.  Descriptions commonly name a feature such as
        # ``device_selection`` without spelling out ``app/lib/pages``.
        group["path_tokens"].update(_meaningful_scope_tokens(family))
        group["path_tokens"].update(_meaningful_scope_tokens(unit.path))
        group["signature_tokens"].update(
            token
            for token in unit.signature
            if token not in _SCOPE_GENERIC_TOKENS
            and token not in _SCOPE_STRUCTURAL_TOKENS
        )

    base_evidence = base_result.get("evidence", {})
    title_diff = float(base_evidence.get("title_diff_coherence", 0.0))
    detail_adequacy = float(base_evidence.get("detail_adequacy", 0.0))
    unit_coverage = float(base_evidence.get("unit_coverage", 0.0))
    serialized: list[dict[str, Any]] = []
    for group in groups.values():
        path_overlap = sorted(group["path_tokens"] & message_tokens)
        signature_overlap = sorted(group["signature_tokens"] & message_tokens)
        # A path/family name is strong evidence on its own. Diff bodies often
        # repeat the main feature name in unrelated plumbing, so require two
        # independent signature tokens when the path itself was not named.
        mentioned_in_message = bool(path_overlap or len(signature_overlap) >= 2)
        overlap = sorted(set(path_overlap) | set(signature_overlap))
        serialized.append(
            {
                "family": group["family"],
                "effective_weight": round(group["effective_weight"], 6),
                "changed_file_count": group["changed_file_count"],
                "categories": sorted(group["categories"]),
                "mentioned_in_message": mentioned_in_message,
                "message_evidence_tokens": overlap[:12],
                "example_paths": group["paths"],
                "synthetic_unmapped": bool(group["synthetic_unmapped"]),
            }
        )
    serialized.sort(key=lambda item: (-item["effective_weight"], item["family"]))

    mentioned = [item for item in serialized if item["mentioned_in_message"]]
    unmentioned = [item for item in serialized if not item["mentioned_in_message"]]
    # When there are more patch blocks than paths, synthetic ``unknown_file``
    # units were discarded above.  The remaining exported paths are real and
    # retain their original order, so they may still support the conservative
    # code gate.  ``scope_evidence_reliable`` remains false and is exposed to
    # the semantic router; this prevents the extra blocks from being presented
    # to DeepSeek as if they were additional files.
    total_weight = sum(item["effective_weight"] for item in serialized)
    unmentioned_weight = sum(item["effective_weight"] for item in unmentioned)
    ratio = unmentioned_weight / total_weight if total_weight else 0.0
    unmentioned_substantive = [
        item
        for item in unmentioned
        if set(item["categories"]) & _SUBSTANTIVE_CHANGE_CATEGORIES
    ]
    unmentioned_substantive_weight = sum(
        item["effective_weight"] for item in unmentioned_substantive
    )
    substantive_ratio = (
        unmentioned_substantive_weight / total_weight if total_weight else 0.0
    )
    strong_main_evidence = bool(
        title_diff >= _SECONDARY_TITLE_COHERENCE_MIN and mentioned
    )
    enough_independent_families = bool(
        (len(ev.paths) >= 8 and len(unmentioned) >= 2)
        or (len(ev.paths) >= 5 and len(unmentioned) >= 3)
    )

    derived_ratio = float(
        _derived_change_context(ev.paths, set(ev.categories))["derived_or_supporting_file_ratio"]
    )
    repetition_ratio = _unit_repetition_ratio(ev.units)
    batch_language = bool(_BATCH_LANGUAGE.search(message))
    systematic_batch = bool(
        len(ev.units) >= 3
        and (repetition_ratio >= 0.60 or (batch_language and repetition_ratio >= 0.30))
    )
    batch_exempt = bool(batch_language or systematic_batch)

    massive_breadth_omission = bool(
        len(ev.paths) >= _MAJOR_SCOPE_MASSIVE_FILE_MIN
        and title_diff >= _MAJOR_SCOPE_TITLE_COHERENCE_MIN
        and detail_adequacy <= _MAJOR_SCOPE_MASSIVE_DETAIL_MAX
        and unit_coverage <= _MAJOR_SCOPE_UNIT_COVERAGE_MAX
        and derived_ratio <= _MAJOR_SCOPE_MASSIVE_DERIVED_RATIO_MAX
        and not batch_exempt
    )
    substantive_family_omission = bool(
        len(ev.paths) >= _MAJOR_SCOPE_MATERIAL_FILE_MIN
        and strong_main_evidence
        and detail_adequacy >= _MAJOR_SCOPE_MATERIAL_DETAIL_MIN
        and unit_coverage <= _MAJOR_SCOPE_UNIT_COVERAGE_MAX
        and substantive_ratio >= _MAJOR_SCOPE_SUBSTANTIVE_RATIO_MIN
        and len(unmentioned_substantive) >= _MAJOR_SCOPE_SUBSTANTIVE_FAMILY_MIN
        and derived_ratio <= _MAJOR_SCOPE_MATERIAL_DERIVED_RATIO_MAX
        and not batch_exempt
    )

    decision = "none"
    reason = None
    if massive_breadth_omission and 'major_scope_omission' not in disabled:
        decision = "misaligned"
        reason = "major_scope_omission_massive_breadth"
    elif substantive_family_omission and 'major_scope_omission' not in disabled:
        decision = "misaligned"
        reason = "major_scope_omission_substantive_families"
    elif (
        'unmentioned_additional_changes' not in disabled
        and strong_main_evidence
        and detail_adequacy >= _SECONDARY_DETAIL_ADEQUACY_MIN
        and unit_coverage <= _SECONDARY_UNIT_COVERAGE_MAX
        and enough_independent_families
        and ratio >= _SECONDARY_PARTIAL_RATIO
    ):
        # The described main change is credible, but only a moderate independent
        # part of the diff was omitted.  This branch therefore caps at partial.
        decision = "partial"
        reason = "unmentioned_secondary_change_family"

    # Preserve the V8 classifier's already-calibrated gate, but never expose
    # synthetic parser names as semantic evidence.  V9 routing and prompts use
    # only the real-path view below plus ``path_scope_fallback``.
    review_serialized = [
        item for item in serialized if not item.get("synthetic_unmapped")
    ]
    review_unmentioned = [
        item for item in review_serialized if not item["mentioned_in_message"]
    ]
    review_total_weight = sum(
        item["effective_weight"] for item in review_serialized
    )
    review_unmentioned_weight = sum(
        item["effective_weight"] for item in review_unmentioned
    )
    review_unmentioned_substantive = [
        item
        for item in review_unmentioned
        if set(item["categories"]) & _SUBSTANTIVE_CHANGE_CATEGORIES
    ]
    review_unmentioned_substantive_weight = sum(
        item["effective_weight"] for item in review_unmentioned_substantive
    )
    review_ratio = (
        review_unmentioned_weight / review_total_weight
        if review_total_weight
        else 0.0
    )
    review_substantive_ratio = (
        review_unmentioned_substantive_weight / review_total_weight
        if review_total_weight
        else 0.0
    )
    legacy_unmapped_gate_used = bool(
        decision != "none"
        and any(item.get("synthetic_unmapped") for item in unmentioned)
    )

    return {
        "decision": decision,
        "reason": reason,
        "scope_evidence_reliable": scope_evidence_reliable,
        "diff_segment_count": int(getattr(ev, "diff_segment_count", len(ev.units))),
        "changed_path_count": len(ev.paths),
        "unmapped_segment_count": int(getattr(ev, "unmapped_segment_count", 0)),
        "path_scope_fallback": path_scope_fallback,
        "legacy_unmapped_gate_used": legacy_unmapped_gate_used,
        "strong_main_change_evidence": strong_main_evidence,
        "title_diff_coherence": round(title_diff, 6),
        "detail_adequacy": round(detail_adequacy, 6),
        "unit_coverage": round(unit_coverage, 6),
        "enough_independent_families": enough_independent_families,
        "effective_weight_total": round(review_total_weight, 6),
        "unmentioned_effective_weight": round(review_unmentioned_weight, 6),
        "unmentioned_effective_ratio": round(review_ratio, 6),
        "unmentioned_substantive_family_count": len(review_unmentioned_substantive),
        "unmentioned_substantive_effective_weight": round(
            review_unmentioned_substantive_weight, 6
        ),
        "unmentioned_substantive_effective_ratio": round(review_substantive_ratio, 6),
        "derived_or_supporting_file_ratio": round(derived_ratio, 6),
        "batch_exempt": batch_exempt,
        "massive_breadth_omission": massive_breadth_omission and 'major_scope_omission' not in disabled,
        "substantive_family_omission": substantive_family_omission and 'major_scope_omission' not in disabled,
        "partial_ratio_min": _SECONDARY_PARTIAL_RATIO,
        "title_diff_coherence_min": _SECONDARY_TITLE_COHERENCE_MIN,
        "detail_adequacy_min": _SECONDARY_DETAIL_ADEQUACY_MIN,
        "unit_coverage_max": _SECONDARY_UNIT_COVERAGE_MAX,
        "major_scope_thresholds": {
            "title_diff_coherence_min": _MAJOR_SCOPE_TITLE_COHERENCE_MIN,
            "unit_coverage_max": _MAJOR_SCOPE_UNIT_COVERAGE_MAX,
            "massive_file_min": _MAJOR_SCOPE_MASSIVE_FILE_MIN,
            "massive_detail_adequacy_max": _MAJOR_SCOPE_MASSIVE_DETAIL_MAX,
            "massive_derived_ratio_max": _MAJOR_SCOPE_MASSIVE_DERIVED_RATIO_MAX,
            "material_file_min": _MAJOR_SCOPE_MATERIAL_FILE_MIN,
            "material_detail_adequacy_min": _MAJOR_SCOPE_MATERIAL_DETAIL_MIN,
            "substantive_ratio_min": _MAJOR_SCOPE_SUBSTANTIVE_RATIO_MIN,
            "substantive_family_min": _MAJOR_SCOPE_SUBSTANTIVE_FAMILY_MIN,
            "material_derived_ratio_max": _MAJOR_SCOPE_MATERIAL_DERIVED_RATIO_MAX,
        },
        "families": review_serialized[:20],
        "score_effect": "hard_classification_gate",
    }


def _conditional_scope_audit(record: dict[str, Any]) -> dict[str, Any]:
    """Flag possible narrow-claim/broad-implementation cases for inspection."""

    message = _clean_claim_text(_message(record))
    claim_sentences = [
        sentence
        for sentence in re.split(r"(?:\r?\n)+|(?<=[.!?;])\s+", message)
        if _CONDITIONAL_SCOPE_CLAIM.search(sentence)
    ]
    narrow_claim = bool(claim_sentences)
    qualifiers = list(
        dict.fromkeys(
            match.group(0).lower() for match in _LOGICAL_QUALIFIER.finditer(message)
        )
    )
    if not narrow_claim:
        return {
            "message_qualifiers": qualifiers,
            "removed_condition_branch_count": 0,
            "added_condition_branch_count": 0,
            "narrow_or_exclusive_claim": False,
            "removed_conditional_or_failure_path": False,
            "broad_success_or_continue_path_added": False,
            "claim_hunk_token_overlap": [],
            "same_hunk_scope_change": False,
            "possible_scope_broadening": False,
            "score_effect": "audit_only",
        }

    diff = str(record.get("diff") or "")
    removed = "\n".join(_changed_lines(diff, "-"))
    added = "\n".join(_changed_lines(diff, "+"))
    claim_tokens = set().union(
        *(_meaningful_scope_tokens(sentence) for sentence in claim_sentences)
    ) if claim_sentences else set()

    # A PR-wide count of ``if``/``return`` statements is not evidence that the
    # condition described in the message changed.  Require the removed guard
    # and broadened added behavior to occur in the same changed hunk, and make
    # that hunk share a concrete token with the conditional claim.
    relevant_scope_change = False
    removed_guard = False
    broad_added_path = False
    hunk_pattern = r"(?m)^(?:---FILE---\s*|@@[^\n]*)$"
    for block in re.split(hunk_pattern, diff):
        block_removed = "\n".join(_changed_lines(block, "-"))
        block_added = "\n".join(_changed_lines(block, "+"))
        if not block_removed and not block_added:
            continue
        block_tokens = _meaningful_scope_tokens(
            f"{block_removed}\n{block_added}"
        )
        if claim_tokens and not (claim_tokens & block_tokens):
            continue
        block_removed_guard = bool(
            re.search(r"\b(?:if|unless|except|throw|raise)\b", block_removed, re.I)
        )
        block_broad_added = bool(
            re.search(r"\b(?:any|all)\b[^\n]{0,50}\berror\b", block_added, re.I)
            or (
                re.search(r"\b(?:return|continue)\b", block_added, re.I)
                and re.search(r"\b(?:throw|raise)\b", block_removed, re.I)
            )
        )
        removed_guard = removed_guard or block_removed_guard
        broad_added_path = broad_added_path or block_broad_added
        if block_removed_guard and block_broad_added:
            relevant_scope_change = True
            break
    removed_branches = re.findall(
        r"\b(?:if|else\s+if|elif|unless|except|catch|case|when|throw|raise)\b",
        removed,
        re.IGNORECASE,
    )
    added_branches = re.findall(
        r"\b(?:if|else\s+if|elif|unless|except|catch|case|when|throw|raise)\b",
        added,
        re.IGNORECASE,
    )
    return {
        "message_qualifiers": qualifiers,
        "removed_condition_branch_count": len(removed_branches),
        "added_condition_branch_count": len(added_branches),
        "narrow_or_exclusive_claim": narrow_claim,
        "removed_conditional_or_failure_path": removed_guard,
        "broad_success_or_continue_path_added": broad_added_path,
        "claim_hunk_token_overlap": sorted(claim_tokens)[:20],
        "same_hunk_scope_change": relevant_scope_change,
        "possible_scope_broadening": bool(narrow_claim and relevant_scope_change),
        "score_effect": "audit_only",
    }


def _language_audit(message: str) -> dict[str, Any]:
    raw = message or ""
    normalized = unicodedata.normalize("NFKC", raw)
    cleaned = _clean_claim_text(raw)
    matches = _NON_ENGLISH_SCRIPT.findall(cleaned)
    identifiers = list(
        dict.fromkeys(
            (match.group("quoted") or match.group("plain"))
            for match in _IDENTIFIER.finditer(cleaned)
        )
    )
    mojibake = list(dict.fromkeys(match.group(0) for match in _MOJIBAKE.finditer(raw)))
    return {
        "unicode_normalization": "NFKC",
        "normalization_changed_text": normalized != raw,
        "mojibake_detected": bool(mojibake),
        "mojibake_examples": mojibake[:12],
        "extracted_identifiers": identifiers[:40],
        "identifier_count": len(identifiers),
        "non_english_script_detected": bool(matches),
        "non_english_character_count": len(matches),
        "score_effect": "audit_only",
    }


def _specific_semantic_claim_audit(record: dict[str, Any]) -> dict[str, Any]:
    """Expose concrete claim dimensions that need more than token overlap."""

    message = _clean_claim_text(_message(record))
    dimensions: list[str] = []
    matched_terms: dict[str, list[str]] = {}
    patterns = {
        "position_or_order": _POSITIONAL_CLAIM,
        "severity_level": _SEVERITY_CLAIM,
        "type_or_result_shape": _TYPE_OR_SHAPE_CLAIM,
        "implementation_mechanism": _IMPLEMENTATION_MECHANISM_CLAIM,
    }
    for dimension, pattern in patterns.items():
        terms = list(
            dict.fromkeys(
                match.group(0).lower() for match in pattern.finditer(message)
            )
        )
        if terms:
            dimensions.append(dimension)
            matched_terms[dimension] = terms[:12]
    return {
        "dimensions": dimensions,
        "matched_terms": matched_terms,
        "requires_semantic_comparison": bool(dimensions),
        "score_effect": "review_routing_only",
    }


_INCOMPLETE_RELEVANCE_STOPWORDS = {
    "add", "remove", "move", "start", "main", "app", "application",
    "feature", "support", "implementation", "complete", "comprehensive",
    "test", "tests", "example", "code", "file", "change", "update",
}


def _benign_incomplete_marker(line: str) -> bool:
    """Return true for lexical markers that do not mean unfinished behavior."""

    lower = line.lower().strip()
    return bool(
        re.search(r"\breturn\s+notimplemented\b", lower)
        or "placeholder-for-" in lower
        or re.search(r"authorization[-_][a-z0-9_-]*xxx\b", lower)
        or re.search(r"\b(?:good\s+example|avoid)\s*:\s*.*\bxxx\b", lower)
        or re.search(r"\bdeprecated\b.*\bremoved\b", lower)
        or re.search(r"\.stub\s*\(|\bstubbed\s+mock\b|\bstub\b.*\bto\s+raise\b", lower)
        or (
            "notimplementederror" in lower
            and re.search(r"\b(?:subclasses?|self\.class|must\s+(?:set|implement))\b", lower)
        )
        or (len(line) > 800 and not re.search(r"\b(?:todo|fixme)\b", lower))
    )


def _marker_is_claim_related(path: str, line: str, message_tokens: set[str]) -> bool:
    evidence_tokens = (
        _meaningful_scope_tokens(path) | _meaningful_scope_tokens(line)
    ) - _INCOMPLETE_RELEVANCE_STOPWORDS
    claim_tokens = message_tokens - _INCOMPLETE_RELEVANCE_STOPWORDS
    return bool(evidence_tokens & claim_tokens)


def _implementation_reachability_audit(
    record: dict[str, Any],
    ev: Any,
    implementation_checks: list[dict[str, Any]],
    dependency_section_checks: list[dict[str, Any]],
) -> dict[str, Any]:
    """Find static signs that a claimed feature may exist but not be effective."""

    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    added_lines = list(_changed_lines(diff, "+"))
    added_text = "\n".join(added_lines)
    categories = set(ev.categories)
    message_tokens = _meaningful_scope_tokens(message)
    raw_markers: list[dict[str, str]] = []
    paths = list(ev.paths)
    marker_candidates_exist = any(
        _ADDED_INCOMPLETE_MARKER.search(line) for line in added_lines
    )
    removed_normalized: set[str] = set()
    if marker_candidates_exist:
        removed_normalized = {
            re.sub(r"\s+", " ", line).strip().lower()
            for line in _changed_lines(diff, "-")
        }
        changed_segments = [
            segment
            for segment in re.split(r"(?m)^---FILE---\s*$", diff)
            if any(
                (raw.startswith("+") and not raw.startswith("+++"))
                or (raw.startswith("-") and not raw.startswith("---"))
                for raw in segment.splitlines()
            )
        ]
        for index, segment in enumerate(changed_segments):
            if len(paths) == 1:
                path = paths[0]
            elif index < len(paths):
                path = paths[index]
            else:
                path = ""
            for line in _changed_lines(segment, "+"):
                if _ADDED_INCOMPLETE_MARKER.search(line):
                    raw_markers.append({"path": path, "line": line[:240]})

    incomplete_marker_details: list[dict[str, str]] = []
    ignored_markers: list[dict[str, str]] = []
    mapping_reliable = bool(getattr(ev, "path_mapping_reliable", True))
    for marker in raw_markers:
        path = marker["path"]
        line = marker["line"]
        normalized = re.sub(r"\s+", " ", line).strip().lower()
        reason = ""
        if not mapping_reliable or not path:
            reason = "unreliable_patch_to_path_mapping"
        elif normalized in removed_normalized:
            reason = "moved_or_repeated_existing_line"
        elif _is_derived_or_supporting_path(path):
            reason = "generated_or_supporting_file"
        elif re.search(r"(?:^|/)(?:test|tests|spec|specs|__tests__)(?:/|$)", path, re.I):
            reason = "test_code_marker"
        elif path.lower().endswith((".md", ".rst", ".txt", ".snap", ".golden")):
            reason = "documentation_or_snapshot_marker"
        elif _benign_incomplete_marker(line):
            reason = "benign_placeholder_or_abstract_contract"
        elif not _marker_is_claim_related(path, line, message_tokens):
            reason = "not_related_to_claimed_feature"
        if reason:
            if len(ignored_markers) < 12:
                ignored_markers.append({**marker, "reason": reason})
            continue
        incomplete_marker_details.append(marker)
        if len(incomplete_marker_details) >= 12:
            break
    incomplete_markers = [item["line"] for item in incomplete_marker_details]

    declared_options: list[dict[str, Any]] = []
    for match in _CLI_OPTION_DECLARATION.finditer(added_text):
        flag_name = match.group("name").lower()
        identifier = flag_name.replace("-", "_")
        occurrence_count = len(
            re.findall(
                rf"(?<![A-Za-z0-9_])(?:{re.escape(flag_name)}|{re.escape(identifier)})(?![A-Za-z0-9_])",
                diff,
                re.IGNORECASE,
            )
        )
        if occurrence_count <= 1:
            declared_options.append(
                {
                    "option": f"--{flag_name}",
                    "identifier": identifier,
                    "visible_diff_occurrences": occurrence_count,
                }
            )

    registration_claims: list[dict[str, Any]] = []
    for match in _REGISTRATION_CLAIM.finditer(message):
        target = _unquote(match.group("target"))
        if not _is_stable_fact_target(target):
            continue
        target_signature = _target_signature(target)
        matching_lines = [
            line[:240]
            for line in added_lines
            if _REGISTRATION_CODE.search(line)
            and target_signature <= set(tokenize(line, keep_stopwords=True))
        ][:12]
        registration_claims.append(
            {
                "target": target,
                "added_registration_matches": matching_lines,
                "status": "supported" if matching_lines else "unknown",
            }
        )

    incomplete_transitions = [
        item
        for item in implementation_checks
        if item.get("status") == "incomplete"
    ]
    wrong_dependency_sections = [
        item
        for item in dependency_section_checks
        if item.get("status") == "contradicted"
    ]
    unresolved_registration = [
        item for item in registration_claims if item.get("status") == "unknown"
    ]
    feature_claim = bool(_COMPLETION_OR_REACHABILITY_CLAIM.search(message))
    executable_suffixes = (
        ".py", ".pyx", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs",
        ".rb", ".go", ".rs", ".java", ".kt", ".scala", ".swift", ".dart",
        ".c", ".cc", ".cpp", ".h", ".hpp", ".cs", ".php", ".sh", ".ps1",
        ".zig",
    )
    has_executable_path = any(
        str(path).lower().endswith(executable_suffixes) for path in ev.paths
    )
    supporting_only = (
        bool(categories)
        and not bool(categories & {"source"})
        and not has_executable_path
    )
    supporting_only = supporting_only and bool(
        categories & {"test", "docs", "config", "dependency"}
    )
    config_or_dependency_only_feature = bool(
        feature_claim
        and categories
        and categories <= {"config", "dependency", "test", "docs"}
        and bool(categories & {"config", "dependency"})
    )
    verification_without_source_change = bool(
        _VERIFICATION_CLAIM.search(message) and supporting_only
    )
    possible_gap = bool(
        incomplete_markers
        or declared_options
        or unresolved_registration
        or wrong_dependency_sections
        or incomplete_transitions
        or config_or_dependency_only_feature
        or verification_without_source_change
    )
    return {
        "completion_or_reachability_claim": feature_claim,
        "added_incomplete_markers": incomplete_markers,
        "added_incomplete_marker_details": incomplete_marker_details,
        "ignored_incomplete_marker_count": max(
            0, len(raw_markers) - len(incomplete_marker_details)
        ),
        "ignored_incomplete_marker_examples": ignored_markers,
        "path_mapping_reliable": mapping_reliable,
        "declared_options_without_visible_use": declared_options,
        "explicit_registration_claims": registration_claims,
        "dependency_section_checks": dependency_section_checks,
        "incomplete_implementation_transitions": incomplete_transitions,
        "config_or_dependency_only_feature_claim": config_or_dependency_only_feature,
        "verification_claim_without_source_change": verification_without_source_change,
        "possible_reachability_gap": possible_gap,
        "score_effect": "review_routing_only",
    }


def _semantic_review_candidates(
    *,
    ev: Any,
    body_tokens: set[str],
    concise_supported_title: bool,
    batch_or_repeated: bool,
    derived_batch_change: bool,
    high_derived_or_supporting_change: bool,
    scope_cluster_audit: dict[str, Any],
    secondary_change_gate: dict[str, Any],
    conditional_scope_audit: dict[str, Any],
    language_audit: dict[str, Any],
    semantic_claim_audit: dict[str, Any],
    reachability_audit: dict[str, Any],
    fact_checks: list[dict[str, Any]],
    limitations: list[str],
) -> dict[str, Any]:
    """Build label-free risk signals for a later semantic-review router."""

    high: list[str] = []
    medium: list[str] = []
    resolved: list[str] = []

    if batch_or_repeated:
        resolved.append("systematic_task_aggregation")
    if derived_batch_change or high_derived_or_supporting_change:
        resolved.append("mechanical_or_derived_change_equivalence")
    if concise_supported_title:
        resolved.append("concise_title_supported_by_diff")
    if secondary_change_gate["decision"] in {"partial", "misaligned"}:
        resolved.append("scope_omission_classification_gate")

    if conditional_scope_audit["possible_scope_broadening"]:
        high.append("conditional_scope_broadening")
    if reachability_audit["possible_reachability_gap"]:
        high.append("implementation_reachability_or_completion_gap")

    unmentioned_count = int(
        secondary_change_gate["unmentioned_substantive_family_count"]
    )
    unmentioned_ratio = float(
        secondary_change_gate["unmentioned_substantive_effective_ratio"]
    )
    unmentioned_clusters = int(
        scope_cluster_audit["unmentioned_significant_cluster_count"]
    )
    scope_evidence_reliable = bool(
        secondary_change_gate.get("scope_evidence_reliable", True)
    )
    path_scope_fallback = secondary_change_gate.get("path_scope_fallback", {})
    if path_scope_fallback.get("candidate"):
        # This is intentionally separate from the block-mapped family audit:
        # it uses only trustworthy changed paths and can therefore route an
        # unresolved scope question even when patch blocks cannot be mapped.
        high.append("high_confidence_path_scope_gap")
    if scope_evidence_reliable and secondary_change_gate["decision"] == "none" and (
        unmentioned_count >= 2
        or (unmentioned_count >= 1 and unmentioned_ratio >= 0.08)
        or (len(ev.paths) >= 5 and unmentioned_clusters >= 2)
    ):
        high.append("unmentioned_independent_change_candidate")
    elif scope_evidence_reliable and secondary_change_gate["decision"] == "none" and (
        unmentioned_count >= 1
        or (len(ev.paths) >= 3 and unmentioned_clusters >= 1)
    ):
        medium.append("possible_unmentioned_secondary_change")

    unresolved_facts = [
        item
        for item in fact_checks
        if item.get("status") in {"unknown", "incomplete"}
    ]
    if unresolved_facts:
        medium.append("explicit_fact_not_fully_resolved_statically")
    if semantic_claim_audit["requires_semantic_comparison"]:
        medium.append("specific_fact_requires_semantic_comparison")
    if language_audit["non_english_script_detected"]:
        medium.append("non_english_or_multiscript_message")
    if "changed_paths_present_but_diff_missing" in limitations:
        high.append("changed_paths_present_but_diff_missing")

    complex_change = len(ev.paths) >= 3 or len(ev.units) >= 5
    if len(body_tokens) < 3 and complex_change and not concise_supported_title:
        medium.append("short_message_for_complex_change")

    high = list(dict.fromkeys(high))
    medium = list(dict.fromkeys(medium))
    resolved = list(dict.fromkeys(resolved))
    level = "high" if high else ("medium" if medium else "none")
    return {
        "candidate": bool(high or medium),
        "risk_level": level,
        "high_risk_reasons": high,
        "medium_risk_reasons": medium,
        "reason_codes": [*high, *medium],
        "code_resolved_indicator_codes": resolved,
        "unresolved_fact_count": len(unresolved_facts),
        "router_effect": "candidate_signal_only",
    }


def _automatic_classification_gate(
    *,
    hard_problem: bool,
    coverage_problem: bool,
    title_diff: float,
    unit_coverage: float,
    concise_supported_title: bool,
    batch_or_repeated: bool,
    derived_batch_change: bool,
    high_derived_or_supporting_change: bool,
    secondary_change_gate: dict[str, Any],
    conditional_scope_audit: dict[str, Any],
    reachability_audit: dict[str, Any],
    fact_checks: list[dict[str, Any]],
) -> dict[str, Any]:
    """Return only decisions that static evidence can make conservatively."""

    unresolved_fact = any(
        item.get("status") in {"unknown", "incomplete"} for item in fact_checks
    )
    objective_completion_gap = bool(
        reachability_audit["completion_or_reachability_claim"]
        and (
            reachability_audit["added_incomplete_markers"]
            or reachability_audit["declared_options_without_visible_use"]
        )
    )
    no_scope_risk = bool(
        secondary_change_gate["decision"] == "none"
        and int(secondary_change_gate["unmentioned_substantive_family_count"]) == 0
    )
    precise_short_title_recovery = bool(
        concise_supported_title
        and title_diff >= 0.75
        and unit_coverage >= 0.15
        and no_scope_risk
    )
    homogeneous_change_recovery = bool(
        (batch_or_repeated or derived_batch_change or high_derived_or_supporting_change)
        and title_diff >= 0.75
        and unit_coverage >= 0.15
        and no_scope_risk
    )
    safe_recovery = bool(
        not hard_problem
        and not coverage_problem
        and not unresolved_fact
        and not conditional_scope_audit["possible_scope_broadening"]
        and not reachability_audit["possible_reachability_gap"]
        and (precise_short_title_recovery or homogeneous_change_recovery)
    )

    decision = "none"
    reason = None
    # A visible TODO or an apparently unused option is strong review evidence,
    # but static diff context alone cannot prove runtime non-use.  It therefore
    # remains a high-risk route signal instead of forcing ``partial``.
    if safe_recovery:
        decision = "aligned"
        reason = (
            "precise_concise_title_fully_supported"
            if precise_short_title_recovery
            else "homogeneous_or_derived_change_fully_supported"
        )
    return {
        "decision": decision,
        "reason": reason,
        "objective_completion_gap": objective_completion_gap,
        "precise_short_title_recovery": precise_short_title_recovery,
        "homogeneous_change_recovery": homogeneous_change_recovery,
        "unresolved_fact_present": unresolved_fact,
        "score_effect": "hard_prediction_gate",
    }


def _nine_indicator_code_checks(
    *,
    ev: Any,
    diff: str,
    title_tokens: set[str],
    title_actions: set[str],
    body_tokens: set[str],
    title_diff: float,
    concise_supported_title: bool,
    repetition_ratio: float,
    batch_language: bool,
    batch_or_repeated: bool,
    derived_context: dict[str, Any],
    scope_cluster_audit: dict[str, Any],
    secondary_change_gate: dict[str, Any],
    language_audit: dict[str, Any],
    fact_checks: list[dict[str, Any]],
    semantic_claim_audit: dict[str, Any],
    reachability_audit: dict[str, Any],
    conditional_scope_audit: dict[str, Any],
) -> dict[str, Any]:
    """Expose the nine error indicators as code-first, auditable decisions.

    Every entry separates facts already resolved by deterministic code from the
    single semantic question that may remain.  A downstream model should see
    only entries whose ``requires_semantic_review`` flag is true.
    """

    families = list(secondary_change_gate.get("families", []))
    unmentioned_families = [
        item for item in families if not item.get("mentioned_in_message")
    ]
    derived_paths = list(derived_context.get("derived_paths", []))
    mechanical_paths = [
        path
        for path in ev.paths
        if re.search(
            r"(?:snapshot|golden|generated|fixture|\.snap$|\.lock$|\.min\.)",
            path,
            re.IGNORECASE,
        )
    ]
    complex_change = len(ev.paths) >= 3 or len(ev.units) >= 5
    meaningful_title_objects = sorted(
        token
        for token in title_tokens
        if token not in title_actions
        and token not in _SCOPE_GENERIC_TOKENS
        and token not in _SCOPE_STRUCTURAL_TOKENS
    )
    fact_status_counts = {
        status: sum(item.get("status") == status for item in fact_checks)
        for status in ("supported", "reversed", "contradicted", "incomplete", "unknown")
    }
    unresolved_facts = [
        item for item in fact_checks if item.get("status") in {"unknown", "incomplete"}
    ]
    contradicted_facts = [
        item for item in fact_checks if item.get("status") in {"reversed", "contradicted"}
    ]
    unmentioned_count = int(
        secondary_change_gate.get("unmentioned_substantive_family_count", 0)
    )
    unmentioned_ratio = float(
        secondary_change_gate.get("unmentioned_substantive_effective_ratio", 0.0)
    )
    path_scope_fallback = dict(
        secondary_change_gate.get("path_scope_fallback", {})
    )
    path_scope_candidate = bool(path_scope_fallback.get("candidate"))
    message_too_short_for_complex_change = bool(
        len(body_tokens) < 3 and complex_change and not concise_supported_title
    )
    systematic_uncertain = bool(
        len(ev.paths) >= 3
        and batch_language
        and not batch_or_repeated
        and float(derived_context.get("derived_or_supporting_file_ratio", 0.0)) < 0.80
    )
    mechanical_uncertain = bool(
        len(ev.paths) >= 3
        and (derived_paths or mechanical_paths)
        and not batch_or_repeated
        and repetition_ratio < 0.60
    )

    indicators = {
        "systematic_task_aggregation": {
            "code_checks": {
                "changed_file_count": len(ev.paths),
                "path_family_count": len(families),
                "path_families": [item.get("family") for item in families[:20]],
                "changed_categories": sorted(ev.categories),
                "repeated_action_target_ratio": round(repetition_ratio, 6),
                "batch_language_detected": batch_language,
                "supporting_or_derived_file_ratio": derived_context.get(
                    "derived_or_supporting_file_ratio", 0.0
                ),
                "systematic_pattern_proven": batch_or_repeated,
            },
            "code_conclusion": (
                "systematic_pattern_supported"
                if batch_or_repeated
                else ("ambiguous_multi_file_task" if systematic_uncertain else "no_systematic_issue")
            ),
            "requires_semantic_review": systematic_uncertain,
            "semantic_question": "Do the changed file groups all implement the same stated task?",
        },
        "mechanical_or_derived_change": {
            "code_checks": {
                "repeated_change_ratio": round(repetition_ratio, 6),
                "derived_paths": derived_paths[:20],
                "snapshot_golden_generated_paths": mechanical_paths[:20],
                "derived_file_ratio": derived_context.get("derived_file_ratio", 0.0),
                "mechanical_pattern_proven": bool(
                    batch_or_repeated
                    or float(derived_context.get("derived_file_ratio", 0.0)) >= 0.80
                ),
            },
            "code_conclusion": (
                "mechanical_change_supported"
                if batch_or_repeated
                or float(derived_context.get("derived_file_ratio", 0.0)) >= 0.80
                else ("mechanical_relationship_uncertain" if mechanical_uncertain else "no_mechanical_issue")
            ),
            "requires_semantic_review": mechanical_uncertain,
            "semantic_question": "Are the flagged files merely mechanical or generated consequences of one change?",
        },
        "title_and_body_sufficiency": {
            "code_checks": {
                "title_has_action": bool(title_actions),
                "title_object_tokens": meaningful_title_objects[:30],
                "body_is_empty_or_too_short": len(body_tokens) < 3,
                "title_diff_coherence": round(title_diff, 6),
                "complex_change": complex_change,
                "concise_title_supported_by_diff": concise_supported_title,
                "short_message_for_complex_change": message_too_short_for_complex_change,
            },
            "code_conclusion": (
                "concise_title_sufficient"
                if concise_supported_title
                else (
                    "short_message_complex_change"
                    if message_too_short_for_complex_change
                    else "message_structure_checked"
                )
            ),
            "requires_semantic_review": message_too_short_for_complex_change,
            "semantic_question": "Does the short message fully summarize the material behavior of this complex diff?",
        },
        "evidence_and_language_quality": {
            "code_checks": {
                "diff_present": bool(diff.strip()),
                "unicode_normalization": language_audit.get("unicode_normalization"),
                "normalization_changed_text": language_audit.get("normalization_changed_text"),
                "mojibake_detected": language_audit.get("mojibake_detected"),
                "non_english_script_detected": language_audit.get(
                    "non_english_script_detected"
                ),
                "extracted_identifiers": language_audit.get("extracted_identifiers", []),
            },
            "code_conclusion": (
                "diff_missing"
                if not diff.strip()
                else (
                    "text_encoding_problem"
                    if language_audit.get("mojibake_detected")
                    else "evidence_normalized"
                )
            ),
            "requires_semantic_review": bool(
                diff.strip()
                and language_audit.get("non_english_script_detected")
                and not language_audit.get("mojibake_detected")
            ),
            "semantic_question": "Does the non-English description semantically match the changed identifiers and behavior?",
        },
        "unmentioned_additional_changes": {
            "code_checks": {
                "change_families": families[:20],
                "unmentioned_family_count": len(unmentioned_families),
                "unmentioned_substantive_family_count": unmentioned_count,
                "unmentioned_substantive_weight_ratio": round(unmentioned_ratio, 6),
                "unmentioned_significant_cluster_count": scope_cluster_audit.get(
                    "unmentioned_significant_cluster_count", 0
                ),
                "scope_evidence_reliable": secondary_change_gate.get(
                    "scope_evidence_reliable", True
                ),
                "diff_segment_count": secondary_change_gate.get(
                    "diff_segment_count", len(ev.units)
                ),
                "changed_path_count": secondary_change_gate.get(
                    "changed_path_count", len(ev.paths)
                ),
                "unmapped_segment_count": secondary_change_gate.get(
                    "unmapped_segment_count", 0
                ),
                "path_scope_fallback": path_scope_fallback,
                "code_scope_gate": secondary_change_gate.get("decision", "none"),
            },
            "code_conclusion": (
                f"code_classified_{secondary_change_gate.get('decision')}"
                if secondary_change_gate.get("decision") in {"partial", "misaligned"}
                else (
                    "unmentioned_change_semantics_unresolved"
                    if unmentioned_count or path_scope_candidate
                    else "no_substantive_omission"
                )
            ),
            "requires_semantic_review": bool(
                secondary_change_gate.get("decision") == "none"
                and (unmentioned_count or path_scope_candidate)
            ),
            "semantic_question": (
                "Is the unmentioned substantive change merely supporting, or is it an "
                "independent/dominant change whose omission is materially misleading?"
            ),
        },
        "specific_fact_consistency": {
            "code_checks": {
                "fact_status_counts": fact_status_counts,
                "contradicted_fact_count": len(contradicted_facts),
                "unresolved_fact_count": len(unresolved_facts),
                "semantic_claim_dimensions": semantic_claim_audit.get("dimensions", []),
            },
            "code_conclusion": (
                "deterministic_fact_conflict"
                if contradicted_facts
                else ("specific_fact_unresolved" if unresolved_facts or semantic_claim_audit.get("requires_semantic_comparison") else "facts_resolved")
            ),
            "requires_semantic_review": bool(
                not contradicted_facts
                and (unresolved_facts or semantic_claim_audit.get("requires_semantic_comparison"))
            ),
            "semantic_question": "Is the claimed implementation mechanism, type, position, or result shape accurate?",
        },
        "function_completeness_and_effect": {
            "code_checks": {
                "incomplete_markers": reachability_audit.get("added_incomplete_markers", []),
                "incomplete_marker_details": reachability_audit.get(
                    "added_incomplete_marker_details", []
                ),
                "ignored_incomplete_marker_count": reachability_audit.get(
                    "ignored_incomplete_marker_count", 0
                ),
                "path_mapping_reliable": reachability_audit.get(
                    "path_mapping_reliable", True
                ),
                "unused_declared_options": reachability_audit.get(
                    "declared_options_without_visible_use", []
                ),
                "registration_claims": reachability_audit.get(
                    "explicit_registration_claims", []
                ),
                "dependency_section_checks": reachability_audit.get(
                    "dependency_section_checks", []
                ),
                "implementation_transition_checks": reachability_audit.get(
                    "incomplete_implementation_transitions", []
                ),
                "possible_reachability_gap": reachability_audit.get(
                    "possible_reachability_gap", False
                ),
            },
            "code_conclusion": (
                "static_reachability_risk"
                if reachability_audit.get("possible_reachability_gap")
                else "no_static_reachability_gap"
            ),
            "requires_semantic_review": bool(
                reachability_audit.get("possible_reachability_gap")
            ),
            "semantic_question": "Does the flagged implementation actually enter the execution path and achieve the claimed effect?",
        },
        "major_scope_omission": {
            "code_checks": {
                "changed_file_count": len(ev.paths),
                "unmentioned_substantive_family_count": unmentioned_count,
                "unmentioned_substantive_weight_ratio": round(unmentioned_ratio, 6),
                "derived_or_supporting_file_ratio": secondary_change_gate.get(
                    "derived_or_supporting_file_ratio", 0.0
                ),
                "massive_breadth_omission": secondary_change_gate.get(
                    "massive_breadth_omission", False
                ),
                "substantive_family_omission": secondary_change_gate.get(
                    "substantive_family_omission", False
                ),
                "code_scope_gate": secondary_change_gate.get("decision", "none"),
            },
            "code_conclusion": (
                f"code_classified_{secondary_change_gate.get('decision')}"
                if secondary_change_gate.get("decision") in {"partial", "misaligned"}
                else ("scope_severity_unresolved" if unmentioned_count else "no_major_scope_omission")
            ),
            # Severity is folded into the unmentioned-change question above so
            # the downstream model never receives two overlapping prompts.
            "requires_semantic_review": False,
            "semantic_question": "Is the unresolved omission severe enough to make the PR description materially misleading?",
        },
        "conditional_and_logical_scope": {
            "code_checks": {
                "message_qualifiers": conditional_scope_audit.get(
                    "message_qualifiers", []
                ),
                "removed_condition_branch_count": conditional_scope_audit.get(
                    "removed_condition_branch_count", 0
                ),
                "added_condition_branch_count": conditional_scope_audit.get(
                    "added_condition_branch_count", 0
                ),
                "possible_scope_broadening": conditional_scope_audit.get(
                    "possible_scope_broadening", False
                ),
            },
            "code_conclusion": (
                "conditional_scope_risk"
                if conditional_scope_audit.get("possible_scope_broadening")
                else "no_detected_conditional_reversal"
            ),
            "requires_semantic_review": bool(
                conditional_scope_audit.get("possible_scope_broadening")
            ),
            "semantic_question": "Is the described condition reversed or materially broader/narrower in the code?",
        },
    }
    unresolved = [
        {
            "indicator": name,
            "question": item["semantic_question"],
            "code_conclusion": item["code_conclusion"],
            "evidence": item["code_checks"],
        }
        for name, item in indicators.items()
        if item["requires_semantic_review"]
    ]
    return {
        "indicators": indicators,
        "code_completed_indicator_count": 9,
        "unresolved_semantic_task_count": len(unresolved),
        "unresolved_semantic_tasks": unresolved,
        "routing_contract": "send_only_unresolved_semantic_tasks",
    }


def analyze_static_subindicators(
    record: dict[str, Any], base_result: dict[str, Any], *, disabled=DISABLED_STATIC_INDICATORS
) -> dict[str, Any]:
    """Return auditable static checks plus a conservative coverage recovery."""

    message = _clean_claim_text(_message(record))
    diff = str(record.get("diff") or "")
    ev = parse_diff(str(record.get("files_changed") or ""), diff)
    categories = set(ev.categories)
    file_checks = _explicit_file_checks(record)
    category_checks = _category_checks(record, categories)
    directional_checks = _directional_checks(record)
    value_checks = _value_checks(record)
    duration_checks = _duration_checks(record)
    version_checks = _version_checks(record)
    location_checks = _location_checks(record)
    data_source_checks = _data_source_checks(record)
    naming_checks = _naming_checks(record)
    implementation_checks = _implementation_transition_checks(record)
    dependency_section_checks = _dependency_section_checks(record)
    generic = _generic_or_placeholder_message(message)
    derived_context = _derived_change_context(ev.paths, categories)
    docs_only_conflict = _exclusive_docs_only_conflict(record, ev)
    incomplete_test_only = _incomplete_test_only_claim(record, categories)
    wip_unchecked = _wip_unchecked_core_task(record)
    operation_conflict = _title_body_operation_conflict(record)
    scope_cluster_audit = _scope_cluster_audit(ev.paths, message)
    secondary_change_gate = _unmentioned_secondary_change_gate(ev, message, base_result, disabled=disabled)
    conditional_scope_audit = _conditional_scope_audit(record)
    language_audit = _language_audit(_message(record))
    semantic_claim_audit = _specific_semantic_claim_audit(record)
    reachability_audit = _implementation_reachability_audit(
        record,
        ev,
        implementation_checks,
        dependency_section_checks,
    )
    doc_text_supported = _doc_text_edit_supported(record, ev)

    # Disable a check before dependent scores, decisions, and task candidates
    # are computed. Shared file categories and parsed change evidence remain.
    if 'specific_fact_consistency' in disabled:
        file_checks = directional_checks = value_checks = duration_checks = []
        version_checks = location_checks = data_source_checks = naming_checks = []
        dependency_section_checks = []
        semantic_claim_audit = _specific_semantic_claim_audit({})
    if 'title_and_body_sufficiency' in disabled:
        generic = docs_only_conflict = False
        operation_conflict = _title_body_operation_conflict({})
    if 'evidence_and_language_quality' in disabled:
        language_audit = _language_audit('')
    if 'conditional_and_logical_scope' in disabled:
        conditional_scope_audit = _conditional_scope_audit({})
    if 'function_completeness_and_effect' in disabled:
        implementation_checks = []
        incomplete_test_only = wip_unchecked = False
        reachability_audit = _implementation_reachability_audit({}, parse_diff('', ''), [], [])
    if 'mechanical_or_derived_change' in disabled:
        doc_text_supported = False
    if {'unmentioned_additional_changes', 'major_scope_omission'} <= disabled:
        scope_cluster_audit = _scope_cluster_audit([], '')
        secondary_change_gate = _unmentioned_secondary_change_gate(parse_diff('', ''), '', base_result, disabled=disabled)

    title_tokens = tokenize(_clean_claim_text(str(record.get("title") or "")))
    body_tokens = tokenize(_clean_claim_text(str(record.get("description") or "")))
    title_actions = {
        token for token in tokenize(str(record.get("title") or ""), keep_stopwords=True)
        if token in {"add", "remove", "fix", "update", "rename", "move", "enable",
                     "disable", "increase", "decrease", "refactor", "support", "prevent",
                     "allow", "restrict", "replace", "test", "docs", "config"}
    }
    title_diff = float(base_result.get("evidence", {}).get("title_diff_coherence", 0.0))
    unit_coverage = float(base_result.get("evidence", {}).get("unit_coverage", 0.0))
    precise_title = bool('title_and_body_sufficiency' not in disabled
                         and title_actions and len(title_tokens) >= 2 and title_diff >= 0.65)
    concise_supported_title = bool(precise_title and len(body_tokens) < 3)

    repetition_ratio = _unit_repetition_ratio(ev.units)
    batch_language = bool(_BATCH_LANGUAGE.search(message))
    batch_or_repeated = bool(
        'systematic_task_aggregation' not in disabled and len(ev.units) >= 3
        and (repetition_ratio >= 0.60 or (batch_language and repetition_ratio >= 0.30))
    )
    derived_batch_change = bool(
        'mechanical_or_derived_change' not in disabled and len(ev.paths) >= 8
        and batch_language
        and derived_context["derived_or_supporting_file_ratio"] >= 0.60
    )
    high_derived_or_supporting_change = bool(
        'mechanical_or_derived_change' not in disabled and len(ev.paths) >= 8
        and derived_context["derived_or_supporting_file_ratio"] >= 0.80
        and title_diff >= 0.75
    )
    claimed_categories = {item["category"] for item in category_checks}
    supporting_categories = sorted(
        (categories & {"test", "docs", "config", "dependency"}) - claimed_categories
        if "source" in categories
        else set()
    )

    hard_problem = bool(
        generic
        or any(item["status"] == "reversed" for item in directional_checks)
        or any(
            item["status"] == "reversed" and item["hard_verifiable"]
            for item in value_checks
        )
        or any(item["status"] in {"reversed", "contradicted"} for item in version_checks)
        or any(item["status"] == "contradicted" for item in location_checks)
        or any(item["status"] == "reversed" for item in data_source_checks)
        or any(item["status"] == "reversed" for item in naming_checks)
        or any(item["status"] == "reversed" for item in implementation_checks)
        or any(item["status"] == "contradicted" for item in dependency_section_checks)
        or any(
            item["source"] == "title" and item["status"] == "contradicted"
            for item in file_checks
        )
        or docs_only_conflict
        or incomplete_test_only
        or operation_conflict["conflict"]
    )
    coverage_problem = bool(
        any(item["status"] == "contradicted" for item in category_checks)
        or any(
            item["source"] == "body" and item["status"] == "contradicted"
            for item in file_checks
        )
    )

    current_coverage = float(base_result.get("change_coverage_score", 0.0))
    recovery = current_coverage
    recovery_reasons: list[str] = []
    if not hard_problem and not coverage_problem and precise_title:
        if concise_supported_title and (len(ev.units) <= 2 or unit_coverage >= 0.45):
            recovery = max(recovery, min(0.72, 0.55 * unit_coverage + 0.45 * title_diff))
            recovery_reasons.append("precise_concise_title_supported_by_diff")
        if batch_or_repeated:
            recovery = max(recovery, min(0.72, 0.30 * unit_coverage + 0.70 * title_diff))
            recovery_reasons.append("batch_or_repeated_change_not_itemized")
    if not hard_problem and not coverage_problem and derived_batch_change and title_diff >= 0.45:
        recovery = max(recovery, min(0.68, 0.48 + 0.20 * title_diff))
        recovery_reasons.append("derived_or_supporting_batch_change_not_itemized")
    if not hard_problem and not coverage_problem and high_derived_or_supporting_change:
        recovery = max(recovery, 0.68)
        recovery_reasons.append("high_derived_or_supporting_ratio_not_itemized")

    semantic_recovery_reasons: list[str] = []
    semantic_recovery = {
        "claim_fulfillment_min": 0.0,
        "tri_source_coherence_min": 0.0,
    }
    if not hard_problem and any(item["status"] == "supported" for item in duration_checks):
        semantic_recovery = {
            "claim_fulfillment_min": 0.30,
            "tri_source_coherence_min": 0.30,
        }
        semantic_recovery_reasons.append("equivalent_duration_value_supported")
    if not hard_problem and doc_text_supported:
        semantic_recovery["claim_fulfillment_min"] = max(
            semantic_recovery["claim_fulfillment_min"], 0.30
        )
        semantic_recovery["tri_source_coherence_min"] = max(
            semantic_recovery["tri_source_coherence_min"], 0.30
        )
        semantic_recovery_reasons.append("small_documentation_text_edit_supported")

    limitations: list[str] = []
    if not diff.strip():
        limitations.append("empty_diff_cannot_verify_runtime_claims")
        if str(record.get("files_changed") or "").strip():
            limitations.append("changed_paths_present_but_diff_missing")
    if _BINARY_OR_UNREVIEWABLE.search(diff):
        limitations.append("binary_or_unreviewable_diff_content")
    fact_checks = [
        *directional_checks,
        *value_checks,
        *version_checks,
        *location_checks,
        *data_source_checks,
        *naming_checks,
        *implementation_checks,
        *dependency_section_checks,
    ]
    if any(item["status"] == "unknown" for item in fact_checks):
        limitations.append("explicit_claim_not_statically_locatable")
    if any(item["status"] == "incomplete" for item in implementation_checks):
        limitations.append("explicit_implementation_transition_incomplete")
    limitations.extend(
        [
            "test_execution_not_observed",
            "runtime_reachability_not_proven",
            "external_issue_resolution_not_proven",
        ]
    )

    semantic_review_candidates = _semantic_review_candidates(
        ev=ev,
        body_tokens=body_tokens,
        concise_supported_title=concise_supported_title,
        batch_or_repeated=batch_or_repeated,
        derived_batch_change=derived_batch_change,
        high_derived_or_supporting_change=high_derived_or_supporting_change,
        scope_cluster_audit=scope_cluster_audit,
        secondary_change_gate=secondary_change_gate,
        conditional_scope_audit=conditional_scope_audit,
        language_audit=language_audit,
        semantic_claim_audit=semantic_claim_audit,
        reachability_audit=reachability_audit,
        fact_checks=fact_checks,
        limitations=limitations,
    )
    automatic_classification_gate = _automatic_classification_gate(
        hard_problem=hard_problem,
        coverage_problem=coverage_problem,
        title_diff=title_diff,
        unit_coverage=unit_coverage,
        concise_supported_title=concise_supported_title,
        batch_or_repeated=batch_or_repeated,
        derived_batch_change=derived_batch_change,
        high_derived_or_supporting_change=high_derived_or_supporting_change,
        secondary_change_gate=secondary_change_gate,
        conditional_scope_audit=conditional_scope_audit,
        reachability_audit=reachability_audit,
        fact_checks=fact_checks,
    )
    nine_indicator_code_checks = _nine_indicator_code_checks(
        ev=ev,
        diff=diff,
        title_tokens=set(title_tokens),
        title_actions=title_actions,
        body_tokens=set(body_tokens),
        title_diff=title_diff,
        concise_supported_title=concise_supported_title,
        repetition_ratio=repetition_ratio,
        batch_language=batch_language,
        batch_or_repeated=batch_or_repeated,
        derived_context=derived_context,
        scope_cluster_audit=scope_cluster_audit,
        secondary_change_gate=secondary_change_gate,
        language_audit=language_audit,
        fact_checks=fact_checks,
        semantic_claim_audit=semantic_claim_audit,
        reachability_audit=reachability_audit,
        conditional_scope_audit=conditional_scope_audit,
    )
    if disabled:
        for indicator in disabled:
            nine_indicator_code_checks['indicators'].pop(indicator, None)
        nine_indicator_code_checks['unresolved_semantic_tasks'] = [
            task for task in nine_indicator_code_checks['unresolved_semantic_tasks']
            if task['indicator'] not in disabled
        ]

    return {
        "generic_or_placeholder_message": generic,
        "explicit_file_claims": file_checks,
        "explicit_category_claims": category_checks,
        "directional_target_claims": directional_checks,
        "explicit_value_claims": value_checks,
        "duration_equivalence_claims": duration_checks,
        "explicit_version_claims": version_checks,
        "explicit_location_claims": location_checks,
        "explicit_data_source_claims": data_source_checks,
        "explicit_naming_claims": naming_checks,
        "explicit_implementation_transitions": implementation_checks,
        "explicit_dependency_sections": dependency_section_checks,
        "concise_supported_title": concise_supported_title,
        "batch_language": batch_language,
        "repeated_unit_pair_ratio": round(repetition_ratio, 6),
        "batch_or_repeated_change": batch_or_repeated,
        "derived_or_supporting_batch_change": derived_batch_change,
        "high_derived_or_supporting_change": high_derived_or_supporting_change,
        "derived_change_context": derived_context,
        "supporting_change_categories": supporting_categories,
        "exclusive_docs_only_conflict": docs_only_conflict,
        "incomplete_test_only_claim": incomplete_test_only,
        "wip_unchecked_core_task": wip_unchecked,
        "title_body_operation_conflict": operation_conflict,
        "scope_cluster_audit": scope_cluster_audit,
        "unmentioned_secondary_change_gate": secondary_change_gate,
        "conditional_scope_audit": conditional_scope_audit,
        "language_audit": language_audit,
        "specific_semantic_claim_audit": semantic_claim_audit,
        "implementation_reachability_audit": reachability_audit,
        "semantic_review_candidates": semantic_review_candidates,
        "nine_indicator_code_checks": nine_indicator_code_checks,
        "automatic_classification_gate": automatic_classification_gate,
        "small_documentation_text_edit_supported": doc_text_supported,
        "logical_qualifiers_for_audit": sorted(
            {match.group(0).lower() for match in _LOGICAL_QUALIFIER.finditer(message)}
        ),
        "coverage_problem": coverage_problem,
        "coverage_recovery_score": round(recovery, 6),
        "coverage_recovery_reasons": recovery_reasons,
        "semantic_recovery_floors": semantic_recovery,
        "semantic_recovery_reasons": semantic_recovery_reasons,
        "evidence_limitations": list(dict.fromkeys(limitations)),
    }


__all__ = ["analyze_static_subindicators"]
