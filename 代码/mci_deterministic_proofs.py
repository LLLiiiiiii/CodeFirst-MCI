"""Narrow edit proofs for code-only recovery; no annotations or fitted scores."""
import re

from mci_diff_evidence import diff_blocks
from mci_omission_policy import changed_paths
from mci_structural_evidence import edits
from mci_command_fact_proofs import command_fact_counterproof

PROOF_VERSION = 'v18-exact-edit-and-command-facts-v2'


def prediction_proof(record, result, thresholds, override):
    if override == 'all_edits_proven_by_exact_structural_removal':
        return exact_edit_proof(record, result, thresholds)
    if override == 'exact_url_rename_has_unmentioned_editor_behavior':
        return exact_scope_counterproof(record, result)
    if override == 'documented_command_framework_conflict':
        return exact_command_counterproof(record, result)
    return None


def exact_command_counterproof(record, result):
    blocks = result.get('_source_blocks')
    if blocks is None:
        blocks = diff_blocks(str(record.get('diff') or ''), changed_paths(str(record.get('files_changed') or '')))
    proof = command_fact_counterproof(record, blocks)
    return {**proof, 'version': PROOF_VERSION} if proof else None


def _css_rules(text):
    """Parse complete CSS blocks in this limited proof language, fail closed."""
    rules = []
    while text.strip():
        text = text.lstrip()
        opening = text.find('{')
        if opening < 1:
            return None
        selector = text[:opening].strip()
        depth, quote, escaped, end = 0, None, False, None
        for pos in range(opening, len(text)):
            char = text[pos]
            if quote:
                if escaped:
                    escaped = False
                elif char == '\\':
                    escaped = True
                elif char == quote:
                    quote = None
            elif char in '\"\'':
                quote = char
            elif char == '{':
                depth += 1
            elif char == '}':
                depth -= 1
                if depth == 0:
                    end = pos
                    break
        if end is None or quote:
            return None
        rules.append((selector, text[opening + 1:end]))
        text = text[end + 1:]
    return rules


def exact_edit_proof(record, result, thresholds):
    """Only coverage can fail; concrete conflicts and unknown facts veto proof."""
    if not thresholds or result.get('core_conflict'):
        return None
    if not (result.get('claim_fulfillment_score', -1) >= thresholds.get('claim_pass_min', float('-inf'))
            and result.get('tri_source_coherence_score', -1) >= thresholds['coherence_pass_min']
            and result.get('change_coverage_score', 1) < thresholds['coverage_pass_min']):
        return None
    if any((result.get(key) or {}).get('decision') in {'partial', 'misaligned'}
           for key in ('classification_gate', 'automatic_classification_gate')):
        return None
    policy = result.get('omission_policy') or {}
    if policy.get('confirmed_issues') or policy.get('unresolved_concerns'):
        return None
    static = result.get('evidence', {}).get('v3_0_3_rule_checks', {}).get('static_subindicators', {})
    for key, values in static.items():
        if key.startswith(('explicit_', 'directional_')) and isinstance(values, list):
            if any(isinstance(v, dict) and v.get('status') in {'unknown', 'incomplete', 'reversed', 'contradicted'} for v in values):
                return None
    title = str(record.get('title') or '')
    message = title + '\n' + str(record.get('description') or '')
    if not re.search(r'\b(?:remove|delete)\b', title, re.I) or not re.search(r'\b(?:bouncing|bounce)\b', message, re.I):
        return None
    if not re.search(r'\b(?:down|up|left|right)\s+arrow\b', message, re.I):
        return None
    # Don't prove extra promises or conditional/platform-only removal from a
    # global CSS deletion. A rationale mentioning mobile is not a restriction.
    if re.search(r'\b(?:only|except|unless|when|preserv\w*|replac\w*|add\w*|implement\w*|support\w*|fix\w*|updat\w*|refactor\w*)\b', message, re.I):
        return None
    if re.search(r'\b(?:remove|delete)\b[^.\n]{0,100}\b(?:and|also)\b', message, re.I):
        return None
    paths = changed_paths(str(record.get('files_changed') or ''))
    blocks = result.get('_source_blocks')
    if blocks is None:
        blocks = diff_blocks(str(record.get('diff') or ''), paths)
    # Multiple revisions are NOT cancelled to manufacture a final-state proof.
    if len(paths) != 1 or not paths[0].lower().endswith('.css') or len(blocks) != 1:
        return None
    block = blocks[0]
    if block['binding'] not in {'single_file', 'explicit_header'} or block['path'] != paths[0]:
        return None
    old, new = edits(block)
    if not old or any(s.strip() for s in new):
        return None
    rules = _css_rules('\n'.join(old))
    if not rules or len(rules) != 2:
        return None
    selector, declarations = rules[0]
    frame_name, frames = rules[1]
    if not re.fullmatch(r'[.#][\w-]+::(?:before|after)', selector):
        return None
    directions = {'down': '↓', 'up': '↑', 'left': '←', 'right': '→'}
    named_directions = [d for d in directions if re.search(r'\b' + d + r'\s+arrow\b', message, re.I)]
    if len(named_directions) != 1:
        return None
    direction = named_directions[0]
    content = re.search(r'\bcontent\s*:\s*([\"\'])([^\"\']+)\1\s*;', declarations)
    animation = re.search(r'\banimation\s*:\s*(bounce[\w-]*)\s+[^;]+;', declarations)
    if not content or content.group(2) != directions[direction] or not animation:
        return None
    if frame_name != '@keyframes ' + animation.group(1):
        return None
    frame_rules = _css_rules(frames)
    if not frame_rules or not all(re.fullmatch(r'(?:\d+%\s*,?\s*)+', s) for s, _ in frame_rules):
        return None
    percentages = {v.strip() for selector, _ in frame_rules for v in selector.split(',')}
    if not {'0%', '100%'} <= percentages:
        return None
    if not all(re.fullmatch(r'\s*transform\s*:\s*[^;{}]+;\s*', body) for _, body in frame_rules):
        return None
    return {'version': PROOF_VERSION, 'kind': 'exact_css_arrow_and_animation_removal',
            'block_ids': [block['id']], 'path': block['path'], 'selector': selector,
            'animation': animation.group(1), 'all_supplied_edits_accounted': True}


def exact_scope_counterproof(record, result):
    """A pure URL-key rename plus an unmentioned IDE behavior setting.

    Require every non-IDE hunk to be the EXACT promised transformation. This
    is not a generic "different filename means independent task" rule. Keep
    each revision; do not cancel a forward/reverse setting transition.
    """
    if result.get('core_conflict') or (result.get('omission_policy') or {}).get('confirmed_issues'):
        return None
    title = str(record.get('title') or '')
    message = title + '\n' + str(record.get('description') or '')
    match = re.fullmatch(r'(?:(?:refactor|chore|fix)(?:\([^)]*\))?:\s*)?(?:update|rename|change)\s+`?([A-Za-z_]\w*)`?\s+to\s+`?([A-Za-z_]\w*)`?\s+in\s+URLs?\.?', title, re.I)
    if not match or re.search(r'\b(?:editor|vscode|VS Code|language server|IDE|Pylance)\b', message, re.I):
        return None
    old_name, new_name = match.groups()
    if old_name == new_name:
        return None
    blocks = result.get('_source_blocks')
    if blocks is None:
        blocks = diff_blocks(str(record.get('diff') or ''), changed_paths(str(record.get('files_changed') or '')))
    settings, renamed = [], []
    setting = re.compile(r'^\s*"(python\.languageServer|eslint\.enable|javascript\.validate\.enable|typescript\.validate\.enable)"\s*:\s*("[^"\n]*"|true|false)\s*,?\s*$')
    key = re.compile(r'(?<=[?&])' + re.escape(old_name) + r'(?==)')
    quoted = re.compile(r'([\"\'])' + re.escape(old_name) + r'\1')
    for block in blocks:
        old, new = edits(block)
        if not old or not new:
            return None
        before = setting.fullmatch(old[0]) if len(old) == 1 else None
        after = setting.fullmatch(new[0]) if len(new) == 1 else None
        if before and after and before.group(1) == after.group(1) and before.group(2) != after.group(2):
            if before.group(1) in message:
                return None
            settings.append({'block_ids': [block['id']], 'setting': before.group(1),
                             'before': old[0].strip(), 'after': new[0].strip()})
            continue
        transform = lambda s: quoted.sub(lambda m: m.group(1) + new_name + m.group(1), key.sub(new_name, s))
        if [transform(s) for s in old] != new or old == new:
            return None
        renamed.append(block['id'])
    if not renamed or not settings:
        return None
    return {'version': PROOF_VERSION, 'kind': 'pure_url_key_rename_with_independent_editor_behavior',
            'decision': 'partial', 'old_name': old_name, 'new_name': new_name,
            'rename_block_ids': renamed, 'setting_transitions': settings,
            'all_supplied_edits_accounted': True, 'revisions_cancelled': False}
