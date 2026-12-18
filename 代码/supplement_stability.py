"""Repeat repository-grouped five-fold evaluation and report subgroups."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import pickle
import random
import re
from statistics import mean, stdev
from unittest.mock import patch

from openpyxl import load_workbook

import validate_minimal_method as base
from mci_calibration import search_thresholds
from mci_metrics import LABELS, classification_metrics
from mci_io_utils import write_json, write_jsonl


ROOT = Path(__file__).resolve().parent.parent
ORIGINAL = base.OUT
OUT = ROOT/'outputs/repeated_group_evaluation'
SECOND = OUT/'round2'
SEED = 43


def original_assignment():
    path = ROOT/'outputs/repo_folds_round1/按仓库分组五折划分_第1套.xlsx'
    book = load_workbook(path,read_only=True,data_only=True)
    result = {str(row[0]):(row[1].casefold(),int(row[3]))
              for row in list(book['PR分折明细'].values)[1:] if row[0] is not None}
    book.close()
    return result


def make_metadata():
    import csv
    with (ROOT/'data/manual_annotations_validation.csv').open(encoding='utf-8-sig',newline='') as stream:
        annotations = list(csv.DictReader(stream))
    metadata = {}
    for row in annotations:
        with (ROOT/'data/manual_annotations'/row['filename']).open(encoding='utf-8-sig') as stream:
            header = ''.join(next(stream) for _ in range(9))
        agent, = re.findall(r'(?m)^- \*\*Agent:\*\* (.+)$',header)
        task, = re.findall(r'(?m)^- \*\*Task Type:\*\* (.+)$',header)
        url, = re.findall(r'(?m)^- \*\*GitHub URL:\*\* (\S+)$',header)
        metadata[row['pr_id']] = {'agent':agent.strip(),'task_type':task.strip(),
                                 'repository':'/'.join(url.split('/')[3:5]).casefold()}
    assert len(metadata)==600
    assert len({row['agent'] for row in metadata.values()})==5
    assert len({row['task_type'] for row in metadata.values()})==6
    write_json(OUT/'metadata.json',metadata)
    return metadata


def second_assignment(metadata, gold):
    original = original_assignment()
    repositories = defaultdict(list)
    for uid,row in metadata.items():
        assert row['repository']==original[uid][0]
        repositories[row['repository']].append(uid)
    counts = {repo:tuple(sum(gold[uid]==label for uid in ids) for label in LABELS)
              for repo,ids in repositories.items()}
    targets = [tuple(sum(gold[uid]==label and original[uid][1]==fold for uid in gold)
                     for label in LABELS) for fold in range(1,6)]
    largest = max(repositories,key=lambda repo:len(repositories[repo]))
    anchor = original[repositories[largest][0]][1]-1
    multiple = sorted(repo for repo,ids in repositories.items() if len(ids)>1 and repo!=largest)
    singles = [[repo for repo in sorted(repositories) if len(repositories[repo])==1 and counts[repo][i]] for i in range(3)]
    rng = random.Random(SEED)
    best = None
    for _ in range(256):
        folds = [[] for _ in range(5)]
        folds[anchor].append(largest)
        remaining = [list(row) for row in targets]
        remaining[anchor] = [a-b for a,b in zip(remaining[anchor],counts[largest])]
        order = multiple[:]
        rng.shuffle(order)
        order.sort(key=lambda repo:-len(repositories[repo]))
        for repo in order:
            fits = [fold for fold in range(5) if all(a>=b for a,b in zip(remaining[fold],counts[repo]))]
            if not fits:
                break
            chosen = max(fits,key=lambda fold:(sum(a*b/c for a,b,c in zip(remaining[fold],counts[repo],targets[fold])),rng.random()))
            folds[chosen].append(repo)
            remaining[chosen] = [a-b for a,b in zip(remaining[chosen],counts[repo])]
        else:
            for index,repos in enumerate(singles):
                shuffled = repos[:]
                rng.shuffle(shuffled)
                position = 0
                for fold in range(5):
                    size = remaining[fold][index]
                    folds[fold].extend(shuffled[position:position+size])
                    position += size
                assert position==len(shuffled)
            spread = max(map(len,folds))-min(map(len,folds))
            if best is None or spread<best[0]:
                best = (spread,folds)
    assert best is not None
    assignment = {uid:fold for fold,repos in enumerate(best[1],1) for repo in repos for uid in repositories[repo]}
    assert assignment.keys()==gold.keys()
    changed = sum(assignment[uid]!=original[uid][1] for uid in assignment)
    assert changed>0
    rows = [{'id':uid,'repository':metadata[uid]['repository'],'fold':assignment[uid]} for uid in sorted(assignment)]
    write_json(OUT/'assignment_round2.json',{'seed':SEED,'changed_pr_assignments':changed,'rows':rows})
    return assignment


def prepare():
    OUT.mkdir(parents=True,exist_ok=True)
    SECOND.mkdir(parents=True,exist_ok=True)
    with (ORIGINAL/'prepared.pkl').open('rb') as stream:
        previous = pickle.load(stream)
    records,gold = previous['records'],previous['gold']
    metadata = make_metadata()
    assignment = second_assignment(metadata,gold)
    source_files = sorted((ROOT/'代码').glob('mci_*.py'))+[ROOT/'代码/run.py']
    identity = sha256(b''.join(path.read_bytes() for path in source_files)).hexdigest()
    input_identity = sha256(json.dumps(records,sort_keys=True,ensure_ascii=False).encode('utf-8')).hexdigest()
    memo_path = OUT/'scores.pkl'
    memo = {}
    if memo_path.exists():
        with memo_path.open('rb') as stream:
            saved = pickle.load(stream)
        if saved['source_sha256']==identity and saved.get('input_sha256')==input_identity:
            memo = saved['scores']
    scorer = base.runner.score_record
    for index,(uid,record) in enumerate(records.items(),1):
        if uid not in memo:
            memo[uid] = scorer(record)
        if index%50==0:
            print(f'Repetition scoring {index}/600',flush=True)
    with memo_path.open('wb') as stream:
        pickle.dump({'source_sha256':identity,'input_sha256':input_identity,'scores':memo},stream)
    def score_once(record,**kwargs):
        return dict(memo[record['id']])
    groups = {}
    with patch.object(base.runner,'score_record',score_once):
        for fold in range(1,6):
            test = sorted(uid for uid in records if assignment[uid]==fold)
            train = sorted(records.keys()-set(test))
            train_repos = {metadata[uid]['repository'] for uid in train}
            test_repos = {metadata[uid]['repository'] for uid in test}
            assert not train_repos & test_repos
            thresholds,_ = search_thresholds([memo[uid] for uid in train],[gold[uid] for uid in train])
            cases = [base.make_case(records[uid],base.runner._small_model_result(records[uid],thresholds)) for uid in test]
            groups[f'fold{fold}'] = {'thresholds':thresholds,'cases':cases,'training_n':len(train),
                'held_out_n':len(test),'repository_overlap':0,'training_repositories':len(train_repos),
                'held_out_repositories':len(test_repos)}
            print(f'Second repetition fold {fold}: {thresholds}, {sum(c["request_key"] is not None for c in cases)} reviews',flush=True)
    state = {'records':records,'gold':gold,'groups':groups,'train_recalibrated_thresholds':None}
    with (SECOND/'prepared.pkl').open('wb') as stream:
        pickle.dump(state,stream)
    evaluate()


def evaluate():
    SECOND.mkdir(parents=True,exist_ok=True)
    cache = base.load_cache()
    write_jsonl(SECOND/'review_cache.jsonl',list(cache.values()))
    with (SECOND/'prepared.pkl').open('rb') as stream:
        state = pickle.load(stream)
    base.OUT = SECOND
    base.evaluate(state)
    base.OUT = ORIGINAL
    report = json.loads((SECOND/'results.json').read_text(encoding='utf-8'))
    report['seed'] = SEED
    report.pop('fixed_thresholds',None)
    report.pop('train_recalibrated_thresholds',None)
    write_json(SECOND/'results.json',report)
    summarize()


def summarize(gold=None):
    first = json.loads((ORIGINAL/'results.json').read_text(encoding='utf-8'))
    second = json.loads((SECOND/'results.json').read_text(encoding='utf-8'))
    repeats = [first,second]
    result = {'repeat_seeds':[42,SEED],'distinct_prs_per_repeat':600,'rounds':[],'mean_std':{}}
    for number,repeat in enumerate(repeats,1):
        result['rounds'].append({method:repeat['groups'].get('fold_aggregate_'+method)
                                for method in ('code_only','cascade')})
    for method in ('code_only','cascade'):
        if all(row[method] is not None for row in result['rounds']):
            result['mean_std'][method] = {metric:{'mean':mean(row[method][metric] for row in result['rounds']),
                'sample_std':stdev(row[method][metric] for row in result['rounds'])} for metric in base.METRICS}
    result['pending_requests'] = second['uncached_requests']
    result['saved_new_review_records'] = len(base.load_jsonl(SECOND/'new_reviews.jsonl')) if (SECOND/'new_reviews.jsonl').exists() else 0
    write_json(OUT/'repeated_results.json',result)
    metadata = json.loads((OUT/'metadata.json').read_text(encoding='utf-8'))
    if gold is None:
        with (ORIGINAL/'prepared.pkl').open('rb') as stream:
            gold = pickle.load(stream)['gold']
    rows = [row for fold in range(1,6) for row in base.load_jsonl(ORIGINAL/f'fold{fold}.predictions.jsonl')]
    assert len(rows)==len({row['id'] for row in rows})==600
    subgroups = {}
    for field in ('agent','task_type'):
        subgroups[field] = []
        for group in sorted({row[field] for row in metadata.values()}):
            selected = [row for row in rows if metadata[row['id']][field]==group]
            truth = [gold[row['id']] for row in selected]
            labels = tuple(label for label in LABELS if label in truth)
            entry = {'group':group,'n':len(selected),'counts':dict(Counter(truth)),
                'routed':sum(row['review_requested'] for row in selected),
                'review_ratio':sum(row['review_requested'] for row in selected)/len(selected),'metric_labels':list(labels)}
            for method,key in [('code_only','code_label'),('cascade','predicted_label')]:
                entry[method] = classification_metrics(truth,[row[key] for row in selected],labels=labels)
            subgroups[field].append(entry)
    write_json(OUT/'subgroup_results.json',subgroups)
    print(f'Subgroups ready; second repetition needs {result["pending_requests"]} new requests.',flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage',choices=('prepare','evaluate','run'))
    args = parser.parse_args()
    if args.stage=='prepare':
        prepare()
    elif args.stage=='evaluate':
        evaluate()
    else:
        evaluate()
        report = json.loads((SECOND/'results.json').read_text(encoding='utf-8'))
        if report['uncached_requests']:
            base.OUT = SECOND
            base.main()
            base.OUT = ORIGINAL
        evaluate()


if __name__=='__main__':
    main()
