"""Prepare the excerpt review used in the fixed experiment."""
from copy import deepcopy
import json
from mci_alignment_audit import trigger_block_ids
from mci_deepseek_review_prompt import format_review_excerpts
from mci_review_cases import signature


def make_excerpt_case(case):
    request = deepcopy(case['request'])
    document = json.loads(request['messages'][1]['content'])
    pr, review = document['pr'], document['review']
    if set(pr) != {'title', 'description', 'files_changed', 'diff', 'diff_scope'}:
        raise ValueError('存档请求的PR输入字段与主实验不一致')
    wanted = set()
    for task in case['tasks']:
        evidence = task.get('evidence') or {}
        wanted.update(trigger_block_ids(evidence))
        wanted.update(evidence.get('required_block_ids') or [])
    selected = [block for block in case['source_blocks'] if block['id'] in wanted]
    if not selected or {block['id'] for block in selected} != wanted:
        raise ValueError(f"PR {case['id']} 的定位证据无法对应到原Diff")
    if any(ref['block'] not in wanted for ref in review['source_choices']['changed_lines']):
        raise ValueError(f"PR {case['id']} 存在片段之外的引用候选")

    evidence_index = [entry for entry in review['evidence_index'] if entry['id'] in wanted]
    block_ids = [block['id'] for block in selected]
    if [entry['id'] for entry in evidence_index] != block_ids:
        raise ValueError(f"PR {case['id']} 的原始证据索引与片段不一致")
    excerpts = format_review_excerpts(selected)
    pr.update(diff=excerpts, diff_scope='task-focused hunks; return uncertain if insufficient')
    review['evidence_index'] = evidence_index
    payload = json.dumps(document, ensure_ascii=False, separators=(',', ':'))
    if case['id'] in payload:
        raise ValueError(f"PR {case['id']} 的编号出现在片段复核输入中")
    request['messages'][1]['content'] = payload
    return {**case, 'request': request, 'request_key': signature(request),
            'supplied_diff': excerpts, 'evidence_index': evidence_index,
            'excerpt_block_ids': block_ids,
            'gate_context': {**case['gate_context'], 'full_diff_supplied': False}}
