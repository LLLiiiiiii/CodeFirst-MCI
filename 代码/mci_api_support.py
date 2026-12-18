"""Classify PRs with fixed paper-derived definitions and export two columns."""

from __future__ import annotations

import argparse
from getpass import getpass
from hashlib import sha256 as new_sha256
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.table import Table, TableStyleInfo
except ModuleNotFoundError as exc:  # pragma: no cover
    raise SystemExit("缺少 openpyxl：python -m pip install openpyxl") from exc


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "llm_final_pilot_30.jsonl"
DEFAULT_OUTPUT = (
    Path(__file__).resolve().parent
    / "results"
    / "deepseek_paper_definitions_v2_pilot_30_predictions.xlsx"
)
ALLOWED_FIELDS = ("id", "title", "description", "files_changed", "diff")
LABELS = ("aligned", "partial", "misaligned")
LABEL_PATTERN = re.compile(r"\b(aligned|partial|misaligned)\b", re.IGNORECASE)
PROMPT_VERSION = "paper-definitions-v2"
DEFINITION_SOURCE = "MSR-2026 paper-derived three-class definitions supplied by the researcher"
SYSTEM_PROMPT_BASE = """Classify PR-message/code consistency using only the supplied JSON fields:
id, title, description, files_changed, and diff.

Use exactly these paper-derived category definitions:

aligned / 一致:
PR标题和正文能够反映实际代码修改；描述范围与代码改动规模相称；描述提到的
文件类型确实被修改；描述表达的任务类型与实际任务一致。

partial / 部分一致（基本一致）:
描述与代码存在一定偏差，但尚未达到“明显误导”的程度。论文没有给出更细的
文字边界或单独的分数区间。RQ1、RQ3在二分类分析中将这类PR与“一致”合并，
以只识别明确错误；RQ2则将它和“不一致”一起纳入不一致类型分析。

misaligned / 不一致:
描述与实际代码明显不符，例如声称实现了实际未实现的修改、遗漏重大改动，
或者使用空泛、模板化、未完成的描述。自动判定中，这对应高PR-MCI。

The RQ1/RQ2/RQ3 grouping notes explain the paper's analyses only. For this task,
do not merge categories: classify every record into exactly one of aligned, partial,
or misaligned. Judge only from the supplied PR title, description, changed-file list,
and diff. Do not use any additional indicator table, learned examples, artificial
score threshold, or inferred human label."""
SYSTEM_PROMPT_LABEL_ONLY = (
    SYSTEM_PROMPT_BASE
    + "\nReply with exactly one lowercase word and nothing else: aligned, partial, or misaligned."
)
SYSTEM_PROMPT_WITH_CONFIDENCE = (
    SYSTEM_PROMPT_BASE
    + '\nReply only as compact JSON: {"label":"aligned","confidence":0.90}.'
)
LABEL_ONLY_MAX_TOKENS = 8
WITH_CONFIDENCE_MAX_TOKENS = 32


def file_sha256(path: Path) -> str:
    digest = new_sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw in enumerate(handle, 1):
            if not raw.strip():
                continue
            value = json.loads(raw)
            if not isinstance(value, dict):
                raise ValueError(f"第 {line_number} 行不是JSON对象")
            records.append(value)
    return records


def five_field_view(record: dict[str, Any]) -> dict[str, str]:
    """The only object that can be serialized into the model request."""

    return {field: str(record.get(field) or "") for field in ALLOWED_FIELDS}


def compact_payload(record: dict[str, Any], max_input_chars: int) -> tuple[str, bool]:
    """Serialize all five fields without truncating any part of the diff.

    A positive ``max_input_chars`` is an optional validation ceiling. Records that
    exceed it fail before any API call instead of being silently shortened. The
    default value of zero disables the ceiling and preserves every diff character.
    """

    view = five_field_view(record)
    raw = json.dumps(view, ensure_ascii=False, separators=(",", ":"))
    if max_input_chars > 0 and len(raw) > max_input_chars:
        raise ValueError(
            f"记录 {view['id']} 的完整输入为 {len(raw)} 字符，超过显式上限 "
            f"{max_input_chars}；脚本不会截断diff，请提高上限或设为0"
        )
    return raw, False


def parse_label_only(text: str) -> tuple[str, None]:
    matches = LABEL_PATTERN.findall(text or "")
    unique = {match.lower() for match in matches}
    if len(unique) != 1:
        raise ValueError(f"模型没有返回唯一合法标签：{text!r}")
    return next(iter(unique)), None


def parse_with_confidence(text: str) -> tuple[str, float]:
    value = json.loads(text)
    label = str(value.get("label") or "").lower()
    confidence = float(value.get("confidence"))
    if label not in LABELS or not 0.0 <= confidence <= 1.0:
        raise ValueError(f"模型返回的标签或置信度无效：{text!r}")
    return label, confidence


def load_checkpoint(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    rows: dict[str, dict[str, Any]] = {}
    for row in load_jsonl(path):
        record_id = str(row.get("id") or "")
        label = str(row.get("predicted_label") or "").lower()
        if not record_id or label not in LABELS or record_id in rows:
            raise ValueError("断点文件含有无效或重复记录")
        rows[record_id] = row
    return rows


def append_checkpoint(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def export_excel(path: Path, ordered_rows: list[dict[str, Any]]) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "判断结果"
    sheet.append(["PR ID", "判断结果"])
    for row in ordered_rows:
        sheet.append([str(row["id"]), str(row["predicted_label"])])

    header_fill = PatternFill("solid", fgColor="1F4E78")
    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = Font(name="Arial", color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for row_index in range(2, sheet.max_row + 1):
        sheet.cell(row_index, 1).number_format = "@"
        sheet.cell(row_index, 2).alignment = Alignment(horizontal="center")
    sheet.column_dimensions["A"].width = 20
    sheet.column_dimensions["B"].width = 18
    sheet.freeze_panes = "A2"
    sheet.sheet_view.showGridLines = False
    table = Table(displayName="DeepSeekPredictions", ref=f"A1:B{sheet.max_row}")
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    sheet.add_table(table)
    path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(path)


def get_api_key() -> str:
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if key:
        return key
    if sys.stdin.isatty():
        return getpass("请输入 DEEPSEEK_API_KEY（输入不会显示）：").strip()
    raise RuntimeError("未设置环境变量 DEEPSEEK_API_KEY")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--model",
        default=os.environ.get("DEEPSEEK_MODEL", "deepseek-v4-pro"),
        help=(
            "模型ID；可用DEEPSEEK_MODEL设置。若使用冻结V3，请填写实际服务商"
            "提供的V3模型ID，不要把会滚动升级的别名当作固定V3。"
        ),
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
        help="OpenAI兼容API地址；可用DEEPSEEK_BASE_URL设置。",
    )
    parser.add_argument(
        "--max-input-chars",
        type=int,
        default=0,
        help="完整请求的可选字符上限；0表示不设上限。超过时失败，绝不截断diff。",
    )
    parser.add_argument("--max-attempts", type=int, default=2)
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--limit", type=int)
    parser.add_argument(
        "--reuse-predictions",
        type=Path,
        help=(
            "复用另一断点JSONL中同模型、thinking关闭的已有结果；"
            "只为当前输入中尚未完成的ID调用API"
        ),
    )
    parser.add_argument("--with-confidence", action="store_true")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()

    if not args.input.is_file():
        raise FileNotFoundError(f"找不到输入文件：{args.input}")
    if args.output.exists():
        raise FileExistsError(f"拒绝覆盖已有结果：{args.output}")
    if args.max_input_chars < 0 or 0 < args.max_input_chars < 5000:
        raise ValueError("--max-input-chars 必须为0，或至少为5000")
    if args.max_attempts < 1:
        raise ValueError("--max-attempts 至少为1")

    input_hash = file_sha256(args.input)
    records = load_jsonl(args.input)
    if args.limit is not None:
        if args.limit < 1:
            raise ValueError("--limit 至少为1")
        records = records[: args.limit]
    ids = [str(record.get("id") or "") for record in records]
    if not all(ids) or len(ids) != len(set(ids)):
        raise ValueError("输入必须包含唯一且非空的id")

    checkpoint = args.output.with_suffix(".checkpoint.jsonl")
    manifest = args.output.with_suffix(".manifest.json")
    completed = load_checkpoint(checkpoint)
    for record_id, row in completed.items():
        if str(row.get("prompt_version") or "") != PROMPT_VERSION:
            raise ValueError(
                f"当前断点记录{record_id}使用了不同提示词；请改用新的输出文件名"
            )
    unknown_completed = set(completed) - set(ids)
    if unknown_completed:
        raise ValueError("断点文件包含当前输入中不存在的ID")

    checkpoint_completed_n = len(completed)
    reusable_rows: list[dict[str, Any]] = []
    reuse_hash = None
    reuse_ignored_n = 0
    if args.reuse_predictions is not None:
        if not args.reuse_predictions.is_file():
            raise FileNotFoundError(f"找不到复用结果：{args.reuse_predictions}")
        if args.reuse_predictions.resolve() == checkpoint.resolve():
            raise ValueError("--reuse-predictions不能指向当前输出的断点文件")
        reuse_hash = file_sha256(args.reuse_predictions)
        reusable = load_checkpoint(args.reuse_predictions)
        reuse_ignored_n = len(set(reusable) - set(ids))
        for record_id in ids:
            if record_id not in reusable:
                continue
            row = reusable[record_id]
            if str(row.get("model") or "") != args.model:
                raise ValueError(f"复用记录{record_id}使用了不同模型")
            if str(row.get("thinking") or "") != "disabled":
                raise ValueError(f"复用记录{record_id}没有关闭thinking")
            if str(row.get("prompt_version") or "") != PROMPT_VERSION:
                raise ValueError(f"复用记录{record_id}使用了不同提示词版本")
            if args.with_confidence and "confidence" not in row:
                raise ValueError(f"复用记录{record_id}不含置信度")
            if not args.with_confidence and "confidence" in row:
                raise ValueError(f"复用记录{record_id}来自置信度模式")
            if record_id in completed:
                if completed[record_id]["predicted_label"] != row["predicted_label"]:
                    raise ValueError(f"当前断点与复用结果在{record_id}上冲突")
                continue
            reusable_rows.append(row)
            completed[record_id] = row

    planned_chars = 0
    truncated_count = 0
    prepared: dict[str, tuple[str, bool]] = {}
    for record in records:
        record_id = str(record["id"])
        if record_id in completed:
            continue
        payload, truncated = compact_payload(record, args.max_input_chars)
        prepared[record_id] = (payload, truncated)
        planned_chars += len(payload)
        truncated_count += int(truncated)

    print(f"input: {args.input.resolve()}")
    print(f"input_sha256: {input_hash}")
    print(f"records: {len(records)}")
    print(f"already_completed_in_current_checkpoint: {checkpoint_completed_n}")
    print(f"reused_predictions: {len(reusable_rows)}")
    print(f"reuse_rows_ignored_not_in_input: {reuse_ignored_n}")
    print(f"completed_before_new_api_calls: {len(completed)}")
    print(f"new_calls_planned: {len(prepared)}")
    print(f"truncated_diffs_planned: {truncated_count}")
    print("diff_policy: full diff; truncation disabled")
    print(f"planned_input_characters: {planned_chars}")
    print(f"model: {args.model}")
    print(f"base_url: {args.base_url}")
    print("thinking: disabled")
    print("reasoning_effort: none")
    print(f"prompt_version: {PROMPT_VERSION}")
    print(
        "maximum_output_tokens_per_call: "
        f"{WITH_CONFIDENCE_MAX_TOKENS if args.with_confidence else LABEL_ONLY_MAX_TOKENS}"
    )
    print(f"confidence_requested: {args.with_confidence}")
    if not args.run:
        print("PREVIEW ONLY：没有调用API。确认后添加 --run。")
        return

    for row in reusable_rows:
        append_checkpoint(checkpoint, row)

    try:
        from openai import OpenAI
    except ModuleNotFoundError as exc:  # pragma: no cover
        raise SystemExit("缺少 openai：python -m pip install openai") from exc

    client = OpenAI(
        api_key=get_api_key(),
        base_url=args.base_url,
        timeout=args.timeout,
        max_retries=0,
    )
    system_prompt = (
        SYSTEM_PROMPT_WITH_CONFIDENCE
        if args.with_confidence
        else SYSTEM_PROMPT_LABEL_ONLY
    )
    parse_response = parse_with_confidence if args.with_confidence else parse_label_only
    max_tokens = (
        WITH_CONFIDENCE_MAX_TOKENS
        if args.with_confidence
        else LABEL_ONLY_MAX_TOKENS
    )
    failures: list[dict[str, Any]] = []

    for position, record in enumerate(records, 1):
        record_id = str(record["id"])
        if record_id in completed:
            continue
        payload, truncated = prepared[record_id]
        last_error = ""
        for attempt in range(1, args.max_attempts + 1):
            try:
                response = client.chat.completions.create(
                    model=args.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": payload},
                    ],
                    temperature=0,
                    max_tokens=max_tokens,
                    stream=False,
                    reasoning_effort="none",
                    extra_body={"thinking": {"type": "disabled"}},
                )
                content = str(response.choices[0].message.content or "").strip()
                label, confidence = parse_response(content)
                row: dict[str, Any] = {
                    "id": record_id,
                    "predicted_label": label,
                    "model": args.model,
                    "thinking": "disabled",
                    "prompt_version": PROMPT_VERSION,
                    "input_truncated": truncated,
                }
                if confidence is not None:
                    row["confidence"] = confidence
                usage = getattr(response, "usage", None)
                if usage is not None:
                    row["input_tokens"] = getattr(usage, "prompt_tokens", None)
                    row["output_tokens"] = getattr(usage, "completion_tokens", None)
                append_checkpoint(checkpoint, row)
                completed[record_id] = row
                print(f"[{position}/{len(records)}] {record_id}: {label}")
                break
            except Exception as exc:  # API and schema failures are retried explicitly.
                last_error = f"{type(exc).__name__}: {exc}"
                if attempt < args.max_attempts:
                    time.sleep(min(2**attempt, 8))
        else:
            failures.append({"id": record_id, "error": last_error})
            print(f"[{position}/{len(records)}] {record_id}: FAILED - {last_error}")

    if file_sha256(args.input) != input_hash:
        raise RuntimeError("运行过程中输入文件发生变化")
    if failures:
        failure_path = args.output.with_suffix(".failures.json")
        failure_path.write_text(
            json.dumps(failures, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        raise RuntimeError(
            f"仍有 {len(failures)} 条失败；已保留断点，不生成不完整Excel：{failure_path}"
        )
    if len(completed) != len(records):
        raise RuntimeError("断点记录数与输入记录数不一致")

    ordered_rows = [completed[record_id] for record_id in ids]
    export_excel(args.output, ordered_rows)
    stale_failure_path = args.output.with_suffix(".failures.json")
    if stale_failure_path.exists():
        stale_failure_path.unlink()
    audit = {
        "records": len(records),
        "unique_ids": len(set(ids)),
        "input": str(args.input.resolve()),
        "input_sha256": input_hash,
        "input_unchanged": file_sha256(args.input) == input_hash,
        "model": args.model,
        "base_url": args.base_url,
        "thinking": "disabled",
        "reasoning_effort": "none",
        "prompt_version": PROMPT_VERSION,
        "definition_source": DEFINITION_SOURCE,
        "human_labeled_examples_sent": 0,
        "model_input_fields": list(ALLOWED_FIELDS),
        "forbidden_gold_fields_sent": 0,
        "max_input_characters_per_call": args.max_input_chars or None,
        "input_truncation": "none",
        "maximum_output_tokens_per_call": max_tokens,
        "confidence_requested": args.with_confidence,
        "excel_columns": ["PR ID", "判断结果"],
        "checkpoint": str(checkpoint.resolve()),
        "reused_predictions_file": (
            str(args.reuse_predictions.resolve())
            if args.reuse_predictions is not None
            else None
        ),
        "reused_predictions_sha256": reuse_hash,
        "reused_predictions_count": len(reusable_rows),
        "new_api_calls": len(records) - checkpoint_completed_n - len(reusable_rows),
    }
    manifest.write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"完成：{len(records)} 条")
    print(f"Excel：{args.output.resolve()}")


if __name__ == "__main__":
    main()
