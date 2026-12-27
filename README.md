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

## 2. 数据和配置

- `data/` 包含固定的训练集（500 条）、测试集（100 条）及人工共识标签。输入 CSV 中的 PR 编号用于本地关联。
- `data/baselines/pr_mci_test_scores.csv` 保存二分类基线的测试集得分。`data/baselines/v9/` 保存表 5 的逐条预测，以及表 A2 配对比较所需的全量复核标签。
- `代码/thresholds.json` 保存论文固定测试使用的三源一致性阈值 0.24 和变更覆盖度阈值 0.44。
- `提示词.json` 和 `模型回复记录.jsonl` 保存主实验的 16 条复核请求及对应回复。主实验使用 DeepSeek-V4-Pro，关闭思考模式，设置 `temperature=0`。

表 5 的存档使用 PR 编号对齐。各组均包含固定测试集的 100 条预测。

| 设置 | 存档 |
| --- | --- |
| 规则检查器、CodeFirst-MCI | `data/baselines/v9/codefirst_mci_fixed_test.jsonl`，主实验复核回复见 `模型回复记录.jsonl` |
| 逻辑回归、决策树、LightGBM | `data/baselines/v9/supervised_baselines.jsonl` |
| DeepSeek、DeepSeekstatic、Qwen | `data/baselines/v9/` 下的对应预测文件及同名 `*.responses.jsonl`，回复包含 PR 编号、模型输出原文和输入、输出 Token 数 |

公开版对一条训练 PR 及相关人工标注文件中的 API 凭据做了等长脱敏。阈值配置中的数据哈希对应公开的训练 CSV。

## 3. 安装和离线复现

在仓库根目录运行下列命令。运行有监督基线时还需安装 scikit-learn 和 LightGBM。

```powershell
python -m pip install -r "./代码/requirements.txt"
python -X utf8 "./代码/run_recalibrated_test.py" --main-only
python -X utf8 "./代码/run_pr_mci_threshold_sensitivity.py"
python -X utf8 "./代码/compute_paired_tests_review.py"
```

第一条实验命令以仓库内的回复离线复现固定测试，准确率为 0.880，宏平均 F1 为 0.795，平衡准确率为 0.790。后两条实验命令分别复算 PR-MCI 阈值扰动和表 A2 的八组配对比较。生成文件写入 `outputs/`。

## 4. 论文实验入口

以下脚本均位于 `代码/`。先运行固定测试，为后续实验生成主实验预测。

| 脚本 | 用途 |
| --- | --- |
| `run_supervised_baselines.py` | 用同一训练集拟合逻辑回归、决策树和 LightGBM，在固定测试集上比较 |
| `deepseek_v4_judge_test100_paper_definitions.py` | DeepSeek 零样本直接分类，采用本文类别定义 |
| `run_qwen_direct_baseline.py` | Qwen3.8-Max 零样本直接分类，沿用 DeepSeek 的提示设置 |
| `run_static_evidence_direct_baseline.py` | DeepSeekstatic 直接分类，加入静态证据 |
| `run_recalibrated_test.py` | 固定测试、五类静态检查与阈值消融、引用校验和标签融合消融，以及 Diff 片段复核 |
| `run_all_localized_review.py` | 全量复核。优先核验能定位的疑点，无法定位时使用通用问题 |
| `run_review_repeatability.py --rounds 2` | 在固定测试上独立重复复核两轮 |
| `run_core_parameter_sensitivity.py` | 核心参数敏感性分析，可用 `--plan-missing` 检查待补的模型复核，或用 `--run-missing` 补跑 |

如需重新调用模型，设置对应的 `DEEPSEEK_API_KEY` 或 `DASHSCOPE_API_KEY`，并为相应脚本加上 `--run`。仓库提供主实验和三组直接分类的回复存档。重跑其他涉及大模型的实验时，缺失回复需通过 API 获取。
