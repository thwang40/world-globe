#!/usr/bin/env python3
"""Build public/data/volleyball.json from scripts/volleyball_seed.py (offline)."""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/data/volleyball.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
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
from volleyball_seed import SEASON, SOURCES, STADIUMS, TEAMS  # noqa: E402
from volleyball_venue_details import DETAILS  # noqa: E402

# Club counts per 2026–27 competition, keyed by division where a league has two.
EXPECTED_TEAMS = {
    "TPVL": 5,
    "SV.Men": 12,
    "SV.Women": 14,
    "SuperLega": 12,
    "SerieA1": 14,
    "Efeler": 14,
    "Sultanlar": 14,
    "PlusLiga": 14,
    "TauronKobiet": 12,
    "BR.Men": 12,
    "BR.Women": 12,
    "KR.Men": 7,
    "KR.Women": 7,
}
EXPECTED_STADIUMS = 127


def team_record(team):
    rec = {"id": team["id"], "league": team["league"]}
    if team.get("conference"):
        rec["conference"] = team["conference"]
    rec.update(
        filterTags=[],
        name=team["name"],
        nameZh=team["nameZh"],
        stadiumId=team["stadiumId"],
    )
    if team.get("secondaryIds"):
        rec["secondaryIds"] = list(team["secondaryIds"])
    return rec


def _longest_name_substring_in_text(name_zh, text, min_len=6):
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
    """Align with baseball/basketball/football story validator (nameZh or aliases in 繁中 detail)."""
    names = stadium_name_zh_variants(stadium)
    zh = detail_section_text(stadium, "zh")
    if any(n in zh for n in names):
        return
    nz = (stadium.get("nameZh") or "").strip()
    if not nz:
        return
    for blob in (zh, (stadium.get("introZh") or "")):
        sub = _longest_name_substring_in_text(nz, blob)
        if sub:
            aliases = list(stadium.get("nameZhAliases") or [])
            if sub not in aliases:
                aliases.append(sub)
            stadium["nameZhAliases"] = aliases
            if any(n in zh for n in stadium_name_zh_variants(stadium)):
                return
    detail = stadium.get("detail") or {}
    visit = (detail.get("visitZh") or "").strip()
    lead = f"賽事與地圖標題使用「{nz}」這個正式館名。"
    detail["visitZh"] = lead + visit


def source_url(std, detail):
    if std.get("wiki"):
        return f"https://{std['wikiHost']}/wiki/{quote(std['wiki'].replace(' ', '_'), safe='_()')}"
    return detail["sources"][0]


def build_payload():
    teams = [team_record(t) for t in TEAMS]

    stadiums = []
    for sid, std in STADIUMS.items():
        primary = [t for t in teams if t["stadiumId"] == sid]
        tenants = primary + [t for t in teams if sid in t.get("secondaryIds", [])]
        if not tenants:
            raise SystemExit(f"stadium without a team: {sid}")
        detail = DETAILS.get(sid)
        if not detail:
            raise SystemExit(f"stadium without a venue story: {sid}")
        rec = {"id": sid, "league": tenants[0]["league"]}
        for key in (
            "name",
            "nameZh",
            "city",
            "cityZh",
            "country",
            "lat",
            "lng",
            "opened",
            "capacity",
            "surface",
            "roof",
            "introEn",
            "introZh",
        ):
            rec[key] = std[key]
        rec["wiki"] = std.get("wiki", "")
        rec["wikiHost"] = std.get("wikiHost", "")
        rec["sourceUrl"] = source_url(std, detail)
        rec["teamIds"] = [t["id"] for t in tenants]
        for flag in ("openedUnknown", "capacityUnknown"):
            if std.get(flag):
                rec[flag] = True
        if not primary:
            rec["secondary"] = True
        if len(tenants) > 1:
            rec["sharedVenue"] = True
        if std.get("nameZhAliases"):
            rec["nameZhAliases"] = list(std["nameZhAliases"])
        merge_detail_into_stadium(rec, detail)
        ensure_detail_mentions_stadium_name_zh(rec)
        stadiums.append(rec)

    return {"season": SEASON, "sources": SOURCES, "teams": teams, "stadiums": stadiums}


def assert_counts(payload):
    teams, stadiums = payload["teams"], payload["stadiums"]
    counts = Counter(t.get("conference") or t["league"] for t in teams)
    wrong = {
        key: (counts.get(key, 0), EXPECTED_TEAMS.get(key, 0))
        for key in set(counts) | set(EXPECTED_TEAMS)
        if counts.get(key, 0) != EXPECTED_TEAMS.get(key, 0)
    }
    if wrong:
        raise SystemExit(f"team counts (got, expected): {wrong}")
    if len(stadiums) != EXPECTED_STADIUMS:
        raise SystemExit(f"expected {EXPECTED_STADIUMS} stadiums, got {len(stadiums)}")

    for label, items in (("team", teams), ("stadium", stadiums)):
        dupes = [key for key, n in Counter(i["id"] for i in items).items() if n > 1]
        if dupes:
            raise SystemExit(f"duplicate {label} ids: {dupes}")

    team_ids = {t["id"] for t in teams}
    stadium_ids = {s["id"] for s in stadiums}
    for team in teams:
        missing = [sid for sid in (team["stadiumId"], *team.get("secondaryIds", [])) if sid not in stadium_ids]
        if missing:
            raise SystemExit(f"{team['id']} points at unknown stadiums: {missing}")
    for stadium in stadiums:
        if not stadium["teamIds"] or set(stadium["teamIds"]) - team_ids:
            raise SystemExit(f"{stadium['id']} has bad teamIds: {stadium['teamIds']}")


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
            "surface",
            "roof",
            "introEn",
            "introZh",
            "sourceUrl",
        ],
    )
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
        print(f"OK: {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")
        return
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(payload['teams'])} teams, {len(payload['stadiums'])} stadiums)")


if __name__ == "__main__":
    main()
