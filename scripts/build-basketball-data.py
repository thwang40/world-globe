#!/usr/bin/env python3
"""Write public/data/basketball.json from catalog + Wikipedia coordinates."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/basketball-catalog.json"
ALIASES_PATH = ROOT / "scripts/basketball-wiki-aliases.json"
OVERRIDES_PATH = ROOT / "scripts/basketball-intro-overrides.json"
ZH_SUPPLEMENT_PATH = ROOT / "scripts/basketball-intro-zh-supplement.json"
WIKI_PATH = Path("/tmp/basketball-wiki.json")
FACTS_PATH = Path("/tmp/basketball-wiki-facts.json")

LIONEERS_ZH = "新竹御\u5d7f攻城獅"
YEAR_RE = re.compile(r"\b((?:18|19|20)\d{2})\b")
OPENING_CTX = re.compile(
    r"(opened|opening|built|constructed|completed|inaugurated|"
    r"啟用|開幕|落成|啟幕|完工|建成|興建)",
    re.I,
)
CAPACITY_CTX = re.compile(r"([\d,]{3,6})\s*(?:seat|seats|席|人)", re.I)

_CC = None  # lazy OpenCC instance


def opencc():
    global _CC
    if _CC is not None:
        return _CC
    try:
        from opencc import OpenCC

        _CC = OpenCC("s2twp")
    except ImportError:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "opencc-python-reimplemented", "-q"]
        )
        from opencc import OpenCC

        _CC = OpenCC("s2twp")
    return _CC


def to_traditional_zh(text):
    if not text:
        return ""
    cc = opencc()
    return cc.convert(text) if cc else text


def trim_sentences(text, max_n=4, min_n=2):
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?。！？])\s+", text)
    parts = [p.strip() for p in parts if p.strip() and len(p) > 12]
    if not parts:
        return text[:600]
    chosen = []
    for p in parts:
        if len(chosen) >= max_n:
            break
        if p[-1] in ".!?。！？" or len(chosen) < max_n - 1:
            chosen.append(p)
    while len(chosen) < min_n and len(chosen) < len(parts):
        nxt = parts[len(chosen)]
        if nxt not in chosen:
            chosen.append(nxt)
    return " ".join(chosen[:max_n])


def zh_has_cjk(text, min_chars=8):
    return sum(1 for c in text if "\u4e00" <= c <= "\u9fff") >= min_chars


def is_generic_intro(text):
    if not text:
        return True
    generic_bits = (
        "hosts professional basketball on a hardwood",
        "is listed as a EuroLeague home venue",
        "hosts CBA games in",
        "is a Korean Basketball League arena",
        "hosts NBL games",
        "B.League Premier (2026–27 season)",
        "B 普雷米亞聯賽（2026–27 季）",
        "may refer to:",
    )
    return any(g in text for g in generic_bits)


def intro_from_wiki(info):
    return trim_sentences(info.get("extract") or "", 4, 2)


def opening_years_in_sentence(sentence):
    if not sentence:
        return []
    scrubbed = re.sub(r"20\d{2}[-–]\d{2}\s*季", " ", sentence)
    scrubbed = re.sub(r"20\d{2}[-–]\d{2}\s*season", " ", scrubbed, flags=re.I)
    if re.search(r"(動工|動土|groundbreaking|construction began)", scrubbed, re.I):
        m = re.search(
            r"((?:18|19|20)\d{2})\s*年?\s*(?:啟用|開幕|啟幕|落成|opened|opening|inaugurated)",
            scrubbed,
            re.I,
        )
        if m:
            return [int(m.group(1))]
        m = re.search(
            r"(?:啟用|開幕|啟幕|落成|opened|opening|inaugurated)\s*(?:in\s+)?((?:18|19|20)\d{2})",
            scrubbed,
            re.I,
        )
        return [int(m.group(1))] if m else []
    if not OPENING_CTX.search(scrubbed):
        return []
    return [int(m) for m in YEAR_RE.findall(scrubbed)]


def scrub_intro_years(intro, opened):
    if not intro or opened is None:
        return intro, False
    parts = re.split(r"(?<=[.!?。！？])\s+", intro.strip())
    kept = []
    changed = False
    for part in parts:
        if not part:
            continue
        years = opening_years_in_sentence(part)
        if years and any(y != opened for y in years):
            changed = True
            continue
        kept.append(part)
    if not kept:
        return intro, False
    return " ".join(kept), changed


def scrub_intro_capacity(intro, capacity):
    if not intro or not capacity:
        return intro, False
    changed = False
    parts = []
    for part in re.split(r"(?<=[.!?。！？])\s+", intro.strip()):
        if not part:
            continue
        conflict = False
        for m in CAPACITY_CTX.finditer(part):
            n = int(m.group(1).replace(",", ""))
            if abs(n - capacity) > max(400, capacity * 0.12):
                conflict = True
                break
        if conflict:
            changed = True
            continue
        parts.append(part)
    if not parts:
        return intro, False
    return " ".join(parts), changed


def opening_override_ok(text, opened):
    if not text or opened is None:
        return True
    for part in re.split(r"(?<=[.!?。！？])\s+", text.strip()):
        years = opening_years_in_sentence(part)
        if years and any(y != opened for y in years):
            return False
    return True


def find_opening_year_mismatches(stadium):
    opened = stadium.get("opened")
    if opened is None:
        return []
    out = []
    for field in ("introEn", "introZh"):
        intro = stadium.get(field) or ""
        for part in re.split(r"(?<=[.!?。！？])\s+", intro.strip()):
            years = opening_years_in_sentence(part)
            for y in years:
                if y != opened:
                    out.append({"id": stadium["id"], "field": field, "year": y, "opened": opened, "sentence": part[:120]})
    return out


def sane_wiki_capacity(value):
    return value is not None and 500 <= value <= 28000


def should_apply_opened(current, wiki_opened, source):
    if wiki_opened is None:
        return False
    if current is None:
        return True
    if wiki_opened == current:
        return False
    if current and abs(wiki_opened - current) > 12:
        if source != "P1619":
            return False
    return source in ("P1619", "P571", "P729", "extract")


def should_apply_capacity(current, wiki_cap, source):
    if not sane_wiki_capacity(wiki_cap):
        return False
    if current is None:
        return True
    if wiki_cap == current:
        return False
    if wiki_cap > current * 2.5 or wiki_cap < current * 0.35:
        return False
    return source in ("P1083", "extract")


def apply_wiki_facts(raw, rec, facts, corrections):
    info = facts.get(raw["wiki"]) or {}
    opened = info.get("opened")
    capacity = info.get("capacity")
    if should_apply_opened(rec.get("opened"), opened, info.get("openedSource")):
        corrections.append(
            {
                "arena": raw["id"],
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
                "arena": raw["id"],
                "field": "capacity",
                "old": rec.get("capacity"),
                "new": capacity,
                "wiki": raw["wiki"],
            }
        )
        rec["capacity"] = capacity
    return rec


def intro_zh_from_wiki(info):
    raw = info.get("extractZh") or ""
    if not raw and info.get("zhTitle"):
        raw = info.get("extractZh") or ""
    return trim_sentences(to_traditional_zh(raw), 4, 2)


ALIASES = json.loads(ALIASES_PATH.read_text()) if ALIASES_PATH.exists() else {}

EXTRA_COORDS = {
    "Adastria Mito Arena": (36.317222, 140.446389),
    "Adidas Arena": (48.895, 2.359),
    "Basketball Development Center": (41.073, 28.99),
    "Beijing Olympic Sports Center Gymnasium": (39.9928, 116.3972),
    "Binjiang Gymnasium": (30.19, 120.21),
    "Buesa Arena": (42.8649, -2.6794),
    "Busan Sajik Gymnasium": (35.194167, 129.061611),
    "Changwon Gymnasium": (35.233, 128.681),
    "Coca-Cola Arena": (25.1951, 55.2796),
    "Daegu Gymnasium": (35.871, 128.586),
    "Footprint Center": (33.4458, -112.0712),
    "Mortgage Matchup Center": (33.4458, -112.0712),
    "Xfinity Mobile Arena": (39.9013, -75.1720),
    "Wells Fargo Center (Philadelphia)": (39.9013, -75.1720),
    "Goyang Gymnasium": (37.637, 126.834),
    "Hangzhou Gymnasium": (30.259, 120.168),
    "Hsinchu Municipal Gymnasium": (24.798, 120.967),
    "Huis Ten Bosch Ocean Dome Arena": (33.085, 129.788),
    "Jinqiang International Event Center": (30.568, 104.065),
    "Kyoto City Gymnasium": (35.015, 135.768),
    "LDLC Arena": (45.764, 4.979),
    "LaLa arena TOKYO-BAY": (35.6948, 139.9889),
    "Liaoning Gymnasium": (41.765, 123.458),
    "Matsue City General Gymnasium": (35.468, 133.048),
    "Nanjing Youth Olympic Sports Park Arena": (31.94, 118.73),
    "National Cheng Kung University Chung Cheng Gym": (22.997, 120.219),
    "Okinawa Arena": (26.326, 127.784),
    "Ota City General Gymnasium": (36.291667, 139.374722),
    "Aichi Prefectural Gymnasium": (35.183086, 136.902561),
    "Ookini Arena Maishima": (34.665628, 135.3976),
    "Shanxi Sports Centre Gymnasium": (37.79, 112.55),
    "Shenzhen Gymnasium": (22.555, 114.093),
    "Shiga Daihatsu Arena": (35.071, 135.847),
    "Suwon KT Sonicboom Arena": (37.299778, 127.009667),
    "Suzhou Sports Center Gymnasium": (31.298, 120.742),
    "Taichung Intercontinental Basketball Stadium": (24.19972222, 120.685),
    "Taichung Intercontinental Mini Egg": (24.19972222, 120.685),
    "Taipei Heping Basketball Gymnasium": (25.042, 121.558),
    "Tianhe Gymnasium": (23.14, 113.324),
    "Toyota Arena Tokyo": (35.658611, 139.9025),
    "Unipol Hall": (44.527, 11.35),
    "Urumqi Olympic Sports Center": (43.88, 87.62),
    "Ürümqi Olympic Sports Center": (43.88, 87.62),
    "White Ring": (36.465, 138.129),
    "Wing Arena Kariya": (35.018, 137.002),
    "Wonju Gymnasium": (37.342, 127.945),
    "Youngor Arena": (29.86, 121.56),
    "Guoxin Gymnasium": (36.104214, 120.436141),
    "Conson Gymnasium": (36.104214, 120.436141),
    "Zuchang Gymnasium": (24.806944, 118.568056),
    "Bank of Dongguan Basketball Center": (22.99889, 113.8349),
    "Roig Arena": (39.449211, -0.364261),
    "Spark Arena": (-36.847174, 174.776945),
    "Perth Arena": (-31.9483, 115.8519),
    "Xinzhuang Gymnasium": (25.0405, 121.452),
    "Hsinchu County Stadium": (24.819383, 121.020272),
}


def ensure_wiki():
    if not WIKI_PATH.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/write_basketball_supplement.py")])
        subprocess.check_call([sys.executable, str(ROOT / "scripts/gen_basketball_catalog.py")])
        subprocess.check_call([sys.executable, str(ROOT / "scripts/fetch-basketball-wiki.py")])
    if not FACTS_PATH.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/fetch-basketball-wiki-facts.py")])


def place(wiki_title):
    wiki = {}
    if WIKI_PATH.exists():
        wiki = json.loads(WIKI_PATH.read_text())
    info = wiki.get(wiki_title) or {}
    lat, lng = info.get("lat"), info.get("lng")
    resolved = info.get("resolved") or wiki_title
    if lat is None and wiki_title in EXTRA_COORDS:
        lat, lng = EXTRA_COORDS[wiki_title]
    if lat is None and resolved in EXTRA_COORDS:
        lat, lng = EXTRA_COORDS[resolved]
    host = "en.wikipedia.org"
    return {
        "lat": lat,
        "lng": lng,
        "wiki": resolved,
        "wikiHost": host,
        "sourceUrl": f"https://{host}/wiki/{resolved.replace(' ', '_')}",
    }


def main():
    if not CATALOG.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/write_basketball_supplement.py")])
        subprocess.check_call([sys.executable, str(ROOT / "scripts/gen_basketball_catalog.py")])
    ensure_wiki()
    intro_overrides = json.loads(OVERRIDES_PATH.read_text()) if OVERRIDES_PATH.exists() else {}
    zh_supplement = json.loads(ZH_SUPPLEMENT_PATH.read_text()) if ZH_SUPPLEMENT_PATH.exists() else {}
    blob = json.loads(CATALOG.read_text())
    wiki_all = json.loads(WIKI_PATH.read_text()) if WIKI_PATH.exists() else {}
    facts_all = json.loads(FACTS_PATH.read_text()) if FACTS_PATH.exists() else {}
    corrections = []
    stadiums = []
    for raw in blob["stadiums"]:
        rec = {k: v for k, v in raw.items() if k != "intro_en"}
        catalog_en = raw.get("introEn") or raw.get("intro_en", "")
        catalog_zh = raw.get("introZh") or raw.get("intro_zh", "")
        rec["noteEn"] = raw.get("noteEn") or raw.get("note_en", "")
        rec["noteZh"] = raw.get("noteZh") or raw.get("note_zh", "")
        rec.pop("intro_en", None)
        rec.pop("intro_zh", None)
        rec.pop("note_en", None)
        rec.pop("note_zh", None)
        rec.update(place(raw["wiki"]))
        if rec["lat"] is None:
            raise SystemExit(f"missing coordinates for {raw['id']} {raw['wiki']}")
        rec = apply_wiki_facts(raw, rec, facts_all, corrections)
        wiki_info = wiki_all.get(raw["wiki"]) or {}
        override = intro_overrides.get(raw["id"]) or {}
        wiki_en = intro_from_wiki(wiki_info)
        wiki_zh = intro_zh_from_wiki(wiki_info)
        intro_en = (
            override.get("introEn")
            if override.get("introEn") and opening_override_ok(override.get("introEn"), rec.get("opened"))
            else None
        ) or wiki_en or catalog_en
        if is_generic_intro(intro_en) and catalog_en and not is_generic_intro(catalog_en):
            intro_en = catalog_en
        if override.get("introZh") and opening_override_ok(override.get("introZh"), rec.get("opened")):
            intro_zh = override["introZh"]
        elif raw["id"] in zh_supplement:
            intro_zh = zh_supplement[raw["id"]]
        elif wiki_zh and zh_has_cjk(wiki_zh) and not is_generic_intro(wiki_zh):
            intro_zh = wiki_zh
        elif catalog_zh and zh_has_cjk(catalog_zh) and not is_generic_intro(catalog_zh):
            intro_zh = catalog_zh
        elif wiki_en and zh_has_cjk(to_traditional_zh(wiki_en)) and not is_generic_intro(wiki_en):
            intro_zh = to_traditional_zh(wiki_en)
        else:
            intro_zh = zh_supplement.get(raw["id"], catalog_zh or to_traditional_zh(intro_en))
        intro_en = normalize_lioneers(intro_en)
        intro_zh = normalize_lioneers(intro_zh)
        intro_en, yr1 = scrub_intro_years(intro_en, rec.get("opened"))
        intro_zh, yr2 = scrub_intro_years(intro_zh, rec.get("opened"))
        intro_en, cap1 = scrub_intro_capacity(intro_en, rec.get("capacity"))
        intro_zh, cap2 = scrub_intro_capacity(intro_zh, rec.get("capacity"))
        if yr1 or yr2 or cap1 or cap2:
            corrections.append(
                {
                    "arena": raw["id"],
                    "field": "intro",
                    "old": "scrubbed opening-year or capacity mismatch",
                    "new": f"opened={rec.get('opened')} capacity={rec.get('capacity')}",
                    "wiki": raw["wiki"],
                }
            )
        rec["introEn"] = intro_en
        rec["introZh"] = intro_zh
        stadiums.append(rec)

    teams = []
    for t in blob["teams"]:
        team = dict(t)
        if team.get("id") == "tpbl-lioneers":
            team["nameZh"] = LIONEERS_ZH
        elif team.get("nameZh"):
            team["nameZh"] = normalize_lioneers(team["nameZh"])
        teams.append(team)

    payload = {
        "season": "2026–27",
        "sources": [
            "https://en.wikipedia.org/wiki/List_of_NBA_arenas",
            "https://en.wikipedia.org/wiki/Taiwan_Professional_Basketball_League",
            "https://en.wikipedia.org/wiki/P._League%2B",
            "https://en.wikipedia.org/wiki/B.League",
            "https://en.wikipedia.org/wiki/Korean_Basketball_League",
            "https://en.wikipedia.org/wiki/Chinese_Basketball_Association",
            "https://en.wikipedia.org/wiki/2026%E2%80%9327_EuroLeague",
            "https://en.wikipedia.org/wiki/National_Basketball_League_(Australia)",
            "https://en.wikipedia.org/wiki/Philippine_Basketball_Association",
        ],
        "teams": teams,
        "stadiums": stadiums,
    }
    mismatches = []
    for stadium in stadiums:
        mismatches.extend(find_opening_year_mismatches(stadium))
    if mismatches:
        raise SystemExit(
            "intro opening-year mismatches (must match `opened`):\n"
            + json.dumps(mismatches[:30], ensure_ascii=False, indent=2)
        )

    out = ROOT / "public/data/basketball.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    corrections_path = ROOT / "scripts/basketball-last-fact-corrections.json"
    corrections_path.write_text(json.dumps(corrections, ensure_ascii=False, indent=2))
    from collections import Counter

    print("teams", len(blob["teams"]), "stadiums", len(stadiums), "bytes", out.stat().st_size)
    print("by league teams", Counter(t["league"] for t in blob["teams"]))
    print("by league stadiums", Counter(s["league"] for s in stadiums))
    print("fact_corrections", len(corrections))
    print("corrections_file", corrections_path)


def normalize_lioneers(text):
    if not text:
        return text
    return (
        text.replace("新竹御頂攻城獅", LIONEERS_ZH)
        .replace("新竹御嶿攻城獅", LIONEERS_ZH)
        .replace("御頂攻城獅", LIONEERS_ZH[2:])
        .replace("御嶿攻城獅", LIONEERS_ZH[2:])
    )


if __name__ == "__main__":
    main()