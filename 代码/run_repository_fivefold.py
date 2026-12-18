"""Run both repository-grouped five-fold evaluations for the paper."""

import argparse
import pickle
from pathlib import Path
from shutil import copyfile
from unittest.mock import patch

import supplement_stability as repetition
import validate_minimal_method as evaluation
from mci_io_utils import write_jsonl


SAVED_FIRST = evaluation.OUT
SAVED_SECOND = repetition.SECOND
DEFAULT_OUTPUT = evaluation.ROOT / 'outputs' / 'repository_grouped_fivefold'


def load_cache(directory):
    with patch.object(evaluation, 'OUT', directory):
        return evaluation.load_cache()


def replay_round(destination, state_path, cache, request_missing):
    with state_path.open('rb') as stream:
        state = pickle.load(stream)
    state['groups'] = {f'fold{fold}': state['groups'][f'fold{fold}'] for fold in range(1, 6)}

    with patch.object(evaluation, 'OUT', destination):
        destination.mkdir(parents=True, exist_ok=True)
        cache.update(evaluation.load_cache())
        write_jsonl(destination / 'review_cache.jsonl', list(cache.values()))
        evaluation.evaluate(state)
        if request_missing and (destination / 'pending_requests.jsonl').stat().st_size:
            evaluation.run_pending_reviews()
            evaluation.evaluate(state)
            cache.update(evaluation.load_cache())
    return state['gold']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', nargs='?', default='replay', choices=('replay', 'prepare', 'run'),
                        help='replay saved replies, prepare both splits offline, or request missing replies')
    parser.add_argument('--output-dir', type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    output = args.output_dir.resolve()
    first, second = output / 'round1', output / 'round2'
    if second == SAVED_SECOND:
        parser.error('Choose an output directory separate from the saved experiment.')
    cache = load_cache(SAVED_FIRST)
    cache.update(load_cache(SAVED_SECOND))

    with patch.multiple(repetition, ORIGINAL=first, OUT=output, SECOND=second):
        if args.stage == 'prepare':
            first.mkdir(parents=True, exist_ok=True)
            cache.update(load_cache(first))
            cache.update(load_cache(second))
            write_jsonl(first / 'review_cache.jsonl', list(cache.values()))
            with patch.object(evaluation, 'OUT', first):
                evaluation.prepare(include_test_set=False)
                repetition.prepare()
        else:
            prepared = (first / 'prepared.pkl', second / 'prepared.pkl')
            if not any(path.exists() for path in prepared):
                prepared = (SAVED_FIRST / 'prepared.pkl', SAVED_SECOND / 'prepared.pkl')
            if not all(path.is_file() for path in prepared):
                parser.error('Both prepared rounds are required. Run prepare to rebuild them.')
            output.mkdir(parents=True, exist_ok=True)
            if not (output / 'metadata.json').exists():
                copyfile(SAVED_SECOND.parent / 'metadata.json', output / 'metadata.json')
            gold = replay_round(first, prepared[0], cache, args.stage == 'run')
            replay_round(second, prepared[1], cache, args.stage == 'run')
            repetition.summarize(gold)

    print(f'Results: {output}', flush=True)


if __name__ == '__main__':
    main()
