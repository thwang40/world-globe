#!/usr/bin/env python3
"""Build public/data/sumo.json from scripts/sumo_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/sumo.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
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
from sports_venue_detail import assert_all_venue_details, merge_detail_into_stadium  # noqa: E402
from sumo_seed import EVENTS, SEASON, SOURCES, STADIUMS  # noqa: E402
from sumo_venue_details import DETAILS as SUMO_DETAILS  # noqa: E402

EXPECTED_EVENTS = 6
EXPECTED_STADIUMS = 4


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe=":_()',")


def build_payload():
    teams = []
    for event_id, league, name, name_zh, stadium_id, start, end, tags in EVENTS:
        teams.append(
            {
                "id": event_id,
                "league": "Honbasho",
                "filterTags": list(tags),
                "bashoLeague": league,
                "name": name,
                "nameZh": name_zh,
                "stadiumId": stadium_id,
                "eventStart": start,
                "eventEnd": end,
            }
        )

    stadium_by_id = {}
    for sid, std in STADIUMS.items():
        hosted = [team for team in teams if team["stadiumId"] == sid]
        rec = {
            "id": sid,
            "league": "Honbasho" if hosted else "",
            **std,
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": wiki_url(std["wiki"]),
            "teamIds": [team["id"] for team in hosted],
        }
        if len(hosted) > 1:
            rec["sharedVenue"] = True
        merge_detail_into_stadium(rec, SUMO_DETAILS.get(sid))
        stadium_by_id[sid] = rec

    stadiums = list(stadium_by_id.values())
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    if len(teams) != EXPECTED_EVENTS:
        raise SystemExit(f"expected {EXPECTED_EVENTS} honbasho, got {len(teams)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} venues, got {len(stadiums)}")
    ids = {s["id"] for s in stadiums}
    for team in teams:
        if team["stadiumId"] not in ids:
            raise SystemExit(f"team {team['id']} missing stadium {team['stadiumId']}")
    unused = [s["id"] for s in stadiums if not s.get("teamIds")]
    if unused:
        raise SystemExit(f"stadiums with no teams: {unused}")
    missing_detail = [s["id"] for s in stadiums if s["id"] not in SUMO_DETAILS]
    if missing_detail:
        raise SystemExit(f"missing venue detail for {missing_detail}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId"],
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
            "mainCourt",
            "mainCourtZh",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
            "capacity",
        ],
    )
    for team in teams:
        if not team.get("eventStart") or not team.get("eventEnd"):
            raise SystemExit(f"{team['id']} missing dates")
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
        print(f"OK: {OUT} ({len(payload['teams'])} basho, {len(payload['stadiums'])} venues)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} basho, {len(payload['stadiums'])} venues)")


if __name__ == "__main__":
    main()