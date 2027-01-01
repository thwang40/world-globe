#!/usr/bin/env python3
"""Build public/data/marathon.json from scripts/marathon_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/marathon.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from marathon_seed import EVENTS, POINTS, RACES, SEASON, SOURCES  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_RACES = 7
EXPECTED_POINTS = 14
RACE_IDS = ("Tokyo", "Boston", "London", "Sydney", "Berlin", "Chicago", "NewYork")


def build_payload():
    teams = []
    for event_id, league, name, name_zh, start_id, finish_id, start, end in EVENTS:
        teams.append(
            {
                "id": event_id,
                "league": league,
                "filterTags": ["WMM", league],
                "name": name,
                "nameZh": name_zh,
                "stadiumId": finish_id,
                "secondaryIds": [start_id],
                "eventStart": start,
                "eventEnd": end,
            }
        )

    stadiums = []
    for sid, point in POINTS.items():
        race = RACES[point["race"]]
        hosted = [
            team
            for team in teams
            if team["stadiumId"] == sid or sid in team.get("secondaryIds", [])
        ]
        rec = {
            "id": sid,
            "league": point["race"],
            "pointRole": point["pointRole"],
            "name": point["name"],
            "nameZh": point["nameZh"],
            "city": point["city"],
            "cityZh": point["cityZh"],
            "country": point["country"],
            "lat": point["lat"],
            "lng": point["lng"],
            "opened": race["opened"],
            "eventHereSince": race["opened"],
            "distanceKm": race["distanceKm"],
            "courseRecordMen": race["courseRecordMen"],
            "courseRecordMenAthlete": race["courseRecordMenAthlete"],
            "courseRecordMenAthleteZh": race["courseRecordMenAthleteZh"],
            "courseRecordMenYear": race["courseRecordMenYear"],
            "courseRecordMenSource": race["courseRecordMenSource"],
            "courseRecordWomen": race["courseRecordWomen"],
            "courseRecordWomenAthlete": race["courseRecordWomenAthlete"],
            "courseRecordWomenAthleteZh": race["courseRecordWomenAthleteZh"],
            "courseRecordWomenYear": race["courseRecordWomenYear"],
            "courseRecordWomenSource": race["courseRecordWomenSource"],
            "startName": race["startName"],
            "startNameZh": race["startNameZh"],
            "finishName": race["finishName"],
            "finishNameZh": race["finishNameZh"],
            "introEn": point["introEn"],
            "introZh": point["introZh"],
            "wiki": point["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": point["sourceUrl"],
            "teamIds": [team["id"] for team in hosted],
            "secondary": point["pointRole"] == "start",
        }
        stadiums.append(rec)

    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    if len(teams) != EXPECTED_RACES:
        raise SystemExit(f"expected {EXPECTED_RACES} races, got {len(teams)}")
    if len(stadiums) != EXPECTED_POINTS:
        raise SystemExit(f"expected {EXPECTED_POINTS} start/finish points, got {len(stadiums)}")
    leagues = [team["league"] for team in teams]
    if sorted(leagues) != sorted(RACE_IDS):
        raise SystemExit(f"race leagues {leagues} != {list(RACE_IDS)}")
    starts = [s for s in stadiums if s.get("pointRole") == "start"]
    finishes = [s for s in stadiums if s.get("pointRole") == "finish"]
    if len(starts) != EXPECTED_RACES or len(finishes) != EXPECTED_RACES:
        raise SystemExit("each race needs one start pin and one finish pin")
    stadium_ids = {stadium["id"] for stadium in stadiums}
    for team in teams:
        missing = [sid for sid in (team["stadiumId"], *team.get("secondaryIds", [])) if sid not in stadium_ids]
        if missing:
            raise SystemExit(f"{team['id']} missing points {missing}")
        if "WMM" not in team.get("filterTags", []):
            raise SystemExit(f"{team['id']} missing WMM filter tag")


def assert_marathon_fields(stadiums):
    errors = []
    needed = [
        "courseRecordMen",
        "courseRecordMenAthlete",
        "courseRecordMenYear",
        "courseRecordMenSource",
        "courseRecordWomen",
        "courseRecordWomenAthlete",
        "courseRecordWomenYear",
        "courseRecordWomenSource",
        "distanceKm",
        "pointRole",
        "startName",
        "finishName",
    ]
    for stadium in stadiums:
        for key in needed:
            if stadium.get(key) in (None, ""):
                errors.append((stadium["id"], key))
        for key in ("courseRecordMenSource", "courseRecordWomenSource"):
            url = stadium.get(key) or ""
            if not str(url).startswith("https://"):
                errors.append((stadium["id"], key, "source must be https"))
        if stadium.get("distanceKm") != 42.195:
            errors.append((stadium["id"], "distanceKm"))
    if errors:
        raise SystemExit(f"marathon fields failed: {errors}")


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
            "opened",
            "eventHereSince",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    assert_marathon_fields(stadiums)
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
        print(f"OK: {OUT} ({len(payload['teams'])} races, {len(payload['stadiums'])} points)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} races, {len(payload['stadiums'])} points)")


if __name__ == "__main__":
    main()
