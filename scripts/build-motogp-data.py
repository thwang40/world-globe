#!/usr/bin/env python3
"""Build public/data/motogp.json from scripts/motogp_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/motogp.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motogp_seed import BASES, CIRCUITS, RACES, SEASON, SOURCES, TEAMS  # noqa: E402

# Sunday race dates from MotoGP 2027 calendar (motogp.com blog, 25 Sep 2026).
OFFICIAL_RACE_SUNDAYS = {
    1: "2027-03-07",
    2: "2027-03-14",
    3: "2027-04-04",
    4: "2027-04-11",
    5: "2027-04-25",
    6: "2027-05-09",
    7: "2027-05-16",
    8: "2027-05-30",
    9: "2027-06-13",
    10: "2027-06-27",
    11: "2027-07-11",
    12: "2027-07-18",
    13: "2027-08-15",
    14: "2027-08-29",
    15: "2027-09-12",
    16: "2027-09-19",
    17: "2027-10-03",
    18: "2027-10-17",
    19: "2027-10-24",
    20: "2027-10-31",
    21: "2027-11-14",
    22: "2027-11-28",
}
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_RACES = 22
EXPECTED_TEAMS = 11
EXPECTED_CIRCUITS = 22
EXPECTED_BASES = 11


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
            }
        )

    for team in TEAMS:
        teams.append(
            {
                "id": team["id"],
                "league": "Teams",
                "name": team["name"],
                "nameZh": team["nameZh"],
                "stadiumId": team["baseId"],
                "constructor": team["constructor"],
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
            "opened": circ["opened"],
            "eventHereSince": circ["firstGp"],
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
            "lapRecordSource": circ.get("lapRecordSource"),
            "firstGp": circ["firstGp"],
            "teamIds": [],
        }

    for bid, base in BASES.items():
        stadium_by_id[bid] = {
            "id": bid,
            "league": "Teams",
            "name": base["name"],
            "nameZh": base["nameZh"],
            "city": base["city"],
            "cityZh": base["cityZh"],
            "country": base["country"],
            "lat": base["lat"],
            "lng": base["lng"],
            "opened": base["opened"],
            "capacityUnknown": True,
            "introEn": base["introEn"],
            "introZh": base["introZh"],
            "wiki": base["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": base["sourceUrl"],
            "teamIds": [],
        }

    for team in teams:
        stadium_by_id[team["stadiumId"]]["teamIds"].append(team["id"])

    return {
        "season": SEASON,
        "sources": SOURCES,
        "teams": teams,
        "stadiums": list(stadium_by_id.values()),
    }


def assert_lap_record_sources(cal_stadiums):
    for rec in cal_stadiums:
        lr = rec.get("lapRecord") or ""
        src = rec.get("lapRecordSource")
        if str(lr).startswith("—") or "Not yet" in lr or "尚未" in str(rec.get("lapRecordZh") or ""):
            if src:
                raise SystemExit(f"{rec['id']} must not have lapRecordSource without a published lap time")
            continue
        if not src or not str(src).startswith("https://www.motogp.com/"):
            raise SystemExit(f"{rec['id']} lap record requires motogp.com source URL")


def assert_official_calendar(cal_teams):
    for race in cal_teams:
        expected = OFFICIAL_RACE_SUNDAYS.get(race["round"])
        if not expected:
            raise SystemExit(f"no official date for round {race['round']}")
        if race.get("raceEnd") != expected:
            raise SystemExit(
                f"round {race['round']} raceEnd {race.get('raceEnd')!r} != official {expected}"
            )


def assert_counts(payload):
    teams = payload["teams"]
    stadiums = payload["stadiums"]
    cal_teams = [t for t in teams if t["league"] == "Calendar"]
    team_entries = [t for t in teams if t["league"] == "Teams"]
    cal_stadiums = [s for s in stadiums if s["league"] == "Calendar"]
    bases = [s for s in stadiums if s["league"] == "Teams"]
    if len(cal_teams) != EXPECTED_RACES:
        raise SystemExit(f"expected {EXPECTED_RACES} calendar races, got {len(cal_teams)}")
    assert_official_calendar(cal_teams)
    if len(team_entries) != EXPECTED_TEAMS:
        raise SystemExit(f"expected {EXPECTED_TEAMS} teams, got {len(team_entries)}")
    if len(cal_stadiums) != EXPECTED_CIRCUITS:
        raise SystemExit(f"expected {EXPECTED_CIRCUITS} circuits, got {len(cal_stadiums)}")
    assert_lap_record_sources(cal_stadiums)
    if len(bases) != EXPECTED_BASES:
        raise SystemExit(f"expected {EXPECTED_BASES} team bases, got {len(bases)}")
    rounds = sorted(t["round"] for t in cal_teams)
    if rounds != list(range(1, EXPECTED_RACES + 1)):
        raise SystemExit(f"calendar rounds must be 1..{EXPECTED_RACES}, got {rounds}")
    ids = {s["id"] for s in stadiums}
    for team in teams:
        if team["stadiumId"] not in ids:
            raise SystemExit(f"team {team['id']} missing venue {team['stadiumId']}")
    unused = [s["id"] for s in stadiums if not s.get("teamIds")]
    if unused:
        raise SystemExit(f"venues with no teams: {unused}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId"],
        [
            "id",
            "league",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
            "lat",
            "lng",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for team in teams:
        if team["league"] == "Calendar" and not team.get("round"):
            raise SystemExit(f"calendar team missing round: {team['id']}")
        if "球會" in (team.get("nameZh") or ""):
            raise SystemExit(f"{team['id']} nameZh contains 球會")
    for stadium in stadiums:
        if stadium["league"] == "Calendar":
            for key in ("lengthKm", "corners", "lapRecord", "lapRecordZh", "firstGp"):
                if stadium.get(key) is None:
                    raise SystemExit(f"circuit {stadium['id']} missing {key}")
        if not stadium.get("opened"):
            raise SystemExit(f"{stadium['id']} missing opened")
        blob = (stadium.get("introZh") or "") + (stadium.get("nameZh") or "")
        if "球會" in blob:
            raise SystemExit(f"{stadium['id']} Chinese text contains 球會")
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
        print(f"OK: {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} places)")
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} places)")


if __name__ == "__main__":
    main()
