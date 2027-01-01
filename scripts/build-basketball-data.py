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

LIONEERS_ZH = "新竹御\u5dbf攻城獅"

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
        wiki_info = wiki_all.get(raw["wiki"]) or {}
        override = intro_overrides.get(raw["id"]) or {}
        wiki_en = intro_from_wiki(wiki_info)
        wiki_zh = intro_zh_from_wiki(wiki_info)
        intro_en = override.get("introEn") or wiki_en or catalog_en
        if is_generic_intro(intro_en) and catalog_en and not is_generic_intro(catalog_en):
            intro_en = catalog_en
        if override.get("introZh"):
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
        rec["introEn"] = intro_en.replace("御頂攻城獅", LIONEERS_ZH[2:]).replace("御嵿攻城獅", LIONEERS_ZH[2:])
        rec["introZh"] = intro_zh.replace("御頂攻城獅", LIONEERS_ZH[2:]).replace("御嵿攻城獅", LIONEERS_ZH[2:])
        stadiums.append(rec)

    teams = []
    for t in blob["teams"]:
        team = dict(t)
        if team.get("id") == "tpbl-lioneers":
            team["nameZh"] = LIONEERS_ZH
        elif team.get("nameZh"):
            team["nameZh"] = (
                team["nameZh"]
                .replace("新竹御頂攻城獅", LIONEERS_ZH)
                .replace("新竹御嵿攻城獅", LIONEERS_ZH)
            )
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
    out = ROOT / "public/data/basketball.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    from collections import Counter

    print("teams", len(blob["teams"]), "stadiums", len(stadiums), "bytes", out.stat().st_size)
    print("by league teams", Counter(t["league"] for t in blob["teams"]))
    print("by league stadiums", Counter(s["league"] for s in stadiums))


if __name__ == "__main__":
    main()