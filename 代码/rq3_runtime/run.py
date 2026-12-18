"""V18 context-checked bidirectional local review; no quota or diff-length gate.

Every PR first passes through the deterministic nine-indicator layer. Only
records carrying one or two unresolved semantic tasks are sent to DeepSeek.
The model receives the title, description, changed-file list and full diff,
plus the task-specific review packet. The PR ID stays in the local index.

The command is preview-only by default.  Add ``--run`` to make the planned API
calls.  Successful calls are checkpointed immediately for safe resume.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import time
from typing import Any

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.table import Table, TableStyleInfo
except ModuleNotFoundError as exc:  # pragma: no cover - environment-specific
    raise SystemExit("缺少 openpyxl：python -m pip install openpyxl") from exc

from mci_metrics import LABELS, classification_metrics
from mci_io_utils import load_records, scoring_view, sha256, write_json, write_jsonl
from mci_deepseek_review_prompt import DIFF_INPUT_POLICY, LABEL_ONLY_MAX_TOKENS, PROMPT_VERSION, SYSTEM_PROMPT_LABEL_ONLY, build_review_payload, parse_task_verification
from mci_review_routing import ROUTER_VERSION, build_semantic_review_risk
from mci_diff_evidence import diff_blocks
from mci_omission_policy import changed_paths, POLICY_VERSION
from mci_verification_gate import fusion_decision
from mci_score_prs import _predict_with_input_evidence
from mci_deterministic_proofs import PROOF_VERSION, prediction_proof
from mci_scoring import METHOD_VERSION, THRESHOLD_COMPATIBLE_METHOD_VERSIONS, score_record
from mci_api_support import append_checkpoint, get_api_key


CODE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_THRESHOLDS = Path(__file__).resolve().parent / "thresholds.json"
DEFAULT_OUTPUT = CODE_ROOT.parent / "新运行结果" / "v18_claim_focus_v5_no_pr_id_predictions.xlsx"
FORBIDDEN_GOLD_FIELDS = {
    "consensus_label",
    "gold_label",
    "annotator_1",
    "annotator_2",
    "consensus_notes",
}
API_DEFAULT_HEADERS = {"Accept-Encoding": "identity"}


def _load_verification_checkpoint(path: Path) -> dict[str, dict[str, Any]]:
    """Load V15 verifier rows without expecting a model-produced PR label."""

    if not path.exists():
        return {}
    rows: dict[str, dict[str, Any]] = {}
    for line_number, line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), 1
    ):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"V15断点第{line_number}行不是有效JSON"
            ) from exc
        if not isinstance(row, dict):
            raise ValueError(f"V15断点第{line_number}行必须是JSON对象")
        record_id = str(row.get("id") or "")
        effect = str(row.get("verification_effect") or "").lower()
        if not record_id:
            raise ValueError("V15断点包含空PR ID")
        if record_id in rows:
            raise ValueError(f"V15断点包含重复PR ID：{record_id}")
        if effect not in {"none", "partial", "misaligned"}:
            raise ValueError(f"V15断点包含无效语义核验效果：{record_id}")
        if not isinstance(row.get("task_reviews"), list):
            raise ValueError(f"V15断点缺少任务核验结果：{record_id}")
        rows[record_id] = row
    return rows


def _load_failure_fallbacks(path: Path) -> dict[str, dict[str, str]]:
    """Load rejected model reviews that must fall back to the code label."""

    if not path.exists():
        return {}
    document = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, list):
        raise ValueError("V15失败记录必须是JSON数组")
    rows: dict[str, dict[str, str]] = {}
    for item in document:
        if not isinstance(item, dict):
            raise ValueError("V15失败记录必须是JSON对象")
        record_id = str(item.get("id") or "")
        error = str(item.get("error") or "")
        if not record_id or not error:
            raise ValueError("V15失败记录缺少PR ID或错误原因")
        if record_id in rows:
            raise ValueError(f"V15失败记录包含重复PR ID：{record_id}")
        rows[record_id] = {"id": record_id, "error": error}
    return rows


def _load_thresholds(path: Path) -> dict[str, Any]:
    document = json.loads(path.read_text(encoding="utf-8"))
    required = ("claim_pass_min", "coherence_pass_min", "coverage_pass_min")
    if any(name not in document for name in required):
        raise ValueError("阈值文件缺少V3.0.3所需的三个阈值")
    if document.get("method_version") not in THRESHOLD_COMPATIBLE_METHOD_VERSIONS:
        raise ValueError("阈值文件与当前V18代码版本不兼容")
    return document


def _small_model_result(
    record: dict[str, Any], thresholds: dict[str, Any], *,
    use_core_conflict: bool = True, disabled_static_indicators=frozenset(),
    source_blocks=None,
) -> dict[str, Any]:
    """Score and classify using only the five-field label-isolated view."""

    view = scoring_view(record)
    # Parse provenance once for the new omission checks, payload and validator.
    # Legacy numeric feature extractors still retain their own parsers.
    blocks = source_blocks if source_blocks is not None else diff_blocks(
        str(view.get('diff') or ''), changed_paths(str(view.get('files_changed') or ''))
    )
    result = score_record(view, source_blocks=blocks, disabled_static_indicators=disabled_static_indicators)
    result['_source_blocks'] = blocks
    input_warnings = []
    if not str(view.get("diff") or "").strip():
        input_warnings.append("missing_diff")
    if not str(view.get("files_changed") or "").strip():
        input_warnings.append("missing_files_changed")
    label, override = _predict_with_input_evidence(
        result, view, thresholds, use_core_conflict=use_core_conflict,
    )
    result["input_warnings"] = input_warnings
    result["predicted_label"] = label
    result["prediction_override"] = override
    result['code_prediction_policy_version'] = PROOF_VERSION
    result['code_prediction_proof'] = prediction_proof(view, result, thresholds, override)
    result["semantic_review_risk"] = build_semantic_review_risk(
        result, label, input_warnings, record=view, thresholds=thresholds,
        disabled_static_indicators=disabled_static_indicators,
    )
    return result


def _final_label(
    small_label: str,
    large_review: dict[str, Any] | str,
    fusion_policy: str,
    routed: bool,
) -> tuple[str, bool, bool]:
    if not routed:
        return small_label, False, False
    if not isinstance(large_review, dict):
        raise ValueError("V18 fusion requires structured task verification")
    decision = fusion_decision(small_label, large_review)
    return decision["label"], True, decision["overridden"]


def _gate_context(small: dict[str, Any], focused_excerpt: bool) -> dict[str, Any]:
    packet = small["semantic_review_risk"].get("deepseek_review_packet") or {}
    return {
        **(packet.get("gate_context") or {}),
        "full_diff_supplied": not focused_excerpt,
    }


def _review_output_tokens(tasks):
    required = sum(len(t.get('required_block_ids') or []) for t in tasks)
    # Output evidence grows with an explicitly enumerated companion group;
    # original PR input remains complete and has no character ceiling.
    return min(8192, 512 + required * 110) if required else (LABEL_ONLY_MAX_TOKENS if len(tasks) == 2 else 512)


def _select_review_ids(ids, results, *, code_only=False):
    """Send every value-qualified local review; never fill or cap a quota."""
    if code_only:
        return [], set()
    return [pid for pid in ids if results[pid]["semantic_review_risk"]["needs_semantic_review"]], set()


def _alignment_audit_status(small, review, final_label):
    """Do not present an unreviewed reverse-risk as a verified aligned result."""
    audit = small.get('omission_policy', {}).get('alignment_reverse_audit', {})
    codes = {c['code'] for c in audit.get('unresolved_concerns', [])}
    if final_label != 'aligned':
        return 'not_aligned', sorted(codes)
    if not codes:
        return 'no_specific_reverse_signal', []  # not a proof of correctness
    reviewed = set((review.get('gate_context') or {}).get('reviewed_concern_codes') or [])
    tasks = review.get('tasks') or []
    cleared = reviewed if tasks and all(t.get('relation_verified') and t.get('effect') == 'none' for t in tasks) else set()
    pending = codes - cleared
    return ('unresolved_reverse_risk' if pending else 'specific_reverse_risks_reviewed'), sorted(pending)


def _export_excel(path: Path, rows: list[dict[str, Any]]) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "级联结果"
    headers = [
        "PR ID",
        "Claim fulfillment",
        "Change coverage",
        "Tri-source coherence",
        "核心冲突",
        "小模型结果",
        "调用大模型",
        "大模型核验状态",
        "语义核验效果",
        "证据核验通过",
        "任务核验结果",
        "大模型输入模式",
        "完整Diff回退",
        "代码回退原因",
        "最终结果",
        "融合门控原因",
        "一致反查状态",
        "待解决反查疑点",
    ]
    sheet.append(headers)
    for row in rows:
        sheet.append(
            [
                row["id"],
                row["claim_fulfillment_score"],
                row["change_coverage_score"],
                row["tri_source_coherence_score"],
                "是" if row["core_conflict"] else "否",
                row["small_prediction"],
                "是" if row["routed_to_large_model"] else "否",
                {
                    "not_routed": "代码直接完成",
                    "completed": "核验成功",
                    "fallback_to_code": "核验失败，保留代码结果",
                }[row["large_review_status"]],
                {
                    "none": "无需调整",
                    "partial": "局部问题",
                    "misaligned": "明显冲突",
                }.get(row["large_verification_effect"], ""),
                "是" if row["large_review_evidence_verified"] else "否",
                json.dumps(
                    row["large_review_tasks"], ensure_ascii=False, separators=(",", ":")
                ) if row["large_review_tasks"] else "",
                row["large_review_input_mode"],
                "是" if row["large_review_full_diff_fallback"] else "否",
                row["large_review_fallback_reason"],
                row["predicted_label"],
                row["fusion_gate"]["reason"],
                {'not_aligned': '非一致结果', 'no_specific_reverse_signal': '未检出具体反证（非正确保证）',
                 'unresolved_reverse_risk': '一致初判仍有未解决疑点',
                 'specific_reverse_risks_reviewed': '已复核本次具体疑点'}.get(row.get('alignment_audit_status'), ''),
                ', '.join(row.get('pending_alignment_checks', [])),
            ]
        )

    header_fill = PatternFill("solid", fgColor="1F4E78")
    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = Font(name="Arial", color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for row_index in range(2, sheet.max_row + 1):
        sheet.cell(row_index, 1).number_format = "@"
        for column in (2, 3, 4):
            sheet.cell(row_index, column).number_format = "0.000000"
        for column in range(5, 19):
            sheet.cell(row_index, column).alignment = Alignment(horizontal="center")
        sheet.cell(row_index, 11).alignment = Alignment(
            horizontal="left", vertical="top", wrap_text=True
        )
        sheet.cell(row_index, 14).alignment = Alignment(
            horizontal="left", vertical="top", wrap_text=True
        )
    widths = [20, 20, 19, 22, 14, 17, 16, 24, 18, 16, 55, 18, 16, 48, 17, 62, 38, 60]
    for index, width in enumerate(widths, 1):
        sheet.column_dimensions[sheet.cell(1, index).column_letter].width = width
    sheet.freeze_panes = "A2"
    sheet.sheet_view.showGridLines = False
    table = Table(displayName="GeneralCascadeResults", ref=f"A1:R{sheet.max_row}")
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


def main() -> None:
    run_started = time.perf_counter()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="待判断的PR JSON或JSONL文件")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--thresholds", type=Path, default=DEFAULT_THRESHOLDS)
    parser.add_argument("--model", default="deepseek-v4-pro")
    parser.add_argument(
        "--fusion-policy",
        choices=("verified",),
        default="verified",
        help="verified: DeepSeek只核验局部关系，最终标签由代码映射",
    )
    parser.add_argument(
        "--max-input-chars",
        type=int,
        default=0,
        help="兼容旧命令的参数，现已停用；无论取值多少都发送完整Diff，不设字符上限",
    )
    parser.add_argument("--max-attempts", type=int, choices=(1, 2), default=1,
                        help="每条最多请求次数；默认1，显式设2时重用同一完整输入")
    parser.add_argument("--timeout", type=float, default=120.0)
    parser.add_argument('--code-only', action='store_true',
                        help='明确关闭DeepSeek，全部保留代码结果；默认只转交通过局部复核价值门槛的PR，不设数量/比例配额')
    parser.add_argument(
        "--retry-failures",
        action="store_true",
        help="重新调用已有失败记录；默认保留代码结果且不再次调用",
    )
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    if not args.input.is_file():
        raise FileNotFoundError(f"找不到输入文件：{args.input}")
    if not args.thresholds.is_file():
        raise FileNotFoundError(f"找不到阈值文件：{args.thresholds}")
    if args.output.suffix.lower() != ".xlsx":
        raise ValueError("--output 必须是.xlsx文件")
    if args.max_attempts < 1:
        raise ValueError("--max-attempts 至少为1")
    if args.timeout <= 0:
        raise ValueError("--timeout 必须大于0")

    checkpoint = args.output.with_suffix(".checkpoint.jsonl")
    state_path = args.output.with_suffix(".checkpoint_state.json")
    predictions_path = args.output.with_suffix(".jsonl")
    metrics_path = args.output.with_suffix(".metrics.json")
    manifest_path = args.output.with_suffix(".manifest.json")
    failure_path = args.output.with_suffix(".failures.json")
    attempt_path = args.output.with_suffix('.attempts.jsonl')
    final_outputs = (args.output, predictions_path, metrics_path, manifest_path)
    if any(path.exists() for path in final_outputs) and not args.force:
        raise FileExistsError("结果文件已经存在；确认覆盖时请添加 --force")

    input_hash = sha256(args.input)
    thresholds_hash = sha256(args.thresholds)
    thresholds = _load_thresholds(args.thresholds)
    records = load_records(args.input)
    if not records:
        raise ValueError("输入文件没有PR记录")
    ids = [str(record.get("id") or "") for record in records]
    if not all(ids) or len(ids) != len(set(ids)):
        raise ValueError("输入记录必须包含唯一且非空的id")

    small_results: dict[str, dict[str, Any]] = {}
    for record_id, record in zip(ids, records):
        small_results[record_id] = _small_model_result(record, thresholds)
    routed_ids, budget_skipped = _select_review_ids(ids, small_results, code_only=args.code_only)

    state = {
        "input_sha256": input_hash,
        "thresholds_sha256": thresholds_hash,
        "model": args.model,
        "method_version": METHOD_VERSION,
        "prompt_version": PROMPT_VERSION,
        "router_version": ROUTER_VERSION,
        'code_prediction_policy_version': PROOF_VERSION,
        "diff_input_policy": DIFF_INPUT_POLICY,
        "fusion_policy": args.fusion_policy,
        "retry_policy": "same_full_payload_only",
        "max_attempts": args.max_attempts,
        "timeout": args.timeout,
        'review_selection_policy': 'local-value-no-quota-v1',
        'code_only': args.code_only,
        "routed_ids": routed_ids,
    }
    if state_path.exists():
        saved_state = json.loads(state_path.read_text(encoding="utf-8"))
        if saved_state != state:
            raise ValueError(
                "现有断点属于不同输入、阈值、模型、复核门槛或输入规则；请改用新的输出文件名"
            )

    completed = _load_verification_checkpoint(checkpoint)
    if any(row.get("prompt_version") != PROMPT_VERSION for row in completed.values()):
        raise ValueError("断点文件使用了不同的DeepSeek提示词版本")
    if set(completed) - set(routed_ids):
        raise ValueError("断点文件含有本次不应路由的ID")
    existing_failures = (
        {} if args.retry_failures else _load_failure_fallbacks(failure_path)
    )
    existing_failures = {
        record_id: row
        for record_id, row in existing_failures.items()
        if record_id not in completed
    }
    if set(existing_failures) - set(routed_ids):
        raise ValueError("失败记录含有本次不应路由的ID")
    prepared: dict[str, tuple[str, bool]] = {}
    planned_chars = 0
    planned_truncated = 0
    record_by_id = dict(zip(ids, records))
    for record_id in routed_ids:
        if record_id in completed or record_id in existing_failures:
            continue
        payload, truncated = build_review_payload(
            record_by_id[record_id],
            small_results[record_id]["semantic_review_risk"],
            args.max_input_chars,
            evidence_mode="full",
            source_blocks=small_results[record_id].get('_source_blocks'),
        )
        prepared[record_id] = (payload, truncated)
        planned_chars += len(payload)
        planned_truncated += int(truncated)

    print(f"input: {args.input.resolve()}")
    print(f"records: {len(records)}")
    print(f"small_aligned: {sum(small_results[i]['predicted_label'] == 'aligned' for i in ids)}")
    print(f"small_partial: {sum(small_results[i]['predicted_label'] == 'partial' for i in ids)}")
    print(f"small_misaligned: {sum(small_results[i]['predicted_label'] == 'misaligned' for i in ids)}")
    print(f"semantic_review_routed: {len(routed_ids)}")
    print(f'value_qualified_reviews: {sum(s["semantic_review_risk"]["needs_semantic_review"] for s in small_results.values())}')
    print('review_selection_policy: localized unresolved relation with possible label change; no count/proportion quota')
    print(f'routed_code_partial: {sum(small_results[i]["predicted_label"] == "partial" for i in routed_ids)}')
    print(f"already_completed_large_calls: {len(completed)}")
    print(f"existing_failures_falling_back_to_code: {len(existing_failures)}")
    print(f"new_large_calls_planned: {len(prepared)}")
    print(f"focused_diff_packets_planned: {planned_truncated}")
    print("diff_policy: full diff; no length gate or truncation")
    if args.max_input_chars:
        print("--max-input-chars is deprecated and ignored; full diff is preserved")
    print(f"first_stage_input_characters: {planned_chars}")
    print(f"fusion_policy: {args.fusion_policy}")
    print(f"model: {args.model}")
    print("thinking: disabled")
    print("confidence_requested: false")
    print(f"prompt_version: {PROMPT_VERSION}")
    print(f"max_requests_per_record: {args.max_attempts}")
    print("retry_policy: same full payload; no input truncation")
    print("model_input: localized unresolved relation or enumerated companion recovery; no whole-PR reclassification")
    print("model_output: constrained task answers + verifiable path/quote; no PR label")
    print("progress_note: terminal final=aligned/partial/misaligned is the PR label")
    if not args.run:
        print("PREVIEW ONLY：没有调用API。确认后添加 --run。")
        return

    args.output.parent.mkdir(parents=True, exist_ok=True)
    if not state_path.exists():
        write_json(state_path, state)

    client = None
    if prepared:
        try:
            from openai import OpenAI
        except ModuleNotFoundError as exc:  # pragma: no cover
            raise SystemExit("缺少 openai：python -m pip install openai") from exc
        client = OpenAI(
            api_key=get_api_key(),
            base_url="https://api.deepseek.com",
            timeout=args.timeout,
            max_retries=0,
            default_headers=API_DEFAULT_HEADERS,
        )
    failures: list[dict[str, str]] = list(existing_failures.values())
    api_calls_this_run = 0
    api_input_characters_this_run = 0
    api_elapsed_seconds_this_run = 0.0
    verification_started = time.perf_counter()
    for position, record_id in enumerate(routed_ids, 1):
        if record_id in completed or record_id in existing_failures:
            continue
        focused_payload, focused_excerpt = prepared[record_id]
        last_error = ""
        for attempt in range(1, args.max_attempts + 1):
            audit_id = f'{record_id}:{time.time_ns()}'
            received = False
            try:
                evidence_mode = "full"
                payload = focused_payload
                if client is None:  # pragma: no cover - guarded by prepared
                    raise RuntimeError("DeepSeek client was not initialized")
                api_calls_this_run += 1
                api_input_characters_this_run += len(payload)
                request_started = time.perf_counter()
                try:
                    response = client.chat.completions.create(
                        model=args.model,
                        messages=[
                            {"role": "system", "content": SYSTEM_PROMPT_LABEL_ONLY},
                            {"role": "user", "content": payload},
                        ],
                        temperature=0,
                        max_tokens=_review_output_tokens(json.loads(payload)['review']['tasks']),
                        stream=False,
                        extra_body={"thinking": {"type": "disabled"}},
                    )
                finally:
                    api_elapsed_seconds_this_run += time.perf_counter() - request_started
                content = str(response.choices[0].message.content or "").strip()
                finish_reason = getattr(response.choices[0], 'finish_reason', None)
                append_checkpoint(attempt_path, {
                    'id': record_id, 'audit_id': audit_id, 'attempt': attempt,
                    'prompt_version': PROMPT_VERSION, 'status': 'received',
                    'raw_response': content, 'finish_reason': finish_reason,
                    'input_characters': len(payload), 'request_seconds': round(time.perf_counter() - request_started, 3),
                })
                received = True
                review_packet = small_results[record_id]["semantic_review_risk"].get(
                    "deepseek_review_packet"
                ) or {"tasks": []}
                parsed_review = parse_task_verification(
                    content,
                    list(review_packet.get("tasks", [])),
                    record_by_id[record_id],
                    supplied_diff=json.loads(payload)["pr"]["diff"],
                    evidence_index=json.loads(payload)['review']['evidence_index'],
                    source_blocks=small_results[record_id].get('_source_blocks'),
                )
                append_checkpoint(attempt_path, {
                    'id': record_id, 'audit_id': audit_id, 'attempt': attempt,
                    'status': 'validated',
                    'task_validation': [{k: t.get(k) for k in ('indicator', 'model_answer', 'answer', 'validation_reasons', 'relation_verified')}
                                        for t in parsed_review['tasks']],
                })
                verification_effect = parsed_review["verification_effect"]
                result: dict[str, Any] = {
                    "id": record_id,
                    "verification_effect": verification_effect,
                    "task_reviews": parsed_review["tasks"],
                    "evidence_verified": parsed_review["evidence_verified"],
                    "model": args.model,
                    "prompt_version": PROMPT_VERSION,
                    "thinking": "disabled",
                    "input_truncated": bool(focused_excerpt),
                    "input_mode": evidence_mode,
                    "focused_evidence_used": bool(focused_excerpt),
                    "full_diff_fallback": False,  # full evidence is the first request, not a fallback
                    "gate_context": _gate_context(small_results[record_id], focused_excerpt),
                    'raw_response': content,
                    'finish_reason': finish_reason,
                    'audit_id': audit_id,
                }
                small_label = str(
                    small_results[record_id]["predicted_label"]
                )
                resulting_label, _, overridden = _final_label(
                    small_label,
                    {
                        "tasks": parsed_review["tasks"],
                        "gate_context": result["gate_context"],
                    },
                    "verified",
                    True,
                )
                result["code_prediction"] = small_label
                result["resulting_prediction"] = resulting_label
                result["code_prediction_overridden"] = overridden
                result["fusion_gate"] = fusion_decision(
                    small_label, {"tasks": parsed_review["tasks"], "gate_context": result["gate_context"]}
                )
                usage = getattr(response, "usage", None)
                if usage is not None:
                    result["input_tokens"] = getattr(usage, "prompt_tokens", None)
                    result["output_tokens"] = getattr(usage, "completion_tokens", None)
                append_checkpoint(checkpoint, result)
                completed[record_id] = result
                print(
                    f"[{position}/{len(routed_ids)}] {record_id}: "
                    f"final={resulting_label}; code={small_label} ({evidence_mode})"
                )
                break
            except Exception as exc:
                last_error = f"{type(exc).__name__}: {exc}"
                append_checkpoint(attempt_path, {
                    'id': record_id, 'audit_id': audit_id, 'attempt': attempt,
                    'status': 'validation_error' if received else 'api_error', 'error': last_error,
                })
                if attempt < args.max_attempts:
                    time.sleep(min(2**attempt, 8))
        else:
            failures.append({"id": record_id, "error": last_error})
            print(f"[{position}/{len(routed_ids)}] {record_id}: FAILED - {last_error}")

    if failures:
        write_json(failure_path, failures)
        print(f"Warning: {len(failures)}条核验失败，按规则保留代码结果")
    elif failure_path.exists():
        failure_path.unlink()
    failure_by_id = {row["id"]: row for row in failures}
    covered_routed_ids = set(completed) | set(failure_by_id)
    if covered_routed_ids != set(routed_ids):
        missing = sorted(set(routed_ids) - covered_routed_ids)
        raise RuntimeError(f"仍有{len(missing)}条路由记录没有结果或回退记录")

    output_rows: list[dict[str, Any]] = []
    for record_id in ids:
        small = small_results[record_id]
        verification_effect = (
            str(completed[record_id]["verification_effect"]).lower()
            if record_id in completed
            else ""
        )
        large_review = (
            {
                "verification_effect": verification_effect,
                "tasks": completed[record_id].get("task_reviews", []),
                "gate_context": completed[record_id].get("gate_context", {}),
            }
            if record_id in completed
            else {}
        )
        final, routed, overridden = _final_label(
            str(small["predicted_label"]),
            large_review,
            args.fusion_policy,
            record_id in routed_ids,
        )
        review_packet = small["semantic_review_risk"].get(
            "deepseek_review_packet"
        ) or {"tasks": []}
        if record_id in completed:
            review_status = "completed"
        elif record_id in failure_by_id:
            review_status = "fallback_to_code"
        else:
            review_status = "not_routed"
        audit_status, pending_checks = _alignment_audit_status(small, large_review, final)
        output_rows.append(
            {
                "id": record_id,
                "claim_fulfillment_score": small["claim_fulfillment_score"],
                "change_coverage_score": small["change_coverage_score"],
                "tri_source_coherence_score": small["tri_source_coherence_score"],
                "core_conflict": bool(small.get("core_conflict")),
                "small_prediction": small["predicted_label"],
                'code_prediction_policy_version': PROOF_VERSION,
                'code_prediction_proof': small.get('code_prediction_proof'),
                'omission_policy': small.get('omission_policy', {}),
                'alignment_audit_status': audit_status,
                'pending_alignment_checks': pending_checks,
                'review_budget_skipped': record_id in budget_skipped,
                'review_value_rejection': small['semantic_review_risk'].get('review_value_rejection'),
                'targeted_recovery_audit': small['semantic_review_risk'].get('targeted_recovery_audit', {}),
                'localized_review_option_count': small['semantic_review_risk'].get('localized_option_count', 0),
                "routed_to_large_model": routed,
                "large_review_status": review_status,
                "large_verification_effect": verification_effect,
                "large_review_evidence_verified": bool(
                    completed.get(record_id, {}).get("evidence_verified", False)
                ),
                'large_review_relation_verified': bool(
                    record_id in completed and completed[record_id].get('task_reviews')
                    and all(t.get('relation_verified') for t in completed[record_id]['task_reviews'])
                ),
                'large_review_finish_reason': completed.get(record_id, {}).get('finish_reason'),
                "large_review_tasks": list(
                    completed.get(record_id, {}).get("task_reviews", [])
                ),
                "large_review_input_mode": str(
                    completed.get(record_id, {}).get("input_mode", "")
                ),
                "large_review_full_diff_fallback": bool(
                    completed.get(record_id, {}).get("full_diff_fallback", False)
                ),
                "large_review_fallback_reason": str(
                    failure_by_id.get(record_id, {}).get("error", "")
                ),
                "small_model_overridden": overridden,
                "fusion_gate": (
                    fusion_decision(str(small["predicted_label"]), large_review)
                    if record_id in completed
                    else {
                        "label": small["predicted_label"], "overridden": False,
                        "reason": "review_failed_preserve_code" if record_id in failure_by_id else
                                  ('review_disabled_code_only' if args.code_only else 'code_direct_no_review'),
                    }
                ),
                "semantic_review_reason_codes": small["semantic_review_risk"].get(
                    "reason_codes", []
                ),
                "deepseek_task_indicators": [
                    task.get("indicator") for task in review_packet.get("tasks", [])
                ],
                "predicted_label": final,
            }
        )

    hashes_after = {
        "input": sha256(args.input),
        "thresholds": sha256(args.thresholds),
    }
    hashes_before = {"input": input_hash, "thresholds": thresholds_hash}
    manifest: dict[str, Any] = {
        "records": len(records),
        "input": str(args.input.resolve()),
        "thresholds": {
            name: thresholds[name]
            for name in (
                "claim_pass_min",
                "coherence_pass_min",
                "coverage_pass_min",
            )
        },
        "small_model": METHOD_VERSION,
        "large_model": args.model,
        "prompt_version": PROMPT_VERSION,
        "router_version": ROUTER_VERSION,
        'code_prediction_policy_version': PROOF_VERSION,
        "diff_input_policy": DIFF_INPUT_POLICY,
        'omission_policy_version': POLICY_VERSION,
        'local_diff_character_budget': None,
        'whole_pr_diff_character_budget': None,
        'five_code_check_modules': ['input_evidence', 'change_grouping', 'specific_facts', 'description_coverage', 'omission_boundary'],
        "route_when": "localized unresolved relation or coverage-only enumerated companion recovery after other code checks pass; no whole-PR automatic recovery; no length gate or quota",
        'review_selection_policy': 'local-value-no-quota-v1',
        'code_only': args.code_only,
        'candidate_review_records': sum(s['semantic_review_risk']['needs_semantic_review'] for s in small_results.values()),
        'review_value_rejection_counts': dict(Counter(s['semantic_review_risk'].get('review_value_rejection') for s in small_results.values() if not s['semantic_review_risk']['needs_semantic_review'])),
        'targeted_recovery_rejection_counts': dict(Counter(s['semantic_review_risk'].get('targeted_recovery_audit', {}).get('reason') for s in small_results.values() if s['semantic_review_risk'].get('targeted_recovery_audit', {}).get('reason'))),
        'reviews_skipped_by_budget': len(budget_skipped),
        'reviewed_code_partial': sum(small_results[i]['predicted_label'] == 'partial' for i in routed_ids),
        'routed_task_counts': dict(Counter(len((small_results[i]['semantic_review_risk'].get('deepseek_review_packet') or {}).get('tasks', [])) for i in routed_ids)),
        'omission_concern_counts': dict(Counter(c['code'] for s in small_results.values() for c in s.get('omission_policy', {}).get('unresolved_concerns', []))),
        'alignment_audit_status_counts': dict(Counter(row['alignment_audit_status'] for row in output_rows)),
        'attempt_log': str(attempt_path.resolve()),
        "fusion_policy": args.fusion_policy,
        "routed_n": len(routed_ids),
        "route_rate": len(routed_ids) / len(records),
        "large_model_routed_records": len(routed_ids),
        "large_model_api_calls_this_run": api_calls_this_run,
        "large_model_input_characters_this_run": api_input_characters_this_run,
        "input_character_metric": "user payload characters; excludes system prompt",
        "large_model_api_seconds_this_run": round(api_elapsed_seconds_this_run, 3),
        "verification_elapsed_seconds_this_run": round(time.perf_counter() - verification_started, 3),
        "elapsed_seconds_before_export": round(time.perf_counter() - run_started, 3),
        "retry_policy": "same_full_payload_only",
        "max_requests_per_record": args.max_attempts,
        "timeout_seconds": args.timeout,
        "large_model_retry_calls_this_run": max(0, api_calls_this_run - len(prepared)),
        "large_model_successful_reviews": len(completed),
        "large_model_failed_reviews": len(failure_by_id),
        'task_validation_reason_counts': dict(Counter(
            reason for review in completed.values() for task in review.get('task_reviews', [])
            for reason in task.get('validation_reasons', [])
        )),
        'tasks_with_verified_relations': sum(
            bool(t.get('relation_verified')) for review in completed.values() for t in review.get('task_reviews', [])
        ),
        "large_model_failure_policy": "retain deterministic code prediction",
        "thinking": "disabled",
        "confidence_requested": False,
        "model_input_fields": [
            "pr.title",
            "pr.description",
            "pr.files_changed",
            "pr.diff",
            "review.provisional_evidence",
            "review.tasks[1..2]",
        ],
        "model_input_strategy": (
            "indexed diff blocks; full bounded diff for whole-PR recovery; uncertain preserves code; "
            "errors never expand to full diff; retries disabled by default"
        ),
        "model_output_contract": (
            "per-task constrained answer + exact path/quote; no model label, "
            "severity, or core status"
        ),
        "final_label_owner": "deterministic code",
        "model_evidence_verified_before_fusion": args.fusion_policy == "verified",
        "code_resolved_indicators_sent": False,
        "forbidden_gold_fields_sent": 0,
        "inputs_unchanged": hashes_before == hashes_after,
        "input_sha256_before": hashes_before,
        "input_sha256_after": hashes_after,
        "output_label_distribution": dict(
            Counter(row["predicted_label"] for row in output_rows)
        ),
    }

    gold_values = [
        str(record.get("consensus_label") or "").lower() for record in records
    ]
    valid_gold_count = sum(label in LABELS for label in gold_values)
    if valid_gold_count not in (0, len(records)):
        raise ValueError("人工标签必须全部存在或全部不存在，不能只标注部分记录")
    if valid_gold_count == len(records):
        manifest["evaluation_metrics"] = classification_metrics(
            gold_values,
            [row["predicted_label"] for row in output_rows],
        )

    write_jsonl(predictions_path, output_rows)
    if "evaluation_metrics" in manifest:
        write_json(metrics_path, manifest["evaluation_metrics"])
    elif metrics_path.exists() and args.force:
        metrics_path.unlink()
    _export_excel(args.output, output_rows)
    manifest["total_elapsed_seconds_this_run"] = round(time.perf_counter() - run_started, 3)
    write_json(manifest_path, manifest)

    print(
        f"完成：{len(records)}条PR，路由大模型{len(routed_ids)}条，"
        f"核验成功{len(completed)}条，代码回退{len(failure_by_id)}条"
    )
    print(
        f"本次实际API请求{api_calls_this_run}次，"
        f"输入字符{api_input_characters_this_run}"
    )
    if "evaluation_metrics" in manifest:
        metrics = manifest["evaluation_metrics"]
        print(f"Accuracy: {metrics['accuracy']:.6f}")
        print(f"Macro-F1: {metrics['macro_f1']:.6f}")
        print(f"Balanced accuracy: {metrics['balanced_accuracy']:.6f}")
    print(f"Excel: {args.output.resolve()}")


if __name__ == "__main__":
    main()
