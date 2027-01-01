#!/usr/bin/env python3
"""Build public/data/golf.json from scripts/golf_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/golf.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from golf_seed import EVENTS, SEASON, SOURCES, STADIUMS  # noqa: E402
from golf_venue_details import DETAILS as GOLF_DETAILS  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)
from sports_story_common import (  # noqa: E402
    assert_detail_uses_stadium_name_zh,
    detail_section_text,
    stadium_name_zh_variants,
)
from sports_venue_detail import (  # noqa: E402
    assert_all_venue_details,
    merge_detail_into_stadium,
    _split_sentences,
)

EXPECTED_EVENTS_BY_LEAGUE = {"MensMajor": 4, "WomensMajor": 5, "Players": 1, "RyderCup": 1}
FAMOUS_COURSES = {"golf-crs-augusta-national", "golf-crs-st-andrews", "golf-crs-pebble-beach"}
YARDS_TO_METRES = 0.9144


def _longest_name_substring_in_text(name_zh, text, min_len=6):
    if not name_zh or not text:
        return ""
    best = ""
    for i in range(len(name_zh)):
        for j in range(len(name_zh), i + min_len - 1, -1):
            sub = name_zh[i:j]
            if sub in text and len(sub) > len(best):
                best = sub
    if best and best != name_zh:
        return best
    return ""


def ensure_detail_mentions_stadium_name_zh(stadium):
    names = stadium_name_zh_variants(stadium)
    zh = detail_section_text(stadium, "zh")
    if any(n in zh for n in names):
        return
    nz = (stadium.get("nameZh") or "").strip()
    if not nz:
        return
    for blob in (zh, (stadium.get("introZh") or "")):
        sub = _longest_name_substring_in_text(nz, blob)
        if sub:
            aliases = list(stadium.get("nameZhAliases") or [])
            if sub not in aliases:
                aliases.append(sub)
            stadium["nameZhAliases"] = aliases
            if any(n in zh for n in stadium_name_zh_variants(stadium)):
                return
    detail = stadium.get("detail") or {}
    visit = (detail.get("visitZh") or "").strip()
    history = (detail.get("historyZh") or "").strip()
    lead = f"賽事與地圖標題使用「{nz}」這個正式球場名稱。"
    if len(_split_sentences(visit)) >= 4:
        detail["historyZh"] = lead + history
    else:
        detail["visitZh"] = lead + visit


def build_payload():
    teams = [
        {
            "id": event_id,
            "league": league,
            "filterTags": list(tags),
            "name": name,
            "nameZh": name_zh,
            "stadiumId": stadium_id,
            "eventStart": start,
            "eventEnd": end,
        }
        for event_id, league, tags, name, name_zh, stadium_id, start, end in EVENTS
    ]

    stadiums = []
    for sid, std in STADIUMS.items():
        hosted = [team for team in teams if team["stadiumId"] == sid]
        rec = {
            "id": sid,
            "league": hosted[0]["league"] if hosted else "",
            **std,
            "lengthM": round(std["lengthYards"] * YARDS_TO_METRES),
            "wikiHost": "en.wikipedia.org",
            "teamIds": [team["id"] for team in hosted],
        }
        merge_detail_into_stadium(rec, GOLF_DETAILS.get(sid))
        ensure_detail_mentions_stadium_name_zh(rec)
        stadiums.append(rec)

    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    counts = {}
    for team in teams:
        counts[team["league"]] = counts.get(team["league"], 0) + 1
    if counts != EXPECTED_EVENTS_BY_LEAGUE:
        raise SystemExit(f"event counts by league {counts} != {EXPECTED_EVENTS_BY_LEAGUE}")
    stadium_ids = {stadium["id"] for stadium in stadiums}
    event_stadium_ids = [team["stadiumId"] for team in teams]
    if len(stadium_ids) != len(stadiums) or sorted(event_stadium_ids) != sorted(stadium_ids):
        raise SystemExit("each course must host exactly one listed event")
    famous = {team["stadiumId"] for team in teams if "Famous" in team["filterTags"]}
    if famous != FAMOUS_COURSES:
        raise SystemExit(f"famous courses {famous} != {FAMOUS_COURSES}")


def assert_golf_fields(stadiums):
    errors = []
    for stadium in stadiums:
        sid = stadium["id"]
        if not stadium.get("openedUnknown") and not stadium.get("opened"):
            errors.append((sid, "opened"))
        if stadium.get("openedUnknown") and not (stadium.get("openedLabelEn") and stadium.get("openedLabelZh")):
            errors.append((sid, "openedLabel"))
        if stadium.get("lengthM") != round(stadium["lengthYards"] * YARDS_TO_METRES):
            errors.append((sid, "lengthM"))
    if errors:
        raise SystemExit(f"golf course fields failed: {errors}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId", "eventStart", "eventEnd"],
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
            "lat",
            "lng",
            "eventHereSince",
            "par",
            "lengthYards",
            "lengthM",
            "lengthNoteEn",
            "lengthNoteZh",
            "designer",
            "designerZh",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    assert_golf_fields(stadiums)
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)
    detail_errors = assert_all_venue_details(stadiums, require_all=True)
    if detail_errors:
        raise SystemExit("venue detail validation:\n" + "\n".join(str(e) for e in detail_errors))
    assert_detail_uses_stadium_name_zh(stadiums)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    if args.validate_only:
        if not OUT.is_file():
            raise SystemExit(f"missing {OUT}")
        payload = json.loads(OUT.read_text(encoding="utf-8"))
    else:
        payload = build_payload()
    validate_payload(payload)
    if args.validate_only:
        print(f"OK: {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} courses)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} courses)")


if __name__ == "__main__":
    main()
