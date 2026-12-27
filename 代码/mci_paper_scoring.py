"""Build the two-score rule checker used in the paper."""
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch


def experimental_module(name, edits, **dependencies):
    path = Path(__file__).with_name(f'{name}.py')
    source = path.read_text(encoding='utf-8')
    for original, replacement in edits:
        if source.count(original) != 1:
            raise ValueError(f'{path.name} no longer matches the ablation: {original.splitlines()[0]}')
        source = source.replace(original, replacement, 1)
    module = ModuleType(f'{name}_without_claim_score')
    module.__file__ = str(path)
    with patch.dict(sys.modules, {module.__name__: module}):
        exec(compile(source, str(path), 'exec'), vars(module))
    vars(module).update(dependencies)
    return module


def variant_components():
    base = experimental_module('mci_base_scoring_v2', [
        ('    weighted_scores: list[tuple[float, float]] = []\n', ''),
        ('    for claim, weight, source in claims:', '    for claim, _, source in claims:'),
        ('        weighted_scores.append((score, weight))\n', ''),
        ('''    if not ev.changed_tokens:
        claim_fulfillment = 0.0 if claims else 0.2
    elif weighted_scores:
        claim_fulfillment = sum(s * w for s, w in weighted_scores) / sum(w for _, w in weighted_scores)
    else:
        claim_fulfillment = 0.2
''', ''),
        ('        claim_fulfillment = min(claim_fulfillment, 0.25)\n', ''),
        ('        "claim_fulfillment_score": round(max(0.0, min(1.0, claim_fulfillment)), 6),\n', ''),
    ])
    intermediate = experimental_module('mci_base_scoring_v3', [
        ('    raw_claim = float(result["claim_fulfillment_score"])\n', ''),
        ('        result["claim_fulfillment_score"] = round(min(raw_claim, 0.25), 6)\n', ''),
        ('    result["evidence"]["v2_raw_claim_fulfillment"] = raw_claim\n', ''),
    ], _score_v2=base.score_record)
    inherited = experimental_module('mci_base_scoring_v302', [
        ('        result["claim_fulfillment_score"] = 0.8\n', ''),
    ], _score_v3_0_1=intermediate.score_record)
    scorer = experimental_module('mci_scoring', [
        ('''            result["claim_fulfillment_score"] = float(
                evidence.get("v2_raw_claim_fulfillment", result["claim_fulfillment_score"])
            )
''', ''),
        ('''        result["claim_fulfillment_score"] = round(
            min(float(result["claim_fulfillment_score"]), 0.20), 6
        )
''', ''),
        ('        old_claim = float(result["claim_fulfillment_score"])\n', ''),
        ('''        result["claim_fulfillment_score"] = round(
            max(old_claim, float(semantic_floors["claim_fulfillment_min"])), 6
        )
''', ''),
        ('if result["claim_fulfillment_score"] > old_claim or result["tri_source_coherence_score"] > old_coherence:',
         'if result["tri_source_coherence_score"] > old_coherence:'),
    ], _score_v3_0_2=inherited.score_record)
    router = experimental_module('mci_review_routing', [
        ('                "claim_fulfillment_score": result.get("claim_fulfillment_score"),\n', ''),
    ])
    return scorer.score_record, router.build_semantic_review_risk
