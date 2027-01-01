#!/usr/bin/env python3
"""Build public/data/esports.json from scripts/esports_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/esports.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from esports_seed import (  # noqa: E402
    LANDMARKS,
    SEASON,
    SOURCES,
    STADIUMS,
    TI_EVENTS,
    WORLDS_2027,
)
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)

EXPECTED_WORLDS = 4
EXPECTED_LANDMARKS = 3
EXPECTED_TI = 13
EXPECTED_STADIUMS = 18


def build_payload():
    teams = []
    for row in WORLDS_2027:
        rec = {
            "id": row["id"],
            "league": "Worlds2027",
            "filterTags": ["Worlds2027"],
            "name": row["name"],
            "nameZh": row["nameZh"],
            "stadiumId": row["stadiumId"],
        }
        if row.get("datesUnannounced"):
            rec["datesUnannounced"] = True
        if row.get("eventStart"):
            rec["eventStart"] = row["eventStart"]
            rec["eventEnd"] = row["eventEnd"]
        teams.append(rec)

    for row in LANDMARKS:
        league = "LCK" if row["id"].startswith("esports-lck") else "IEM"
        teams.append(
            {
                "id": row["id"],
                "league": league,
                "filterTags": [league],
                "name": row["name"],
                "nameZh": row["nameZh"],
                "stadiumId": row["stadiumId"],
                "country": row.get("country"),
            }
        )

    for tid, year, name, name_zh, stadium_id, start, end in TI_EVENTS:
        rec = {
            "id": tid,
            "league": "TI",
            "filterTags": ["TI"],
            "name": name,
            "nameZh": name_zh,
            "stadiumId": stadium_id,
            "year": year,
        }
        if start:
            rec["eventStart"] = start
            rec["eventEnd"] = end
        else:
            rec["datesUnannounced"] = True
        teams.append(rec)

    stadium_by_id = {}
    for sid, std in STADIUMS.items():
        stadium_by_id[sid] = {
            "id": sid,
            "league": "",
            **std,
            "wikiHost": "en.wikipedia.org",
            "teamIds": [],
        }

    for team in teams:
        sid = team["stadiumId"]
        stadium_by_id[sid]["teamIds"].append(team["id"])
        leagues = {t["league"] for t in teams if t["stadiumId"] == sid}
        if "Worlds2027" in leagues:
            stadium_by_id[sid]["league"] = "Worlds2027"
        elif "TI" in leagues:
            stadium_by_id[sid]["league"] = "TI"
        elif "LCK" in leagues:
            stadium_by_id[sid]["league"] = "LCK"
        elif "IEM" in leagues:
            stadium_by_id[sid]["league"] = "IEM"

    for stadium in stadium_by_id.values():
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
    worlds = [t for t in teams if t["league"] == "Worlds2027"]
    landmarks_lck = [t for t in teams if t["league"] == "LCK"]
    landmarks_iem = [t for t in teams if t["league"] == "IEM"]
    ti = [t for t in teams if t["league"] == "TI"]
    if len(worlds) != EXPECTED_WORLDS:
        raise SystemExit(f"expected {EXPECTED_WORLDS} Worlds rows, got {len(worlds)}")
    if len(landmarks_lck) != 1 or len(landmarks_iem) != 2:
        raise SystemExit(f"expected 3 landmarks, got LCK={len(landmarks_lck)} IEM={len(landmarks_iem)}")
    if len(ti) != EXPECTED_TI:
        raise SystemExit(f"expected {EXPECTED_TI} TI rows, got {len(ti)}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} stadiums, got {len(stadiums)}")
    for team in teams:
        if team["stadiumId"] not in {s["id"] for s in stadiums}:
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
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for stadium in stadiums:
        if not stadium.get("openedUnknown") and stadium.get("opened") is None:
            raise SystemExit(f"{stadium['id']} missing opened")
        if not stadium.get("capacityUnknown") and stadium.get("capacity") is None:
            raise SystemExit(f"{stadium['id']} missing capacity")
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
        print(f"OK: {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")


if __name__ == "__main__":
    main()