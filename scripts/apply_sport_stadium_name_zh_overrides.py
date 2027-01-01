#!/usr/bin/env python3
"""Apply stadium nameZh / nameZhAliases overrides for baseball and basketball JSON exports."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OVERRIDES_PATH = ROOT / "scripts" / "sport-stadium-name-zh-overrides.json"


def apply_to_payload(payload: dict, overrides: dict[str, dict]) -> int:
    n = 0
    by_id = {s["id"]: s for s in payload.get("stadiums") or []}
    for sid, patch in overrides.items():
        rec = by_id.get(sid)
        if not rec or not patch:
            continue
        if "nameZh" in patch:
            rec["nameZh"] = patch["nameZh"]
        if "nameZhAliases" in patch:
            rec["nameZhAliases"] = patch["nameZhAliases"]
        n += 1
    return n


def main() -> None:
    raw = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))
    total = 0
    for sport, rel in (
        ("baseball", "public/data/baseball.json"),
        ("basketball", "public/data/basketball.json"),
    ):
        path = ROOT / rel
        ov = raw.get(sport) or {}
        payload = json.loads(path.read_text(encoding="utf-8"))
        total += apply_to_payload(payload, ov)
        path.write_text(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        print(f"applied {sport} overrides", len(ov), "rows touched", total)


if __name__ == "__main__":
    main()