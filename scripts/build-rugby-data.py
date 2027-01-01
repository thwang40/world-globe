#!/usr/bin/env python3
"""Build public/data/rugby.json from scripts/rugby_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/rugby.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rugby_seed import RWC_VENUES, SEASON, SIX_NATIONS, SOURCES, STADIUMS, SUPER_RUGBY  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_SIX = 6
EXPECTED_SR = 10
EXPECTED_RWC = 8
EXPECTED_STADIUMS = 22


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe=":_()',")


def build_payload():
    teams = []
    for team in SIX_NATIONS:
        teams.append(
            {
                "id": team["id"],
                "league": "SixNations",
                "filterTags": ["SixNations"],
                "name": team["name"],
                "nameZh": team["nameZh"],
                "stadiumId": team["stadiumId"],
                "country": team["country"],
                "eventStart": "2027-02-05",
                "eventEnd": "2027-03-13",
            }
        )
    for team in SUPER_RUGBY:
        teams.append(
            {
                "id": team["id"],
                "league": "SuperRugby",
                "filterTags": ["SuperRugby"],
                "name": team["name"],
                "nameZh": team["nameZh"],
                "stadiumId": team["stadiumId"],
                "country": team["country"],
                "eventStart": "2027-02-12",
                "eventEnd": "2027-06-26",
            }
        )
    for rwc_id, name, name_zh, stadium_id in RWC_VENUES:
        teams.append(
            {
                "id": rwc_id,
                "league": "RWC2027",
                "filterTags": ["RWC2027"],
                "name": name,
                "nameZh": name_zh,
                "stadiumId": stadium_id,
                "eventStart": "2027-10-01",
                "eventEnd": "2027-11-13",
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

    for stadium in stadium_by_id.values():
        hosted = [t for t in teams if t["id"] in stadium["teamIds"]]
        leagues = {t["league"] for t in hosted}
        if "SixNations" in leagues:
            stadium["league"] = "SixNations"
        elif "SuperRugby" in leagues:
            stadium["league"] = "SuperRugby"
        elif "RWC2027" in leagues:
            stadium["league"] = "RWC2027"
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
    six = [t for t in teams if t["league"] == "SixNations"]
    sr = [t for t in teams if t["league"] == "SuperRugby"]
    rwc = [t for t in teams if t["league"] == "RWC2027"]
    if len(six) != EXPECTED_SIX:
        raise SystemExit(f"expected {EXPECTED_SIX} Six Nations teams, got {len(six)}")
    if len(sr) != EXPECTED_SR:
        raise SystemExit(f"expected {EXPECTED_SR} Super Rugby teams, got {len(sr)}")
    if len(rwc) != EXPECTED_RWC:
        raise SystemExit(f"expected {EXPECTED_RWC} RWC venues, got {len(rwc)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} stadiums, got {len(stadiums)}")
    ids = {s["id"] for s in stadiums}
    for team in teams:
        if team["stadiumId"] not in ids:
            raise SystemExit(f"team {team['id']} missing stadium {team['stadiumId']}")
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
        blob = (stadium.get("introZh") or "") + (stadium.get("nameZh") or "")
        if "球會" in blob:
            raise SystemExit(f"{stadium['id']} Chinese text contains 球會")
    for team in teams:
        if "球會" in (team.get("nameZh") or ""):
            raise SystemExit(f"{team['id']} nameZh contains 球會")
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
