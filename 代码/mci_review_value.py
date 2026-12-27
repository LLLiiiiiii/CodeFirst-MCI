"""Local review value, not error prediction or a fixed request quota.

Require a concrete unresolved relation tied to actual changed lines. A topic
match, low score, short title, file count or whole-PR uncertainty is not enough.
"""
from __future__ import annotations

import re

from mci_diff_evidence import contains, diff_blocks
from mci_omission_policy import changed_paths
from mci_review_admission import _objects, _GENERIC
from mci_review_noise import concern_is_actionable, real_completion_marker, direct_shape_supported
from mci_local_relation_audit import local_relation_concerns
from mci_structural_relations import structural_relation_concerns


_CONCRETE_RELATION_KEYS = {
    'source_changes', 'logging_case_gaps', 'install_additions', 'conflicting_values',
    'mechanism_gaps', 'version_transitions', 'type_conflicts', 'key_transitions',
    'stored_options', 'test_structure_candidates', 'source_definition_blocks',
    'assignment_edits', 'runtime_transitions',
    'normalization_changes',
    'command_transitions', 'deferred_verification', 'literal_source_transitions',
    'executable_additions', 'execution_gaps',
    'random_key_generators', 'identical_branches', 'path_literal_transitions',
    'editor_setting_transitions', 'literal_layout_transitions', 'tool_registrations',
}


def _source_ids(value):
    found = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {'block_ids', 'source_definition_blocks'} and isinstance(item, list):
                found.update(str(v) for v in item)
            else:
                found.update(_source_ids(item))
    elif isinstance(value, list):
        for item in value:
            found.update(_source_ids(item))
    return found


def _lines(block, sign=None):
    return [s[1:].strip() for s in block['text'].splitlines()
            if s.startswith((sign,) if sign else ('+', '-')) and not s.startswith(('+++', '---'))]


def local_review_options(record, tasks, concerns, source_blocks=None):
    """Localize review questions using only input/code evidence, never gold.

    Source bindings are preserved, not inferred from the model or file order.
    There is no character limit and no record-count-dependent threshold.
    """
    if not record or not str(record.get('diff') or '').strip():
        return []
    blocks = source_blocks if source_blocks is not None else diff_blocks(
        str(record['diff']), changed_paths(str(record.get('files_changed') or '')))
    by_id = {b['id']: b for b in blocks}
    message = str(record.get('title') or '') + '\n' + str(record.get('description') or '')
    claims = [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', message) if s.strip()]
    options = []

    def offer(task, reason, priority, ids, relation):
        ids = sorted(set(ids) & by_id.keys())
        if not ids or not str(task.get('question') or '').strip():
            return
        options.append({'reason': reason, 'priority': priority, 'block_ids': ids,
                        'task': {**task, 'local_review_value': {
                            'unresolved_relation': relation, 'block_ids': ids,
                            'code_cannot_resolve_relation': True}}})

    # These existing detectors specify a property or an operation, not just
    # counts/categories. Revalidate all code-owned source IDs before admission.
    for concern in (list(concerns) + local_relation_concerns(record, blocks)
                    + structural_relation_concerns(record, blocks)):
        evidence = concern.get('evidence') or {}
        ids = _source_ids(evidence)
        concrete = (any(evidence.get(key) for key in _CONCRETE_RELATION_KEYS)
                    or bool(evidence.get('old_target') and evidence.get('new_target'))
                    or bool(evidence.get('dependency') and evidence.get('sections')))
        if not concrete or not ids or not ids <= by_id.keys() or not concern_is_actionable(concern, by_id, message):
            continue
        offer({'indicator': concern['indicator'], 'question': concern['question'],
               'code_conclusion': 'Concrete local pattern; semantic equivalence, effect or independence unresolved, NOT a proven conflict.',
               'evidence': evidence,
               **({'evidence_scope': 'trigger_blocks'} if concern.get('reverse_audit') or concern.get('evidence_scope') == 'trigger_blocks' else {})},
              concern['code'], concern.get('priority', 80), ids, concern['question'])

    for task in tasks:
        evidence = task.get('evidence') or {}
        indicator = task.get('indicator')
        if indicator == 'function_completeness_and_effect':
            matches = []
            for detail in evidence.get('incomplete_marker_details') or []:
                if not real_completion_marker(str(detail.get('line') or '')):
                    continue
                for block in blocks:
                    if detail.get('path') and block['path'] != detail['path']:
                        continue
                    if detail.get('line') and any(contains(line, detail['line']) for line in _lines(block, '+')):
                        matches.append((block, detail['line']))
            for option in evidence.get('unused_declared_options') or []:
                name = str(option.get('option') or '')
                if not name or not (_objects(name) & _objects(message)):
                    continue
                for block in blocks:
                    for line in _lines(block, '+'):
                        if name in line and re.search(r'add_argument|add_option|option\s*\(', line):
                            matches.append((block, line))
            if matches:
                block, line = matches[0]
                local = {**task, 'question': f"Does this specific newly added marker/option prevent the claimed feature from taking effect: {line[:180]!r}? Check its enclosing execution path, not unrelated TODOs or the file category.",
                         'evidence': {'block_ids': [block['id']], 'path': block['path'], 'line': line[:240]}}
                offer(local, 'implementation_reachability_or_completion_gap', 60,
                      [block['id']], 'Effect of the located marker/declared option on the claimed execution path')

        elif indicator == 'conditional_and_logical_scope' and evidence.get('message_qualifiers'):
            for block in blocks:
                condition = next((s for s in _lines(block, '-')
                                  if re.search(r'\b(?:if|unless|except|case)\b', s)
                                  and _objects(s) & _objects(message)), None)
                if condition:
                    local = {**task, 'question': f"Does changing the located condition {condition[:180]!r} preserve the description's stated restriction? Compare this branch and its enclosing guards; removal alone does not prove a conflict.",
                             'evidence': {'block_ids': [block['id']], 'removed_condition': condition[:240],
                                          'message_qualifiers': evidence['message_qualifiers']}}
                    offer(local, 'conditional_scope_broadening', 90, [block['id']], 'Scope of the located changed condition')
                    break

        elif indicator == 'specific_fact_consistency':
            # A dimension such as "implementation" plus a shared topic does
            # not locate a relation. Require an explicit subject AND property.
            if not (evidence.get('semantic_claim_dimensions') or evidence.get('unresolved_fact_count')):
                continue
            relation = re.compile(r'\b(?:as\s+(?:an?\s+)?(?:array|list|dict|tuple|string|boolean|object)|typed\s+as|of\s+type|before|after|prepend\w*|append\w*|returns?\s+(?:an?\s+)?(?:array|list|dict|tuple|string|boolean|object))\b', re.I)
            for claim in claims:
                relation_match = relation.search(claim)
                if not relation_match:
                    continue
                # A historical problem/example is not a promise about the new
                # implementation. "before" in prose is not two pinned operands.
                if re.search(r'\b(?:were|was|would|previously|formerly|used to)\b|^\W*Before\b', claim, re.I):
                    continue
                names = {name.casefold() for value in re.findall(r'`([^`]+)`', claim[:relation_match.start()])
                         for name in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', value)
                         if len(name) >= 3 and name.casefold() not in _GENERIC}
                if not names:
                    continue
                if relation_match.group().lower() in {'before', 'after'}:
                    other_names = {name.casefold() for value in re.findall(r'`([^`]+)`', claim[relation_match.end():])
                                   for name in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', value)
                                   if len(name) >= 3 and name.casefold() not in _GENERIC}
                    if not other_names or names & other_names:
                        continue
                else:
                    other_names = set()
                if direct_shape_supported(claim, [s for b in blocks for s in _lines(b, '+')]):
                    continue
                found = None
                for block in blocks:
                    if other_names and not other_names & {v.casefold() for v in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', block['text'])}:
                        continue
                    for line in _lines(block):
                        if line.startswith(('#', '//', '/*', '*', '<!--')):
                            continue
                        exact = {v.casefold() for v in re.findall(r'[A-Za-z_][A-Za-z0-9_]*', line)}
                        if names & exact and re.search(r'[=:()]', line):
                            found = (block, line)
                            break
                    if found:
                        break
                if found:
                    block, line = found
                    local = {**task,
                             'question': f"For the explicit claim {claim[:400]!r}, does the located declaration/call implement the stated property or mechanism? Resolve this relation only; shared subject names are not proof of correctness or conflict.",
                             'code_conclusion': 'Named subject and property located; relation unresolved, NOT a proven conflict.',
                             'evidence': {'claim_quote': claim[:400], 'block_ids': [block['id']],
                                          'path': block['path'], 'binding': block['binding'],
                                          'changed_line_anchor': line[:240]}}
                    offer(local, 'localized_named_fact_relation', 70, [block['id']], 'Stated property of an explicitly named subject')
                    break
    return options
