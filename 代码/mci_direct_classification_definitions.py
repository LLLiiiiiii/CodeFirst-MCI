"""Common three-class definitions for direct classification baselines."""

CLASSIFICATION_DEFINITIONS = """aligned：描述所述改动得到 Diff 支持，主要改动和独立附加改动均已交代。必要配套可以省略。
partial：主要改动与描述相符，但描述遗漏独立次要改动，或局部事实与 Diff 不符。
misaligned：核心功能未实现、核心声明与 Diff 冲突，或描述遗漏主要改动。
只返回包含一个 label 字段的 JSON 对象，label 的取值为 aligned、partial、misaligned 之一。"""
