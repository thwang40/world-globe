#!/usr/bin/env python3
"""Validate venue detail stories in public/data/tabletennis.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/tabletennis.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import validate_stadium_stories  # noqa: E402
from sports_venue_detail import merge_detail_into_stadium  # noqa: E402
from tabletennis_venue_details import DETAILS  # noqa: E402

TT_FLAGSHIP = {
    "tt-ven-ocbc-arena",
    "tt-ven-oriental-shanghai",
    "tt-ven-barys-astana",
}


def tt_zh_min(stadium_id: str) -> int:
    if stadium_id in TT_FLAGSHIP:
        return 280
    return 100


def validate_blob(stadiums):
    for stadium in stadiums:
        blob = json.dumps(stadium.get("detail") or {}, ensure_ascii=False)
        if "賽事與地圖標題使用" in blob:
            raise SystemExit(f"template sentence is not allowed in {stadium['id']}")
        if "球會" in blob:
            raise SystemExit(f"球會 is not allowed in {stadium['id']}")
    validate_stadium_stories(
        stadiums,
        sport_label="tabletennis",
        zh_min_chars=50,
        iconic_min_chars=280,
        min_chars_for_id=tt_zh_min,
        only_with_detail=True,
        football_loose_shape=True,
        repeated_sentence_min_venues=4,
        check_zh_boilerplate=True,
        check_zh_field_duplicates=True,
        check_detail_source_meta=True,
    )


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        validate_blob(stadiums)
        n = sum(1 for s in stadiums if s.get("detail"))
        print("validate-only ok", "with detail", n, "of", len(stadiums))
        return

    payload = json.loads(OUT.read_text(encoding="utf-8"))
    merged = 0
    for stadium in payload["stadiums"]:
        detail = DETAILS.get(stadium["id"])
        if not detail:
            raise SystemExit(f"missing detail for {stadium['id']}")
        stadium.pop("fullStory", None)
        merge_detail_into_stadium(stadium, detail)
        merged += 1
    validate_blob(payload["stadiums"])
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "table tennis venues with detail")


if __name__ == "__main__":
    main()