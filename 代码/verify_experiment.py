"""Verify the production five-check entry point without calling an API."""
import csv
import json
from pathlib import Path
import socket
from unittest.mock import patch

from mci_io_utils import load_records, sha256
from mci_method_config import ACTIVE_STATIC_INDICATORS, THRESHOLD_KEYS
from run import DEFAULT_THRESHOLDS, _load_thresholds, _small_model_result, build_review_payload

ROOT = Path(__file__).resolve().parent.parent

def main():
    thresholds = _load_thresholds(DEFAULT_THRESHOLDS)
    assert set(THRESHOLD_KEYS) <= thresholds.keys() and 'claim_pass_min' not in thresholds
    with (ROOT/'data/manual_annotations_validation.csv').open(encoding='utf-8-sig', newline='') as stream:
        gold = {row['pr_id']: row['consensus_label'] for row in csv.DictReader(stream)}
    splits = {}
    for split, count in [('train',500),('test',100)]:
        records = load_records(ROOT/f'data/pr_{split}_{count}_problem_type_stratified_v1_unlabeled.csv')
        splits[split] = {row['id'] for row in records}
        assert len(records) == len(splits[split]) == count
    assert splits['train'].isdisjoint(splits['test'])
    assert splits['train'] | splits['test'] == gold.keys()
    expected = {row['id']:row for row in load_records(ROOT/'outputs/minimal_method_revision/test_100.predictions.jsonl')}
    records = load_records(ROOT/'data/pr_test_100_problem_type_stratified_v1_unlabeled.csv')
    correct = routed = 0
    for index, record in enumerate(records,1):
        result = _small_model_result(record, thresholds)
        assert set(result['nine_indicator_code_checks']['indicators']) == set(ACTIVE_STATIC_INDICATORS)
        assert result['predicted_label'] == expected[record['id']]['code_label'], record['id']
        risk = result['semantic_review_risk']
        assert risk['needs_semantic_review'] == expected[record['id']]['review_requested']
        if risk['needs_semantic_review']:
            routed += 1
            payload, focused = build_review_payload(record, risk, source_blocks=result['_source_blocks'])
            document = json.loads(payload)
            assert not focused and document['pr']['diff'] == record['diff']
            assert set(document['pr']) == {'title','description','files_changed','diff','diff_scope'}
        correct += result['predicted_label'] == gold[record['id']]
        if index % 25 == 0:
            print(f'Production verification {index}/100',flush=True)
    report = {'status':'passed','api_calls':0,'records':100,'code_correct':correct,'routed':routed,
              'active_static_checks':list(ACTIVE_STATIC_INDICATORS),
              'thresholds':{key:thresholds[key] for key in THRESHOLD_KEYS},'train_test_overlap':0,
              'runtime_sha256':{path.name:sha256(path) for path in (ROOT/'代码').glob('*.py')}}
    (ROOT/'离线复现核验结果.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({key:value for key,value in report.items() if key != 'runtime_sha256'},ensure_ascii=False))

if __name__ == '__main__':
    with patch.object(socket.socket,'connect',side_effect=RuntimeError('Offline verification')), patch.object(
        socket.socket,'connect_ex',side_effect=RuntimeError('Offline verification')):
        main()
