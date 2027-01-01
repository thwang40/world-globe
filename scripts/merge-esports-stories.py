#!/usr/bin/env python3
"""Merge per-venue story JSON into public/data/esports.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "esports-stories"
OUT = ROOT / "public/data/esports.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import flatten_story_sections, validate_stadium_stories  # noqa: E402

ESPORTS_FLAGSHIP = {
    "esports-std-seoul-arena",
    "esports-std-lol-park",
    "esports-std-spodek",
    "esports-std-climate-pledge",
}


def esports_zh_min(stadium_id: str) -> int:
    if stadium_id in ESPORTS_FLAGSHIP:
        return 200
    return 80


def load_story_raw(stadium_id: str) -> dict:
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
    blob = json.dumps(raw, ensure_ascii=False)
    for bad in ("維基", "記載", "官方表格", "路線頁", "資料顯示", "賽事與地圖標題使用"):
        if bad in blob:
            raise SystemExit(f"source-meta phrase {bad!r} in {path}")
    return raw


def load_story(stadium_id: str):
    raw = load_story_raw(stadium_id)
    nested = {
        "sources": raw.get("sources") or [],
        "sections": raw["sections"],
    }
    return flatten_story_sections(nested)


def apply_story_name_zh(stadium: dict, raw: dict) -> None:
    nz = (raw.get("nameZh") or "").strip()
    if nz:
        stadium["nameZh"] = nz


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        validate_stadium_stories(
            stadiums,
            sport_label="esports",
            zh_min_chars=50,
            iconic_min_chars=200,
            min_chars_for_id=esports_zh_min,
            only_with_detail=True,
            football_loose_shape=True,
            repeated_sentence_min_venues=11,
            check_zh_boilerplate=True,
            check_zh_field_duplicates=True,
            check_detail_source_meta=True,
        )
        n = sum(1 for s in stadiums if s.get("detail"))
        print("validate-only ok", "with detail", n, "of", len(stadiums))
        return

    payload = json.loads(OUT.read_text(encoding="utf-8"))
    merged = 0
    for stadium in payload["stadiums"]:
        path = STORY_DIR / f"{stadium['id']}.json"
        if not path.exists():
            raise SystemExit(f"missing esports venue story {path}")
        stadium.pop("fullStory", None)
        raw = load_story_raw(stadium["id"])
        stadium["detail"] = load_story(stadium["id"])
        apply_story_name_zh(stadium, raw)
        merged += 1
    validate_stadium_stories(
        payload["stadiums"],
        sport_label="esports",
        zh_min_chars=50,
        iconic_min_chars=200,
        min_chars_for_id=esports_zh_min,
        only_with_detail=True,
        football_loose_shape=True,
        repeated_sentence_min_venues=11,
        check_zh_boilerplate=True,
        check_zh_field_duplicates=True,
        check_detail_source_meta=True,
    )
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "esports venues with detail")


if __name__ == "__main__":
    main()