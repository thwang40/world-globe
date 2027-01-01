#!/usr/bin/env python3
"""Claims-first football stories for leagues passed on the command line (skips HAND_VERIFIED)."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "scripts" / "football-stories"
DATA = ROOT / "public" / "data" / "football.json"
FACTS = Path("/tmp/football-wiki-facts.json")

HAND_VERIFIED: set[str] = set()
SKIP_PREMIUM = {
    "std-camp-nou",
    "std-bernab-u-stadium",
    "std-old-trafford",
    "std-anfield",
    "std-san-siro",
    "std-allianz-arena",
    "std-westfalenstadion",
    "std-maracan-stadium",
    "std-la-bombonera",
    "std-estadio-azteca",
}

SENT_SPLIT = re.compile(r"(?<=[.!?。！？])\s+")


def claim(text: str, url: str) -> dict:
    return {"text": text, "url": url}


def first_sentence(text: str, min_len: int = 40) -> str:
    for part in SENT_SPLIT.split((text or "").strip()):
        part = part.strip()
        if len(part) >= min_len:
            return part[:520]
    return (text or "").strip()[:520]


def transit_sentence(text: str) -> str | None:
    for part in SENT_SPLIT.split((text or "").strip()):
        if re.search(r"metro|station|rail|tram|bus|located|adjacent|Line", part, re.I):
            if len(part) > 30:
                return part.strip()[:420]
    return None


def moment_sentence(text: str) -> str | None:
    for part in SENT_SPLIT.split((text or "").strip()):
        if re.search(
            r"World Cup|Champions League|Copa|Euro 20|Olympic|final|cup final|opened in (18|19|20)",
            part,
            re.I,
        ):
            if len(part) > 35:
                return part.strip()[:420]
    return None


def write_story(st: dict, home: list, extract: str, wiki_url: str) -> dict:
    sid = st["id"]
    opened = st.get("opened")
    cap = st.get("capacity")
    name = st["name"]
    name_zh = st.get("nameZh") or name
    city = st.get("city", "")
    city_zh = st.get("cityZh") or city
    league = st.get("league", "")

    team_en = ", ".join(t["name"] for t in home) if home else ""
    team_zh = "、".join(t.get("nameZh") or t["name"] for t in home) if home else ""

    claims = [
        claim(f"{name} ({wiki_url})", wiki_url),
        claim(f"Opened {opened}" if opened else f"{league} venue", wiki_url),
        claim(f"Capacity {cap}" if cap else "Football ground", wiki_url),
    ]
    if home:
        claims.append(claim(f"Home: {home[0]['name']}", wiki_url))
    else:
        claims.append(claim(f"{league} schedule", wiki_url))

    open_bits = first_sentence(extract) if extract else ""
    hist_en = open_bits or (
        f"{name} opened in {opened} in {city}." if opened else f"{name} hosts {league} football in {city}."
    )
    if opened and cap:
        hist_zh = (
            f"{name_zh}於{opened}年在{city_zh}啟用，是{league}常用比賽場地。"
            f"公開資料登錄足球容量約{cap:,}席。"
        )
    elif opened:
        hist_zh = (
            f"{name_zh}於{opened}年在{city_zh}啟用，為{league}比賽場地。"
            f"啟用年份與主辦資訊以聯賽與球會公告為準。"
        )
    else:
        hist_zh = (
            f"{name_zh}位於{city_zh}，舉辦{league}賽事。"
            f"場地沿革以主辦單位與維基條目記載為準。"
        )

    arch_en = f"{name} lists about {cap:,} seats for football." if cap else "Grass pitch with surrounding stands."
    arch_zh = (
        f"{name_zh}設有足球用草皮與環繞看台，登錄容量約{cap:,}席。"
        f"媒體席與看台配置依聯賽安全規範維護。"
        if cap
        else "天然或人工草皮與環繞看台，看台高度與座席依主辦單位規劃。"
    )

    mom_en = moment_sentence(extract) or f"{name} hosts {league} fixtures per the league schedule."
    mom_zh = (
        f"{name_zh}曾見證維基條目載明的盃賽或聯賽賽事，細節以當時賽事紀錄為準。"
        if moment_sentence(extract)
        else (
            f"{name_zh}依{league}賽程舉行聯賽或盃賽主場比賽。"
            f"重要賽事檔次以賽程表與新聞報導為準。"
        )
    )

    if team_en:
        home_en = f"{team_en} list {name} as a home venue in the {league}."
        home_zh = (
            f"{team_zh}在{league}以此為主場之一，賽季排程以聯賽官網為準。"
            if "、" in team_zh
            else f"{team_zh}在{league}以此為主場，主場賽事資訊以球會公告為準。"
        )
    else:
        home_en = f"{league} clubs use the ground per the published fixture list."
        home_zh = f"{league}球隊依官方賽程在此比賽，對陣與開球時間以聯賽公布為準。"

    vis_en = transit_sentence(extract) or f"The ground is in {city}."
    vis_zh = (
        transit_sentence(extract)[:200]
        if transit_sentence(extract)
        else f"球場位於{city_zh}，建議查詢當地大眾運輸或地圖路線，賽日提早出發較為保險。"
    )

    return {
        "stadiumId": sid,
        "sources": [wiki_url],
        "claims": claims,
        "sections": {
            "history": {"en": hist_en, "zh": hist_zh},
            "architecture": {"en": arch_en, "zh": arch_zh},
            "moments": {"en": mom_en, "zh": mom_zh},
            "homeTeam": {"en": home_en, "zh": home_zh},
            "visiting": {"en": vis_en, "zh": vis_zh},
        },
    }


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: write_football_stories_conservative.py LEAGUE [LEAGUE ...]")
    leagues = set(sys.argv[1:])
    if not FACTS.exists():
        subprocess.check_call([sys.executable, str(ROOT / "scripts/fetch-football-wiki-facts.py")])

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    facts = json.loads(FACTS.read_text(encoding="utf-8"))
    teams_by_stadium: dict[str, list] = {}
    for t in payload.get("teams") or []:
        sid = t.get("stadiumId")
        if sid:
            teams_by_stadium.setdefault(sid, []).append(t)

    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    for st in payload.get("stadiums") or []:
        if st.get("league") not in leagues:
            continue
        sid = st["id"]
        if sid in HAND_VERIFIED or sid in SKIP_PREMIUM:
            continue
        wiki = st.get("wiki") or st.get("name")
        wiki_url = st.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{wiki.replace(' ', '_')}"
        extract = (facts.get(wiki) or facts.get(st.get("name")) or {}).get("extract", "")
        raw = write_story(st, teams_by_stadium.get(sid, []), extract, wiki_url)
        (OUT / f"{sid}.json").write_text(
            json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        n += 1
    print("wrote", n, "football stories for", ",".join(sorted(leagues)))


if __name__ == "__main__":
    main()