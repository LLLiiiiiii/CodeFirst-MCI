"""Compute paper metrics and intervals from unrounded predictions."""
import csv
import json
from math import comb, sqrt
from pathlib import Path

import numpy as np

from mci_metrics import LABELS, classification_metrics


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT/'outputs/minimal_method_revision'


def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream))


def wilson(correct, total):
    z = 1.959963984540054
    proportion = correct/total
    denominator = 1+z*z/total
    center = (proportion+z*z/(2*total))/denominator
    margin = z*sqrt(proportion*(1-proportion)/total+z*z/(4*total*total))/denominator
    return [center-margin,center+margin]


def calculate():
    csv.field_size_limit(2**31-1)
    gold = {row['pr_id']:row['consensus_label'] for row in read_csv(ROOT/'data/manual_annotations_validation.csv')}
    rows = [json.loads(line) for line in (OUTPUT/'test_100.predictions.jsonl').read_text(encoding='utf-8').splitlines()]
    rows.sort(key=lambda row:row['id'])
    assert len(rows)==100 and all(row['predicted_label'] is not None for row in rows)
    ids = [row['id'] for row in rows]
    truth = [gold[uid] for uid in ids]
    predictions = {'code':[row['code_label'] for row in rows], 'cascade':[row['predicted_label'] for row in rows]}
    for name in ('D','D0','D6'):
        baseline = {row['id']:row for row in read_csv(ROOT/f'data/baselines/{name}.csv')}
        assert baseline.keys()==set(ids)
        predictions[name] = [baseline[uid]['predicted_label'] for uid in ids]
    metrics = {name:classification_metrics(truth,prediction) for name,prediction in predictions.items()}
    actual = np.array([LABELS.index(label) for label in truth])
    code = np.array([LABELS.index(label) for label in predictions['code']])
    cascade = np.array([LABELS.index(label) for label in predictions['cascade']])
    strata = [np.flatnonzero(actual==index) for index in range(3)]

    def scores(target, prediction):
        matrix = np.bincount(target*3+prediction,minlength=9).reshape(3,3)
        diagonal = matrix.diagonal()
        return np.array([diagonal.sum()/matrix.sum(),
                         (2*diagonal/(matrix.sum(axis=1)+matrix.sum(axis=0))).mean(),
                         (diagonal/matrix.sum(axis=1)).mean()])

    rng = np.random.default_rng(42)
    bootstrap = np.empty((10000,2,3))
    for repeat in range(10000):
        selected = np.concatenate([rng.choice(stratum,size=len(stratum),replace=True) for stratum in strata])
        bootstrap[repeat,0] = scores(actual[selected],code[selected])
        bootstrap[repeat,1] = scores(actual[selected],cascade[selected])
    correct_code, correct_cascade = code==actual, cascade==actual
    improved = int((~correct_code & correct_cascade).sum())
    worsened = int((correct_code & ~correct_cascade).sum())
    discordant = improved+worsened
    paired_p = min(1.0,2*sum(comb(discordant,i) for i in range(min(improved,worsened)+1))/2**discordant)
    minority = strata[list(LABELS).index('misaligned')]
    stats = {
        'code_accuracy_wilson':wilson(int(correct_code.sum()),100),
        'cascade_accuracy_wilson':wilson(int(correct_cascade.sum()),100),
        'code_bootstrap_intervals':np.percentile(bootstrap[:,0],[2.5,97.5],axis=0).T.tolist(),
        'cascade_bootstrap_intervals':np.percentile(bootstrap[:,1],[2.5,97.5],axis=0).T.tolist(),
        'difference_bootstrap_intervals':np.percentile(bootstrap[:,1]-bootstrap[:,0],[2.5,97.5],axis=0).T.tolist(),
        'misaligned_recall_wilson':wilson(int(correct_cascade[minority].sum()),len(minority)),
        'wrong_to_correct':improved,'correct_to_wrong':worsened,'mcnemar_exact_p':paired_p,
    }
    result = {'methods':metrics,'paired_statistics':stats,'replicates':10000,'seed':42}
    (OUTPUT/'paper_statistics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    result = calculate()
    print(json.dumps({name:{key:row[key] for key in ('accuracy','macro_f1','balanced_accuracy')}
                      for name,row in result['methods'].items()},ensure_ascii=False,indent=2))
