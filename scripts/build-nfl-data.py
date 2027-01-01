#!/usr/bin/env python3
"""Build public/data/nfl.json from scripts/nfl_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/nfl.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nfl_seed import SEASON, SOURCES, STADIUMS, TEAMS  # noqa: E402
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

try:
    from nfl_venue_details import DETAILS as NFL_DETAILS  # noqa: E402
except ImportError:
    NFL_DETAILS = {}

EXPECTED_TEAMS = 32
EXPECTED_STADIUMS = 30
DIVISIONS = (
    "AFC East",
    "AFC North",
    "AFC South",
    "AFC West",
    "NFC East",
    "NFC North",
    "NFC South",
    "NFC West",
)


def build_payload():
    teams = []
    stadium_by_id = {}

    for t in TEAMS:
        teams.append(
            {
                "id": t["id"],
                "league": "NFL",
                "conference": t["conference"],
                "filterTags": t.get("filterTags", []),
                "name": t["name"],
                "nameZh": t["nameZh"],
                "stadiumId": t["stadiumId"],
            }
        )

    for sid, std in STADIUMS.items():
        stadium_by_id[sid] = {
            "id": sid,
            "league": "NFL",
            "name": std["name"],
            "nameZh": std["nameZh"],
            "city": std["city"],
            "cityZh": std["cityZh"],
            "country": std["country"],
            "lat": std["lat"],
            "lng": std["lng"],
            "opened": std["opened"],
            "capacity": std["capacity"],
            "surface": std["surface"],
            "roof": std["roof"],
            "introEn": std["introEn"],
            "introZh": std["introZh"],
            "wiki": std["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": std["sourceUrl"],
            "teamIds": [],
        }
        merge_detail_into_stadium(stadium_by_id[sid], NFL_DETAILS.get(sid))

    for team in teams:
        stadium_by_id[team["stadiumId"]]["teamIds"].append(team["id"])

    for stadium in stadium_by_id.values():
        if len(stadium["teamIds"]) > 1:
            stadium["sharedVenue"] = True

    stadiums = list(stadium_by_id.values())
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    if len(teams) != EXPECTED_TEAMS:
        raise SystemExit(f"expected {EXPECTED_TEAMS} teams, got {len(teams)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} stadiums, got {len(stadiums)}")
    confs = {t["conference"] for t in teams}
    if confs != set(DIVISIONS):
        missing = set(DIVISIONS) - confs
        extra = confs - set(DIVISIONS)
        raise SystemExit(f"division mismatch missing={missing} extra={extra}")
    for div in DIVISIONS:
        group = [t for t in teams if t["conference"] == div]
        if len(group) != 4:
            raise SystemExit(f"{div} has {len(group)} teams, expected 4")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    assert_required_fields(
        teams,
        stadiums,
        ["id", "league", "name", "nameZh", "stadiumId", "conference"],
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "lat",
            "lng",
            "capacity",
            "surface",
            "roof",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)
    detail_errors = assert_all_venue_details(
        stadiums, require_all=len(NFL_DETAILS) >= EXPECTED_STADIUMS
    )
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
        print(f"OK: {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")


if __name__ == "__main__":
    main()