#!/usr/bin/env python3
"""Build public/data/f1.json from scripts/f1_seed.py (offline; no Wikipedia fetch)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/f1.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from f1_seed import CIRCUITS, CONSTRUCTORS, FACTORIES, RACES, SEASON, SOURCES  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_RACES = 24
EXPECTED_SPRINTS = 10
EXPECTED_CONSTRUCTORS = 11
EXPECTED_CIRCUITS = 24


def build_payload():
    teams = []
    stadium_by_id = {}

    for race in RACES:
        teams.append(
            {
                "id": race["id"],
                "league": "Calendar",
                "name": race["name"],
                "nameZh": race["nameZh"],
                "stadiumId": race["circuitId"],
                "round": race["round"],
                "raceEnd": race["raceEnd"],
                "sprint": bool(race.get("sprint")),
            }
        )

    for con in CONSTRUCTORS:
        teams.append(
            {
                "id": con["id"],
                "league": "Constructors",
                "name": con["name"],
                "nameZh": con["nameZh"],
                "stadiumId": con["factoryId"],
            }
        )

    for cid, circ in CIRCUITS.items():
        stadium_by_id[cid] = {
            "id": cid,
            "league": "Calendar",
            "name": circ["name"],
            "nameZh": circ["nameZh"],
            "city": circ["city"],
            "cityZh": circ["cityZh"],
            "country": circ["country"],
            "lat": circ["lat"],
            "lng": circ["lng"],
            "opened": circ["firstGp"],
            "capacityUnknown": True,
            "introEn": circ["introEn"],
            "introZh": circ["introZh"],
            "wiki": circ["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": circ["sourceUrl"],
            "lengthKm": circ["lengthKm"],
            "corners": circ["corners"],
            "lapRecord": circ["lapRecord"],
            "lapRecordZh": circ["lapRecordZh"],
            "firstGp": circ["firstGp"],
            "teamIds": [],
        }

    for fid, fac in FACTORIES.items():
        stadium_by_id[fid] = {
            "id": fid,
            "league": "Constructors",
            "name": fac["name"],
            "nameZh": fac["nameZh"],
            "city": fac["city"],
            "cityZh": fac["cityZh"],
            "country": fac["country"],
            "lat": fac["lat"],
            "lng": fac["lng"],
            "opened": fac["opened"],
            "capacityUnknown": True,
            "introEn": fac["introEn"],
            "introZh": fac["introZh"],
            "wiki": fac["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": fac["sourceUrl"],
            "teamIds": [],
        }

    for team in teams:
        stadium_by_id[team["stadiumId"]]["teamIds"].append(team["id"])

    stadiums = list(stadium_by_id.values())
    return {
        "season": SEASON,
        "sources": SOURCES,
        "teams": teams,
        "stadiums": stadiums,
    }


def assert_counts(payload):
    teams = payload["teams"]
    stadiums = payload["stadiums"]
    cal_teams = [t for t in teams if t["league"] == "Calendar"]
    con_teams = [t for t in teams if t["league"] == "Constructors"]
    cal_stadiums = [s for s in stadiums if s["league"] == "Calendar"]
    if len(cal_teams) != EXPECTED_RACES:
        raise SystemExit(f"expected {EXPECTED_RACES} calendar races, got {len(cal_teams)}")
    if len(con_teams) != EXPECTED_CONSTRUCTORS:
        raise SystemExit(f"expected {EXPECTED_CONSTRUCTORS} constructors, got {len(con_teams)}")
    if len(cal_stadiums) != EXPECTED_CIRCUITS:
        raise SystemExit(f"expected {EXPECTED_CIRCUITS} circuits, got {len(cal_stadiums)}")
    sprints = sum(1 for t in cal_teams if t.get("sprint"))
    if sprints != EXPECTED_SPRINTS:
        raise SystemExit(f"expected {EXPECTED_SPRINTS} sprint weekends, got {sprints}")
    rounds = sorted(t["round"] for t in cal_teams)
    if rounds != list(range(1, EXPECTED_RACES + 1)):
        raise SystemExit(f"calendar rounds must be 1..{EXPECTED_RACES}, got {rounds}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId"],
        ["id", "league", "name", "nameZh", "city", "cityZh", "lat", "lng", "introEn", "introZh", "wiki", "sourceUrl"],
    )
    for team in teams:
        if team["league"] == "Calendar" and not team.get("round"):
            raise SystemExit(f"calendar team missing round: {team['id']}")
    for stadium in stadiums:
        if stadium["league"] == "Calendar":
            for key in ("lengthKm", "corners", "lapRecord", "lapRecordZh", "firstGp"):
                if stadium.get(key) is None:
                    raise SystemExit(f"circuit {stadium['id']} missing {key}")
        if not stadium.get("teamIds"):
            raise SystemExit(f"stadium {stadium['id']} has no teamIds")
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    if args.validate_only:
        if not OUT.is_file():
            raise SystemExit(f"missing committed data: {OUT}")
        payload = json.loads(OUT.read_text(encoding="utf-8"))
    else:
        payload = build_payload()
    validate_payload(payload)
    if args.validate_only:
        print(f"OK: {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} places)")
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} places)")


if __name__ == "__main__":
    main()