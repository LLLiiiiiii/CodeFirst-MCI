"""Coverage-only recovery of explicitly enumerated supporting blocks.

This does not reopen every partial PR or ask the model to reclassify it. Code
must account for every supplied block and pass other existing checks first.
The verifier then resolves only whether the enumerated companions belong to
the stated task, with exact evidence required for every suspect block.
"""
import re
from difflib import SequenceMatcher

from mci_omission_policy import file_role, test_structure_change
from mci_review_admission import _objects
from mci_diff_evidence import changed_text
from mci_structural_evidence import syntax_role, symbols, edits


def _anchors(text):
    # Preserve non-Latin identifiers instead of treating a Russian/Chinese
    # title as empty. This locates text only; it does not translate or prove it.
    return _objects(text) | {t.casefold() for t in re.findall(r'[^\W\d]\w*', text)
                             if len(t) >= 3 and any(ord(c) > 127 for c in t)}


def _module_reference(item, blocks):
    """An actual import/require use can disambiguate a module from a file claim."""
    if item.get('status') != 'unknown':
        return False
    target = str(item.get('claimed_path') or '')
    if not target or '/' not in target:
        return False
    for b in blocks:
        for line in changed_text(b['text']).splitlines():
            if not re.search(r'\b(?:import|from|require)\b', line):
                continue
            for literal in re.findall(r'[\"\']([^\"\']+)[\"\']', line):
                qualified_module = bool(re.match(r'(?:[\w.-]+\.[A-Za-z]{2,}/|@[^/]+/)', literal))
                if qualified_module and (literal == target or re.search('/' + re.escape(target) + r'(?:/v\d+)?$', literal)):
                    return True
    return False


def _existing_test_rewrite_ids(blocks):
    """Locate old fixture/assertion rewrites; NOT proof of an independent task.

    Group only by actual patch ID, never guessed filenames or shared words.
    In particular don't let a new regression test explain away old test edits.
    """
    groups = {}
    for block in blocks:
        groups.setdefault(block['id'].rsplit('-H', 1)[0], []).append(block)
    found = set()
    for group in groups.values():
        text = '\n'.join(b['text'] for b in group)
        test_context = bool(re.search(r'\b(?:test|describe)\s*\.\s*(?:describe|beforeEach|beforeAll)\s*\(|\b(?:describe|it|test)\s*\(', text))
        old = '\n'.join(s for b in group for s in edits(b)[0])
        new = '\n'.join(s for b in group for s in edits(b)[1])
        fixture_removed = bool(re.search(r'\b\w*(?:Factory|factory)\s*\.\s*create\s*\(|\b(?:beforeEach|beforeAll|setUp)\s*\(', old))
        assertions_replaced = bool(re.search(r'\b(?:expect|assert\w*)\s*\(', old) and re.search(r'\b(?:expect|assert\w*)\s*\(', new))
        if test_context and fixture_removed and assertions_replaced:
            found.update(b['id'] for b in group)
    for candidate in test_structure_change(blocks):
        found.update(candidate['block_ids'])
    return found


def recovery_option(record, result, options, thresholds, blocks, *, audit=None):
    def reject(reason, **details):
        if audit is not None:
            audit.update(reason=reason, **details)
        return None

    if not thresholds or not blocks:
        return reject('missing_thresholds_or_source_blocks')
    static = result.get('evidence', {}).get('v3_0_3_rule_checks', {}).get('static_subindicators', {})
    if not (result.get('claim_fulfillment_score', -1) >= thresholds.get('claim_pass_min', float('-inf'))
            and result.get('tri_source_coherence_score', -1) >= thresholds['coherence_pass_min']
            and result.get('change_coverage_score', 1) < thresholds['coverage_pass_min']):
        return reject('not_coverage_only_failure')
    if result.get('core_conflict') or result.get('omission_policy', {}).get('confirmed_issues'):
        return reject('confirmed_core_or_omission_conflict')
    operation = static.get('title_body_operation_conflict')
    if (operation.get('conflict') if isinstance(operation, dict) else operation) or any(
            static.get(key) for key in ('incomplete_test_only_claim', 'wip_unchecked_core_task', 'exclusive_docs_only_conflict')):
        return reject('explicit_scope_or_completion_conflict')
    if any(o['task']['indicator'] in {'specific_fact_consistency', 'conditional_and_logical_scope',
                                     'function_completeness_and_effect', 'title_and_body_sufficiency'} for o in options):
        return reject('unresolved_noncoverage_relation')
    for key in ('directional_target_claims', 'explicit_value_claims', 'explicit_version_claims',
                'explicit_location_claims', 'explicit_data_source_claims', 'explicit_naming_claims',
                'explicit_implementation_transitions', 'explicit_dependency_sections'):
        if any(item.get('status') in {'unknown', 'incomplete', 'reversed', 'contradicted'}
               and not (key == 'explicit_location_claims' and _module_reference(item, blocks))
               for item in static.get(key, [])):
            return reject('unresolved_explicit_fact', fact_dimension=key)
    if any('binary' in reason or 'unreviewable' in reason for reason in static.get('evidence_limitations', [])):
        return reject('binary_or_unreviewable_evidence')
    message = re.sub(r'https?://\S+', '', str(record.get('title') or '') + '\n' + str(record.get('description') or ''))
    title = str(record.get('title') or '')
    names = _anchors(title)
    for value in re.findall(r'`([^`]+)`', message):
        names.update(_anchors(value))
    # Basic singularization is only an anchor locator, never a semantic proof.
    stem = lambda value: value[:-1] if value.endswith('s') else value
    names = {stem(n) for n in names}
    if not names:
        return reject('no_claim_object_anchor')
    main, flagged, unaccounted = [], [], []
    by_id = {b['id']: b for b in blocks}
    for b in blocks:
        changed = changed_text(b['text'])
        if not changed.strip():
            return reject('empty_source_block', block_ids=[b['id']])
        role = file_role(b['path'])
        content_role = syntax_role(b)
        import_only = all(not s.strip() or re.match(r'\s*(?:from\s+\S+\s+import\b|import\b|export\b|#include\b|[{};,])', s)
                          for s in changed.splitlines())
        cache = bool(re.search(r'input_tokens|output_tokens|prompt_tokens', changed)
                     and re.search(r'[a-f0-9]{24,}', changed))
        if role in {'test', 'derived', 'lock', 'configuration', 'documentation'} or import_only or cache or content_role:
            flagged.append({'id': b['id'], 'path': b['path'], 'binding': b['binding'],
                            'kind': 'imports' if import_only else 'cache' if cache else content_role or role})
        elif names & {stem(t) for t in _anchors(changed)}:
            main.append(b['id'])
        else:
            unaccounted.append(b)
    # A narrowly described typo can be located without the title naming the
    # README. Require a one-word, one-character edit in an actual bound doc.
    # All other doc blocks remain questions, never automatically explained.
    if not main and re.search(r'\btypos?\b', title, re.I):
        for candidate in flagged:
            if not candidate['path'] or file_role(candidate['path']) != 'documentation':
                continue
            old, new = edits(by_id[candidate['id']])
            if len(old) != 1 or len(new) != 1:
                continue
            old_words, new_words = old[0].split(), new[0].split()
            if len(old_words) != len(new_words):
                continue
            differences = [(a, b) for a, b in zip(old_words, new_words) if a != b]
            if len(differences) == 1:
                a, b = differences[0]
                changes = [op for op in SequenceMatcher(None, a, b).get_opcodes() if op[0] != 'equal']
                if len(changes) == 1 and max(changes[0][2] - changes[0][1], changes[0][4] - changes[0][3]) == 1:
                    main.append(candidate['id'])
                    flagged.remove(candidate)
                    break
    # A docs/test/example task may have no production-code main block. Require
    # a named artifact/topic in a bound path; don't just pick the first file.
    if not main and flagged:
        primary = next((f for f in flagged if f['path']
                        and names & {stem(t) for t in _anchors(f['path'])}
                        and ((f['kind'] == 'documentation' and re.search(r'\b(?:docs?|documentation|readme|typo)\b', message, re.I))
                             or (f['kind'] == 'test' and re.search(r'\b(?:tests?|examples?|golden)\b', title, re.I)))), None)
        if primary:
            main.append(primary['id'])
            flagged.remove(primary)
    if not main and flagged and re.search(r'\btrigger\b.{0,30}\bCI\b', title, re.I):
        primary = next((f for f in flagged if f['kind'] == 'test_annotation'), None)
        if primary and all(f['kind'] in {'test_annotation', 'artifact_listing'} for f in flagged) and not unaccounted:
            main.append(primary['id'])
            flagged.remove(primary)
    # Source siblings can also be unresolved companions. Account for them by
    # exact patch/file identity or a definition-reference edge, NEVER by generic
    # shared words. Their semantic independence still requires model evidence.
    main_blocks = [by_id[bid] for bid in main]
    main_patches = {b['id'].rsplit('-H', 1)[0] for b in main_blocks}
    main_paths = {b['path'] for b in main_blocks if b['path']}
    symbol_sets = {b['id']: symbols(b) for b in blocks}
    main_definitions = set().union(*(symbol_sets[b['id']][0] for b in main_blocks))
    main_refs = set().union(*(symbol_sets[b['id']][1] for b in main_blocks))
    pending = list(unaccounted)
    while pending:
        remaining = []
        for b in pending:
            defined, refs = symbol_sets[b['id']]
            same_source = (b['id'].rsplit('-H', 1)[0] in main_patches or (b['path'] and b['path'] in main_paths))
            linked_symbols = (main_definitions & refs) | (main_refs & defined)
            # A named enclosing scope locates a question even if changed lines
            # only edit an option inside that scope. It isn't a positive proof.
            header = b['text'].splitlines()[0]
            named_scope = bool(main and header.startswith('@@') and names & {stem(t) for t in _anchors(header)})
            if not same_source and not linked_symbols and not named_scope:
                remaining.append(b)
                continue
            flagged.append({'id': b['id'], 'path': b['path'], 'binding': b['binding'],
                            'kind': 'source_relation', 'relation': 'same_supplied_source' if same_source else 'definition_reference' if linked_symbols else 'named_enclosing_scope',
                            'symbols': sorted(linked_symbols)})
            main_definitions.update(defined)
            main_refs.update(refs)
            main_patches.add(b['id'].rsplit('-H', 1)[0])
            if b['path']:
                main_paths.add(b['path'])
        if len(remaining) == len(pending):
            return reject('unlinked_source_operations', block_ids=[b['id'] for b in remaining],
                          unknown_binding_count=sum(not b['path'] for b in remaining))
        pending = remaining
    # Existing test rewrites remain questions even if a changed assertion
    # happens to share the feature's name. This is NOT a new negative label.
    test_rewrite_ids = _existing_test_rewrite_ids(blocks)
    # A concrete coverage concern inside a main block must be reviewed too.
    # Previously the "option must be flagged" test discarded this evidence.
    concern_ids = {bid for option in options for bid in option['block_ids']}
    for bid in list(main):
        if bid in concern_ids or bid in test_rewrite_ids:
            main.remove(bid)
            b = by_id[bid]
            flagged.append({'id': bid, 'path': b['path'], 'binding': b['binding'],
                            'kind': 'existing_test_rewrite' if bid in test_rewrite_ids else 'localized_coverage_concern'})
    if not main or not flagged:
        return reject('no_separable_main_and_remaining_relationship', main_count=len(main), flagged_count=len(flagged))
    flagged_ids = [b['id'] for b in flagged]
    if any(not set(o['block_ids']) <= set(flagged_ids) for o in options):
        return reject('localized_concern_not_covered_by_certificate')
    certificate = {'coverage_only_failure': True, 'other_code_checks_passed': True,
                   'all_blocks_accounted': True, 'main_block_ids': main,
                   'flagged_block_ids': flagged_ids,
                   'all_block_ids': [b['id'] for b in blocks]}
    if audit is not None:
        audit.update(reason=None, main_count=len(main), flagged_count=len(flagged))
    return {'reason': 'targeted_supporting_change_recovery', 'priority': 65,
            'block_ids': flagged_ids, 'recovery_certificate': certificate,
            'task': {'indicator': 'supporting_change_relationship',
                'question': 'Code isolated these enumerated source/test/import/config/doc/derived blocks as the remaining coverage uncertainty. Are ALL blocks necessary companions or direct consequences of the stated task, rather than independent behavior or substantial unmentioned restructuring? Same-source or definition-reference links locate a question, NOT proof of support. Judge only this relationship. For supporting, give exact changed-line evidence for EVERY required block; if any block cannot be justified, answer independent or uncertain.',
                'code_conclusion': 'Other existing code checks pass; only the enumerated companion relationship remains open. File roles alone do not prove it.',
                'evidence': {'flagged_blocks': flagged, 'required_block_ids': flagged_ids, 'block_ids': flagged_ids},
                'evidence_scope': 'trigger_blocks'}}
