#!/usr/bin/env python3
"""Build public/data/cricket.json from scripts/cricket_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/cricket.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cricket_seed import IPL_TEAMS, SEASON, SOURCES, STADIUMS, TEST_GROUNDS  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_IPL = 10
EXPECTED_TEST = 30
EXPECTED_STADIUMS = 38


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe=":_()',")


def build_payload():
    teams = []
    for team in IPL_TEAMS:
        rec = {
            "id": team["id"],
            "league": "IPL",
            "filterTags": ["IPL"],
            "name": team["name"],
            "nameZh": team["nameZh"],
            "stadiumId": team["stadiumId"],
            "eventStart": "2027-03-27",
            "eventEnd": "2027-05-30",
        }
        if team.get("secondaryIds"):
            rec["secondaryIds"] = list(team["secondaryIds"])
        teams.append(rec)

    for test_id, name, name_zh, stadium_id in TEST_GROUNDS:
        teams.append(
            {
                "id": test_id,
                "league": "Test",
                "filterTags": ["Test"],
                "name": name,
                "nameZh": name_zh,
                "stadiumId": stadium_id,
            }
        )

    stadium_by_id = {}
    for sid, std in STADIUMS.items():
        rec = {
            "id": sid,
            "league": "",
            **std,
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": wiki_url(std["wiki"]),
            "teamIds": [],
        }
        stadium_by_id[sid] = rec

    for team in teams:
        stadium_by_id[team["stadiumId"]]["teamIds"].append(team["id"])
        for extra in team.get("secondaryIds") or []:
            stadium_by_id[extra]["teamIds"].append(team["id"])
            stadium_by_id[extra]["secondary"] = True

    for stadium in stadium_by_id.values():
        hosted = [t for t in teams if t["id"] in stadium["teamIds"]]
        leagues = {t["league"] for t in hosted}
        if "IPL" in leagues:
            stadium["league"] = "IPL"
        elif "Test" in leagues:
            stadium["league"] = "Test"
        if len(stadium["teamIds"]) > 1:
            stadium["sharedVenue"] = True

    return {
        "season": SEASON,
        "sources": SOURCES,
        "teams": teams,
        "stadiums": list(stadium_by_id.values()),
    }


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    ipl = [t for t in teams if t["league"] == "IPL"]
    tests = [t for t in teams if t["league"] == "Test"]
    if len(ipl) != EXPECTED_IPL:
        raise SystemExit(f"expected {EXPECTED_IPL} IPL teams, got {len(ipl)}")
    if len(tests) != EXPECTED_TEST:
        raise SystemExit(f"expected {EXPECTED_TEST} Test grounds, got {len(tests)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} stadiums, got {len(stadiums)}")
    ids = {s["id"] for s in stadiums}
    for team in teams:
        if team["stadiumId"] not in ids:
            raise SystemExit(f"team {team['id']} missing stadium {team['stadiumId']}")
        for extra in team.get("secondaryIds") or []:
            if extra not in ids:
                raise SystemExit(f"team {team['id']} missing secondary {extra}")
    unused = [s["id"] for s in stadiums if not s.get("teamIds")]
    if unused:
        raise SystemExit(f"stadiums with no teams: {unused}")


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
            "capacity",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for stadium in stadiums:
        if not stadium.get("openedUnknown") and not stadium.get("opened"):
            raise SystemExit(f"{stadium['id']} missing opened")
        if "板球" in (stadium.get("nameZh") or ""):
            raise SystemExit(f"{stadium['id']} nameZh must not contain 板球")
        if "球會" in (stadium.get("introZh") or "") or "球會" in (stadium.get("nameZh") or ""):
            raise SystemExit(f"{stadium['id']} Chinese text contains 球會")
    for team in teams:
        if "板球" in (team.get("nameZh") or "") or "球會" in (team.get("nameZh") or ""):
            raise SystemExit(f"{team['id']} nameZh contains a banned fragment")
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
        print(f"OK: {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")


if __name__ == "__main__":
    main()
