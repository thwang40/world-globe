#!/usr/bin/env python3
"""Merge per-venue story JSON into public/data/baseball.json (offline)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "baseball-stories"
OUT = ROOT / "public" / "data" / "baseball.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import validate_stadium_stories  # noqa: E402


def load_story(stadium_id):
    path = STORY_DIR / f"{stadium_id}.json"
    if not path.exists():
        raise SystemExit(f"missing story file {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("stadiumId") and raw["stadiumId"] != stadium_id:
        raise SystemExit(f"stadiumId mismatch in {path}")
    sections = raw.get("sections")
    if not sections:
        raise SystemExit(f"no sections in {path}")
    return {
        "sources": raw.get("sources") or [],
        "short": bool(raw.get("short")),
        "sections": sections,
    }


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        validate_stadium_stories(payload.get("stadiums") or [], sport_label="baseball")
        print("validate-only ok", "stadiums", len(payload["stadiums"]))
        return
    payload = json.loads(OUT.read_text(encoding="utf-8"))
    for stadium in payload["stadiums"]:
        stadium["fullStory"] = load_story(stadium["id"])
    validate_stadium_stories(payload["stadiums"], sport_label="baseball")
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    short_n = sum(1 for s in payload["stadiums"] if s.get("fullStory", {}).get("short"))
    print("merged", len(payload["stadiums"]), "stadiums", "short", short_n)


if __name__ == "__main__":
    main()