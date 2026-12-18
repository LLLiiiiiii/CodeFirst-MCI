"""Retarget an existing coverage request to a concrete stated/code relation.

No new PRs are admitted here; no pattern is itself a negative classification.
File identities are never guessed. Full evidence remains available.
"""
import re

from mci_omission_policy import file_role
from mci_structural_evidence import edits, syntax_role


def _source(block):
    if block['path'] and file_role(block['path']) in {'test', 'derived', 'lock', 'documentation', 'configuration'}:
        return False
    return syntax_role(block) not in {'documentation', 'artifact_listing', 'resolver_metadata'}


def _option(indicator, code, question, claim, blocks, details):
    ids = [b['id'] for b in blocks]
    return {'reason': code, 'priority': 95, 'block_ids': ids,
        'task': {'indicator': indicator, 'question': question,
            'code_conclusion': 'Concrete stated/code relation located; this is a question, NOT a proven mismatch.',
            'evidence': {'claim_quote': claim, 'block_ids': ids, **details},
            'evidence_scope': 'trigger_blocks'}}


def retarget_coverage_question(record, option, blocks):
    """Replace, never append, a weak configuration-key coverage question."""
    if option['task']['indicator'] != 'unmentioned_additional_changes' or option['reason'] != 'unmentioned_configuration_key_change':
        return option
    title = str(record.get('title') or '')
    body = str(record.get('description') or '')
    message = title + '\n' + body

    # A named newly added field vs an explicitly rejected OLD property update.
    # Locate the old property mutation, not incidental keys in test fixtures.
    for claim in body.splitlines():
        match = re.search(r'\b(?:added|add|introduce[ds]?)\s+(?:an?\s+)?`([A-Za-z_]\w*)`\s*(?:runtime\s+)?field\b', claim, re.I)
        if not match or not re.search(r'\b(?:instead|now)\b', claim, re.I):
            continue
        if re.search(r'\b(?:not|never|no longer)\b', claim[max(0, match.start() - 35):match.start()], re.I):
            continue
        new_name = match.group(1)
        previous = body[:body.find(claim)]
        old_names = re.findall(r'\b([A-Za-z_]\w*)\s+(?:property|field)\b', previous)
        for old_name in old_names:
            if old_name == new_name or not re.search(r'\b(?:overrid\w*|mutat\w*|replac\w*)\b.{0,100}' + re.escape(old_name), previous, re.I):
                continue
            setter = 'set' + old_name[0].upper() + old_name[1:]
            pattern = re.compile(r'(?:->|\.)' + re.escape(setter) + r'\s*\(|\.' + re.escape(old_name) + r'\s*=(?!=)')
            found = [b for b in blocks if _source(b) and any(pattern.search(s) and not s.lstrip().startswith(('//', '#', '*')) for s in edits(b)[1])]
            if found:
                return _option('specific_fact_consistency', 'claimed_new_field_vs_old_property_mutation',
                    f'The PR explicitly claims {claim!r} and rejects overriding {old_name}. The located changed operation mutates {old_name}. Does the supplied implementation preserve the advertised new-field mechanism or substitute the rejected mutation? Check every relevant supplied revision; do not infer final commit order or require a known filename for content comparison.',
                    claim, found, {'claimed_field': new_name, 'alternative_property': old_name})

    # A complete named processing implementation with a VISIBLE conditional
    # fallback. The fallback may be valid: the model must check its effect.
    if re.search(r'\b(?:complete|fully|comprehensive)\b', message, re.I) and not re.search(r'\b(?:fallback|minimal|limited|best-effort)\b', body, re.I):
        names = re.findall(r'`([^`\n]+)\.(?:ts|js|py)`', body)
        functions = set(re.findall(r'`([A-Za-z_]\w*)\(', body))
        for name in names:
            subject = name.replace('\\', '/').rsplit('/', 1)[-1]
            if not re.fullmatch(r'[A-Za-z_]\w*', subject):
                continue
            claim = next((s for s in body.splitlines() if re.search(r'\b(?:complete|fully|comprehensive)\b', s, re.I) and name in s), None)
            if not claim:
                continue
            if re.search(r'\b(?:not|never)\s+(?:an?\s+)?(?:complete|fully|comprehensive)\b', claim, re.I):
                continue
            for block in blocks:
                if not _source(block):
                    continue
                added = '\n'.join(edits(block)[1])
                if (functions and any(re.search(r'(?m)^\s*(?:export\s+)?(?:async\s+)?function\s+' + re.escape(fn) + r'\s*\(', added) for fn in functions)
                        and re.search(r'\bif\s*\([^)]*\b' + re.escape(subject) + r'\b[^)]*\)', added)
                        and re.search(r'\.\s*(?:parse|process|transform|run)\s*\(', added)
                        and re.search(r'\belse\s*\{[\s\S]*?\breturn\s+(?:\{|[A-Za-z_]\w*)', added)):
                    return _option('function_completeness_and_effect', 'complete_named_processor_has_visible_fallback',
                        f'The PR claims {claim!r}. The named processing functions visibly choose between the advertised processor and a fallback branch. Does the fallback preserve the claimed parsing/processing semantics and scope, or leave a concrete local gap? A fallback is NOT automatically incomplete; cite its actual return/processing operations, not a dependency entry.',
                        claim, [block], {'claimed_processor': subject, 'named_functions': sorted(functions)})

    # Configuration-only wording must not hide an actual source API rename.
    # No direct verdict: renaming can itself be a necessary migration step.
    if re.search(r'\b(?:configuration|config|build|packaging)\b', title, re.I) and not re.search(r'\b(?:renam\w*|refactor\w*|interfaces?|methods?|API)\b', body, re.I):
        signature = re.compile(r'^\s*(?:(?:async|public|static|export|function)\s+)*([A-Za-z_]\w*)\s*(\([^\n]*\)\s*(?::[^\n{]+)?\s*\{)\s*$')
        renamed = []
        for block in blocks:
            if not _source(block):
                continue
            old, new = edits(block)
            if len(old) != 1 or len(new) != 1:
                continue
            before, after = signature.fullmatch(old[0]), signature.fullmatch(new[0])
            if before and after and before.group(1) != after.group(1) and before.group(2) == after.group(2):
                if {before.group(1), after.group(1)} & {'if', 'while', 'for', 'switch', 'catch', 'constructor'}:
                    continue
                if any(name in message for name in (before.group(1), after.group(1))):
                    continue
                renamed.append((block, before.group(1), after.group(1)))
        if renamed:
            return _option('unmentioned_additional_changes', 'configuration_scope_with_source_api_rename',
                'The PR describes build/package configuration, but the located source edit renames an existing method without changing its parameter signature. Is that rename a required companion of the stated configuration task, or a material unmentioned interface/refactoring change? Evaluate the actual callers/exports and consequences; shared project identity alone is not proof either way.',
                title, [v[0] for v in renamed], {'method_renames': [{'old': v[1], 'new': v[2], 'block_ids': [v[0]['id']]} for v in renamed]})
    return option
