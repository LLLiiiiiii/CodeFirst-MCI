"""Label-isolating input/output helpers for deterministic V3.0.3."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from mci_base_io import ALLOWED_SCORING_FIELDS, load_records as _load_json_records, scoring_view, sha256, write_json, write_jsonl


def load_records(path: Path) -> list[dict[str, Any]]:
    """Load CSV, JSON, or JSONL without exposing labels to the scorer.

    CSV is read with ``utf-8-sig`` so files produced for Excel on Windows are
    accepted without leaving a byte-order mark in the first column name.
    Unknown columns may be present, but ``scoring_view`` still forwards only
    the five audited scoring fields.
    """

    if path.suffix.lower() != ".csv":
        return _load_json_records(path)

    # The dataset contains very large PR diffs.  The csv module otherwise
    # rejects any single field above its small platform default (~128 KiB).
    # This is an input allowance, not a truncation limit.
    csv.field_size_limit(1024 * 1024 * 1024)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = set(reader.fieldnames or ())
        missing = set(ALLOWED_SCORING_FIELDS) - fieldnames
        if missing:
            raise ValueError(
                "input CSV is missing required scoring columns: "
                + ", ".join(sorted(missing))
            )
        return [dict(row) for row in reader]


__all__ = [
    "ALLOWED_SCORING_FIELDS",
    "load_records",
    "scoring_view",
    "sha256",
    "write_json",
    "write_jsonl",
]
