#!/usr/bin/env python3
"""Build conservative basketball story JSON from catalog + English Wikipedia intro."""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/basketball-catalog.json"
OUT = ROOT / "scripts/basketball-stories"

SKIP = {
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

WIKI_API = "https://en.wikipedia.org/w/api.php"


def wiki_intro(title: str) -> tuple[str, str]:
    params = {
        "action": "query",
        "prop": "extracts",
        "explaintext": "1",
        "exintro": "1",
        "format": "json",
        "titles": title.replace(" ", "_"),
    }
    url = WIKI_API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "world-globe-basketball/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    pages = data.get("query", {}).get("pages", {})
    page = next(iter(pages.values()))
    extract = (page.get("extract") or "").strip()
    full_url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))
    return extract, full_url


def first_matching_sentence(text: str, pattern: str) -> str | None:
    for part in re.split(r"(?<=[.!?])\s+", text):
        if re.search(pattern, part, re.I) and len(part) > 30:
            return part.strip()
    return None


def main():
    payload = json.loads(CATALOG.read_text(encoding="utf-8"))
    teams: dict[str, list] = {}
    for t in payload["teams"]:
        sid_home = t.get("stadiumId")
        if not sid_home:
            continue
        teams.setdefault(sid_home, []).append(t)

    wrote = 0
    for st in payload["stadiums"]:
        sid = st["id"]
        if sid in SKIP:
            continue
        wiki_title = st.get("wiki") or st.get("name")
        if not wiki_title:
            continue
        try:
            intro, wiki_url = wiki_intro(wiki_title)
        except Exception as e:
            print("skip", sid, e)
            continue
        time.sleep(1.0)
        opened = st.get("opened")
        cap = st.get("capacity")
        home = teams.get(sid) or []
        claims = [{"text": wiki_title + " Wikipedia intro", "url": wiki_url}]
        if opened:
            claims.append({"text": f"Catalog opened {opened}", "url": wiki_url})
        if cap:
            claims.append({"text": f"Catalog capacity {cap}", "url": wiki_url})
        for t in home[:2]:
            claims.append({"text": f"{t['name']} plays here", "url": wiki_url})

        open_sent = first_matching_sentence(intro, r"opened|built|completed|inaugurated|\b(18|19|20)\d{2}\b")
        cap_sent = first_matching_sentence(intro, r"seat|capacity|capacity of")

        hist_en = open_sent or (
            f"{st['name']} in {st.get('city','')} hosts {st.get('league','')} basketball; "
            f"the building is associated with the {wiki_title} article."
        )
        hist_zh = f"{st.get('nameZh', st['name'])}為{st.get('league','')}球館，見英文維基條目記載。"
        if opened:
            hist_zh = f"{st.get('nameZh', st['name'])}{opened}年啟用，舉辦{st.get('league','')}賽事。"

        arch_en = cap_sent or (f"The building seats about {cap} for basketball." if cap else "Indoor hardwood court.")
        arch_zh = f"座位約{cap}席。" if cap else "室內木地板球館。"

        mom_en = first_matching_sentence(intro, r"Final Four|championship|EuroBasket|Olympics|NBA|opened")
        if not mom_en:
            mom_en = f"The venue has hosted major basketball events cited in the {wiki_title} article."
        mom_zh = "重大籃球賽事見英文維基條目所載年份與賽事名稱。"

        team_en = ", ".join(t["name"] for t in home) if home else st.get("league", "")
        team_zh = "、".join(t.get("nameZh") or t["name"] for t in home) if home else st.get("league", "")

        loc_sent = first_matching_sentence(intro, r"metro|station|tram|subway|located|adjacent")
        visit_en = loc_sent or (
            f"The arena stands in {st.get('city', '')}; confirm stations on the venue's English Wikipedia entry."
        )
        visit_zh = f"館址在{st.get('cityZh') or st.get('city', '')}，站名與轉乘請核對英文維基條目與官方公告。"

        doc = {
            "stadiumId": sid,
            "sources": [wiki_url],
            "claims": claims[:6],
            "sections": {
                "history": {"en": hist_en[:500], "zh": hist_zh},
                "architecture": {"en": arch_en[:400], "zh": arch_zh},
                "moments": {"en": mom_en[:400], "zh": mom_zh},
                "homeTeam": {
                    "en": f"Home team(s): {team_en}." if home else f"{team_en} games on schedule.",
                    "zh": f"主場球隊：{team_zh}。" if home else f"{team_zh}賽事。",
                },
                "visiting": {"en": visit_en[:400], "zh": visit_zh},
            },
        }
        (OUT / f"{sid}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        wrote += 1
    print("wrote", wrote, "from wiki")


if __name__ == "__main__":
    main()