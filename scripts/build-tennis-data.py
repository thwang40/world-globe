#!/usr/bin/env python3
"""Build public/data/tennis.json from scripts/tennis_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/tennis.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tennis_seed import SEASON, SOURCES, TOURNAMENTS, VENUES  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED = {"GrandSlam": 4, "Finals": 2, "Masters1000": 19, "venues": 20, "total": 25}


def build_payload():
    teams = []
    stadium_by_id = {}

    for t in TOURNAMENTS:
        teams.append(
            {
                "id": t["id"],
                "league": t["league"],
                "name": t["name"],
                "nameZh": t["nameZh"],
                "stadiumId": t["venueId"],
                "surface": t["surface"],
                "eventEnd": t["eventEnd"],
            }
        )

    for vid, ven in VENUES.items():
        stadium_by_id[vid] = {
            "id": vid,
            "league": ven.get("league") or "Masters1000",
            "name": ven["name"],
            "nameZh": ven["nameZh"],
            "city": ven["city"],
            "cityZh": ven["cityZh"],
            "country": ven["country"],
            "lat": ven["lat"],
            "lng": ven["lng"],
            "opened": ven["firstHeld"],
            "capacity": ven["capacity"],
            "mainCourt": ven["mainCourt"],
            "mainCourtZh": ven["mainCourtZh"],
            "surface": ven.get("surface"),
            "introEn": ven["introEn"],
            "introZh": ven["introZh"],
            "wiki": ven["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": ven["sourceUrl"],
            "teamIds": [],
        }

    for team in teams:
        stadium = stadium_by_id[team["stadiumId"]]
        stadium["teamIds"].append(team["id"])
        if team["league"] == "GrandSlam":
            stadium["league"] = "GrandSlam"
        elif team["league"] == "Finals":
            stadium["league"] = "Finals"

    for stadium in stadium_by_id.values():
        if len(stadium["teamIds"]) > 1:
            stadium["sharedVenue"] = True

    stadiums = list(stadium_by_id.values())
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams = payload["teams"]
    stadiums = payload["stadiums"]
    by_league = {}
    for t in teams:
        by_league[t["league"]] = by_league.get(t["league"], 0) + 1
    for league, n in EXPECTED.items():
        if league in ("venues", "total"):
            continue
        if by_league.get(league) != n:
            raise SystemExit(f"expected {n} {league} tournaments, got {by_league.get(league)}")
    if len(teams) != EXPECTED["total"]:
        raise SystemExit(f"expected {EXPECTED['total']} tournaments, got {len(teams)}")
    if len(stadiums) != EXPECTED["venues"]:
        raise SystemExit(f"expected {EXPECTED['venues']} venues, got {len(stadiums)}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId", "surface", "eventEnd"],
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "lat",
            "lng",
            "capacity",
            "mainCourt",
            "mainCourtZh",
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
        print(f"OK: {OUT} ({len(payload['teams'])} tournaments, {len(payload['stadiums'])} venues)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} tournaments, {len(payload['stadiums'])} venues)")


if __name__ == "__main__":
    main()