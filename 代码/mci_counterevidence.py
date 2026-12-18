"""Cheap counterevidence checks; exact proofs and semantic risks stay separate.

No PR IDs, labels, repository-specific names or fitted thresholds are used.
Aggregated revisions are never cancelled or treated as an ordered final state.
"""
from __future__ import annotations

import ast
import re
from typing import Any


def _edits(block):
    removed, added = [], []
    for line in block['text'].splitlines():
        if line.startswith('-') and not line.startswith('---'):
            removed.append(line[1:])
        elif line.startswith('+') and not line.startswith('+++'):
            added.append(line[1:])
    return removed, added


def _replacement(message):
    identifier = r'`?([A-Za-z_$][A-Za-z0-9_$]*)`?'
    patterns = [
        (rf'\b(?:replace|replacing|rename|renaming)\s+{identifier}\s+(?:with|to)\s+{identifier}', False),
        (rf'\buse\s+{identifier}\s+instead\s+of\s+{identifier}', True),
    ]
    for pattern, reverse in patterns:
        match = re.search(pattern, message, re.I)
        if match:
            left, right = match.groups()
            return (right, left) if reverse else (left, right)
    return None


def _mechanical_replacement(message, blocks):
    pair = _replacement(message)
    if not pair or pair[0] == pair[1] or not blocks:
        return None
    old, new = pair
    # A proof about the edits cannot certify additional natural-language
    # promises. Keep compound/conditional descriptions out of direct recovery.
    remainder = re.sub(r'https?://\S+', '', message)
    for pattern in (
        r'\b(?:replace|replacing|rename|renaming)\s+`?[A-Za-z_$][\w$]*`?\s+(?:with|to)\s+`?[A-Za-z_$][\w$]*`?',
        r'\buse\s+`?[A-Za-z_$][\w$]*`?\s+instead\s+of\s+`?[A-Za-z_$][\w$]*`?',
    ):
        remainder = re.sub(pattern, '', remainder, flags=re.I)
    if re.search(r'\b(?:add\w*|remov\w*|delet\w*|fix\w*|implement\w*|support\w*|only|except|preserv\w*|keep|all|every|if|when|unless|before|after)\b', remainder, re.I):
        return None
    token = re.compile(r'(?<![\w$])' + re.escape(old) + r'(?![\w$])')
    replacements = 0
    for block in blocks:
        # This proves a text transformation in EVERY supplied changed hunk;
        # it does not assert filenames or require a guessed path binding.
        removed, added = _edits(block)
        # Preserve order as well as literal contents. A bag of lines would
        # wrongly exempt reordered calls or changed control-flow sequencing.
        before = [token.sub(new, s) for s in removed]
        after = list(added)
        if before != after:
            return None
        replacements += sum(len(token.findall(line)) for line in removed)
    return {'old': old, 'new': new, 'replacement_count': replacements,
            'all_changed_hunks_proven': True} if replacements else None


def _created_texts(blocks):
    """Only complete newly-created source patches, not arbitrary diff excerpts."""
    groups = {}
    for block in blocks:
        key = block['id'].rsplit('-H', 1)[0]
        groups.setdefault(key, []).append(block)
    for group in groups.values():
        if len(group) != 1:
            continue
        b = group[0]
        match = re.match(r'@@ -0,0 \+1(?:,(\d+))? @@', b['text'])
        if not match:
            continue
        removed, added = _edits(b)
        expected = int(match.group(1) or 1)
        if not removed and len(added) == expected:
            yield b, '\n'.join(added)


def analyze_counterevidence(record: dict[str, Any], blocks: list[dict[str, Any]], static: dict[str, Any]):
    message = f"{record.get('title') or ''}\n{record.get('description') or ''}"
    concerns = []
    confirmed = []
    mechanical = _mechanical_replacement(message, blocks)

    def risk(code, indicator, question, evidence, priority):
        concerns.append({'code': code, 'indicator': indicator, 'question': question,
                         'evidence': evidence, 'priority': priority})

    # Exact paired changes to concrete facts are more informative than general
    # words such as 'support'. Multiple revisions still require semantic review.
    versions = []
    version = re.compile(r'\b(?:net\d+\.\d+|v?\d+\.\d+(?:\.\d+)?)\b', re.I)
    for b in blocks:
        removed, added = _edits(b)
        old = {v for line in removed for v in version.findall(line)}
        new = {v for line in added for v in version.findall(line)}
        claimed_removed = [v for v in old - new if re.search(r'(?<!\w)' + re.escape(v) + r'(?!\w)', message, re.I)]
        if claimed_removed and new - old:
            versions.append({'block_ids': [b['id']], 'claimed_removed_versions': sorted(claimed_removed),
                             'added_versions': sorted(new - old), 'path': b['path'],
                             'line': next((line for line in added if version.search(line)), '')[:200]})
    if versions:
        risk('claimed_version_changed_in_diff', 'specific_fact_consistency',
             'Is the explicitly described version still accurate given these changed version literals? The export may contain multiple revisions; do not assume their final ordering.',
             {'version_transitions': versions[:3]}, 87)

    type_conflicts = []
    for claim_line in message.splitlines():
        claimed_type = re.search(r'\b(?:using|typed as|of type)\s+`([A-Z][\w.]*)`', claim_line)
        if not claimed_type:
            continue
        expected = claimed_type.group(1)
        for field in re.findall(r'`([a-z_][\w]*)`', claim_line[:claimed_type.start()]):
            declaration = re.compile(r'^\s*\+\s*(?:readonly\s+)?' + re.escape(field) + r'\??\s*:\s*([A-Z][\w.]*)')
            for b in blocks:
                for line in b['text'].splitlines():
                    match = declaration.match(line)
                    if match and expected not in line and not match.group(1).startswith(expected + '.'):
                        type_conflicts.append({'field': field, 'expected_type': expected,
                                               'observed_type': match.group(1), 'line': line[:180],
                                               'block_ids': [b['id']], 'path': b['path']})
    if type_conflicts:
        risk('claimed_field_type_disagrees_with_added_declaration', 'specific_fact_consistency',
             'Does the explicitly described field type match the added declaration? Distinguish aliases, separate interfaces and aggregated revisions before judging a mismatch.',
             {'type_conflicts': type_conflicts[:3]}, 92)

    # Key removals/renames remain risks: a renamed key may be a necessary
    # companion, not an independent task. Avoid broad migration/refactor claims.
    broad = bool(re.search(r'\b(?:refactor\w*|migrat\w*|regenerat\w*|reorganiz\w*)\b', message, re.I))
    keys = []
    if not broad:
        key = re.compile(r'^\s*["\']([A-Za-z_]\w*)["\']\s*[:=]')
        field = re.compile(r'^\s*(?:-\s*)?id:\s*([A-Za-z_][\w-]*)\s*$')
        for b in blocks:
            removed, added = _edits(b)
            old = {m.group(1) for line in removed for m in [key.match(line) or field.match(line)] if m}
            new = {m.group(1) for line in added for m in [key.match(line) or field.match(line)] if m}
            unmentioned = [k for k in old - new if not re.search(r'(?<!\w)' + re.escape(k) + r'(?!\w)', message)]
            if unmentioned:
                keys.append({'block_ids': [b['id']], 'path': b['path'], 'removed_keys': sorted(unmentioned),
                             'added_keys': sorted(new - old), 'line': next((line for line in removed if key.match(line) or field.match(line)), '')[:200]})
        if keys:
            risk('unmentioned_configuration_key_change', 'unmentioned_additional_changes',
                 'Are these unmentioned removed/renamed configuration or form keys a material extra change, or necessary companions of the stated task? Do not decide by key count alone.',
                 {'key_transitions': keys[:3]}, 85)

    dependency_claim = re.compile(r'\b(?:add(?:ed|s)?|includ(?:e|ed|es))\s+`?([A-Za-z][\w.-]+)`?\s+as\s+(?:a\s+)?(?:runtime\s+)?dependenc', re.I)
    claimed_dependencies = {m.group(1) for m in dependency_claim.finditer(message)}
    stored_options = []
    for b, text in _created_texts(blocks):
        # A complete recipe can prove wrong placement without guessing a file
        # name. A partial recipe patch cannot prove absence from requirements.
        if claimed_dependencies and re.search(r'^requirements:\s*$', text, re.M) and re.search(r'^extra:\s*$', text, re.M):
            sections = []
            dep_locations = {d: [] for d in claimed_dependencies}
            for line in text.splitlines():
                if not line.strip() or line.lstrip().startswith(('#', '{%')):
                    continue
                indent = len(line) - len(line.lstrip(' '))
                while sections and sections[-1][0] >= indent:
                    sections.pop()
                heading = re.match(r'^\s*([A-Za-z_][\w-]*):\s*$', line)
                if heading:
                    sections.append((indent, heading.group(1)))
                for dep in claimed_dependencies:
                    if re.match(r'^\s*-\s*' + re.escape(dep) + r'(?:\s|[<>=!~]|$)', line):
                        dep_locations[dep].append([s[1] for s in sections])
            for dep, locations in dep_locations.items():
                if locations and all(s[:2] == ['extra', 'recipe-maintainers'] for s in locations):
                    evidence = {'dependency': dep, 'sections': locations, 'block_ids': [b['id']],
                                'line': next(line for line in text.splitlines() if re.match(r'^\s*-\s*' + re.escape(dep) + r'(?:\s|[<>=!~]|$)', line))}
                    # Other revisions/recipes mentioning this dependency could
                    # invalidate a global absence claim; keep those as risks.
                    other_mentions = any(other['id'] != b['id'] and dep in other['text']
                                         and re.search(r'(?m)^\+\s*(?:run|host|requirements):', other['text']) for other in blocks)
                    if not other_mentions:
                        confirmed.append({'code': 'claimed_dependency_only_in_recipe_maintainers',
                                          'decision': 'partial', 'evidence': evidence})
                    else:
                        risk('dependency_section_requires_review', 'function_completeness_and_effect',
                             'Is the claimed dependency actually installed by the recipe, rather than merely listed as a maintainer?', evidence, 92)
        if not re.search(r'\b(?:(?:multi[- ]?)?thread\w*|parallel\w*|concurren\w*)\b', message, re.I):
            continue
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError):
            continue
        stores = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)
                  and isinstance(node.value, ast.Name) and node.value.id == 'self'
                  and isinstance(node.ctx, ast.Store) and re.search(r'thread|worker|parallel', node.attr, re.I)}
        loads = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)
                 and isinstance(node.value, ast.Name) and node.value.id == 'self' and isinstance(node.ctx, ast.Load)}
        for attr in stores - loads:
            # Reflection/external consumers are possible: never force a label.
            stored_options.append({'attribute': attr, 'block_ids': [b['id']], 'path': b['path'],
                                   'line': next((line for line in text.splitlines() if f'self.{attr}' in line), '')[:200]})
    if stored_options:
        risk('parallel_option_stored_without_local_consumer', 'function_completeness_and_effect',
             'The complete new module stores a parallel/thread option but contains no self-attribute read. Does the claimed parallel behavior actually execute? Check for external/reflective consumers; absence in this module alone is not proof.',
             {'stored_options': stored_options[:3]}, 93)

    return {'mechanical_replacement_proof': mechanical, 'confirmed_issues': confirmed,
            'unresolved_concerns': concerns}
