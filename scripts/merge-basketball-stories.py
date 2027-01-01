#!/usr/bin/env python3
"""Merge per-venue story JSON into public/data/basketball.json (offline)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "basketball-stories"
OUT = ROOT / "public" / "data" / "basketball.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import flatten_story_sections, validate_stadium_stories  # noqa: E402

CBA_B1_PREMIUM = {
    "cba-wukesong",
    "cba-national",
    "cba-liaoning",
    "cba-tianhe",
    "cba-shanghai",
    "cba-shenzhen",
    "cba-guoxin",
    "cba-dongguan",
    "cba-hangzhou",
    "cba-binjiang",
    "b1-okinawa",
    "b1-brex",
    "b1-toyota-tokyo",
    "b1-yokohama",
    "b1-kobe",
    "b1-todoroki",
    "b1-chiba-port",
    "b1-lala",
}


def basketball_zh_min(stadium_id: str) -> int:
    if stadium_id.startswith(("nba-", "el-")):
        return 280
    if stadium_id.startswith(("kbl-", "nbl-")) or stadium_id in CBA_B1_PREMIUM:
        return 200
    return 65


def basketball_validate_kwargs(stadiums):
    return {
        "sport_label": "basketball",
        "zh_min_chars": 65,
        "iconic_min_chars": 280,
        "section_similarity_threshold": 0.78,
        "repeated_sentence_min_venues": 35,
        "min_chars_for_id": basketball_zh_min,
    }


def load_story(stadium_id):
    path = STORY_DIR / f"{stadium_id}.json"
    if not path.exists():
        raise SystemExit(f"missing story file {path}")
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("stadiumId") and raw["stadiumId"] != stadium_id:
        raise SystemExit(f"stadiumId mismatch in {path}")
    claims = raw.get("claims") or []
    if len(claims) < 4:
        raise SystemExit(f"need at least 4 verified claims in {path}")
    sections = raw.get("sections")
    if not sections:
        raise SystemExit(f"no sections in {path}")
    nested = {
        "sources": raw.get("sources") or [],
        "sections": sections,
    }
    return flatten_story_sections(nested)


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        sts = payload.get("stadiums") or []
        validate_stadium_stories(sts, **basketball_validate_kwargs(sts))
        print("validate-only ok", "stadiums", len(payload["stadiums"]))
        return
    payload = json.loads(OUT.read_text(encoding="utf-8"))
    for stadium in payload["stadiums"]:
        stadium.pop("fullStory", None)
        stadium["detail"] = load_story(stadium["id"])
    validate_stadium_stories(payload["stadiums"], **basketball_validate_kwargs(payload["stadiums"]))
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", len(payload["stadiums"]), "stadiums with detail")


if __name__ == "__main__":
    main()