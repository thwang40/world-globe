#!/usr/bin/env python3
"""Merge per-venue football story JSON into public/data/football.json (partial OK)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "football-stories"
OUT = ROOT / "public" / "data" / "football.json"

sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import (  # noqa: E402
    assert_football_stadium_name_zh_catalog,
    flatten_story_sections,
    validate_stadium_stories,
)

NAME_ZH_OVERRIDES_PATH = ROOT / "scripts" / "football-stadium-name-zh-overrides.json"
LABELS_PATH = ROOT / "scripts" / "football-stadium-labels.json"

FOOTBALL_FLAGSHIP = {
    "std-camp-nou",
    "std-bernab-u-stadium",
    "std-old-trafford",
    "std-anfield",
    "std-san-siro",
    "std-allianz-arena",
    "std-westfalenstadion",
    "std-maracan-stadium",
    "std-la-bombonera",
    "std-wembley-stadium",
    "std-emirates-stadium",
    "std-tottenham-hotspur-stadium",
    "std-parc-des-princes",
    "std-stamford-bridge-stadium",
    "std-juventus-stadium",
}


def football_zh_min(stadium_id: str) -> int:
    if stadium_id in FOOTBALL_FLAGSHIP:
        return 280
    if stadium_id.startswith("std-"):
        return 200
    return 65


def football_validate_kwargs():
    return {
        "sport_label": "football",
        "zh_min_chars": 65,
        "iconic_min_chars": 280,
        "section_similarity_threshold": 0.78,
        "repeated_sentence_min_venues": 25,
        "min_chars_for_id": football_zh_min,
        "only_with_detail": True,
    }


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
    return raw


def load_story(stadium_id: str):
    raw = load_story_raw(stadium_id)
    nested = {
        "sources": raw.get("sources") or [],
        "sections": raw["sections"],
    }
    return flatten_story_sections(nested)


def sync_name_zh_from_labels(stadiums: list[dict]) -> None:
    if not LABELS_PATH.exists():
        return
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))
    for stadium in stadiums:
        row = labels.get(stadium["id"]) or {}
        if row.get("name"):
            stadium["name"] = row["name"]
        if row.get("nameZh"):
            stadium["nameZh"] = row["nameZh"]


def load_name_zh_overrides() -> dict:
    if not NAME_ZH_OVERRIDES_PATH.exists():
        return {}
    return json.loads(NAME_ZH_OVERRIDES_PATH.read_text(encoding="utf-8"))


def apply_catalog_name_overrides(stadium: dict, overrides: dict) -> None:
    row = overrides.get(stadium["id"]) or {}
    if row.get("name"):
        stadium["name"] = row["name"]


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


def parse_leagues(argv: list[str]) -> set[str] | None:
    if "--leagues" not in argv:
        return None
    i = argv.index("--leagues")
    if i + 1 >= len(argv):
        raise SystemExit("usage: --leagues EPL,LaLiga,...")
    return {x.strip() for x in argv[i + 1].split(",") if x.strip()}


def main():
    league_filter = parse_leagues(sys.argv)
    if "--validate-only" in sys.argv:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        stadiums = payload.get("stadiums") or []
        sync_name_zh_from_labels(stadiums)
        assert_football_stadium_name_zh_catalog(stadiums)
        validate_stadium_stories(
            stadiums,
            **football_validate_kwargs(),
        )
        n = sum(1 for s in payload["stadiums"] if s.get("detail"))
        print("validate-only ok", "with detail", n, "of", len(payload["stadiums"]))
        return

    payload = json.loads(OUT.read_text(encoding="utf-8"))
    sync_name_zh_from_labels(payload["stadiums"])
    name_overrides = load_name_zh_overrides()
    for stadium in payload["stadiums"]:
        apply_catalog_name_overrides(stadium, name_overrides)
    merged = 0
    for stadium in payload["stadiums"]:
        if league_filter and stadium.get("league") not in league_filter:
            continue
        path = STORY_DIR / f"{stadium['id']}.json"
        if not path.exists():
            continue
        stadium.pop("fullStory", None)
        raw = load_story_raw(stadium["id"])
        stadium["detail"] = load_story(stadium["id"])
        apply_story_name_zh(stadium, raw)
        merged += 1
    sync_name_zh_from_labels(payload["stadiums"])
    assert_football_stadium_name_zh_catalog(payload["stadiums"])
    validate_stadium_stories(payload["stadiums"], **football_validate_kwargs())
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("merged", merged, "football stadiums with detail")


if __name__ == "__main__":
    main()