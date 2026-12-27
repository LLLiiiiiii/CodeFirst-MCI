"""Stable diff-block provenance, independent of a lossy unique-file list."""

from __future__ import annotations

import re
import json
from typing import Any


def changed_text(text: str) -> str:
    return "\n".join(
        line[1:] for line in text.splitlines()
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---"))
    )


def contains(text: str, quote: str) -> bool:
    # Whitespace may vary; case, versions, signs and literals must not.
    quote = re.sub(r"\s+", " ", quote).strip()
    return bool(quote and quote in re.sub(r"\s+", " ", text).strip())


def diff_blocks(diff: str, paths: list[str]) -> list[dict[str, Any]]:
    """Keep every revision/segment; never infer commit order or cancel edits."""
    pieces = diff.split("---FILE---")
    positional = len(pieces) == len(paths) and len(set(paths)) == len(paths)
    blocks: list[dict[str, Any]] = []
    for segment, piece in enumerate(pieces):
        # A segment may itself be a normal multi-file Git patch.
        git_patches = re.split(r"(?m)(?=^diff --git )", piece)
        git_patches = [p for p in git_patches if p.strip()]
        for patch_index, patch in enumerate(git_patches):
            match = re.search(r"(?m)^\+\+\+ b/(.+)$", patch)
            if not match:
                match = re.search(r"(?m)^diff --git a/.+ b/(.+)$", patch)
            explicit_path = match.group(1).strip() if match else ""
            source_header = re.search(r'(?m)^---SOURCE-FILE (.+)---$', patch)
            if source_header:
                try:
                    value = json.loads(source_header.group(1))
                    if isinstance(value, str):
                        explicit_path = value
                except json.JSONDecodeError:
                    pass
            if explicit_path:
                path, binding = (explicit_path, "explicit_header") if explicit_path in paths else ("", "header_outside_file_list")
            elif len(paths) == 1:
                path, binding = paths[0], "single_file"
            elif positional:
                path, binding = paths[segment], "positional"
            else:
                path, binding = "", "unknown_file"
            hunks = re.split(r"(?m)(?=^@@(?:\s|$))", patch)
            for hunk_index, hunk in enumerate(hunks):
                if not changed_text(hunk).strip():
                    continue
                blocks.append({
                    "id": f"S{segment + 1:04d}-P{patch_index + 1:02d}-H{hunk_index + 1:04d}",
                    "path": path, "binding": binding, "text": hunk.strip('\r\n'),
                })
    return blocks


def verify_block_quote(block: dict[str, Any], quote: str) -> bool:
    """Match contiguous code on ONE diff side, tolerating only line indentation.

    Missing diff '+'/'-' prefixes are presentation differences, not invented
    code. Never join deleted and added statements into one imagined program,
    collapse whitespace inside literals, or accept context-only evidence.
    """
    quote = str(quote or '').strip()
    if not 6 <= len(quote) <= 240:
        return False
    # If a visible multi-line string delimiter occurs, don't normalize its
    # internal indentation. This is deliberately conservative for partial hunks.
    literal_sensitive = any(len(re.findall(r'(?<!\\)`', s)) % 2 or s.count('\"\"\"') % 2 or s.count("'''" ) % 2
                            for s in block['text'].splitlines())
    canon = (lambda s: s) if literal_sensitive else (lambda s: s.strip())
    wanted = [canon(s) for s in quote.splitlines()]
    old, new, raw = [], [], []
    for line in block['text'].splitlines():
        if line.startswith(('+++', '---', '@@', 'diff --git', '\\ No newline')):
            continue
        if line.startswith(('+', '-')):
            item = (canon(line[1:]), True)
            (new if line[0] == '+' else old).append(item)
            raw.append((canon(line), True))
        elif line.startswith(' '):
            item = (canon(line[1:]), False)
            old.append(item)
            new.append(item)
            raw.append((canon(line), False))

    def matches(rows):
        for start in range(len(rows) - len(wanted) + 1):
            window = rows[start:start + len(wanted)]
            if not any(changed for _, changed in window):
                continue
            if len(wanted) == 1:
                if wanted[0] and wanted[0] in window[0][0]:
                    return True
            elif (window[0][0].endswith(wanted[0]) and window[-1][0].startswith(wanted[-1])
                  and all(row[0] == value for row, value in zip(window[1:-1], wanted[1:-1]))):
                return True
        return False

    # Raw-diff quotations remain supported, but ordinary unprefixed code must
    # match the old or new side rather than cross a deletion/addition boundary.
    raw_quote = all(not s or s.startswith(('+', '-', ' ')) for s in quote.splitlines())
    return matches(old) or matches(new) or (raw_quote and matches(raw))
