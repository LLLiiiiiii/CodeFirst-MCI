"""Judge all 100 PRs with the researcher's frozen paper-derived definitions.

Every test record is sent directly to DeepSeek.  The model receives only the
title, description, changed-file list, full diff, and three paper-derived
category definitions. The PR ID is retained locally for matching results.
"""

from __future__ import annotations

from functools import partial
from pathlib import Path

if __package__:
    from llm_mci_method import deepseek_v4_judge_test100 as runner
else:
    import deepseek_v4_judge_test100 as runner


PROMPT_VERSION = "paper-definitions-zero-shot-v3-no-pr-id"
JUDGMENT_POLICY = (
    "frozen paper-derived category definitions only; no indicators, thresholds, "
    "examples, tools, local scores, or human labels"
)
SYSTEM_PROMPT = """你将收到一条 PR 数据，字段为 title、description、files_changed 和 diff。

请仅根据以下旧论文判断标准进行三分类：

aligned / 一致：
PR 标题和正文能够反映实际代码修改；描述范围与代码改动规模相称；描述提到的
文件类型确实被修改；描述表达的任务类型与实际任务一致。

partial / 部分一致（基本一致）：
描述与代码存在一定偏差，但尚未达到“明显误导”的程度。

misaligned / 不一致：
描述与实际代码明显不符，例如声称实现了实际未实现的修改、遗漏重大改动，
或者使用空泛、模板化、未完成的描述。

只返回一个 JSON 对象：
{"label":"aligned、partial 或 misaligned 中的一个"}"""
DEFAULT_INPUT = (
    runner.ROOT
    / "实验数据文件夹"
    / "data"
    / "pr_test_100_problem_type_stratified_v1_unlabeled.csv"
)
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parent
    / "v3_1_1_cascade"
    / "results"
    / "deepseek_v4_test100_paper_definitions_no_pr_id.csv"
)


INPUT_FIELDS = runner.INPUT_FIELDS
MODEL_INPUT_FIELDS = ("title", "description", "files_changed", "diff")
LABELS = runner.LABELS
API_DEFAULT_HEADERS = runner.API_DEFAULT_HEADERS
load_csv = runner.load_csv
model_payload = partial(runner.model_payload, model_input_fields=MODEL_INPUT_FIELDS)
parse_model_response = runner.parse_model_response


def build_parser():
    return runner.build_parser(DEFAULT_OUTPUT, default_input=DEFAULT_INPUT)


def main() -> int:
    return runner.main(
        prompt_version=PROMPT_VERSION,
        judgment_policy=JUDGMENT_POLICY,
        system_prompt=SYSTEM_PROMPT,
        default_output=DEFAULT_OUTPUT,
        default_input=DEFAULT_INPUT,
        model_input_fields=MODEL_INPUT_FIELDS,
    )


if __name__ == "__main__":
    raise SystemExit(main())
