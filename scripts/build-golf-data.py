#!/usr/bin/env python3
"""Build public/data/golf.json from scripts/golf_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/golf.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from golf_events import EXPECTED_TOUR_COUNTS  # noqa: E402
from golf_seed import EVENTS, SEASON, SOURCES, STADIUMS  # noqa: E402
from golf_venue_details import DETAILS as GOLF_DETAILS  # noqa: E402
from golf_venue_details_extra import DETAILS_EXTRA  # noqa: E402
from sports_build_common import (  # noqa: E402
    assert_intro_opened_match,
    assert_no_trailing_paren_name,
    assert_required_fields,
    assert_sport_zh_tw,
)
from sports_story_common import (  # noqa: E402
    assert_detail_uses_stadium_name_zh,
    detail_section_text,
    stadium_name_zh_variants,
)
from sports_venue_detail import (  # noqa: E402
    assert_all_venue_details,
    merge_detail_into_stadium,
)

GOLF_DETAILS_ALL = {**GOLF_DETAILS, **DETAILS_EXTRA}
LEGACY_EVENT_COUNT = 11
FAMOUS_COURSES = {"golf-crs-augusta-national", "golf-crs-st-andrews", "golf-crs-pebble-beach"}
YARDS_TO_METRES = 0.9144


def _longest_name_substring_in_text(name_zh, text, min_len=4):
    if not name_zh or not text:
        return ""
    best = ""
    for i in range(len(name_zh)):
        for j in range(len(name_zh), i + min_len - 1, -1):
            sub = name_zh[i:j]
            if sub in text and len(sub) > len(best):
                best = sub
    if best and best != name_zh:
        return best
    return ""


def ensure_detail_mentions_stadium_name_zh(stadium):
    """Register nameZhAliases from intro/detail overlap; never inject meta lead copy."""
    names = stadium_name_zh_variants(stadium)
    zh = detail_section_text(stadium, "zh")
    if any(n in zh for n in names):
        return
    nz = (stadium.get("nameZh") or "").strip()
    if not nz:
        return
    intro_zh = (stadium.get("introZh") or "").strip()
    if intro_zh and nz in intro_zh:
        aliases = list(stadium.get("nameZhAliases") or [])
        if nz not in aliases:
            stadium["nameZhAliases"] = aliases + [nz]
        if any(n in zh for n in stadium_name_zh_variants(stadium)):
            return
    for blob in (zh, intro_zh, (stadium.get("introEn") or "")):
        sub = _longest_name_substring_in_text(nz, blob)
        if sub:
            aliases = list(stadium.get("nameZhAliases") or [])
            if sub not in aliases:
                aliases.append(sub)
            stadium["nameZhAliases"] = aliases
            if any(n in zh for n in stadium_name_zh_variants(stadium)):
                return


def on_tour(team, tour):
    return tour in (team.get("filterTags") or [])


def build_payload():
    teams = []
    for t in EVENTS:
        team = {
            "id": t["id"],
            "league": t["league"],
            "filterTags": list(t.get("filterTags") or []),
            "name": t["name"],
            "nameZh": t["nameZh"],
            "stadiumId": t["stadiumId"],
            "eventStart": t.get("eventStart") or "",
            "eventEnd": t.get("eventEnd") or "",
        }
        if t.get("datesByTour"):
            team["datesByTour"] = t["datesByTour"]
        if t.get("datesUnannounced"):
            team["datesUnannounced"] = True
        teams.append(team)

    stadium_by_id = {}
    for sid, std in STADIUMS.items():
        hosted = [team for team in teams if team["stadiumId"] == sid]
        rec = {
            "id": sid,
            "league": hosted[0]["league"] if hosted else "",
            **std,
            "lengthM": round(std["lengthYards"] * YARDS_TO_METRES),
            "wikiHost": "en.wikipedia.org",
            "teamIds": [team["id"] for team in hosted],
        }
        if len(hosted) > 1:
            rec["sharedVenue"] = True
        merge_detail_into_stadium(rec, GOLF_DETAILS_ALL.get(sid))
        ensure_detail_mentions_stadium_name_zh(rec)
        stadium_by_id[sid] = rec

    stadiums = list(stadium_by_id.values())
    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    legacy = {e["id"] for e in EVENTS if e["id"].startswith("golf-evt-")}  # all
    # Ensure original headline events remain
    original_ids = {
        "golf-evt-players",
        "golf-evt-masters",
        "golf-evt-chevron",
        "golf-evt-pga-championship",
        "golf-evt-us-womens-open",
        "golf-evt-us-open",
        "golf-evt-womens-pga",
        "golf-evt-evian",
        "golf-evt-open",
        "golf-evt-womens-open",
        "golf-evt-ryder-cup",
    }
    got_ids = {t["id"] for t in teams}
    if not original_ids <= got_ids:
        raise SystemExit(f"missing legacy golf events {original_ids - got_ids}")
    for tour, expected in EXPECTED_TOUR_COUNTS.items():
        count = sum(1 for t in teams if on_tour(t, tour))
        if count != expected:
            raise SystemExit(f"{tour} tour events {count} != {expected}")
    stadium_ids = {stadium["id"] for stadium in stadiums}
    for team in teams:
        if team["stadiumId"] not in stadium_ids:
            raise SystemExit(f"unknown stadium {team['stadiumId']} for {team['id']}")
    if len(stadium_ids) != len(stadiums):
        raise SystemExit("duplicate stadium ids")
    famous = {team["stadiumId"] for team in teams if "Famous" in team.get("filterTags", [])}
    if famous != FAMOUS_COURSES:
        raise SystemExit(f"famous courses {famous} != {FAMOUS_COURSES}")
    missing_detail = [s["id"] for s in stadiums if s["id"] not in GOLF_DETAILS_ALL]
    if missing_detail:
        raise SystemExit(f"missing venue detail for {missing_detail}")


def assert_golf_fields(stadiums):
    errors = []
    for stadium in stadiums:
        sid = stadium["id"]
        if not stadium.get("openedUnknown") and not stadium.get("opened"):
            errors.append((sid, "opened"))
        if stadium.get("openedUnknown") and not (stadium.get("openedLabelEn") and stadium.get("openedLabelZh")):
            errors.append((sid, "openedLabel"))
        if stadium.get("lengthM") != round(stadium["lengthYards"] * YARDS_TO_METRES):
            errors.append((sid, "lengthM"))
    if errors:
        raise SystemExit(f"golf course fields failed: {errors}")


def validate_payload(payload):
    assert_counts(payload)
    teams, stadiums = payload["teams"], payload["stadiums"]
    team_fields = ["id", "league", "name", "nameZh", "stadiumId"]
    assert_required_fields(
        teams,
        stadiums,
        team_fields,
        [
            "id",
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
            "lat",
            "lng",
            "eventHereSince",
            "par",
            "lengthYards",
            "lengthM",
            "lengthNoteEn",
            "lengthNoteZh",
            "designer",
            "designerZh",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for team in teams:
        if team.get("datesUnannounced"):
            continue
        if not team.get("eventStart") or not team.get("eventEnd"):
            raise SystemExit(f"{team['id']} missing dates")
    assert_golf_fields(stadiums)
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)
    detail_errors = assert_all_venue_details(stadiums, require_all=True)
    if detail_errors:
        raise SystemExit("venue detail validation:\n" + "\n".join(str(e) for e in detail_errors))
    assert_detail_uses_stadium_name_zh(stadiums)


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
        pga = sum(1 for t in payload["teams"] if on_tour(t, "PGA"))
        lpga = sum(1 for t in payload["teams"] if on_tour(t, "LPGA"))
        dp = sum(1 for t in payload["teams"] if on_tour(t, "DPWorld"))
        print(
            f"OK: {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} courses; "
            f"PGA {pga}, LPGA {lpga}, DPWorld {dp})"
        )
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} courses)")


if __name__ == "__main__":
    main()