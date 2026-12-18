"""Narrow structural counterchecks, all evidence-local and label-free."""
import re

from mci_structural_evidence import edits
from mci_structural_evidence import syntax_role


def structural_relation_concerns(record, blocks):
    message = str(record.get('title') or '') + '\n' + str(record.get('description') or '')
    concerns = []

    def risk(code, indicator, question, key, rows, priority):
        if rows:
            concerns.append({'code': code, 'indicator': indicator, 'question': question,
                             'evidence': {key: rows[:3]}, 'priority': priority,
                             'evidence_scope': 'trigger_blocks'})

    random_keys, duplicate_branches, changed_paths = [], [], []
    editor_changes, literal_layout, registered_tools = [], [], []
    uuid_claim = bool(re.search(r'\b(?:deterministic|sha[- ]?256|content.based)\b[^\n]{0,100}\bUUID\b|\bUUID\b[^\n]{0,100}\b(?:deterministic|sha[- ]?256|content.based)\b', message, re.I))
    prioritization = bool(re.search(r'\b(?:prioriti[sz]\w*|different\w*|distinguish\w*|non-file|virtual file)\b', message, re.I))
    indentation_claim = bool(re.search(r'\bfix\w*\s+indentation\b', message, re.I))
    path_literal = re.compile(r'[\"\']([\w./\\-]+\.[A-Za-z][A-Za-z0-9]{0,7})[\"\']')
    editor_key = re.compile(r'^\s*[\"\']((?:editor|python|typescript|javascript|eslint|files|terminal|workbench)\.[\w.]+)[\"\']\s*:\s*(.+?)\s*,?\s*$')
    output_task = bool(re.search(r'\b(?:console|logging|prompt|output)\b', str(record.get('title') or ''), re.I))
    layout_described = bool(re.search(r'\b(?:whitespace|indent\w*|format\w*|layout|spacing)\b', message, re.I))
    literal = re.compile(r'(?P<open>\$?[\"\'])(?P<body>(?:\\.|[^\"\'\\])*)(?P<close>[\"\'])')
    for block in blocks:
        old, new = edits(block)
        added = '\n'.join(new)
        before_settings = {m.group(1): (m.group(2), line) for line in old for m in [editor_key.match(line)] if m}
        for line in new:
            m = editor_key.match(line)
            if m and m.group(1) in before_settings and m.group(2) != before_settings[m.group(1)][0]:
                subject = m.group(1)
                if subject not in message and not re.search(r'\b(?:editor|vscode|VS Code|language server|IDE)\b', message, re.I):
                    editor_changes.append({'block_ids': [block['id']], 'path': block['path'], 'setting': subject,
                        'before': before_settings[subject][1].strip()[:240], 'line': line.strip()[:240]})
        if output_task and not layout_described and syntax_role(block) != 'documentation':
            after_literals = {}
            for line in new:
                if line.lstrip().startswith(('#', '//', '/*', '*')):
                    continue
                for m in literal.finditer(line):
                    if m.group('open')[-1] == m.group('close'):
                        after_literals.setdefault(line[:m.start('body')] + '<literal>' + line[m.end('body'):], []).append((m.group('body'), line))
            for line in old:
                if line.lstrip().startswith(('#', '//', '/*', '*')):
                    continue
                for m in literal.finditer(line):
                    if m.group('open')[-1] != m.group('close'):
                        continue
                    before = m.group('body').replace('\\t', '\t')
                    key = line[:m.start('body')] + '<literal>' + line[m.end('body'):]
                    for body, after in after_literals.get(key, []):
                        body = body.replace('\\t', '\t')
                        if before != body and before.strip() == body.strip() and before.strip():
                            literal_layout.append({'block_ids': [block['id']], 'path': block['path'],
                                'before': line.strip()[:240], 'line': after.strip()[:240]})
        if re.search(r'\btools?\b', str(record.get('title') or ''), re.I) and syntax_role(block) != 'documentation':
            for m in re.finditer(r'(?m)^\s*"([\w.-]+)"\s*:\s*\{([^{}]+)\}', added):
                name, body = m.groups()
                if ('"repository"' in body and re.search(r'"type"\s*:\s*"(?:composer|phar|npm|pip|binary)"', body)
                        and name not in message and not any('"' + name + '"' in s for s in old)):
                    registered_tools.append({'block_ids': [block['id']], 'path': block['path'], 'tool': name,
                        'line': next(s.strip()[:240] for s in body.splitlines() if '"repository"' in s)})
        if uuid_claim:
            for line in new:
                if re.search(r'\b(?:uuidv4|uuid4|randomUUID)\s*\(', line) and not line.lstrip().startswith(('//', '#')):
                    random_keys.append({'block_ids': [block['id']], 'path': block['path'], 'line': line.strip()[:240]})
        if prioritization:
            # Only simple, complete brace branches with an identical statement
            # sequence. Never flatten nested control flow or cancel revisions.
            for match in re.finditer(r'\bif\s*\(([^{}\n]+)\)\s*\{([^{}]+)\}\s*else\s*\{([^{}]+)\}', added):
                condition, yes, no = match.groups()
                if yes.strip() and yes.strip() == no.strip() and re.search(r'\w+\s*\(', yes):
                    duplicate_branches.append({'block_ids': [block['id']], 'path': block['path'],
                        'condition': condition[:160], 'line': yes.strip()[:240]})
        if indentation_claim:
            # Compare a path replacement in the same statement skeleton, not
            # every path appearing anywhere in the PR.
            destinations = {}
            for line in new:
                for m in path_literal.finditer(line):
                    destinations.setdefault(line[:m.start(1)] + '<path>' + line[m.end(1):], []).append((m.group(1), line))
            for line in old:
                for m in path_literal.finditer(line):
                    skeleton = line[:m.start(1)] + '<path>' + line[m.end(1):]
                    for target, after in destinations.get(skeleton, []):
                        if m.group(1) != target:
                            changed_paths.append({'block_ids': [block['id']], 'path': block['path'],
                                'before': line.strip()[:240], 'line': after.strip()[:240]})
    risk('deterministic_uuid_claim_uses_random_generator', 'specific_fact_consistency',
         'The description claims deterministic/content-derived UUID generation, but this changed key uses a random UUID generator. Is it the same key the claim refers to, or a deliberately different identifier? Check actual use and revisions; generator presence alone is not a proven contradiction.',
         'random_key_generators', random_keys, 94)
    risk('claimed_prioritization_has_identical_branches', 'function_completeness_and_effect',
         'The description claims prioritization or differentiated handling, but both branches of this newly changed condition run the identical statements. Does the enclosing execution path implement the claimed distinction elsewhere, or is that specific enhancement absent? Identical branches alone do not prove the overall bug fix failed.',
         'identical_branches', duplicate_branches, 92)
    risk('indentation_claim_changes_path_literal', 'specific_fact_consistency',
         'The body says indentation was fixed, but this paired edit changes a path literal in the same statement. Does the description accurately identify the actual change? Compare the body separately from a correct title, and do not treat harmless whitespace alone as an error.',
         'path_literal_transitions', changed_paths, 88)
    risk('unmentioned_editor_setting_transition', 'unmentioned_additional_changes',
         'These exact editor/language-service setting values change while the stated task does not describe editor configuration. Are they genuinely necessary companions, or an independent omitted environment change? Aggregated forward and reverse revisions must not be cancelled or assumed to be the final state.',
         'editor_setting_transitions', editor_changes, 91)
    risk('output_task_changes_literal_whitespace', 'unmentioned_additional_changes',
         'The task describes added console/log output, but this paired edit changes whitespace INSIDE a displayed string, not source indentation. Is that a material output-format change or a necessary companion? Inspect actual output use; do not penalize ordinary code formatting.',
         'literal_layout_transitions', literal_layout, 87)
    risk('additional_tool_registration', 'unmentioned_additional_changes',
         'The description names a tool-support task, but the located additions register a different unmentioned tool repository and executable type. Is this an independent additional tool, or necessary supporting registration? Documentation/test occurrences alone are not sufficient evidence.',
         'tool_registrations', registered_tools, 88)
    return concerns
