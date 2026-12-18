"""Offline, per-check usage and paired code-label influence audit. No API calls."""
from __future__ import annotations
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from copy import deepcopy
from hashlib import sha256
import csv
import json
from pathlib import Path
import pickle
import time

from mci_method_config import ACTIVE_STATIC_INDICATORS, DISABLED_STATIC_INDICATORS
from mci_score_prs import _predict_with_input_evidence
import mci_scoring as scoring
import mci_static_subindicators as static
from mci_diff_evidence import diff_blocks
from mci_omission_policy import changed_paths
from mci_local_relation_audit import local_relation_concerns
from mci_structural_relations import structural_relation_concerns

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'outputs/static_check_usage'
FIXED={'coherence_pass_min':.19,'coverage_pass_min':.45}


def work(record):
    # Reuse the same immutable upstream result across all five removals. The
    # formal scoring functions and thresholds are unchanged; only the documented
    # disabled-check argument differs. Return independent copies to each caller.
    base_fn=scoring._score_v3_0_2
    upstream=base_fn(record)
    scoring._score_v3_0_2=lambda view:deepcopy(upstream)
    repeat_fn=static._unit_repetition_ratio
    repeat_memo={}
    def cached_repeat(units):
        units=list(units)
        key=tuple(tuple(sorted(u.signature)) for u in units)
        if key not in repeat_memo:repeat_memo[key]=repeat_fn(units)
        return repeat_memo[key]
    static._unit_repetition_ratio=cached_repeat
    try:
        full=scoring.score_record(record)
        full_label,override=_predict_with_input_evidence(full,record,FIXED)
        variants={}
        for name in ACTIVE_STATIC_INDICATORS:
            removed=scoring.score_record(record,disabled_static_indicators=DISABLED_STATIC_INDICATORS|{name})
            label,reason=_predict_with_input_evidence(removed,record,FIXED)
            variants[name]={'label':label,'reason':reason,'initial_label_changed':label!=full_label}
        return record['id'],full,full_label,variants
    finally:
        scoring._score_v3_0_2=base_fn
        static._unit_repetition_ratio=repeat_fn


def triggered(score,name,extra_concerns):
    checks=score['nine_indicator_code_checks']['indicators'][name]
    details=checks['code_checks']
    sub=score['evidence']['v3_0_3_rule_checks']['static_subindicators']
    policy=score.get('omission_policy',{})
    concerns=list(policy.get('unresolved_concerns') or [])+extra_concerns
    confirmed_types={
        'explicit_literal_placement_contradiction':'specific_fact_consistency',
        'claimed_dependency_only_in_recipe_maintainers':'function_completeness_and_effect',
        'unmentioned_secondary_change_family':'unmentioned_additional_changes',
    }
    if any(c.get('indicator')==name for c in concerns):return True
    if any(confirmed_types.get(c['code'])==name for c in policy.get('confirmed_issues',[])):return True
    if name=='mechanical_or_derived_change':
        return bool(checks['code_conclusion']!='no_mechanical_issue'
            or sub['derived_or_supporting_batch_change'] or sub['high_derived_or_supporting_change']
            or sub['small_documentation_text_edit_supported'])
    if name=='unmentioned_additional_changes':
        return bool(checks['code_conclusion']!='no_substantive_omission')
    if name=='specific_fact_consistency':
        return bool(sum(details['fact_status_counts'].values()) or details['semantic_claim_dimensions']
            or score.get('core_conflict') or score.get('conflict_reasons')
            or score['evidence']['v3_0_3_rule_checks']['incomplete_renames']
            or sub['duration_equivalence_claims'])
    if name=='function_completeness_and_effect':
        return bool(checks['requires_semantic_review']
            or details['registration_claims'] or details['implementation_transition_checks']
            or sub['incomplete_test_only_claim'] or sub['wip_unchecked_core_task'])
    if name=='conditional_and_logical_scope':
        return bool(checks['requires_semantic_review'])
    raise ValueError(name)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    with (ROOT/'outputs/minimal_method_revision/prepared.pkl').open('rb') as f:state=pickle.load(f)
    with (ROOT/'outputs/repeated_group_evaluation/scores.pkl').open('rb') as f:cache=pickle.load(f)
    source_files=sorted((ROOT/'代码').glob('mci_*.py'))+[ROOT/'代码/run.py']
    source_hash=sha256(b''.join(p.read_bytes() for p in source_files)).hexdigest()
    assert source_hash==cache['source_sha256']
    records=state['records']
    assert cache['input_sha256']==sha256(json.dumps(records,sort_keys=True,ensure_ascii=False).encode('utf-8')).hexdigest()
    rows=[]
    for split in ('train_500','test_100'):
        cases=state['groups'][split]['cases']
        assert state['groups'][split]['thresholds']==FIXED
        for case in cases:
            uid=case['id'];score=cache['scores'][uid]
            record=records[uid]
            blocks=diff_blocks(str(record.get('diff') or ''),changed_paths(str(record.get('files_changed') or '')))
            extra=local_relation_concerns(record,blocks)+structural_relation_concerns(record,blocks)
            # Coverage-only recovery is an additional routing mechanism. Its
            # supporting-change tasks are NOT attributed to a static check.
            selected=Counter(task['indicator'] for task in case.get('tasks',[]))
            assert not (selected.keys()-(set(ACTIVE_STATIC_INDICATORS)|{'supporting_change_relationship'}))
            for name in ACTIVE_STATIC_INDICATORS:
                rows.append({'split':split,'id':uid,'indicator':name,'triggered':triggered(score,name,extra),
                    'selected_review_tasks':selected[name],'code_label':case['code_label']})

    cache_path=OUT/'code_label_removals.pkl'
    if cache_path.exists():
        with cache_path.open('rb') as f:results=pickle.load(f)
        assert results['source_sha256']==source_hash
        done=results['records']
    else:done={}
    started=time.time()
    with ProcessPoolExecutor(max_workers=4) as pool:
        futures={pool.submit(work,record):uid for uid,record in records.items() if uid not in done}
        for future in as_completed(futures):
            uid,full,label,variants=future.result()
            assert full==cache['scores'][uid],f'Baseline scoring mismatch: {uid}'
            expected=next(case['code_label'] for split in ('train_500','test_100') for case in state['groups'][split]['cases'] if case['id']==uid)
            assert label==expected,(uid,label,expected)
            done[uid]={'code_label':label,'variants':variants}
            if len(done)%25==0:
                with cache_path.open('wb') as f:pickle.dump({'source_sha256':source_hash,'records':done},f)
                print(f'Audited {len(done)}/600 PRs in {time.time()-started:.1f}s; API calls 0',flush=True)
    with cache_path.open('wb') as f:pickle.dump({'source_sha256':source_hash,'records':done},f)

    label_only_without_trigger=[]
    for row in rows:
        variant=done[row['id']]['variants'][row['indicator']]
        row['label_without_check']=variant['label']
        row['initial_label_changed']=variant['initial_label_changed']
        # A selected local relation is a check finding even if it originated in
        # the subsequent concrete-pattern scanner rather than the broad audit.
        row['triggered']=bool(row['triggered'] or row['selected_review_tasks'])
        if row['initial_label_changed'] and not row['triggered']:label_only_without_trigger.append(row)
    summary={'source_sha256':source_hash,'api_calls':0,'fixed_thresholds':FIXED,
        'definitions':{'triggered':'PR with a non-default deterministic finding or unresolved concern, including a selected concrete-pattern task',
            'initial_label_changed':'Paired code-label difference after disabling only this check; no new threshold tuning or model calls',
            'selected_review_tasks':'Final tasks admitted by the router and payload builder in the main fixed-threshold configuration'},
        'groups':{},'additional_coverage_recovery_tasks':{},'label_influence_without_broad_finding':label_only_without_trigger}
    for split in ('train_500','test_100'):
        summary['groups'][split]={}
        summary['additional_coverage_recovery_tasks'][split]=sum(t['indicator']=='supporting_change_relationship' for c in state['groups'][split]['cases'] for t in c.get('tasks',[]))
        for name in ACTIVE_STATIC_INDICATORS:
            selected=[r for r in rows if r['split']==split and r['indicator']==name]
            summary['groups'][split][name]={k:sum(r[k] for r in selected) for k in ('triggered','initial_label_changed','selected_review_tasks')}
    with (OUT/'per_pr.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    (OUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)


if __name__=='__main__':main()
