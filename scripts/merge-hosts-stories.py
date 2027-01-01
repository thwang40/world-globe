#!/usr/bin/env python3
"""Merge per-venue story JSON into public/data/hosts.json."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "hosts-stories"
OUT = ROOT / "public/data/hosts.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import flatten_story_sections, validate_stadium_stories  # noqa: E402

HOSTS_FLAGSHIP = {
    "hosts-city-athens",
    "hosts-city-paris",
    "hosts-city-london",
    "hosts-city-los-angeles",
    "hosts-city-beijing",
    "hosts-ven-metlife",
    "hosts-ven-centenario",
}


def hosts_zh_min(stadium_id: str) -> int:
    if stadium_id in HOSTS_FLAGSHIP:
        return 180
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
    if not raw.get("sections"):
        raise SystemExit(f"no sections in {path}")
    return raw


def load_story(stadium_id: str):
    raw = load_story_raw(stadium_id)
    return flatten_story_sections({"sources": raw.get("sources") or [], "sections": raw["sections"]})


def apply_story_name_zh(stadium: dict, raw: dict) -> None:
    nz = (raw.get("nameZh") or "").strip()
    if nz:
        stadium["nameZh"] = nz


def validate(stadiums):
    validate_stadium_stories(
        stadiums,
        sport_label="hosts",
        zh_min_chars=50,
        iconic_min_chars=180,
        min_chars_for_id=hosts_zh_min,
        only_with_detail=True,
        football_loose_shape=True,
        repeated_sentence_min_venues=4,
        check_zh_boilerplate=True,
        check_zh_field_duplicates=True,
    )


def main():
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        validate(stadiums)
        n = sum(1 for s in stadiums if s.get("detail"))
        print("validate-only ok", "with detail", n, "of", len(stadiums))
        return

    payload = json.loads(OUT.read_text(encoding="utf-8"))
    merged = 0
    for stadium in payload["stadiums"]:
        raw = load_story_raw(stadium["id"])
        stadium["detail"] = load_story(stadium["id"])
        apply_story_name_zh(stadium, raw)
        merged += 1
    validate(payload["stadiums"])
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "host venues with detail")


if __name__ == "__main__":
    main()
