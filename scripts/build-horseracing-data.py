#!/usr/bin/env python3
"""Build public/data/horseracing.json from scripts/horseracing_seed.py (offline)."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/horseracing.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from horseracing_seed import EVENTS, SEASON, SOURCES, VENUES  # noqa: E402
from horseracing_venue_details import DETAILS  # noqa: E402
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

EXPECTED_EVENTS = 11
EXPECTED_VENUES = 10


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe="_()':")


def ensure_detail_mentions_stadium_name_zh(stadium):
    names = stadium_name_zh_variants(stadium)
    zh = detail_section_text(stadium, "zh")
    if any(n in zh for n in names):
        return
    nz = (stadium.get("nameZh") or "").strip()
    if not nz:
        return
    detail = stadium.get("detail") or {}
    visit = (detail.get("visitZh") or "").strip()
    detail["visitZh"] = f"前往{nz}：" + visit if visit else f"前往{nz}可參加賽期導覽或公開賽事日，請留意主辦方公告。"


def build_payload():
    teams = []
    for evt in EVENTS:
        team = {
            "id": evt["id"],
            "league": evt["league"],
            "filterTags": list(evt.get("filterTags") or [evt["league"]]),
            "name": evt["name"],
            "nameZh": evt["nameZh"],
            "stadiumId": evt["stadiumId"],
            "eventStart": evt["eventStart"],
            "eventEnd": evt["eventEnd"],
        }
        if evt.get("surface"):
            team["surface"] = evt["surface"]
        teams.append(team)

    stadium_by_id = {}
    for sid, ven in VENUES.items():
        hosted = [t for t in teams if t["stadiumId"] == sid]
        detail = DETAILS.get(sid)
        if not detail:
            raise SystemExit(f"missing venue detail for {sid}")
        rec = {
            "id": sid,
            "league": hosted[0]["league"] if hosted else "",
            "name": ven["name"],
            "nameZh": ven["nameZh"],
            "city": ven["city"],
            "cityZh": ven["cityZh"],
            "country": ven["country"],
            "lat": ven["lat"],
            "lng": ven["lng"],
            "opened": ven.get("opened"),
            "venueOpened": ven.get("opened"),
            "eventHereSince": ven.get("opened"),
            "capacity": ven.get("capacity"),
            "mainCourt": ven["mainCourt"],
            "mainCourtZh": ven["mainCourtZh"],
            "surface": ven.get("surface"),
            "introEn": ven["introEn"],
            "introZh": ven["introZh"],
            "wiki": ven["wiki"],
            "wikiHost": "en.wikipedia.org",
            "sourceUrl": wiki_url(ven["wiki"]),
            "teamIds": [t["id"] for t in hosted],
        }
        if ven.get("openedUnknown"):
            rec["openedUnknown"] = True
            rec.pop("opened", None)
            rec.pop("venueOpened", None)
            rec.pop("eventHereSince", None)
        if len(hosted) > 1:
            rec["sharedVenue"] = True
        merge_detail_into_stadium(rec, detail)
        ensure_detail_mentions_stadium_name_zh(rec)
        stadium_by_id[sid] = rec

    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": list(stadium_by_id.values())}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    if len(teams) != EXPECTED_EVENTS:
        raise SystemExit(f"expected {EXPECTED_EVENTS} events, got {len(teams)}")
    if len(stadiums) != EXPECTED_VENUES:
        raise SystemExit(f"expected {EXPECTED_VENUES} venues, got {len(stadiums)}")
    by_league = {}
    for t in teams:
        by_league[t["league"]] = by_league.get(t["league"], 0) + 1
    if by_league.get("TripleCrown") != 3:
        raise SystemExit(f"TripleCrown count {by_league.get('TripleCrown')}")
    if by_league.get("Europe") != 3:
        raise SystemExit(f"Europe count {by_league.get('Europe')}")
    if by_league.get("AsiaPacific") != 5:
        raise SystemExit(f"AsiaPacific count {by_league.get('AsiaPacific')}")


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
            "mainCourt",
            "mainCourtZh",
            "introEn",
            "introZh",
            "wiki",
            "sourceUrl",
        ],
    )
    for stadium in stadiums:
        if not stadium.get("openedUnknown") and not stadium.get("opened"):
            raise SystemExit(f"{stadium['id']} missing opened")
        if stadium.get("capacity") is None:
            raise SystemExit(f"{stadium['id']} missing capacity")
    assert_no_trailing_paren_name(stadiums)
    assert_sport_zh_tw(teams, stadiums)
    assert_intro_opened_match(stadiums)
    detail_errors = assert_all_venue_details(stadiums, require_all=True)
    if detail_errors:
        raise SystemExit("venue detail validation:\n" + str(detail_errors[:12]))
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
        print(f"OK: {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} events, {len(payload['stadiums'])} venues)")


if __name__ == "__main__":
    main()