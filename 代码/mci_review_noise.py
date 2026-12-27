"""Reject demonstrably weak review triggers, without changing PR labels."""
import re
from collections import Counter


_VERSION = re.compile(r'\b(?:net\d+\.\d+|v?\d+\.\d+(?:\.\d+)?)\b', re.I)


def _mentioned_key(key, message):
    if len(key) < 6:
        return False
    if re.search(r'(?<![\w-])' + re.escape(key) + r'(?![\w-])', message, re.I):
        return True
    canonical = lambda value: re.sub(r'[_-]', '', value).casefold()
    # Alias only explicit identifiers/field-list entries. A shell command such
    # as "cargo insta --version" is not the old field named "insta-version".
    identifiers = re.findall(r'`([A-Za-z_][\w.-]*)`', message)
    identifiers += re.findall(r'(?m)^\s*[-*]\s+([A-Za-z_]\w*)\s*(?:\(|:)', message)
    return any(canonical(re.sub(r'\.(?:py|js|ts|sh)$', '', name)) == canonical(key) for name in identifiers)


def _key_row_is_actionable(row, by_id, message):
    keys = row.get('removed_keys') or []
    blocks = [by_id[b] for b in row.get('block_ids', []) if b in by_id]
    text = '\n'.join(b['text'] for b in blocks)
    cache_context = bool(re.search(r'input_tokens|output_tokens|prompt_tokens|completion_tokens|cache_key', text, re.I))
    hash_only = bool(keys) and all(re.fullmatch(r'[a-fA-F0-9]{16,}|[a-fA-F0-9-]{36}', k) for k in keys)
    if cache_context and hash_only:
        return False
    if keys and all(_mentioned_key(k, message) for k in keys):
        return False
    # A dependency resolver record is not runtime application configuration.
    # Require resolver syntax as well as a restricted metadata vocabulary.
    metadata = {'engines', 'dependencies', 'devDependencies', 'peerDependencies', 'peerDependenciesMeta',
                'optionalDependencies', 'license', 'peer', 'optional', 'dev', 'funding', 'bin', 'os', 'cpu',
                'identity', 'kind', 'location', 'revision', 'state', 'version'}
    resolver = bool(re.search(r'node_modules/|\bintegrity\s*[\":]|\bresolution\s*:|"resolved"\s*:|"pins"\s*:', text))
    if resolver and keys and set(keys) <= metadata:
        return False
    for b in blocks:
        path = b['path'].lower()
        # This rejects JSON examples inside documented code fences, NOT all
        # documentation changes or independent policy/behavior changes.
        if (path.endswith(('.md', '.mdx', '.rst')) and '```' in b['text']
                and re.search(r'documentation|\bdocs?\b|examples?|output format', message, re.I)):
            continue
        # The description names the exact deleted test. Its embedded JSON is
        # test data, not an unmentioned removal of live configuration fields.
        named_test = re.search(r'\b(?:remove|delete|drop)\s+`([A-Za-z_]\w*)`\s+test\b', message, re.I)
        if named_test and re.search(r'\b(?:fn|def|function)\s+' + re.escape(named_test.group(1)) + r'\b', b['text']):
            continue
        if (re.search(r'(?:test|spec)(?:[._/]|$)', path) and re.search(r'golden tests?.{0,40}passing subset|limit golden tests', message, re.I)
                and all(re.search(r'[\"\']' + re.escape(k) + r'[\"\']\s*:\s*(?:true|false)\b', text, re.I) for k in keys)):
            continue
        # A described binary rename with unchanged executable target explains
        # the old->new bin key; unrelated key/payload changes remain reviewable.
        if re.search(r'\b(?:rename|expose)\b', message, re.I):
            old_lines = [s[1:].strip() for s in b['text'].splitlines() if s.startswith('-') and not s.startswith('---')]
            new_lines = [s[1:].strip() for s in b['text'].splitlines() if s.startswith('+') and not s.startswith('+++')]
            paired = set()
            for old in old_lines:
                m = re.match(r'[\"\']([^\"\']+)[\"\']\s*:\s*([\"\'][^\"\']*(?:bin/|/bin/)[^\"\']*[\"\'])', old)
                if not m:
                    continue
                for new in new_lines:
                    n = re.match(r'[\"\']([^\"\']+)[\"\']\s*:\s*([\"\'][^\"\']+[\"\'])', new)
                    if n and n.group(2) == m.group(2) and n.group(1) in message:
                        paired.add(m.group(1))
            if keys and set(keys) <= paired:
                continue
        return True
    return False


def real_completion_marker(line):
    """A placeholder identifier/argument is not an unfinished implementation."""
    return bool(re.search(r'\b(?:TODO|FIXME|WIP|NotImplementedError|NotImplementedException)\b', line)
                or re.search(r'^\s*(?:pass\s*$|(?:raise|throw)\b.*(?:not implemented|unsupported)|(?:#|//|/\*).*\b(?:placeholder|stub)\b)', line, re.I))


def concern_is_actionable(concern, by_id, message):
    evidence = concern.get('evidence') or {}
    code = concern.get('code')
    if code == 'claimed_version_changed_in_diff':
        for row in evidence.get('version_transitions', []):
            for bid in row.get('block_ids', []):
                block = by_id.get(bid)
                if not block:
                    continue
                old = [s[1:].strip() for s in block['text'].splitlines() if s.startswith('-') and not s.startswith('---')]
                new = [s[1:].strip() for s in block['text'].splitlines() if s.startswith('+') and not s.startswith('+++')]
                for before in old:
                    for after in new:
                        bv, av = _VERSION.findall(before), _VERSION.findall(after)
                        if not bv or not av or bv == av:
                            continue
                        # Preserve the component/model/key: Gemini 1.5 and GPT
                        # 3.5 cannot become a version pair merely by proximity.
                        if _VERSION.sub('<version>', before) != _VERSION.sub('<version>', after):
                            continue
                        # Do not match "1.0" inside a claim about "0.1.0".
                        if not any(re.search(r'(?<![\w.])' + re.escape(a) + r'(?![\w.])', message, re.I) for a in bv):
                            continue
                        stated_upgrade = any(re.search(
                            r'(?<![\w.])[`^~]*' + re.escape(a) + r'[`^~\s]*(?:to|→|->|=>)[`^~\s]*' + re.escape(b) + r'(?![\w.])', message, re.I)
                            for a in bv for b in av)
                        if not stated_upgrade:
                            return True
        return False
    if code == 'unmentioned_configuration_key_change':
        return any(_key_row_is_actionable(row, by_id, message) for row in evidence.get('key_transitions', []))
    if code == 'unmentioned_test_structure_change':
        # Ignore indentation only, not whitespace inside assertion literals.
        normalize = lambda values: Counter(s.lstrip('+-').strip() for s in values)
        candidates = evidence.get('test_structure_candidates') or []
        described_cleanup = re.search(r'\b(?:timer|cleanup|clean.up|race|mock|fixture|setup|tear.?down)\b', message, re.I)
        if described_cleanup and candidates and all(
                normalize(c.get('removed_assertions', [])) == normalize(c.get('added_assertions', []))
                for c in candidates):
            return False
    return True


def direct_shape_supported(claim, lines):
    match = re.search(r'`([A-Za-z_]\w*)`\s+(?:as|returns?)\s+(?:an?\s+)?(array|list|dict|string|boolean)\b', claim, re.I)
    if not match:
        return False
    name, shape = match.groups()
    rhs = [m.group(1).strip() for line in lines
           if (m := re.search(r'\b' + re.escape(name) + r'\s*=\s*(.+)', line))]
    patterns = {'array': r'^\[', 'list': r'^\[', 'dict': r'^\{',
                'string': r'^[\"\']', 'boolean': r'^(?:true|false|True|False)\b'}
    return bool(rhs) and all(re.search(patterns[shape.lower()], value) for value in rhs)
