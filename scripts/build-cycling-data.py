#!/usr/bin/env python3
"""Build public/data/cycling.json from scripts/cycling_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/cycling.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cycling_seed import POINTS, SEASON, SOURCES, STADIUMS  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_TDF = 18
EXPECTED_GIRO = 17
EXPECTED_VUELTA = 3
EXPECTED_STADIUMS = 38


def build_payload():
    teams = []
    for pid, league, name, name_zh, stadium_id, start, end, rnd in POINTS:
        rec = {
            "id": pid,
            "league": league,
            "filterTags": [league],
            "name": name,
            "nameZh": name_zh,
            "stadiumId": stadium_id,
            "eventStart": start,
            "eventEnd": end,
        }
        if rnd:
            rec["round"] = rnd
        teams.append(rec)

    stadium_by_id = {}
    for sid, std in STADIUMS.items():
        rec = {
            "id": sid,
            "league": "",
            **std,
            "wikiHost": "en.wikipedia.org",
            "teamIds": [],
        }
        stadium_by_id[sid] = rec

    for team in teams:
        stadium_by_id[team["stadiumId"]]["teamIds"].append(team["id"])

    for stadium in stadium_by_id.values():
        hosted = [t for t in teams if t["id"] in stadium["teamIds"]]
        leagues = {t["league"] for t in hosted}
        stadium["league"] = next(iter(leagues)) if len(leagues) == 1 else ""

    return {
        "season": SEASON,
        "sources": SOURCES,
        "teams": teams,
        "stadiums": list(stadium_by_id.values()),
    }


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    tdf = [t for t in teams if t["league"] == "TDF2027"]
    giro = [t for t in teams if t["league"] == "Giro2027"]
    vuelta = [t for t in teams if t["league"] == "Vuelta2027"]
    if len(tdf) != EXPECTED_TDF:
        raise SystemExit(f"expected {EXPECTED_TDF} TDF points, got {len(tdf)}")
    if len(giro) != EXPECTED_GIRO:
        raise SystemExit(f"expected {EXPECTED_GIRO} Giro points, got {len(giro)}")
    if len(vuelta) != EXPECTED_VUELTA:
        raise SystemExit(f"expected {EXPECTED_VUELTA} Vuelta points, got {len(vuelta)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} places, got {len(stadiums)}")
    ids = {s["id"] for s in stadiums}
    for team in teams:
        if team["stadiumId"] not in ids:
            raise SystemExit(f"point {team['id']} missing place {team['stadiumId']}")
    unused = [s["id"] for s in stadiums if not s.get("teamIds")]
    if unused:
        raise SystemExit(f"places with no points: {unused}")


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
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for stadium in stadiums:
        if "球會" in (stadium.get("introZh") or "") or "球會" in (stadium.get("nameZh") or ""):
            raise SystemExit(f"{stadium['id']} Chinese text contains 球會")
        if stadium.get("routeStatus") in {"partial", "unannounced"}:
            blob = (stadium.get("introEn") or "") + (stadium.get("noteEn") or "")
            if "Route not yet announced" not in blob:
                raise SystemExit(f"{stadium['id']} missing Route not yet announced")
            zh_blob = (stadium.get("introZh") or "") + (stadium.get("noteZh") or "")
            if "路線尚未公佈" not in zh_blob:
                raise SystemExit(f"{stadium['id']} missing 路線尚未公佈")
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
        print(f"OK: {OUT} ({len(payload['teams'])} points, {len(payload['stadiums'])} places)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} points, {len(payload['stadiums'])} places)")


if __name__ == "__main__":
    main()
