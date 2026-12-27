"""Shared review request construction."""
from hashlib import sha256
import json
import run as runner


def signature(request):
    return sha256(json.dumps(request, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def make_case(record, small):
    case = {'id': record['id'], 'code_label': small['predicted_label'], 'request_key': None}
    risk = small['semantic_review_risk']
    if not risk['needs_semantic_review']:
        return case
    payload, focused = runner.build_review_payload(record, risk, evidence_mode='full', source_blocks=small['_source_blocks'])
    document = json.loads(payload)
    assert not focused and set(document['pr']) == {'title', 'description', 'files_changed', 'diff', 'diff_scope'}
    request = {
        'model': 'deepseek-v4-pro', 'temperature': 0, 'stream': False,
        'max_tokens': runner._review_output_tokens(document['review']['tasks']),
        'extra_body': {'thinking': {'type': 'disabled'}},
        'messages': [{'role': 'system', 'content': runner.SYSTEM_PROMPT_LABEL_ONLY}, {'role': 'user', 'content': payload}],
    }
    case.update(request_key=signature(request), request=request,
                tasks=risk['deepseek_review_packet']['tasks'], supplied_diff=document['pr']['diff'],
                evidence_index=document['review']['evidence_index'], source_blocks=small['_source_blocks'],
                gate_context=runner._gate_context(small, focused))
    return case
