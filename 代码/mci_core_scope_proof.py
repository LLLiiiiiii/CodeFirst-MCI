"""Finite syntax certificate for a described core error-condition broadening.

This is NOT a general control-flow proof, nor a final-revision reconstruction.
It only permits escalation when a verified semantic answer agrees with an
explicit core promise and a very narrow supplied replacement pattern.
"""
import re


VERSION = 'explicit-core-error-scope-v1'
_OLD = re.compile(r'''if\s*\(\s*(?P<err>[A-Za-z_]\w*)\.message\.includes\(\s*(?P<q>['"])(?P<literal>[^'"\\\n]{6,100})(?P=q)\s*\)\s*\)\s*\{\s*
    (?:logger\.(?:warn|error|info|debug)\([^;\n]*\);\s*)?
    return\s+(?P<result>[A-Za-z_]\w*)\s*;\s*\}\s*throw\s+(?P=err)\s*;''', re.X)


def conditional_core_certificate(record, block):
    if block.get('binding') not in {'single_file', 'explicit_header'} or not block.get('path'):
        return None
    if not re.search(r'\.(?:[cm]?js|jsx|ts|tsx)$', block['path'], re.I) or '```' in block['text']:
        return None
    title = str(record.get('title') or '')
    body = str(record.get('description') or '')
    if not (re.search(r'\bcontinu\w*\b', title, re.I) and re.search(r'\b(?:when|if)\b', title, re.I)):
        return None
    header = block['text'].splitlines()[0]
    function = re.search(r'\b(?:function|def)\s+([A-Za-z_]\w*)\s*\(', header)
    if not function or not re.search(r'\b' + re.escape(function.group(1)) + r'\s*\(', body):
        return None
    lines = block['text'].splitlines()
    def side(sign):
        values = [s[1:].strip() for s in lines if s.startswith(sign) and not s.startswith(sign * 3)]
        return '\n'.join(s for s in values if s and not s.startswith('//'))
    old, new = side('-'), side('+')
    match = _OLD.fullmatch(old)
    if not match:
        return None
    new_pattern = r'(?:logger\.(?:warn|error|info|debug)\([^;\n]*\);\s*)?return\s+' + re.escape(match['result']) + r'\s*;'
    if not re.fullmatch(new_pattern, new):
        return None
    literal = match['literal']
    title_words = set(re.findall(r'[a-z]+', title.lower()))
    literal_words = set(re.findall(r'[a-z]+', literal.lower())) - {'error', 'the', 'is', 'a', 'an'}
    if len(title_words & literal_words) < 2:
        return None
    restriction = None
    current = True
    for line in body.splitlines():
        heading = re.match(r'^\s*#{1,6}\s+(.+)', line)
        if heading:
            current = not bool(re.search(r'\b(?:before|old|previous|history)\b', heading[1], re.I))
        if (current and not re.match(r'^\s*[-*]?\s*(?:Previously|Formerly|Before|Old behavior)\b', line, re.I)
                and not re.search(r'\b(?:not|never|no longer)\b', line, re.I)
                and re.search(r'\bother\b.{0,40}\berrors?\b.{0,30}\b(?:halt|stop|throw|fail)\w*\b', line, re.I)):
            restriction = line
            break
    if not restriction or literal not in body or not re.search(r'\b(?:specific|only)\b', body, re.I):
        return None
    # Both sides must sit inside the SAME visible handler. Merely removing an
    # `if` somewhere else, or citing a log comment, never supplies this proof.
    return {'version': VERSION, 'kind': 'core_error_filter_replaced_by_unconditional_return',
            'block_id': block['id'], 'path': block['path'], 'function': function.group(1),
            'error_literal': literal, 'return_variable': match['result'],
            'restriction_quote': restriction, 'scope': 'one_supplied_revision',
            'final_state_inferred': False}
