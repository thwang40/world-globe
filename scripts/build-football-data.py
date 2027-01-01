#!/usr/bin/env python3
"""Write public/data/football.json from catalog + Wikipedia coordinates."""
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/football-catalog.json"
ALIASES_PATH = ROOT / "scripts/football-wiki-aliases.json"
OVERRIDES_PATH = ROOT / "scripts/football-intro-overrides.json"
ZH_SUPPLEMENT_PATH = ROOT / "scripts/football-intro-zh-supplement.json"
WIKI_BY_ID_PATH = ROOT / "scripts/football-stadium-wiki-by-id.json"
MANUAL_FACTS_PATH = ROOT / "scripts/football-stadium-manual-facts.json"
LABELS_PATH = ROOT / "scripts/football-stadium-labels.json"
CITY_ZH_MAP_PATH = ROOT / "scripts/football-city-zh-map.json"
WIKI_PATH = Path("/tmp/football-wiki.json")
FACTS_PATH = Path("/tmp/football-wiki-facts.json")
OUT = ROOT / "public/data/football.json"
CORRECTIONS_PATH = ROOT / "scripts/football-last-fact-corrections.json"

sys.path.insert(0, str(ROOT / "scripts"))
from football_team_zh import team_name_zh  # noqa: E402
from sports_wiki_common import (  # noqa: E402
    assert_football_zh_tw_ui,
    find_intro_capacity_mismatches,
    find_opening_year_mismatches,
    intro_from_wiki,
    intro_has_artifacts,
    intro_zh_from_wiki,
    load_json,
    opening_override_ok,
    polish_tw_zh,
    polish_football_intro_zh,
    scrub_intro_capacity,
    scrub_intro_years,
    scrub_wiki_lead_artifacts,
    should_apply_capacity,
    should_apply_opened,
    city_field_invalid,
    clean_location_cell,
    to_traditional_zh,
    zh_has_cjk,
)

EXPECTATIONS_PATH = ROOT / "scripts/football-league-expectations.json"

ALIASES = load_json(ALIASES_PATH, {})
WIKI_BY_ID = load_json(WIKI_BY_ID_PATH, {})
MANUAL_FACTS = load_json(MANUAL_FACTS_PATH, {})
STADIUM_LABELS = load_json(LABELS_PATH, {})
CITY_ZH_FALLBACK = load_json(CITY_ZH_MAP_PATH, {})
PLACE_INTRO_RE = re.compile(
        r"\bis a (?:province|locality|district|municipality|metropolitan municipality|"
    r"neighborhood|partido|department)\b|"
    r"may refer to:",
    re.I,
)
EXTRA_COORDS = {
    "Wellington Regional Stadium": (-41.273, 174.786),
    "McDiarmid Park": (56.409, -3.477),
    "Taiyuan Football Field": (24.161, 120.721),
    "Xitun Football Field": (24.175, 120.625),
    "Stamford Bridge": (51.481667, -0.191111),
    "Stamford Bridge (stadium)": (51.481667, -0.191111),
    "Parc des Princes": (48.841389, 2.253056),
    "Mestalla Stadium": (39.474722, -0.358333),
    "La Bombonera": (-34.635833, -58.364722),
    "San Mamés Stadium (2013)": (43.264167, -2.949167),
    "San Mamés Stadium": (43.264167, -2.949167),
    "Balaídos Stadium": (42.211944, -8.739722),
    "Mendizorrotza Stadium": (42.8428, -2.6886),
    "El Sadar Stadium": (42.7964, -1.6367),
    "Estadio Bautista Gargantini": (-32.8903, -68.8442),
    "Estadio Guillermo Laza": (-34.6356, -58.4778),
    "Estádio Cícero de Souza Marques": (-23.089167, -47.228889),
    "Estádio José Alvalade": (38.761389, -9.160833),
    "Estádio Municipal de Braga": (41.562222, -8.583056),
    "IAI Stadium Nihondaira": (34.711389, 138.239167),
    "JFE Harenokuni Stadium": (33.956944, 130.944722),
    "José Amalfitani Stadium": (-34.635278, -58.364722),
    "Prince Mohamed bin Fahd Stadium": (26.434167, 50.103889),
    "Sankyo Frontier Kashiwa Stadium": (35.848611, 139.969722),
    "Stade de la Beaujoire": (47.256944, -1.524722),
    "Stadion Klub Al-Ettifaq": (26.42528, 50.11417),
    "Complexo Desportivo FC Alverca": (38.899722, -9.038333),
    "Uvance Todoroki Stadium by Fujitsu": (35.509722, 139.606389),
    "Volksparkstadion": (53.587222, 9.898611),
    "Waldstadion (Frankfurt)": (50.068611, 8.645556),
    "Deutsche Bank Park": (50.068611, 8.645556),
    "Waldstadion": (50.068611, 8.645556),
    "Tainan Municipal Football Field": (22.975556, 120.209722),
    "Estadio Libertadores de América": (-34.669167, -58.368611),
    "Estadio Tomás Adolfo Ducó": (-34.606667, -58.429167),
    "Estadio Riazor": (43.3687, -8.4175),
}


def is_generic_intro(text):
    if not text:
        return True
    bits = (
        "hosts professional football on a grass",
        "is a semi-professional men's league",
        "may refer to:",
    )
    return any(b in text for b in bits)


def ensure_wiki():
    if not WIKI_PATH.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/gen_football_catalog.py")])
        subprocess.check_call([sys.executable, str(ROOT / "scripts/fetch-football-wiki.py")])
    if not FACTS_PATH.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/fetch-football-wiki-facts.py")])
    if not LABELS_PATH.exists():
        subprocess.check_call(
            [sys.executable, str(ROOT / "scripts/generate_football_stadium_labels.py")]
        )


def effective_wiki(stadium_id, wiki_title):
    return WIKI_BY_ID.get(stadium_id) or wiki_title


def wiki_fact_info(wiki_title, facts):
    key = ALIASES.get(wiki_title, wiki_title)
    return facts.get(wiki_title) or facts.get(key) or {}


def apply_wiki_facts(raw, rec, facts, corrections):
    info = wiki_fact_info(raw["wiki"], facts)
    opened = info.get("opened")
    capacity = info.get("capacity")
    if should_apply_opened(rec.get("opened"), opened, info.get("openedSource")):
        corrections.append(
            {
                "stadium": raw["id"],
                "field": "opened",
                "old": rec.get("opened"),
                "new": opened,
                "wiki": raw["wiki"],
            }
        )
        rec["opened"] = opened
    if should_apply_capacity(rec.get("capacity"), capacity, info.get("capacitySource")):
        corrections.append(
            {
                "stadium": raw["id"],
                "field": "capacity",
                "old": rec.get("capacity"),
                "new": capacity,
                "wiki": raw["wiki"],
            }
        )
        rec["capacity"] = capacity
    return rec


def place(wiki_title):
    wiki_all = load_json(WIKI_PATH, {})
    key = ALIASES.get(wiki_title, wiki_title)
    info = wiki_all.get(wiki_title) or wiki_all.get(key) or {}
    lat, lng = info.get("lat"), info.get("lng")
    extract = info.get("extract") or ""
    resolved = info.get("resolved") or key
    if is_generic_intro(extract):
        resolved = wiki_title
    if lat is None and key in EXTRA_COORDS:
        lat, lng = EXTRA_COORDS[key]
    if lat is None and resolved in EXTRA_COORDS:
        lat, lng = EXTRA_COORDS[resolved]
    host = "en.wikipedia.org"
    return {
        "lat": lat,
        "lng": lng,
        "wiki": wiki_title,
        "wikiHost": host,
        "sourceUrl": f"https://{host}/wiki/{wiki_title.replace(' ', '_')}",
    }


def assert_league_team_counts(teams, expectations):
    by_league = Counter(t["league"] for t in teams)
    errors = []
    for league, expected in expectations.items():
        got = by_league.get(league, 0)
        if got != expected:
            errors.append(f"{league}: expected {expected} clubs, got {got}")
    for league, got in by_league.items():
        if league not in expectations:
            errors.append(f"{league}: {got} clubs but no expectation entry")
    if errors:
        raise SystemExit("league club count assertions failed:\n" + "\n".join(errors))


def assert_mls_conferences(teams):
    mls = [t for t in teams if t["league"] == "MLS"]
    if len(mls) != 30:
        raise SystemExit(f"MLS: expected 30 clubs, got {len(mls)}")
    missing = [t["name"] for t in mls if t.get("conference") not in ("East", "West")]
    if missing:
        raise SystemExit(f"MLS clubs without conference: {missing}")
    east = sum(1 for t in mls if t.get("conference") == "East")
    west = sum(1 for t in mls if t.get("conference") == "West")
    if east != 15 or west != 15:
        raise SystemExit(f"MLS conference split: East={east} West={west} (expected 15/15)")


def apply_stadium_labels(raw, rec, corrections):
    labels = STADIUM_LABELS.get(raw["id"]) or {}
    for field in ("city", "cityZh"):
        rec[field] = clean_location_cell(rec.get(field) or "")
    for field in ("name", "nameZh", "city", "cityZh"):
        if field not in labels:
            continue
        val = labels[field]
        if field in ("city", "cityZh"):
            val = clean_location_cell(val or "")
        if rec.get(field) != val:
            corrections.append(
                {
                    "stadium": raw["id"],
                    "field": field,
                    "old": rec.get(field),
                    "new": val,
                    "wiki": "labels",
                }
            )
            rec[field] = val
    if rec.get("city") and city_field_invalid(rec.get("cityZh") or ""):
        key = rec["city"].split(",")[0].strip()
        guess = CITY_ZH_FALLBACK.get(key, "")
        if guess:
            guess = to_traditional_zh(guess)
        if guess and not city_field_invalid(guess):
            rec["cityZh"] = guess
    if rec.get("city") and city_field_invalid(rec.get("cityZh") or ""):
        raise SystemExit(
            f"stadium {raw['id']} missing cityZh for city {rec.get('city')!r} in labels file"
        )
    return rec


def assert_stadium_city_labels(stadiums):
    bad = []
    for rec in stadiums:
        for field in ("city", "cityZh"):
            v = rec.get(field) or ""
            if city_field_invalid(v):
                bad.append({"id": rec["id"], "field": field, "value": v[:80]})
    if bad:
        raise SystemExit(
            "stadium city/cityZh must be set and free of wikitext:\n"
            + json.dumps(bad[:40], ensure_ascii=False, indent=2)
        )


PAREN_SUFFIX_RE = re.compile(r"\s+\([^)]+\)\s*$")


def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p = math.pi / 180.0
    a = (
        math.sin((lat2 - lat1) * p / 2) ** 2
        + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2
    )
    return 2 * r * math.asin(math.sqrt(a))


def assert_unique_stadium_places(stadiums):
    by_qid = {}
    for rec in stadiums:
        qid = rec.get("wikidataQid")
        if qid:
            by_qid.setdefault(qid, []).append(rec["id"])
    dup_qid = {k: v for k, v in by_qid.items() if len(v) > 1}
    near = []
    for i, a in enumerate(stadiums):
        if a.get("lat") is None or a.get("lng") is None:
            continue
        wiki_a = ALIASES.get(a.get("wiki"), a.get("wiki"))
        for b in stadiums[i + 1 :]:
            if b.get("lat") is None or b.get("lng") is None:
                continue
            if haversine_m(a["lat"], a["lng"], b["lat"], b["lng"]) >= 200:
                continue
            wiki_b = ALIASES.get(b.get("wiki"), b.get("wiki"))
            if wiki_a == wiki_b:
                near.append((a["id"], b["id"], "sameWiki"))
    if dup_qid or near:
        raise SystemExit(
            "duplicate stadium place entries:\n"
            + json.dumps({"sameQid": dup_qid, "within200mSameWiki": near[:20]}, ensure_ascii=False, indent=2)
        )


def assert_stadium_names_no_parenthetical(stadiums):
    bad = []
    for rec in stadiums:
        name = (rec.get("name") or "").strip()
        if PAREN_SUFFIX_RE.search(name):
            bad.append({"id": rec["id"], "name": name})
    if bad:
        raise SystemExit(
            "stadium display name must not end with a disambiguation parenthetical:\n"
            + json.dumps(bad[:40], ensure_ascii=False, indent=2)
        )


def assert_stadium_display_names(stadiums):
    bad = []
    for rec in stadiums:
        name = (rec.get("name") or "").strip()
        city = (rec.get("city") or "").split(",")[0].strip()
        if name and city and name.lower() == city.lower():
            bad.append({"id": rec["id"], "issue": "name equals city", "name": name})
        elif name and city and name.lower() in city.lower() and len(name) <= len(city) + 2:
            if not re.search(
                r"(stadium|arena|park|field|ground|estadio|stade|stadion|bridge|nou)",
                name,
                re.I,
            ):
                bad.append({"id": rec["id"], "issue": "name looks like place", "name": name})
    if bad:
        raise SystemExit(
            "stadium display name must be a venue, not only a place:\n"
            + json.dumps(bad[:30], ensure_ascii=False, indent=2)
        )


def apply_manual_facts(rec, corrections):
    manual = MANUAL_FACTS.get(rec["id"]) or {}
    for field in ("opened", "capacity"):
        val = manual.get(field)
        if val is not None and rec.get(field) is None:
            corrections.append(
                {
                    "stadium": rec["id"],
                    "field": field,
                    "old": None,
                    "new": val,
                    "wiki": "manual",
                }
            )
            rec[field] = val
    return rec


def finalize_opened_capacity_flags(rec):
    for field, flag in (("opened", "openedUnknown"), ("capacity", "capacityUnknown")):
        if rec.get(field) is not None:
            rec.pop(flag, None)
        else:
            rec[flag] = True
            rec.pop(field, None)
    return rec


def assert_no_null_opened_capacity(stadiums, facts_all):
    gaps = []
    for rec in stadiums:
        if rec.get("opened") is None and not rec.get("openedUnknown"):
            gaps.append({"stadium": rec["id"], "field": "opened"})
        if rec.get("capacity") is None and not rec.get("capacityUnknown"):
            gaps.append({"stadium": rec["id"], "field": "capacity"})
        info = wiki_fact_info(rec.get("wiki", ""), facts_all)
        if rec.get("openedUnknown") and info.get("opened") is not None:
            gaps.append(
                {
                    "stadium": rec["id"],
                    "field": "opened",
                    "wikidata": info.get("opened"),
                    "note": "marked unknown but wikidata has value",
                }
            )
        if rec.get("capacityUnknown") and info.get("capacity") is not None:
            if should_apply_capacity(None, info.get("capacity"), info.get("capacitySource")):
                gaps.append(
                    {
                        "stadium": rec["id"],
                        "field": "capacity",
                        "wikidata": info.get("capacity"),
                        "note": "marked unknown but wikidata has value",
                    }
                )
    if gaps:
        raise SystemExit(
            "stadium opened/capacity must be set or marked unknown:\n"
            + json.dumps(gaps[:40], ensure_ascii=False, indent=2)
        )


def assert_stadium_wiki_targets(stadiums):
    bad = []
    for rec in stadiums:
        intro = rec.get("introEn") or ""
        if is_generic_intro(intro) or PLACE_INTRO_RE.search(intro):
            bad.append({"id": rec["id"], "wiki": rec.get("wiki"), "lead": intro[:100]})
    if bad:
        raise SystemExit(
            "stadium wiki target looks like a place/disambiguation article:\n"
            + json.dumps(bad[:30], ensure_ascii=False, indent=2)
        )


def assert_intro_quality(stadiums):
    artifact_hits = []
    for rec in stadiums:
        for field in ("introEn", "introZh"):
            text = rec.get(field) or ""
            lang = "zh" if field == "introZh" else "en"
            if intro_has_artifacts(text, lang=lang):
                artifact_hits.append({"id": rec["id"], "field": field, "sample": text[:90]})
    if artifact_hits:
        raise SystemExit(
            "intro artifacts (IPA/pinyin/language glosses):\n"
            + json.dumps(artifact_hits[:30], ensure_ascii=False, indent=2)
        )


def default_intro_en(raw, rec):
    name = rec.get("name") or raw.get("name") or raw.get("wiki")
    city = rec.get("city") or raw.get("city") or ""
    cap = rec.get("capacity")
    base = f"{name} is a football stadium"
    if city:
        base += f" in {city}"
    base += "."
    if cap:
        base += f" It seats about {cap:,} spectators for league matches."
    return base


def main():
    global STADIUM_LABELS, CITY_ZH_FALLBACK
    if not CATALOG.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/gen_football_catalog.py")])
    ensure_wiki()
    STADIUM_LABELS = load_json(LABELS_PATH, {})
    CITY_ZH_FALLBACK = load_json(CITY_ZH_MAP_PATH, {})
    intro_overrides = load_json(OVERRIDES_PATH, {})
    zh_supplement = load_json(ZH_SUPPLEMENT_PATH, {})
    blob = json.loads(CATALOG.read_text(encoding="utf-8"))
    wiki_all = load_json(WIKI_PATH, {})
    facts_all = load_json(FACTS_PATH, {})
    corrections = []
    stadium_teams = blob.get("stadiumTeams") or {}
    stadiums = []
    for raw in blob["stadiums"]:
        raw = dict(raw)
        raw["wiki"] = effective_wiki(raw["id"], raw["wiki"])
        rec = {k: v for k, v in raw.items()}
        rec["teamIds"] = stadium_teams.get(raw["id"], [])
        catalog_en = raw.get("introEn") or ""
        catalog_zh = raw.get("introZh") or ""
        rec.update(place(raw["wiki"]))
        if rec["lat"] is None:
            raise SystemExit(f"missing coordinates for {raw['id']} ({raw['wiki']})")
        rec = apply_wiki_facts(raw, rec, facts_all, corrections)
        rec = apply_manual_facts(rec, corrections)
        rec = apply_stadium_labels(raw, rec, corrections)
        wiki_key = ALIASES.get(raw["wiki"], raw["wiki"])
        wiki_info = wiki_all.get(raw["wiki"]) or wiki_all.get(wiki_key, {})
        if is_generic_intro(wiki_info.get("extract") or ""):
            for candidate in (raw["wiki"], wiki_key):
                alt = wiki_all.get(candidate) or {}
                if alt and not is_generic_intro(alt.get("extract") or ""):
                    wiki_info = alt
                    break
        override = intro_overrides.get(raw["id"]) or {}
        wiki_en = intro_from_wiki(wiki_info)
        wiki_zh = intro_zh_from_wiki(wiki_info)
        intro_en = (
            override.get("introEn")
            if override.get("introEn") and opening_override_ok(override.get("introEn"), rec.get("opened"))
            else None
        ) or wiki_en or catalog_en or default_intro_en(raw, rec)
        if is_generic_intro(intro_en) and catalog_en:
            intro_en = catalog_en
        if override.get("introZh") and opening_override_ok(override.get("introZh"), rec.get("opened")):
            intro_zh = override["introZh"]
        elif raw["id"] in zh_supplement:
            intro_zh = zh_supplement[raw["id"]]
        elif wiki_zh and zh_has_cjk(wiki_zh) and not is_generic_intro(wiki_zh):
            intro_zh = wiki_zh
        elif catalog_zh and zh_has_cjk(catalog_zh):
            intro_zh = catalog_zh
        else:
            intro_zh = zh_supplement.get(raw["id"], to_traditional_zh(intro_en))
        intro_en, yr1 = scrub_intro_years(intro_en, rec.get("opened"))
        intro_zh, yr2 = scrub_intro_years(intro_zh, rec.get("opened"))
        intro_en, cap1 = scrub_intro_capacity(intro_en, rec.get("capacity"))
        intro_zh, cap2 = scrub_intro_capacity(intro_zh, rec.get("capacity"))
        if yr1 or yr2 or cap1 or cap2:
            corrections.append(
                {
                    "stadium": raw["id"],
                    "field": "intro",
                    "old": "scrubbed",
                    "new": f"opened={rec.get('opened')}",
                    "wiki": raw["wiki"],
                }
            )
        rec["introEn"] = scrub_wiki_lead_artifacts(scrub_wiki_lead_artifacts(intro_en))
        rec["introZh"] = polish_football_intro_zh(
            scrub_wiki_lead_artifacts(scrub_wiki_lead_artifacts(intro_zh))
        )
        rec["nameZh"] = polish_football_intro_zh(rec.get("nameZh") or "")
        rec["cityZh"] = polish_tw_zh(rec.get("cityZh") or "")
        info = wiki_fact_info(raw["wiki"], facts_all)
        rec["wikidataQid"] = info.get("qid")
        if rec.get("capacity"):
            rec["introEn"], _ = scrub_intro_capacity(rec["introEn"], rec["capacity"])
            rec["introZh"], _ = scrub_intro_capacity(rec["introZh"], rec["capacity"])
        if rec.get("surface") not in ("grass", "hybrid", "artificial"):
            rec["surface"] = "grass"
        rec = finalize_opened_capacity_flags(rec)
        stadiums.append(rec)

    teams = []
    for t in blob["teams"]:
        t = dict(t)
        t["nameZh"] = team_name_zh(t["id"], t.get("name"), t.get("nameZh"))
        teams.append(t)
    expectations = load_json(EXPECTATIONS_PATH, {})
    assert_league_team_counts(teams, expectations)
    assert_mls_conferences(teams)
    assert_no_null_opened_capacity(stadiums, facts_all)
    assert_stadium_wiki_targets(stadiums)
    assert_intro_quality(stadiums)
    assert_stadium_city_labels(stadiums)
    assert_stadium_display_names(stadiums)
    assert_stadium_names_no_parenthetical(stadiums)
    assert_unique_stadium_places(stadiums)
    assert_football_zh_tw_ui(teams, stadiums, team_name_zh)
    payload = {
        "leagueSeasons": blob.get("leagueSeasons", {}),
        "sources": ["https://en.wikipedia.org/wiki/2026–27_Premier_League"],
        "teams": teams,
        "stadiums": stadiums,
    }
    mismatches = []
    cap_mismatches = []
    for stadium in stadiums:
        mismatches.extend(find_opening_year_mismatches(stadium))
        cap_mismatches.extend(find_intro_capacity_mismatches(stadium))
    if mismatches:
        raise SystemExit(
            "intro opening-year mismatches:\n"
            + json.dumps(mismatches[:25], ensure_ascii=False, indent=2)
        )
    if cap_mismatches:
        raise SystemExit(
            "intro capacity mismatches:\n"
            + json.dumps(cap_mismatches[:25], ensure_ascii=False, indent=2)
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    CORRECTIONS_PATH.write_text(json.dumps(corrections, ensure_ascii=False, indent=2) + "\n")
    print("teams", len(teams), "stadiums", len(stadiums), "bytes", OUT.stat().st_size)
    print("by league teams", Counter(t["league"] for t in teams))
    print("fact_corrections", len(corrections))


def validate_committed():
    if not OUT.exists():
        raise SystemExit(f"missing {OUT}")
    payload = json.loads(OUT.read_text(encoding="utf-8"))
    teams = payload.get("teams") or []
    stadiums = payload.get("stadiums") or []
    expectations = load_json(EXPECTATIONS_PATH, {})
    assert_league_team_counts(teams, expectations)
    assert_mls_conferences(teams)
    assert_no_null_opened_capacity(stadiums, {})
    assert_stadium_wiki_targets(stadiums)
    assert_intro_quality(stadiums)
    assert_stadium_city_labels(stadiums)
    assert_stadium_display_names(stadiums)
    assert_stadium_names_no_parenthetical(stadiums)
    assert_unique_stadium_places(stadiums)
    assert_football_zh_tw_ui(teams, stadiums, team_name_zh)
    mismatches = []
    cap_mismatches = []
    for stadium in stadiums:
        mismatches.extend(find_opening_year_mismatches(stadium))
        cap_mismatches.extend(find_intro_capacity_mismatches(stadium))
    if mismatches:
        raise SystemExit(
            "intro opening-year mismatches:\n"
            + json.dumps(mismatches[:25], ensure_ascii=False, indent=2)
        )
    if cap_mismatches:
        raise SystemExit(
            "intro capacity mismatches:\n"
            + json.dumps(cap_mismatches[:25], ensure_ascii=False, indent=2)
        )
    print("validate-only ok", "teams", len(teams), "stadiums", len(stadiums))


if __name__ == "__main__":
    if "--validate-only" in sys.argv:
        validate_committed()
    else:
        main()