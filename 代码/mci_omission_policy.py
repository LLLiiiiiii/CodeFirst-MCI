"""Label-free omission boundaries. File roles are clues, not semantic verdicts."""

from __future__ import annotations

from mci_method_config import DISABLED_STATIC_INDICATORS

import re
from collections import Counter
from typing import Any

from mci_diff_evidence import diff_blocks
from mci_counterevidence import analyze_counterevidence
from mci_alignment_audit import analyze_alignment_audit

POLICY_VERSION = "v18-aligned-reverse-audit-v1"


def changed_paths(value: str) -> list[str]:
    return list(dict.fromkeys(p.strip(" `\t").replace("\\", "/")
                             for p in re.split(r"[|\r\n,]+", value or "")
                             if p.strip(" `\t") and p.strip() != "---"))


def file_role(path: str) -> str:
    path = path.lower().replace("\\", "/")
    name = path.rsplit("/", 1)[-1]
    if re.search(r"(?:^|/)(?:tests?|specs?|__tests__)(?:/|$)", path) or re.search(r"(?:^test_|[._]test\.|[._]spec\.)", name):
        return "test"
    if re.search(r"(?:generated|__snapshots__|fixtures?|golden)(?:/|[._])", path) or name.endswith((".snap", ".golden", ".min.js", ".pyc")):
        return "derived"
    if name.endswith(".lock") or name in {"package-lock.json", "go.sum"}:
        return "lock"
    if name.endswith((".md", ".rst", ".txt")):
        return "documentation"
    if name.endswith((".yaml", ".yml", ".toml", ".ini", ".json")):
        return "configuration"
    return "source" if path else "unknown"


_HOOK = re.compile(r"\b(?:beforeEach|beforeAll|afterEach|afterAll|setUp|tearDown|setup_method|teardown_method)\s*\(")
_ASSERT = re.compile(r"\b(?:assert\w*|expect|should)\s*\(")
_DEFINITION = re.compile(r"\b(?:def|func|function)\s+[A-Za-z_]\w*\s*\(")
_TEST_TITLE = re.compile(r"^(?:(?:test|tests)(?:\s*[:(]|\b)|(?:add|expand|extend|improve|update)\b.{0,50}\b(?:tests?|test coverage)\b)", re.I)
_REFACTOR = re.compile(r"\b(?:refactor\w*|restructur\w*|reorganiz\w*|shared state|fixture setup)\b|重构|重组", re.I)


def test_structure_change(blocks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Specific risk only: suite-hook removal plus changes to existing assertions.

    This is NOT proof of an independent task; normal fixture maintenance may
    exhibit the same pattern. Multiple revisions must never be cancelled here.
    """
    groups: dict[str, dict[str, Any]] = {}
    for b in blocks:
        # Hook syntax is usable even when an old export lost file bindings.
        # Keep that block's path unknown; never invent a file identity.
        if b['path'] and file_role(b['path']) != 'test':
            continue
        key = b['path'] if b['binding'] in {'explicit_header', 'single_file'} else b['id'].rsplit('-H', 1)[0]
        g = groups.setdefault(key, {'path': b['path'] if b['binding'] in {'explicit_header', 'single_file'} else '', 'removed_hooks': [],
                                         'removed_assertions': [], 'added_assertions': [], 'block_ids': []})
        for line in b['text'].splitlines():
            if line.startswith('-') and not line.startswith('---'):
                if _HOOK.search(line):
                    g['removed_hooks'].append(line[:180])
                if _ASSERT.search(line):
                    g['removed_assertions'].append(line[:180])
            if line.startswith('+') and not line.startswith('+++') and _ASSERT.search(line):
                g['added_assertions'].append(line[:180])
        g['block_ids'].append(b['id'])
    return [{k: v[:4] if isinstance(v, list) and k != 'block_ids' else v for k, v in g.items()}
            for g in groups.values()
            if g['removed_hooks'] and g['removed_assertions'] and g['added_assertions']]


def analyze_omission_policy(record: dict[str, Any], static: dict[str, Any], *,
                            source_blocks: list[dict[str, Any]] | None = None,
                            disabled_static_indicators=DISABLED_STATIC_INDICATORS) -> dict[str, Any]:
    paths = changed_paths(str(record.get('files_changed') or ''))
    diff = str(record.get('diff') or '')
    blocks = source_blocks if source_blocks is not None else diff_blocks(diff, paths)
    title, body = (str(record.get(k) or '') for k in ('title', 'description'))
    message = title + '\n' + body
    counterevidence = analyze_counterevidence(record, blocks, static)
    reverse_audit = analyze_alignment_audit(record, blocks)
    refactors = test_structure_change(blocks)
    concerns: list[dict[str, Any]] = list(counterevidence['unresolved_concerns']) + list(reverse_audit['unresolved_concerns'])
    if refactors and not _REFACTOR.search(message):
        concerns.append({'code': 'unmentioned_test_structure_change', 'indicator': 'unmentioned_additional_changes',
                         'question': 'Does the removed shared test setup and rewritten existing assertions constitute material unmentioned test restructuring, rather than merely tests for the stated feature?',
                         'evidence': {'test_structure_candidates': refactors[:3]}, 'priority': 88})
    production_defs = [b for b in blocks if file_role(b['path']) == 'source'
                       and b['binding'] in {'explicit_header', 'single_file'}
                       and any(line.startswith('+') and _DEFINITION.search(line) for line in b['text'].splitlines())]
    if _TEST_TITLE.search(title) and production_defs:
        concerns.append({'code': 'test_title_with_source_implementation', 'indicator': 'title_and_body_sufficiency',
                         'question': 'Does the test-focused title materially misrepresent newly implemented source functionality? Check the title separately; an accurate body does not erase an explicitly misleading title. A test helper or necessary wiring alone is not a mismatch.',
                         'evidence': {'title': title, 'source_definition_blocks': [b['id'] for b in production_defs[:4]],
                                      'example_paths': [b['path'] for b in production_defs[:4]]}, 'priority': 86})
    gate = static.get('unmentioned_secondary_change_gate') or {}
    confirmed = ([{'code': gate.get('reason'), 'decision': gate['decision']}]
                 if gate.get('decision') in {'partial', 'misaligned'} else [])
    confirmed.extend(counterevidence['confirmed_issues'])
    confirmed.extend(reverse_audit['confirmed_issues'])
    # Only an explicit exclusivity claim plus verified new source definitions
    # is a deterministic title-scope mismatch. Mere test emphasis is a risk.
    exclusive_tests = bool(re.search(r'\b(?:only\s+(?:change[sd]?\s+)?tests?|tests?\s+only|test-only|no\s+(?:source|production)\s+changes?)\b', title, re.I))
    removed_definitions = {line[1:].strip() for b in blocks for line in b['text'].splitlines()
                           if line.startswith('-') and _DEFINITION.search(line)}
    new_definitions = [line for b in production_defs for line in b['text'].splitlines()
                       if line.startswith('+') and _DEFINITION.search(line)
                       and line[1:].strip() not in removed_definitions
                       and not re.search(r'\b(?:test_|mock_|fixture_)\w*\s*\(', line)]
    if exclusive_tests and new_definitions:
        confirmed.append({'code': 'explicit_test_only_title_with_new_source_definition', 'decision': 'partial'})
    if disabled_static_indicators:
        concerns = [item for item in concerns if item['indicator'] not in disabled_static_indicators]
        confirmed_checks = {
            'explicit_literal_placement_contradiction': 'specific_fact_consistency',
            'claimed_dependency_only_in_recipe_maintainers': 'function_completeness_and_effect',
            'explicit_test_only_title_with_new_source_definition': 'title_and_body_sufficiency',
        }
        confirmed = [item for item in confirmed
                     if confirmed_checks.get(item['code']) not in disabled_static_indicators]
        reverse_audit = {**reverse_audit, 'unresolved_concerns': [
            item for item in reverse_audit['unresolved_concerns']
            if item['indicator'] not in disabled_static_indicators]}
        if 'mechanical_or_derived_change' in disabled_static_indicators:
            counterevidence = {**counterevidence, 'mechanical_replacement_proof': None}
    # No new hard label is inferred from file role, length or a pattern alone.
    return {'version': POLICY_VERSION,
            'code_counterevidence': counterevidence,
            'alignment_reverse_audit': reverse_audit,
            'decision': gate.get('decision') if gate.get('decision') in {'partial', 'misaligned'} else ('partial' if confirmed else 'none'),
            'confirmed_issues': confirmed,
            'unresolved_concerns': concerns,
            'recovery_blocked_by_concrete_concern': bool(concerns or confirmed),
            'five_module_checks': {
                'input_evidence': {'diff_present': bool(diff.strip()),
                                   'unknown_binding_blocks': sum(b['binding'] not in {'explicit_header', 'single_file'} for b in blocks),
                                   'language_audit': static.get('language_audit', {})},
                'change_grouping': {'file_roles': dict(Counter(file_role(p) for p in paths)),
                                    'block_count': len(blocks),
                                    'test_structure_candidates': refactors[:4]},
                'specific_facts': (static.get('nine_indicator_code_checks', {}).get('indicators', {})
                                   .get('specific_fact_consistency', {}).get('code_checks', {})),
                'description_coverage': {'title_checked_separately': True, 'body_present': bool(body.strip()),
                                         'empty_body_alone_is_not_an_issue': True,
                                         'test_focused_title': bool(_TEST_TITLE.search(title))},
                'omission_boundary': {'confirmed_issues': confirmed, 'candidate_codes': [c['code'] for c in concerns],
                                      'file_role_alone_never_proves_supporting': True}},
            'policy': {'acceptable': ['necessary_companion', 'mechanical_repetition', 'direct_generated_output', 'nonbehavioral_cleanup'],
                       'material': ['independent_secondary_task', 'substantial_restructuring', 'missing_important_condition', 'misleading_title_scope'],
                       'severe': ['core_claim_opposite_or_absent', 'dominant_independent_task_omitted']}}
