#!/usr/bin/env python3
"""Build public/data/tabletennis.json from scripts/tabletennis_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/tabletennis.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabletennis_seed import SEASON, SOURCES, TOURNAMENTS, VENUES  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)
from sports_venue_detail import (  # noqa: E402
    assert_all_venue_details,
    merge_detail_into_stadium,
)
from tabletennis_venue_details import DETAILS  # noqa: E402

EXPECTED = {
    "GrandSmash": 4,
    "Champions": 6,
    "Finals": 1,
    "Worlds": 1,
    "events": 12,
    "venues": 12,
}


def build_payload():
    teams = []
    stadium_by_id = {}

    for t in TOURNAMENTS:
        teams.append(
            {
                "id": t["id"],
                "league": t["league"],
                "filterTags": t.get("filterTags", [t["league"]]),
                "name": t["name"],
                "nameZh": t["nameZh"],
                "stadiumId": t["venueId"],
                "surface": t["surface"],
                "eventStart": t["eventStart"],
                "eventEnd": t["eventEnd"],
            }
        )

    for vid, ven in VENUES.items():
        venue_opened = ven.get("venueOpened")
        event_here = ven.get("eventHereSince", venue_opened)
        stadium_by_id[vid] = {
            "id": vid,
            "league": "Champions",
            "name": ven["name"],
            "nameZh": ven["nameZh"],
            "city": ven["city"],
            "cityZh": ven["cityZh"],
            "country": ven["country"],
            "lat": ven["lat"],
            "lng": ven["lng"],
            "opened": venue_opened,
            "venueOpened": venue_opened,
            "eventHereSince": event_here,
            "capacity": ven["capacity"],
            "mainCourt": ven["mainCourt"],
            "mainCourtZh": ven["mainCourtZh"],
            "surface": "indoorHard",
            "introEn": ven["introEn"],
            "introZh": ven["introZh"],
            "wiki": ven["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": ven["sourceUrl"],
            "teamIds": [],
        }
        if ven.get("capacityUnknown"):
            stadium_by_id[vid]["capacityUnknown"] = True
        if ven.get("venueUnannounced"):
            stadium_by_id[vid]["venueUnannounced"] = True
        if ven.get("openedUnknown"):
            stadium_by_id[vid]["openedUnknown"] = True

    for team in teams:
        stadium = stadium_by_id[team["stadiumId"]]
        stadium["teamIds"].append(team["id"])
        stadium["league"] = team["league"]

    for stadium in stadium_by_id.values():
        detail = DETAILS.get(stadium["id"])
        if not detail:
            raise SystemExit(f"missing venue detail for {stadium['id']}")
        merge_detail_into_stadium(stadium, detail)

    stadiums = list(stadium_by_id.values())
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams = payload["teams"]
    stadiums = payload["stadiums"]
    by_league = {}
    for t in teams:
        by_league[t["league"]] = by_league.get(t["league"], 0) + 1
    for key, need in EXPECTED.items():
        if key in ("events", "venues"):
            continue
        if by_league.get(key) != need:
            raise SystemExit(f"{key} count {by_league.get(key)} != {need}")
    if len(teams) != EXPECTED["events"]:
        raise SystemExit(f"expected {EXPECTED['events']} events, got {len(teams)}")
    if len(stadiums) != EXPECTED["venues"]:
        raise SystemExit(f"expected {EXPECTED['venues']} venues, got {len(stadiums)}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId", "surface", "eventStart", "eventEnd"],
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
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
    for team in teams:
        if not team.get("eventStart") or not team.get("eventEnd"):
            raise SystemExit(f"event {team['id']} missing dates")
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)
    detail_errors = assert_all_venue_details(stadiums, require_all=True)
    if detail_errors:
        raise SystemExit("venue detail validation:\n" + str(detail_errors[:12]))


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