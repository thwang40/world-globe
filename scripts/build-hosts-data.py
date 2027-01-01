#!/usr/bin/env python3
"""Build public/data/hosts.json from scripts/hosts_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/hosts.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hosts_seed import EVENTS, SEASON, SOURCES, VENUES  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

REQUIRED_YEARS = {2026, 2028, 2030, 2032}
EXPECTED = {"Summer": 32, "Winter": 27, "WorldCup": 25, "venues": 65, "events": 84}


def build_payload():
    teams = []
    for event in EVENTS:
        rec = dict(event)
        teams.append(rec)

    stadiums = []
    for sid, ven in VENUES.items():
        hosted = [
            team
            for team in teams
            if team["stadiumId"] == sid or sid in (team.get("secondaryIds") or [])
        ]
        rec = {
            "id": sid,
            "league": hosted[0]["league"] if hosted else "",
            **ven,
            "wikiHost": "en.wikipedia.org",
            "teamIds": [team["id"] for team in hosted],
        }
        if len(hosted) > 1:
            rec["sharedVenue"] = True
        stadiums.append(rec)
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    counts = {}
    for team in teams:
        counts[team["league"]] = counts.get(team["league"], 0) + 1
    for league, expected in (("Summer", EXPECTED["Summer"]), ("Winter", EXPECTED["Winter"]), ("WorldCup", EXPECTED["WorldCup"])):
        if counts.get(league) != expected:
            raise SystemExit(f"{league} count {counts.get(league)} != {expected}")
    if len(teams) != EXPECTED["events"]:
        raise SystemExit(f"expected {EXPECTED['events']} events, got {len(teams)}")
    if len(stadiums) != EXPECTED["venues"]:
        raise SystemExit(f"expected {EXPECTED['venues']} venues, got {len(stadiums)}")
    years = {team["year"] for team in teams}
    missing = REQUIRED_YEARS - years
    if missing:
        raise SystemExit(f"missing required years {sorted(missing)}")
    unused = [stadium["id"] for stadium in stadiums if not stadium["teamIds"]]
    if unused:
        raise SystemExit(f"venues with no events: {unused}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId", "eventStart", "eventEnd", "year"],
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
            "lat",
            "lng",
            "opened",
            "eventHereSince",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)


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
        print(f"OK: {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")


if __name__ == "__main__":
    main()
