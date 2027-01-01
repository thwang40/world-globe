#!/usr/bin/env python3
"""Clean football story 繁中: drop ——Latin echoes and fix To-/Tor- 託→托 in city names."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "football-stories"
LABELS_PATH = ROOT / "scripts" / "football-stadium-labels.json"

TOR_TO_REPLACEMENTS = {
    "託盧卡": "托盧卡",
    "託雷翁": "托雷翁",
}

# nameZh——Latin junk before next Chinese digit/char
LATIN_AFTER_EM_DASH = re.compile(
    r"——[^——\u4e00-\u9fff]+?(?=[\u4e00-\u9fff0-9於在（「'])"
)
LEADING_LATIN_NAME = re.compile(
    r"^[A-Za-z][A-Za-z0-9 .'’\-/&]*"
)


def apply_tor_to(text: str) -> str:
    for old, new in TOR_TO_REPLACEMENTS.items():
        text = text.replace(old, new)
    return text


def clean_zh_line(zh: str, name_zh: str) -> str:
    zh = (zh or "").strip()
    if not zh:
        return zh
    zh = apply_tor_to(zh)
    zh = re.sub(r"——[^——\u4e00-\u9fff]+——", "", zh)
    for _ in range(6):
        nxt = LATIN_AFTER_EM_DASH.sub("", zh)
        if nxt == zh:
            break
        zh = nxt
    if re.match(r"^[A-Za-z]", zh) and name_zh:
        zh = LEADING_LATIN_NAME.sub(name_zh, zh, count=1)
    return zh


def main() -> None:
    n = 0
    for path in sorted(STORY_DIR.glob("std-*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        name_zh = (raw.get("nameZh") or "").strip()
        changed = False
        for block in (raw.get("sections") or {}).values():
            if not isinstance(block, dict) or "zh" not in block:
                continue
            old = block["zh"]
            new = clean_zh_line(old, name_zh)
            if new != old:
                block["zh"] = new
                changed = True
        if changed:
            path.write_text(
                json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            n += 1
    if LABELS_PATH.exists():
        labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
        lab_changed = False
        for row in labels.values():
            if not isinstance(row, dict):
                continue
            for key in ("cityZh", "nameZh"):
                if key in row and isinstance(row[key], str):
                    new = apply_tor_to(row[key])
                    if new != row[key]:
                        row[key] = new
                        lab_changed = True
        if lab_changed:
            LABELS_PATH.write_text(
                json.dumps(labels, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
    print("cleaned stories", n)


if __name__ == "__main__":
    main()