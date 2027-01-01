#!/usr/bin/env python3
"""Merge per-venue story JSON into public/data/rugby.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "rugby-stories"
OUT = ROOT / "public/data/rugby.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import flatten_story_sections, validate_stadium_stories  # noqa: E402

RUGBY_FLAGSHIP = {
    "rugby-std-twickenham",
    "rugby-std-eden-park",
    "rugby-std-stadium-australia",
    "rugby-std-stade-de-france",
    "rugby-std-principality",
}

RUGBY_SMALL = {
    "rugby-std-gio",
    "rugby-std-fmg",
    "rugby-std-hfc",
    "rugby-std-hbf",
    "rugby-std-newcastle",
    "rugby-std-nq",
}


def rugby_zh_min(stadium_id: str) -> int:
    if stadium_id in RUGBY_FLAGSHIP:
        return 280
    if stadium_id in RUGBY_SMALL:
        return 40
    return 100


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
    if "球會" in blob:
        raise SystemExit(f"球會 is not allowed in {path}")
    if "賽事與地圖標題使用" in blob:
        raise SystemExit(f"template sentence is not allowed in {path}")
    for bad in ("維基", "記載", "官方表格", "路線頁", "資料顯示", "測試賽場地列表"):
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
    if "nameZhAliases" in raw:
        aliases = raw.get("nameZhAliases") or []
        if aliases:
            stadium["nameZhAliases"] = aliases
        else:
            stadium.pop("nameZhAliases", None)


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        validate_stadium_stories(
            stadiums,
            sport_label="rugby",
            zh_min_chars=50,
            iconic_min_chars=280,
            min_chars_for_id=rugby_zh_min,
            only_with_detail=True,
            football_loose_shape=True,
            repeated_sentence_min_venues=4,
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
            raise SystemExit(f"missing rugby venue story {path}")
        stadium.pop("fullStory", None)
        raw = load_story_raw(stadium["id"])
        stadium["detail"] = load_story(stadium["id"])
        apply_story_name_zh(stadium, raw)
        merged += 1
    validate_stadium_stories(
        payload["stadiums"],
        sport_label="rugby",
        zh_min_chars=50,
        iconic_min_chars=280,
        min_chars_for_id=rugby_zh_min,
        only_with_detail=True,
        football_loose_shape=True,
        repeated_sentence_min_venues=4,
        check_zh_boilerplate=True,
        check_zh_field_duplicates=True,
        check_detail_source_meta=True,
    )
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "rugby venues with detail")


if __name__ == "__main__":
    main()
