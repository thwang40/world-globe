#!/usr/bin/env python3
"""Build public/data/combat.json from scripts/combat_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/combat.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from combat_seed import ICONIC_VENUES, SEASON, SOURCES, STADIUMS  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_VENUES = 8
EXPECTED_STADIUMS = 8


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe=":_()',")


def build_payload():
    teams = []
    for venue in ICONIC_VENUES:
        teams.append(
            {
                "id": venue["id"],
                "league": venue["league"],
                "filterTags": venue.get("filterTags", [venue["league"]]),
                "name": venue["name"],
                "nameZh": venue["nameZh"],
                "stadiumId": venue["stadiumId"],
                "country": venue.get("country"),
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
        tags = set()
        for t in hosted:
            tags.update(t.get("filterTags") or [t["league"]])
        if "Boxing" in tags and "UFC" in tags:
            stadium["league"] = "Boxing"
        elif "UFC" in tags:
            stadium["league"] = "UFC"
        else:
            stadium["league"] = hosted[0]["league"] if hosted else "Boxing"

    return {
        "season": SEASON,
        "sources": SOURCES,
        "teams": teams,
        "stadiums": list(stadium_by_id.values()),
    }


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    if len(teams) != EXPECTED_VENUES:
        raise SystemExit(f"expected {EXPECTED_VENUES} venues, got {len(teams)}")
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