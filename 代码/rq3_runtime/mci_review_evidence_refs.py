"""Code-owned source choices: selecting a reference never supplies an answer."""
import re

from mci_alignment_audit import trigger_block_ids
from mci_diff_evidence import contains


def evidence_choices(record, tasks, blocks):
    """Small navigation aids beside the unchanged full PR and full diff.

    Each reference is reproducible from the original input, including its
    block and raw line position. Unknown paths remain unknown. These choices
    do NOT establish that a line semantically proves a task's answer.
    """
    claims = []
    title = str(record.get('title') or '')
    if len(title.strip()) >= 6:
        claims.append({'ref': 'TITLE', 'quote': title})
    for index, line in enumerate(str(record.get('description') or '').splitlines(), 1):
        if 6 <= len(line.strip()) <= 400 and not line.lstrip().startswith(('http://', 'https://', '<!--')):
            claims.append({'ref': f'BODY-L{index:04d}', 'quote': line})
    # Keep navigation small, not the source: PR title/body/diff are never cut.
    focus_claims = [str((t.get('evidence') or {}).get('claim_quote') or '') for t in tasks]
    claims = claims[:1] + sorted(claims[1:], key=lambda c: (
        not any(claim and contains(c['quote'], claim) for claim in focus_claims),
        not bool(re.search(r'`|\bonly\b|\bother\b|\bexcept\b|\bnet\d|\d+\.\d+', c['quote'], re.I)),
        c['ref']))[:7]
    wanted = set()
    for task in tasks:
        evidence = task.get('evidence') or {}
        wanted.update(trigger_block_ids(evidence))
        wanted.update(task.get('required_block_ids') or evidence.get('required_block_ids') or [])
    choices = []
    for block in blocks:
        if block['id'] not in wanted:
            continue
        lines = []
        for index, line in enumerate(block['text'].splitlines(), 1):
            if not line.startswith(('+', '-')) or line.startswith(('+++', '---')):
                continue
            quote = line[1:]
            if not 1 <= len(quote.strip()) or len(quote) > 160 or not re.search(r'\w', quote):
                continue
            lines.append({'block': block['id'], 'line': index, 'quote': quote})
        # Different operations can occur in one hunk. The first, middle and
        # last useful lines are locators, never evidence of exhaustive coverage.
        if lines:
            positions = sorted({0, len(lines) // 2, len(lines) - 1})
            choices.extend(lines[i] for i in positions)
    choices = [{'ref': f'E{i}', **value} for i, value in enumerate(choices, 1)]
    return {'claims': claims, 'changed_lines': choices}


def resolve_references(item, choices, *, verify_source=True):
    """Resolve only explicitly selected, supplied references; never fill gaps."""
    if not isinstance(item, dict):
        return item
    # Private provenance can ONLY be produced here, never supplied by a model.
    result = {k: v for k, v in item.items() if not str(k).startswith('_')}
    claims = {c['ref']: c for c in choices['claims']}
    lines = {c['ref']: c for c in choices['changed_lines']}
    # Old checkpoints can be replayed only when the long address identifies
    # an ACTUALLY OFFERED choice; never repair an invented old address.
    lines.update({f"{c['block']}:L{c['line']:04d}": c for c in choices['changed_lines']})
    selected = []
    if 'supporting_refs' in result:
        refs = result['supporting_refs']
        if not isinstance(refs, list) or not all(isinstance(v, str) for v in refs):
            raise ValueError('supporting_refs must be a list of explicitly selected source refs')
        if 'supporting_evidence' in result:
            raise ValueError('Use supporting_refs OR supporting_evidence, not both')
        result['supporting_evidence'] = [{'evidence_ref': ref} for ref in refs]
        result['_flat_supporting_refs'] = True
        # The top witness is derived from the model's FIRST explicit choice,
        # not invented by the parser. Every required block is still validated.
        if refs and not any(result.get(k) for k in ('evidence_ref', 'evidence_block', 'evidence_quote')):
            result['evidence_ref'] = refs[0]
    if result.get('claim_ref'):
        if not isinstance(result['claim_ref'], str):
            raise ValueError('claim_ref must be a string')
        ref = claims.get(result['claim_ref'])
        if verify_source and (ref is None or (result.get('claim_quote') and result['claim_quote'] != ref['quote'])):
            raise ValueError('claim_ref is unknown or conflicts with claim_quote')
        if ref is not None:
            if verify_source or not result.get('claim_quote'):
                result['claim_quote'] = ref['quote']
            selected.append(result['claim_ref'])
    if result.get('evidence_ref'):
        if not isinstance(result['evidence_ref'], str):
            raise ValueError('evidence_ref must be a string')
        ref = lines.get(result['evidence_ref'])
        if verify_source and (ref is None or any(result.get(key) and result[key] != value
                for key, value in [('evidence_block', ref['block']), ('evidence_quote', ref['quote'])])):
            raise ValueError('evidence_ref is unknown or conflicts with block/quote')
        if ref is not None:
            if verify_source or not result.get('evidence_block'):
                result['evidence_block'] = ref['block']
            if verify_source or not result.get('evidence_quote'):
                result['evidence_quote'] = ref['quote']
            result['_resolved_line_reference'] = ref
            selected.append(result['evidence_ref'])
    if isinstance(result.get('supporting_evidence'), list):
        result['supporting_evidence'] = [resolve_references(w, choices, verify_source=verify_source)
                                         for w in result['supporting_evidence']]
    result['_selected_source_refs'] = selected
    return result


def reference_proves_line(block, quote, item):
    """An exact source address can witness short data lines, not guessed text.

    Only usable with the complete, identical supplied diff. A bare '0' quote
    stays insufficient; a selected block AND raw line address proves precisely
    that supplied edit, while semantic support still belongs to the model.
    """
    ref = item.get('_resolved_line_reference') or {}
    if ref.get('block') != block['id'] or ref.get('quote') != quote:
        return False
    line_number = ref.get('line')
    if not isinstance(line_number, int) or isinstance(line_number, bool):
        return False
    index = line_number - 1
    lines = block['text'].splitlines()
    if not 0 <= index < len(lines):
        return False
    line = lines[index]
    return bool(line.startswith(('+', '-')) and not line.startswith(('+++', '---'))
                and line[1:] == quote and re.search(r'\w', quote))


def claim_in_message(message, quote):
    """Ignore only Markdown bullet/heading prefixes, never wording or literals."""
    normalize = lambda text: re.sub(r'\s+', ' ', '\n'.join(
        re.sub(r'^\s*(?:[-*+]\s+|\d+[.)]\s+|#{1,6}\s+)', '', s)
        for s in text.splitlines())).strip()
    return bool(len(quote.strip()) >= 6 and (contains(message, quote) or normalize(quote) in normalize(message)))
