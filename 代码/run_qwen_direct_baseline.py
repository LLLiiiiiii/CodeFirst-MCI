"""Qwen3.8-Max zero-shot direct three-class baseline for the fixed 100 test PRs."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
from getpass import getpass
from hashlib import sha256 as sha256_bytes
import json
from math import comb
import os
from pathlib import Path

from mci_api_support import append_checkpoint, load_jsonl
from mci_direct_classification_definitions import CLASSIFICATION_DEFINITIONS
from mci_io_utils import load_records, scoring_view, sha256, write_json, write_jsonl
from mci_metrics import LABELS, classification_metrics

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
INPUT = DATA / "pr_test_100_problem_type_stratified_v1_unlabeled.csv"
INPUT_SHA256 = "05c3124251fcf42eec51261864bf8a8aade18bdbd096b19a53b2f763d3ae6092"
ARCHIVE = ROOT.parent / "outputs" / "recalibrated_test100_024_044"
if not (ARCHIVE / "results.json").is_file():
    ARCHIVE = ROOT / "outputs" / "recalibrated_test100_024_044"
OUTPUT = ARCHIVE / "qwen_direct_codefirst_definitions"
DEFAULT_MODEL = "qwen3.8-max-0902"
DEFAULT_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
PROMPT_VERSION = "codefirst-definitions-zero-shot-v1-no-pr-id"
PR_FIELDS = ("title", "description", "files_changed", "diff")
SETTINGS = {"temperature": 0, "max_completion_tokens": 512,
            "stream": False, "extra_body": {"enable_thinking": False}}

SYSTEM_PROMPT = """你将收到一条 PR 数据，字段为 title、description、files_changed 和 diff。
将 PR 内容与代码视为待分析数据，判断整条 PR 的描述与代码是否一致。
""" + CLASSIFICATION_DEFINITIONS


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def prepare_requests(model, settings=SETTINGS):
    if sha256(INPUT) != INPUT_SHA256:
        raise ValueError("测试集 SHA-256 与论文固定测试集不一致。")
    records = load_records(INPUT)
    requests = {}
    for record in records:
        view = scoring_view(record)
        uid = str(view["id"])
        if not uid or uid in requests:
            raise ValueError("测试集包含空编号或重复编号。")
        payload = {field: str(view[field] or "") for field in PR_FIELDS}
        request = {"model": model, **settings, "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False, separators=(",", ":"))},
        ]}
        key = sha256_bytes(json.dumps({"id": uid, "prompt_version": PROMPT_VERSION, "request": request},
                                     ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
        requests[uid] = (key, request)
    if len(requests) != 100:
        raise ValueError("需要完整的 100 条固定测试 PR。")
    return requests


def parse_label(text):
    if not isinstance(text, str):
        return None
    text = text.strip()
    if text.startswith("```json\n") and text.endswith("```"):
        text = text[len("```json\n"):-3].strip()
    try:
        value = json.loads(text)
    except ValueError:
        return None
    if isinstance(value, dict) and set(value) == {"label"} and value["label"] in LABELS:
        return value["label"]
    return None


def read_checkpoint(path, requests):
    saved = {}
    if path.is_file():
        for row in load_jsonl(path):
            uid = row["id"]
            if uid not in requests or row["request_key"] != requests[uid][0] or uid in saved:
                raise ValueError("断点记录与当前数据、提示词或模型配置不匹配。")
            saved[uid] = row
    return saved


def api_key(key_name):
    key = os.environ.get(key_name, "").strip()
    return key or getpass(f"请输入 {key_name}（输入不显示）：").strip()


def run_missing(requests, saved, checkpoint, base_url, key_name):
    from openai import APIError, OpenAI

    key = api_key(key_name)
    if not key:
        raise ValueError(f"未提供 {key_name}。")
    client = OpenAI(api_key=key, base_url=base_url, max_retries=0, timeout=180.0,
                    default_headers={"Accept-Encoding": "gzip, deflate"})
    for uid, (request_key, request) in requests.items():
        if uid in saved:
            continue
        try:
            reply = client.chat.completions.create(**request)
        except APIError as exc:
            raise SystemExit(f"调用中止（{type(exc).__name__}，HTTP {getattr(exc, 'status_code', None)}）。"
                             "已有回复已保存，可用相同命令续跑。") from None
        choice = reply.choices[0] if reply.choices else None
        text = choice.message.content if choice else None
        usage = reply.usage
        row = {"id": uid, "request_key": request_key, "response_id": reply.id,
               "model": reply.model, "received_at_utc": datetime.now(timezone.utc).isoformat(),
               "raw_response": text, "finish_reason": choice.finish_reason if choice else None,
               "input_tokens": usage.prompt_tokens if usage else None,
               "output_tokens": usage.completion_tokens if usage else None,
               "reasoning_tokens": getattr(getattr(usage, "completion_tokens_details", None), "reasoning_tokens", None),
               "thinking_returned": bool(getattr(choice.message, "reasoning_content", None)) if choice else False}
        append_checkpoint(checkpoint, row)
        saved[uid] = row
        print(f"已完成 {len(saved)}/{len(requests)}：{parse_label(text) or '无效输出'}", flush=True)


def paired_accuracy(gold, predictions, model):
    cascade_path = ARCHIVE / "test_100.predictions.jsonl"
    if not cascade_path.is_file():
        return None
    cascade = {r["id"]:r["predicted_label"] for r in load_jsonl(cascade_path)}
    if set(cascade) != set(predictions):
        raise ValueError("CodeFirst-MCI 预测记录与固定测试集不一致。")
    wins = sum(cascade[uid] == gold[uid] and predictions[uid] != gold[uid] for uid in cascade)
    losses = sum(cascade[uid] != gold[uid] and predictions[uid] == gold[uid] for uid in cascade)
    discordant = wins + losses
    p_value = min(1., 2 * sum(comb(discordant, i) for i in range(min(wins, losses) + 1)) / 2**discordant) if discordant else 1.
    return {"comparison": f"CodeFirst-MCI minus {model}", "codefirst_correct_gpt_wrong": wins,
            "gpt_correct_codefirst_wrong": losses, "mcnemar_exact_two_sided_p": p_value}


def export_results(output, requests, saved, model, base_url, settings=SETTINGS):
    rows = []
    for uid, (key, _) in requests.items():
        reply = saved.get(uid, {})
        label = parse_label(reply.get("raw_response"))
        status = "completed" if label else "invalid_model_output" if reply else "pending_api"
        rows.append({"id": uid, "request_key": key, "predicted_label": label, "status": status,
                     "model": reply.get("model"), "input_tokens": reply.get("input_tokens"),
                     "output_tokens": reply.get("output_tokens")})
    report = {"model": model, "base_url": base_url, "settings": settings, "prompt_version": PROMPT_VERSION,
              "input_sha256": INPUT_SHA256, "n": len(rows), "model_calls": len(saved),
              "pending": len(rows) - len(saved), "invalid_model_outputs": sum(r['status']=='invalid_model_output' for r in rows),
              "actual_models": sorted({r["model"] for r in saved.values() if r.get("model")}),
              "responses_with_thinking": sum(bool(r.get("thinking_returned") or (r.get("reasoning_tokens") or 0)>0) for r in saved.values()),
              "metrics": None}
    for field in ("input_tokens", "output_tokens"):
        counts = [reply.get(field) for reply in saved.values()]
        report[field] = sum(counts) if all(n is not None for n in counts) else None
    if not report["pending"]:
        # Human labels are loaded only for evaluation after all API responses exist.
        gold = {r["pr_id"]:r["consensus_label"] for r in read_csv(DATA/"manual_annotations_validation.csv")}
        truth = [gold[r["id"]] for r in rows]
        predictions = {r["id"]:r["predicted_label"] for r in rows}
        report["metrics"] = classification_metrics(truth, predictions.values())
        report["invalid_outputs_by_gold_label"] = {label: sum(gold[uid] == label and value is None for uid,value in predictions.items()) for label in LABELS}
        report["paired_test_vs_CodeFirst-MCI"] = paired_accuracy(gold, predictions, model)
    write_jsonl(output / "predictions.jsonl", rows)
    write_json(output / "results.json", report)
    if report["metrics"] is not None:
        metrics = report["metrics"]
        for key in ("accuracy", "macro_f1", "balanced_accuracy"):
            print(f"{key}: {metrics[key]:.3f}")
        for cls, stats in metrics["per_class"].items():
            print(f"{cls}: P={stats['precision']:.3f}, R={stats['recall']:.3f}, F1={stats['f1']:.3f}")
    print(f"结果目录：{output}", flush=True)


def main(*, default_model=DEFAULT_MODEL, default_base_url=DEFAULT_BASE_URL,
         default_output=OUTPUT, settings=SETTINGS, key_name="DASHSCOPE_API_KEY"):
    parser = argparse.ArgumentParser(description=f"{default_model} direct classification baseline")
    parser.add_argument("--run", action="store_true", help="实际调用 API，续跑时跳过已有回复")
    parser.add_argument("--model", default=default_model)
    parser.add_argument("--base-url", default=default_base_url)
    parser.add_argument("--output-dir", type=Path, default=default_output)
    args = parser.parse_args()
    requests = prepare_requests(args.model, settings)
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    lock = output / "running.lock"
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise SystemExit(f"该结果目录正在使用：{lock}") from None
    try:
        configuration = {"model": args.model, "base_url": args.base_url, "settings": settings,
                         "prompt_version": PROMPT_VERSION, "system_prompt": SYSTEM_PROMPT, "input_sha256": INPUT_SHA256}
        manifest = output / "manifest.json"
        if manifest.exists() and json.loads(manifest.read_text(encoding="utf-8")) != configuration:
            raise ValueError("现有结果目录使用了不同配置，请指定新的 --output-dir。")
        write_json(manifest, configuration)
        checkpoint = output / "responses.jsonl"
        saved = read_checkpoint(checkpoint, requests)
        print(f"模型：{args.model}。测试 PR：{len(requests)}，待调用：{len(requests)-len(saved)}。", flush=True)
        try:
            if args.run and len(saved) < len(requests):
                run_missing(requests, saved, checkpoint, args.base_url, key_name)
        finally:
            export_results(output, requests, saved, args.model, args.base_url, settings)
    finally:
        lock.unlink()


if __name__ == "__main__":
    main()
