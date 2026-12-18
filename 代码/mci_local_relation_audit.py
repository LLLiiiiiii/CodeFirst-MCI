"""Locate concrete claim/literal and runtime-setting questions, not labels."""
import re

from mci_review_admission import _objects
from mci_structural_evidence import syntax_role


def local_relation_concerns(record, blocks):
    message = str(record.get('title') or '') + '\n' + str(record.get('description') or '')
    concerns = []
    assignments = re.compile(r'\b(?:setting|sets?|assign(?:ing)?)\s+`?([A-Za-z_]\w*)`?\s+(?:to|=)\s+`?(None|null|true|false|True|False)`?\b')
    for claim in assignments.finditer(message):
        target, expected = claim.groups()
        relevant = []
        supports = False
        for b in blocks:
            for line in b['text'].splitlines():
                if not line.startswith(('+', '-')) or line.startswith(('+++', '---')):
                    continue
                if re.search(r'\b' + re.escape(target) + r'\b', line):
                    relevant.append({'block_ids': [b['id']], 'path': b['path'], 'line': line[1:].strip()[:240]})
                    if line.startswith('+') and re.search(r'\b' + re.escape(target) + r'\s*=\s*' + re.escape(expected) + r'\b', line):
                        supports = True
        if relevant and not supports:
            concerns.append({'code': 'claimed_assignment_requires_relation_check', 'indicator': 'specific_fact_consistency',
                'question': f'The description explicitly says {target} is set to {expected}, but the located edits do not show that assignment. Does the changed implementation actually use this mechanism, or a materially different one? Do not infer absence from a partial export.',
                'evidence': {'assignment_claim': claim.group(), 'target': target, 'expected_value': expected, 'assignment_edits': relevant[:3]}, 'priority': 89})

    # Detect changed runtime addresses/settings, not just breadth or filenames.
    # Pair values within the same block and preserve the nonnumeric subject.
    address = re.compile(r'(?P<host>(?:localhost|127\.0\.0\.1|0\.0\.0\.0|[A-Za-z][\w.-]*)):(?P<port>\d{2,5})\b')
    setting = re.compile(r'(?P<key>[A-Za-z_]\w*(?:port|timeout|retries|retry_limit)\w*|port|timeout|retries)\s*[\"\']?\s*[:=]\s*[\"\']?(?P<value>\d+)\b', re.I)
    transitions = []
    for b in blocks:
        old = [s[1:] for s in b['text'].splitlines() if s.startswith('-') and not s.startswith('---')]
        new = [s[1:] for s in b['text'].splitlines() if s.startswith('+') and not s.startswith('+++')]
        for pattern, group in ((address, 'port'), (setting, 'value')):
            after_by_subject = {}
            for after in new:
                for match in pattern.finditer(after):
                    subject = after[:match.start(group)] + '<value>' + after[match.end(group):]
                    after_by_subject.setdefault(subject, []).append((after, match.group(group)))
            for before in old:
                for match in pattern.finditer(before):
                    subject = before[:match.start(group)] + '<value>' + before[match.end(group):]
                    for after, value in after_by_subject.get(subject, []):
                        if value != match.group(group) and not (
                            match.group(group) in message or value in message
                            or re.search(r'\b(?:port|timeout|retries|network|endpoint)\b', message, re.I)):
                            transitions.append({'block_ids': [b['id']], 'path': b['path'],
                                                'before': before.strip()[:240], 'line': after.strip()[:240]})
    if transitions:
        concerns.append({'code': 'unmentioned_runtime_value_transition', 'indicator': 'unmentioned_additional_changes',
            'question': 'These concrete runtime addresses/settings change without being described. Are they necessary companions of the stated task, an independent secondary change, or a dominant omitted change? Compare actual use, not the number of files.',
            'evidence': {'runtime_transitions': transitions[:4]}, 'priority': 91})
    # A new field validator can add input normalization beyond the stated
    # feature. Locate the field and transformation, not a generic "validation"
    # word. Moved existing transformations are not new behavior.
    if not re.search(r'normaliz|\btrim|whitespace|case.insensitive|\bstrip\b|\blowercase\b', message, re.I):
        normalizations = []
        for b in blocks:
            field = re.search(r'@(?:field_validator|validator)\(\s*[\"\']([A-Za-z_]\w*)[\"\']', b['text'])
            if not field:
                continue
            removed = {s[1:].strip() for s in b['text'].splitlines() if s.startswith('-') and not s.startswith('---')}
            added = [s[1:].strip() for s in b['text'].splitlines() if s.startswith('+') and not s.startswith('+++')]
            changed = [s for s in added if s not in removed and re.search(r'\.(?:strip|lstrip|rstrip|lower|upper|casefold)\(', s)]
            if changed:
                normalizations.append({'field': field.group(1), 'line': changed[0][:240], 'block_ids': [b['id']], 'path': b['path']})
        if normalizations:
            concerns.append({'code': 'unmentioned_field_normalization', 'indicator': 'unmentioned_additional_changes',
                'question': 'These newly changed field validators trim or change the case of input values. Is this behavior a necessary companion of the described task, or a material unmentioned input-normalization change? Merely mentioning validation does not necessarily describe value transformations.',
                'evidence': {'normalization_changes': normalizations[:3]}, 'priority': 84})
    concerns.extend(_explicit_relation_gaps(message, blocks))
    for concern in concerns:
        concern['evidence_scope'] = 'trigger_blocks'
    return concerns


def _explicit_relation_gaps(message, blocks):
    """Bind narrow promises to actual edits; never infer the repository state.

    These are questions, not automatic errors. In particular an aggregated
    patch can include several revisions, and an excerpt cannot prove absence.
    """
    concerns = []

    def emit(code, indicator, question, key, items, priority):
        if items:
            concerns.append({'code': code, 'indicator': indicator, 'question': question,
                             'evidence': {key: items[:4]}, 'priority': priority})

    command = re.compile(r'\.command\(\s*[\"\']([^\"\'\s\[]+)')
    command_gaps, deferred_tests, replacement_sources, installers, branch_gaps, containers = [], [], [], [], [], []
    email = re.compile(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}')
    message_emails = set(email.findall(message))
    testing_claim = bool(re.search(r'\b(?:confirm|verif\w*|test\w*|regression)\b', message, re.I))
    documentation_goal = bool(re.search(r'\b(?:docs?|documentation|readme|contributing|table of contents)\b', message, re.I))
    installer_described = bool(re.search(r'\b(?:add\w*|creat\w*|includ\w*)\b[^\n.!]{0,60}\b(?:installer|install script|bootstrap script)\b', message, re.I))
    container_described = bool(re.search(r'\b(?:docker\w*|container\w*|image publishing)\b', message, re.I))
    message_objects = _objects(message)
    for b in blocks:
        old = [s[1:] for s in b['text'].splitlines() if s.startswith('-') and not s.startswith('---')]
        new = [s[1:] for s in b['text'].splitlines() if s.startswith('+') and not s.startswith('+++')]
        old_commands = {m.group(1) for s in old for m in command.finditer(s)}
        new_commands = {m.group(1) for s in new for m in command.finditer(s)}
        # A newly introduced, specifically named switch branch that throws
        # "not implemented" is more precise than a general TODO risk. Keep the
        # scope inside that branch and require a meaningful claim-name anchor.
        for index, line in enumerate(new):
            case = re.match(r'\s*case\s+[\"\']([^\"\']+)[\"\']\s*:', line)
            if not case or not (_objects(case.group(1)) & message_objects):
                continue
            if any(re.search(r'\bcase\s+[\"\']' + re.escape(case.group(1)) + r'[\"\']', s) for s in old):
                continue
            body = []
            for following in new[index + 1:]:
                if re.match(r'\s*(?:case\b|default\s*:)', following):
                    break
                body.append(following)
            marker = next((s for s in body if re.search(r'\b(?:throw|raise)\b.*(?:not implemented|NotImplemented)', s, re.I)), None)
            if marker:
                branch_gaps.append({'block_ids': [b['id']], 'path': b['path'],
                                    'branch': case.group(1), 'line': marker.strip()[:240]})
        for name in old_commands - new_commands:
            if re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', message):
                alternatives = {v for v in new_commands - old_commands
                                if not re.search(r'(?<![\w-])' + re.escape(v) + r'(?![\w-])', message)}
                if alternatives:
                    command_gaps.append({'block_ids': [b['id']], 'path': b['path'],
                        'claimed_command': name, 'added_commands': sorted(alternatives),
                        'before': next(s.strip()[:240] for s in old if name in s),
                        'line': next(s.strip()[:240] for s in new if any(v in s for v in alternatives))})
        if testing_claim:
            # Require an explicit behavioral-verification disclaimer in an
            # added test comment, not TODO anywhere or a test-file count.
            for index, line in enumerate(new):
                if not line.lstrip().startswith(('#', '//', '*', '<!--')):
                    continue
                window = ' '.join(new[index:index + 3])
                if (re.search(r'actual behavior|full (?:module |execution |resolution )?(?:pipeline|behavior)', window, re.I)
                        and re.search(r'would be tested|not (?:yet )?tested|not verif|only (?:documents|checks).*structure|integration tests', window, re.I)
                        and not re.search(r'\b(?:not|no longer)\s+(?:true|applicable)\b', window, re.I)):
                    deferred_tests.append({'block_ids': [b['id']], 'path': b['path'], 'line': line.strip()[:240]})
                    break
        if len(message_emails) >= 2 and re.search(r'\b(?:replace|update|change|from)\b', message, re.I):
            destinations = {v for s in new for v in email.findall(s)} & message_emails
            extra = {v for s in old for v in email.findall(s)} - message_emails
            if destinations and extra:
                replacement_sources.append({'block_ids': [b['id']], 'path': b['path'],
                    'unmentioned_old_values': sorted(extra), 'destinations': sorted(destinations),
                    'before': next(s.strip()[:240] for s in old if any(v in s for v in extra)),
                    'line': next(s.strip()[:240] for s in new if any(v in s for v in destinations))})
        role = syntax_role(b)
        if documentation_goal and not installer_described:
            # A newly added executable installer is not automatically a doc
            # companion. Require an actual shell operation, not just its name.
            script = bool(re.search(r'(?:install|bootstrap)[^/]*\.(?:sh|ps1)$', b['path'], re.I)) or role == 'installer'
            shell = next((s for s in new if re.search(r'\b(?:curl|wget|Invoke-WebRequest|tar|chmod)\b', s) and not s.lstrip().startswith('#')), None)
            if script and shell and not old and role != 'documentation' and (not b['path'] or b['path'].rsplit('/', 1)[-1] not in message):
                installers.append({'block_ids': [b['id']], 'path': b['path'], 'line': shell.strip()[:240]})
        if not container_described and (b['path'].rsplit('/', 1)[-1].lower() == 'dockerfile' or role == 'container') and not old and role != 'documentation':
            operation = next((s for s in new if re.match(r'\s*(?:ENTRYPOINT|CMD|RUN)\s+', s)), None)
            if operation and any(re.match(r'\s*FROM\s+', s) for s in new):
                containers.append({'block_ids': [b['id']], 'path': b['path'], 'line': operation.strip()[:240]})
    emit('explicit_command_name_transition', 'specific_fact_consistency',
         'The message explicitly names the removed CLI command, while this edit adds a different command name not described. Is the described public command still accurate, or is there a concrete naming mismatch? Check aliases and all revisions; do not infer their order.',
         'command_transitions', command_gaps, 92)
    emit('behavior_verification_explicitly_deferred', 'function_completeness_and_effect',
         'The message claims a test or verification, but this added test comment explicitly defers actual behavior to integration testing. Does the supplied test really exercise the claimed behavior, or only document code structure? A comment alone does not prove failure; inspect the actual assertions and execution path.',
         'deferred_verification', deferred_tests, 88)
    emit('literal_replacement_has_extra_sources', 'specific_fact_consistency',
         'The message names the source and destination email addresses, but the located edits also replace a different source address. Is that an equivalent companion replacement, or a material inaccuracy in the claimed replacement scope? Check exact literals and actual use.',
         'literal_source_transitions', replacement_sources, 86)
    emit('documentation_task_adds_executable_installer', 'unmentioned_additional_changes',
         'Alongside the described documentation change, this newly added installer executes download/extraction/permission operations. Is that a necessary example or companion of the described task, or an independent omitted executable change? File extension alone is not evidence of independence.',
         'executable_additions', installers, 89)
    emit('claimed_branch_explicitly_unimplemented', 'function_completeness_and_effect',
         'A newly added switch branch named by the description explicitly throws a not-implemented error. Does this branch block the claimed feature or formatting path, or is it a deliberately unsupported/unrelated case? Check callers and guards; a matching topic or TODO alone is not enough.',
         'execution_gaps', branch_gaps, 93)
    emit('unmentioned_container_execution', 'unmentioned_additional_changes',
         'The supplied change adds an executable container build/runtime definition (FROM plus RUN/CMD/ENTRYPOINT) without a container task in the description. Is this necessary supporting packaging for the stated task, or a material independent deployment/publishing change? Judge the actual operations, not merely the filename.',
         'executable_additions', containers, 83)

    # File replacement promises: presence of the new target plus absence of an
    # old-target deletion in the EXPORT is a question, never proof of absence.
    target = r'`?([\w./-]+\.[A-Za-z][\w.-]*)`?'
    pairs = []
    for match in re.finditer(r'\breplac\w*\s+' + target + r'\s+with\s+' + target, message, re.I):
        pairs.append(match.groups())
    for match in re.finditer(target + r'\s+(?:(?:rule|file|module)\s+)?to\s+replace\s+`?([\w./-]+)`?', message, re.I):
        new_target, old_target = match.groups()
        pairs.append((old_target, new_target))
    for old_target, new_target in pairs:
        old_name, new_name = old_target.rsplit('/', 1)[-1], new_target.rsplit('/', 1)[-1]
        old_edits = [b for b in blocks if b['path'] and (b['path'].endswith('/' + old_name)
                      or b['path'] == old_name or b['path'].rsplit('/', 1)[-1].split('.')[0] == old_name)]
        if any(any(s.startswith('-') and not s.startswith('---') for s in b['text'].splitlines()) for b in old_edits):
            continue
        additions = [b for b in blocks if b['path'] and b['path'].rsplit('/', 1)[-1] == new_name
                     and any(s.startswith('+') and not s.startswith('+++') for s in b['text'].splitlines())]
        if additions:
            concerns.append({'code': 'replacement_old_target_not_located', 'indicator': 'function_completeness_and_effect',
                'question': f'The message says {new_target} replaces {old_target}. The new target is added, but no deletion of the old target was located in the supplied changes. Does the actual change complete that replacement, or merely add a parallel implementation? Absence from an excerpt cannot prove the old target still exists; answer uncertain if the export cannot establish it.',
                'evidence': {'old_target': old_target, 'new_target': new_target,
                             'block_ids': [b['id'] for b in additions]}, 'priority': 87})
    return concerns
