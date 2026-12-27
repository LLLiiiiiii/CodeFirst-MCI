"""Reverse audit before accepting alignment; evidence is not a bag of keywords.

Checks operate on supplied changed blocks only, never annotations or PR IDs.
Multiple revisions and unknown filenames remain explicit evidence limitations.
"""
from __future__ import annotations

import html
import re
import shlex
from collections import Counter

AUDIT_VERSION = 'v18-aligned-reverse-audit-v1'


def trigger_block_ids(value):
    """Read code-owned trigger IDs, not paths guessed from model prose."""
    found = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if key == 'block_ids' and isinstance(item, list):
                found.update(str(v) for v in item)
            else:
                found.update(trigger_block_ids(item))
    elif isinstance(value, list):
        for item in value:
            found.update(trigger_block_ids(item))
    return found


def _canonical(value):
    return re.sub(r'[^a-z0-9]', '', value.lower())


def _changed(block, sign):
    return [s[1:] for s in block['text'].splitlines()
            if s.startswith(sign) and not s.startswith(sign * 3)]


def analyze_alignment_audit(record, blocks):
    title = str(record.get('title') or '')
    message = title + '\n' + str(record.get('description') or '')
    concerns, confirmed = [], []
    edits = [(b, _changed(b, '-'), _changed(b, '+')) for b in blocks]

    def risk(code, indicator, question, evidence, priority=89):
        concerns.append({'code': code, 'indicator': indicator, 'question': question,
                         'evidence': evidence, 'priority': priority})

    # A rename is two-sided. Merely seeing a new symbol cannot certify removal
    # of the old symbol; absence from a partial diff remains a REVIEW signal.
    rename = re.search(r'\brenam(?:e|es|ed|ing)\s+`?([A-Za-z_][\w.-]*)`?\s+to\s+`?([A-Za-z_][\w.-]*)`?', message, re.I)
    if rename:
        old, new = rename.groups()
        old_token = re.compile(r'(?<![\w.-])' + re.escape(old) + r'(?![\w.-])')
        new_token = re.compile(r'(?<![\w.-])' + re.escape(new) + r'(?![\w.-])')
        added = [b for b, _, lines in edits if any(new_token.search(s) for s in lines)]
        removed = [b for b, lines, _ in edits if any(old_token.search(s) for s in lines)]
        if added and not removed:
            risk('rename_new_target_without_visible_old_removal', 'specific_fact_consistency',
                 'Does the diff actually rename the old target, rather than merely add the new one? Require evidence for removal/replacement of the old target; the new target appearing alone is not enough. A partial diff cannot prove repository-wide absence.',
                 {'old_target': old, 'new_target': new, 'block_ids': [b['id'] for b in added[:3]],
                  'old_target_removal_observed': False})

    # A removed concrete query input mentioned in the message is a fact-level
    # question even if its replacement implements the same visible feature.
    quoted_names = {_canonical(s) for s in re.findall(r'`([A-Za-z_][\w.]*)`', message)}
    source = re.compile(r'\.\s*from\s*\(\s*([A-Za-z_$][\w.$]*)\s*\)')
    source_changes = []
    if quoted_names:
        for b, removed, added in edits:
            old = {m.group(1) for s in removed for m in source.finditer(s)}
            new = {m.group(1) for s in added for m in source.finditer(s)}
            relevant = [s for s in old - new if _canonical(s) in quoted_names]
            if relevant and new - old:
                source_changes.append({'old_sources': sorted(relevant), 'new_sources': sorted(new - old),
                                       'block_ids': [b['id']], 'path': b['path'],
                                       'line': next(s for s in added if source.search(s))[:240]})
        if source_changes:
            risk('described_query_source_replaced', 'specific_fact_consistency',
                 'The described data source is removed from this query and replaced by another input. Does the implementation still calculate the claimed quantity from the stated source? Check aliases and multiple revisions, not just matching feature names.',
                 {'source_changes': source_changes[:3]}, 92)

    # Inspect each named logging case, not just the existence of a severity
    # classifier somewhere in the same function.
    classifiers = re.findall(r'\b([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)\(\)', message)
    claimed_messages = [s for s in re.findall(r'["\']([^"\'\n]{8,160})["\']', message)
                        if len(s.split()) >= 3]
    logging_gaps = []
    if classifiers and re.search(r'\b(?:severity|log level|log levels)\b', message, re.I):
        for b, removed, added in edits:
            removed_conditions = [s for s in removed if re.search(r'\bif\b.*(?:severity|level)', s, re.I)]
            if not removed_conditions:
                continue
            for claimed in claimed_messages:
                changed_messages = [s for s in added if claimed in s]
                fixed_levels = [s for s in added if re.search(r'\.(?:Warn|Error|Info|Debug)\s*\(', s)]
                if changed_messages and fixed_levels:
                    logging_gaps.append({'claimed_case': claimed, 'removed_conditions': removed_conditions[:2],
                                         'added_fixed_levels': fixed_levels[:2], 'line': changed_messages[0][:240],
                                         'block_ids': [b['id']]})
        if logging_gaps:
            risk('named_log_case_loses_claimed_severity_branch', 'conditional_and_logical_scope',
                 'Check EACH quoted error case: did removal of this severity condition make one case use a fixed level despite the description promising classified levels? Inspect enclosing conditions and revisions; finding the classifier in another branch is not proof.',
                 {'logging_case_gaps': logging_gaps[:3]}, 94)

    # Added installation entries are actual edits, even when file categories
    # call them tests/config/lockfiles. Their independence still needs semantics.
    if re.match(r'^(?:(?:chore|fix|build)(?:\([^)]*\))?:\s*)?(?:remove|drop|uninstall)\b', title, re.I):
        install = re.compile(r'^\s*(?:(?:python\d*|python\d*\.\d+)\s+-m\s+)?pip\s+install\s+(.+)$')
        def packages(line):
            match = install.match(line)
            if not match or re.search(r'[;&|`]', match.group(1)):
                return set()
            try:
                parts = shlex.split(match.group(1))
            except ValueError:
                return set()
            return {m.group(0).lower() for p in parts if (m := re.match(r'^[A-Za-z][A-Za-z0-9_.-]*', p))
                    and not p.startswith(('http:', 'https:'))}
        additions = []
        for b, removed, added in edits:
            before = set().union(*(packages(s) for s in removed)) if removed else set()
            if not any(install.match(s) for s in removed):
                continue
            for line in added:
                extra = [p for p in packages(line) - before if _canonical(p) not in _canonical(message)]
                if extra:
                    additions.append({'added_packages': sorted(extra), 'line': line[:300], 'block_ids': [b['id']]})
        if additions:
            risk('removal_description_with_unmentioned_install_additions', 'unmentioned_additional_changes',
                 'The description focuses on removal, but these install commands add other packages. Are these necessary companions that the description reasonably covers, or an independent unmentioned dependency/CI change?',
                 {'install_additions': additions[:3]}, 88)

    # Prefix/suffix comparison preserves literal contents; it is not keyword
    # presence. A conflicting local value is not automatically a final-state
    # contradiction when other revisions still show the promised placement.
    position = re.search(r'\b(prepend(?:ing)?|append(?:ing)?)\s+["\']([^"\'\n]{1,60})["\']', message, re.I)
    if position:
        operation, marker = position.groups()
        marker = marker.strip()
        xml_value = re.compile(r'<(?P<tag>value|source|target)(?:\s[^>]*)?>(?P<value>[^<]*)</(?P=tag)>')
        observed, mismatches, supports = [], [], []
        for b, removed, added in edits:
            before = [html.unescape(m.group('value')) for s in removed for m in xml_value.finditer(s)]
            for line in added:
                for m in xml_value.finditer(line):
                    value = html.unescape(m.group('value')).strip()
                    if marker.casefold() not in value.casefold():
                        continue
                    good = value.casefold().startswith(marker.casefold()) if operation.lower().startswith('prepend') else value.casefold().endswith(marker.casefold())
                    row = {'block_ids': [b['id']], 'line': line[:300], 'observed_value': value[:200],
                           'path': b['path'], 'binding': b['binding']}
                    observed.append(row)
                    if good:
                        supports.append(row)
                    elif any(marker.casefold() in s.casefold() for s in before):
                        mismatches.append(row)
        if mismatches:
            evidence = {'operation': operation, 'marker': marker, 'conflicting_values': mismatches[:2],
                        'other_revisions_support_claim': bool(supports)}
            # This narrow proof has one source block, a reliable path binding,
            # one changed value and no competing revision/target. Otherwise risk.
            if len(blocks) == 1 and len(observed) == 1 and not supports and mismatches[0]['binding'] in {'explicit_header', 'single_file'}:
                confirmed.append({'code': 'explicit_literal_placement_contradiction', 'decision': 'partial', 'evidence': evidence})
            else:
                risk('claimed_literal_placement_conflicts_with_changed_value', 'specific_fact_consistency',
                     'Does the named literal occur at the promised beginning/end of the target value? Distinguish generated translations, different resource keys and multiple revisions before asserting final state.', evidence, 92)

    # A claimed keyword-argument exception is not verified simply by changing
    # response parsing after an unchanged call; runtime causality needs review.
    keyword = re.search(r'unexpected keyword argument\s+["\']([A-Za-z_]\w*)["\']', message, re.I)
    if keyword:
        mismatches = []
        for b, _, added in edits:
            if any(re.search(r'\bisinstance\(.+,\s*dict\)', s) for s in added):
                calls = [s[1:] for s in b['text'].splitlines() if s.startswith(' ')
                         and re.search(r'\w+(?:\.\w+)+\([^)]*\*\*', s)]
                if calls:
                    mismatches.append({'unchanged_call': calls[0][:220], 'keyword': keyword.group(1),
                                       'line': next(s for s in added if 'isinstance' in s)[:220], 'block_ids': [b['id']]})
        if mismatches:
            risk('claimed_argument_fix_only_shows_response_parsing', 'specific_fact_consistency',
                 'Does this change actually address the claimed unexpected-keyword exception, or a different response-format problem? The shown call is unchanged and added code parses its return value; do not infer exception resolution from the feature topic alone.',
                 {'mechanism_gaps': mismatches[:2]}, 90)

    # Stable summary for audit/export; it does not itself force a class label.
    return {'version': AUDIT_VERSION, 'checked_dimensions': ['additional_operations', 'named_facts', 'per_case_conditions', 'two_sided_actions'],
            'confirmed_issues': confirmed, 'unresolved_concerns': concerns,
            'concern_counts': dict(Counter(c['indicator'] for c in concerns))}
