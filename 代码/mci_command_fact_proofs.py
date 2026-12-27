"""Narrow, exact command-fact checks; no thresholds, labels or runtime claims."""
import re

from mci_omission_policy import changed_paths, file_role
from mci_structural_evidence import edits


_COMMAND = re.compile(r'\bdotnet\s+test\s+([\w./-]+\.csproj)\s+(?:-f|--framework)\s+(net\d+(?:\.\d+)*(?:-[\w.]+)?)(?=\s|[`"\']|$)')


def command_fact_counterproof(record, blocks):
    """Documentation command for the SAME project changes a claimed framework.

    This proves a concrete local discrepancy, not missing functionality or a
    final commit state. Preserve all revisions; don't cancel a reverse edit.
    """
    title = str(record.get('title') or '')
    body = str(record.get('description') or '')
    message = title + '\n' + body
    paths = changed_paths(str(record.get('files_changed') or ''))
    if not blocks or not paths or not all(file_role(p) == 'documentation' for p in paths):
        return None
    if not re.search(r'\b(?:instructions?|documentation|docs?|guide|readme)\b', title, re.I):
        return None
    # The command must be an actual inline/fenced instruction, not quoted as
    # the old broken command or merely an illustrative historical example.
    declared = []
    active_instructions = False
    for line in body.splitlines():
        heading = re.match(r'^\s*#{1,6}\s+(.+)', line)
        if heading:
            active_instructions = bool(re.search(r'\b(?:testing|usage|instructions?|commands?)\b', heading.group(1), re.I)
                and not re.search(r'\b(?:old|previous|broken|example|before|history)\b', heading.group(1), re.I))
        if re.search(r'\b(?:old|previous|before|broken|example|formerly|from)\b', line, re.I):
            continue
        if active_instructions or re.match(r'^\s*(?:[-*]\s+)?(?:use|run)\s+', line, re.I):
            declared.extend(_COMMAND.findall(line))
    conflicts = []
    for block in blocks:
        if block['path'] and file_role(block['path']) != 'documentation':
            continue
        old, new = edits(block)
        removed = [m for line in old for m in _COMMAND.findall(line)]
        added = [m for line in new for m in _COMMAND.findall(line)]
        for project, framework in declared:
            alternatives = {version for target, version in added if target == project and version != framework}
            if ((project, framework) in removed and len(alternatives) == 1
                    and all(version not in message for version in alternatives)):
                conflicts.append({'block_ids': [block['id']], 'project': project,
                    'claimed_framework': framework, 'added_framework': next(iter(alternatives))})
    if conflicts:
        return {'kind': 'documented_command_framework_conflict', 'decision': 'partial',
                'conflicts': conflicts, 'revisions_cancelled': False, 'final_state_inferred': False}
    return None
