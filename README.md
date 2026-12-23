# CodeFirst-MCI

CodeFirst-MCI 是一种面向人工智能编码代理拉取请求（Pull Request，PR）的描述与代码一致性检测方法。该方法以规则检查结合大模型选择性复核，对 PR 进行三分类。

## 1. 方法

输入包括 PR 标题、正文、修改文件列表和代码差异（Diff）。

方法由三个模块组成：

1. **规则检查器**计算三源一致性和变更覆盖度，结合五类静态检查给出初判，定位尚待核验的疑点。
2. **疑点转交与大模型复核**筛选能够在 Diff 中定位、规则尚无法判定且可能改变初判的问题，调用 DeepSeek-V4-Pro 复核。
3. **引用校验与标签融合**检查模型引用能否在 PR 描述或 Diff 中定位，按通过校验的复核结论与规则初判确定最终类别。

| 输出标签 | 含义 |
| --- | --- |
| aligned | 描述与实际改动一致 |
| partial | 主要改动与描述相符，但存在独立附加改动遗漏或局部事实偏差 |
| misaligned | 核心功能未实现、核心声明与代码冲突或描述遗漏主要改动 |

## 2. 文件结构

```text
CodeFirst-MCI/
├── 代码/
│   ├── run.py
│   ├── run_recalibrated_test.py
│   ├── mci_scoring.py
│   ├── mci_static_subindicators.py
│   ├── mci_review_routing.py
│   ├── mci_deepseek_review_prompt.py
│   ├── mci_verification_gate.py
│   ├── rq3_runtime/
│   └── requirements.txt
├── data/
│   ├── pr_train_500_problem_type_stratified_v1_unlabeled.csv
│   ├── pr_test_100_problem_type_stratified_v1_unlabeled.csv
│   ├── manual_annotations_validation.csv
│   ├── manual_annotations/
│   └── baselines/
├── 提示词.json
├── 模型回复记录.jsonl
└── README.md
```

| 文件或目录 | 内容 |
| --- | --- |
| `data/` | PR-MCI 人工标注样本，包括 500 条训练 PR、100 条测试 PR 及人工共识标签 |
| `data/manual_annotations/` | 逐条人工标注及判定理由 |
| `data/baselines/` | 历史大模型预测记录及 PR-MCI 固定测试集的启发式得分 |
| `提示词.json` | 论文固定测试的模型设置、系统提示词及 16 条实际转交复核的 PR 请求内容 |
| `模型回复记录.jsonl` | 与上述请求指纹匹配的原始回复、API 记录和 Token 用量，来自与论文最终分类结果一致的复现轮次 |
| `代码/rq3_runtime/` | 部分消融和复核脚本依赖的运行模块 |

训练集和测试集的输入 CSV 均只含 `id`、`title`、`description`、`files_changed` 和 `diff`。PR 编号用于本地关联记录，人工标签用于训练、阈值校准与评价。

公开版本对一条训练 PR 及其人工标注文件中的 API 凭据做了等长脱敏，因此训练 CSV 的 SHA-256 与原始实验数据不同。固定测试集、人工共识标签和存档回复保持原样。

## 3. 安装与复现

以下命令在 `CodeFirst-MCI` 目录的 PowerShell 中执行。

```powershell
python -m pip install -r ".\代码\requirements.txt"
```

运行有监督基线和配对检验时，还需安装以下依赖。

```powershell
python -m pip install numpy scikit-learn lightgbm
```

### 使用存档回复离线复现固定测试

论文使用三源一致性阈值 0.24、变更覆盖度阈值 0.44，调用模型时设置 `temperature=0` 并关闭思考模式。下方命令直接读取已提供的提示词设置与模型回复，重新计算规则初判、复核问题、引用校验和最终标签。它不发起新的模型请求。

```powershell
$env:PYTHONPATH = (Resolve-Path ".\代码").Path
@'
import json
from pathlib import Path

import run_recalibrated_test as exp
from mci_metrics import classification_metrics

prompts = json.loads(Path("提示词.json").read_text(encoding="utf-8"))
replies = {
    row["request_key"]: row
    for row in exp.load_jsonl(Path("模型回复记录.jsonl"))
}
records = {
    str(row["id"]): exp.scoring_view(row)
    for row in exp.load_records(exp.ablation.INPUT)
}
scorer, router = exp.variant_components()
scores = exp.score_cases(
    exp.BASELINE, records, prompts["thresholds"], scorer, router
)
cases = {
    uid: exp.ablation.make_case(exp.BASELINE, record, small=scores[uid])
    for uid, record in records.items()
}
assert {case["request_key"] for case in cases.values()
        if case["request_key"]} == set(replies)

predictions = {}
for uid, case in cases.items():
    predictions[uid], _ = exp.ablation.predict(
        exp.BASELINE, records[uid], case,
        replies.get(case["request_key"]), validator=exp.validate_reply
    )

gold = exp.ablation.load_gold(records)
metrics = classification_metrics(
    [gold[uid] for uid in records],
    [predictions[uid] for uid in records]
)
print({k: round(metrics[k], 3)
       for k in ("accuracy", "macro_f1", "balanced_accuracy")})
'@ | python -X utf8 -
```

论文固定测试结果如下。

| Accuracy | Macro-F1 | Balanced Accuracy |
| ---: | ---: | ---: |
| 0.880 | 0.795 | 0.790 |

该实验对 16% 的测试 PR 调用了大模型。

## 4. 其他实验脚本

| 脚本 | 用途 |
| --- | --- |
| `run_recalibrated_test.py` | 固定测试、阈值设置与组件消融 |
| `run_supervised_baselines.py` | 逻辑回归、决策树、LightGBM 与 LightGBM 初判结合选择性复核的对照实验 |
| `deepseek_v4_judge_test100_paper_definitions.py` | DeepSeek-V4-Pro 零样本直接分类，采用本文类别定义 |
| `run_qwen_direct_baseline.py` | Qwen3.8-Max 零样本直接分类，与 DeepSeek 使用相同提示词 |
| `run_static_evidence_direct_baseline.py` | 静态证据辅助的大模型直接分类 |
| `run_all_localized_review.py` | 全量复核对照，优先复核可定位疑点，定位不到时使用通用问题 |
| `run_diff_excerpt_review.py` | 完整 Diff 与局部 Diff 片段的复核对照 |
| `run_core_parameter_sensitivity.py` | 核心参数敏感性分析 |
| `run_pr_mci_threshold_sensitivity.py` | PR-MCI 二分类阈值 0.59 的 ±0.05 扰动分析 |
| `run_repository_fivefold.py` | 两套按仓库分组的五折评估 |
| `run_review_repeatability.py` | 大模型复核重复性检验 |
| `compute_paired_tests_review.py` | McNemar 配对检验及指标差值置信区间 |
| `audit_static_check_usage.py` | 静态检查触发情况统计（历史阈值配置） |

这些脚本位于 `代码/` 下。完整实验重放需要配套的阈值校准、分折与结果存档，主要位于完整实验目录的 `outputs/`、`新运行结果/` 和 `tmp/`。当前文件夹提供主实验的提示词和回复，完整存档仍位于上一级「实验数据文件夹」中。

独立入口 `run.py` 和 `thresholds.json` 保留早期运行配置。论文固定测试以本节离线复现命令所读取的阈值及精简规则配置为准。需要重新发起模型请求时，应在终端配置 `DEEPSEEK_API_KEY`，再使用相应脚本的 `--run` 选项。

PR-MCI 阈值扰动可离线复算。两种直接分类基线使用本文的三类判定定义，Qwen 请求使用 `DASHSCOPE_API_KEY`。

```powershell
python -X utf8 .\代码\run_pr_mci_threshold_sensitivity.py
python -X utf8 .\代码\deepseek_v4_judge_test100_paper_definitions.py --run
python -X utf8 .\代码\run_qwen_direct_baseline.py --run
```
