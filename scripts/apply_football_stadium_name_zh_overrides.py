#!/usr/bin/env python3
"""Apply scripts/football-stadium-name-zh-overrides.json to labels (and optional stadium name)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OVERRIDES_PATH = ROOT / "scripts" / "football-stadium-name-zh-overrides.json"
LABELS_PATH = ROOT / "scripts" / "football-stadium-labels.json"


def main() -> None:
    overrides = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
    n = 0
    for sid, row in overrides.items():
        if sid not in labels:
            continue
        for key in ("name", "nameZh"):
            if key in row and row[key]:
                labels[sid][key] = row[key]
                n += 1
    LABELS_PATH.write_text(json.dumps(labels, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied name zh overrides to labels, fields", n)


if __name__ == "__main__":
    main()