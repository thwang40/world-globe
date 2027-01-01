#!/usr/bin/env python3
"""Claims-first basketball stories: short factual prose (overwrite except HAND_VERIFIED)."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/basketball-catalog.json"
FACTS = Path("/tmp/basketball-wiki-facts.json")
OUT = ROOT / "scripts/basketball-stories"

HAND_VERIFIED = {
    "tpbl-xinzhuang",
    "tpbl-heping-tpbl",
    "plg-heping",
    "tpbl-taichung",
    "tpbl-hsinchu",
    "tpbl-kaohsiung",
    "tpbl-taoyuan",
    "plg-taoyuan",
    "plg-hsinchu",
    "plg-ncku",
    "el-sef",
}

SENT_SPLIT = re.compile(r"(?<=[.!?。！？])\s+")


def first_sentence(text: str, min_len: int = 40) -> str:
    for part in SENT_SPLIT.split((text or "").strip()):
        part = part.strip()
        if len(part) >= min_len:
            return part[:480]
    return (text or "").strip()[:480]


def transit_sentence(text: str) -> str | None:
    for part in SENT_SPLIT.split((text or "").strip()):
        if re.search(r"metro|station|subway|located|adjacent|Figueroa|line", part, re.I):
            return part.strip()[:400]
    return None


def moment_sentence(text: str) -> str | None:
    for part in SENT_SPLIT.split((text or "").strip()):
        if re.search(r"Final Four|championship|Olympics|All-Star|NBA Finals|opened in (18|19|20)", part, re.I):
            if len(part) > 35:
                return part.strip()[:400]
    return None


def claim(text: str, url: str) -> dict:
    return {"text": text, "url": url}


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
        claim(f"Capacity {cap}" if cap else "Indoor arena", wiki_url),
    ]
    if home:
        claims.append(claim(f"Home: {home[0]['name']}", wiki_url))
    else:
        claims.append(claim(f"{league} schedule", wiki_url))

    open_bits = first_sentence(extract) if extract else ""
    hist_en = open_bits or (f"{name} opened in {opened} in {city}." if opened else f"{name} hosts {league} basketball in {city}.")
    hist_zh = f"{name_zh}{opened}年在{city_zh}啟用，為{league}比賽場地。" if opened else f"{name_zh}位於{city_zh}，舉辦{league}賽事。"

    arch_en = f"The arena seats about {cap:,} for basketball." if cap else "Indoor hardwood configuration."
    arch_zh = f"籃球賽事座位約{cap:,}席。" if cap else "室內木地板球場。"

    mom_en = moment_sentence(extract) or f"{league} regular-season games are scheduled here."
    mom_zh = (
        f"{name_zh}曾列名於英文維基條目的賽事紀錄。"
        if moment_sentence(extract)
        else f"{league}例行賽依聯盟賽程在{name_zh}舉行。"
    )

    if team_en:
        home_en = f"{team_en} list {name} as a home venue in the {league}."
        home_zh = f"{team_zh}在{league}以此為主場之一。" if "、" in team_zh else f"{team_zh}在{league}以此為主場。"
    else:
        home_en = f"{league} clubs host games here per the league calendar."
        home_zh = f"{league}球隊依賽程在此比賽。"

    tr = transit_sentence(extract)
    visit_en = tr or f"The building is in {city}."
    visit_zh = f"館址在{city_zh}。" + (f"交通資訊見場館條目。" if tr else "")

    # Venue-specific overrides
    if sid == "nba-msg":
        hist_en = "The present Madison Square Garden opened in 1968 above Pennsylvania Station in Midtown Manhattan; it is the fourth arena to bear the name."
        hist_zh = "現代麥迪遜廣場花園1968年啟用，為第四代同名館，位在曼哈頓中城賓州車站上方。"
        arch_en = "The bowl seats about 19,812 for NBA games between 31st and 33rd streets."
        arch_zh = "NBA賽事座位約19,812席，介於31至33街之間。"
        mom_en = "Madison Square Garden has hosted NBA Finals and NBA All-Star Weekend."
        mom_zh = "館內曾辦NBA總決賽與明星賽。"
        home_en = "The New York Knicks play NBA home games at Madison Square Garden."
        home_zh = "紐約尼克NBA主場在麥迪遜廣場花園。"
        visit_en = "Use rail or subway to Pennsylvania Station, then arena entrances on 31st–33rd streets."
        visit_zh = "搭通勤鐵路或地鐵至賓州車站，由31至33街入口進館。"
    elif sid == "nba-crypto":
        hist_en = "Crypto.com Arena opened on 17 October 1999 beside the Los Angeles Convention Center on Figueroa Street."
        hist_zh = "Crypto.com Arena於1999年10月17日啟用，毗鄰洛杉磯會議中心，位在Figueroa街一帶。"
        arch_en = "Basketball capacity is about 18,997 seats."
        arch_zh = "籃球比賽座位約18,997席。"
        mom_en = "The Lakers and Clippers have both used the arena for NBA home games since it opened."
        mom_zh = "自啟用後洛杉磯湖人與快艇皆曾在此打NBA主場。"
        home_en = "The Los Angeles Lakers and LA Clippers list Crypto.com Arena as their NBA home."
        home_zh = "洛杉磯湖人與洛杉磯快艇NBA主場皆在Crypto.com Arena。"
        visit_en = "Figueroa Street and Pico Station on Metro serve the convention-center campus."
        visit_zh = "洛杉磯捷運Pico站與Figueroa街可抵達會展中心園區。"
        claims.append(claim("Opened 17 October 1999", wiki_url))
    elif sid == "cba-wukesong":
        hist_en = "Wukesong Arena opened for the 2008 Beijing Olympics basketball tournament."
        hist_zh = "五棵松體育館為2008年北京奧運籃球賽事場地而啟用。"
        mom_en = "Men’s and women’s Olympic basketball medal rounds were played here in August 2008."
        mom_zh = "2008年8月奧運男子與女子籃球淘汰賽在此進行。"

    return {
        "stadiumId": sid,
        "sources": [wiki_url],
        "claims": claims[:6],
        "sections": {
            "history": {"en": hist_en, "zh": hist_zh},
            "architecture": {"en": arch_en, "zh": arch_zh},
            "moments": {"en": mom_en, "zh": mom_zh},
            "homeTeam": {"en": home_en, "zh": home_zh},
            "visiting": {"en": visit_en, "zh": visit_zh},
        },
    }


def main():
    blob = json.loads(CATALOG.read_text(encoding="utf-8"))
    facts = json.loads(FACTS.read_text(encoding="utf-8")) if FACTS.exists() else {}
    teams: dict[str, list] = {}
    for t in blob["teams"]:
        if t.get("stadiumId"):
            teams.setdefault(t["stadiumId"], []).append(t)
    n = 0
    for st in blob["stadiums"]:
        sid = st["id"]
        if sid in HAND_VERIFIED:
            continue
        wiki = st.get("wiki") or st["name"]
        wiki_url = st.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{wiki.replace(' ', '_')}"
        info = facts.get(wiki) or facts.get(st["name"]) or {}
        extract = info.get("extract") or ""
        doc = write_story(st, teams.get(sid, []), extract, wiki_url)
        # fix typo in crypto zh
        if sid == "nba-crypto":
            doc["sections"]["history"]["zh"] = doc["sections"]["history"]["zh"].replace("Fi gueroa", "Figueroa")
        (OUT / f"{sid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n += 1
    print("wrote", n, "conservative stories; kept", len(HAND_VERIFIED), "hand-verified")


if __name__ == "__main__":
    main()