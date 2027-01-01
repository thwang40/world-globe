#!/usr/bin/env python3
"""Compose per-venue story JSON from committed Wikipedia source files (offline)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "scripts" / "baseball-story-sources"
OUT_DIR = ROOT / "scripts" / "baseball-stories"
DATA = ROOT / "public" / "data" / "baseball.json"
CURATED = ROOT / "scripts" / "baseball-story-curated.json"

import sys

sys.path.insert(0, str(ROOT / "scripts"))
from sports_wiki_common import (  # noqa: E402
    intro_capacity_numbers,
    polish_football_intro_zh,
    scrub_intro_capacity,
    scrub_intro_years,
    to_traditional_zh,
)

SENT_SPLIT = re.compile(r"(?<=[.!?。！？])\s+")
YEAR = re.compile(r"\b((?:18|19|20)\d{2})\b")
ICONIC = {
    "mlb-fenway",
    "mlb-wrigley",
    "mlb-dodger",
    "mlb-yankee",
    "npb-koshien",
    "npb-tokyodome",
    "kbo-jamsil",
    "cpbl-taipei-dome",
    "cpbl-intercontinental",
}
SHORT_DEFAULT = {
    "abl-adelaide-diamond",
    "abl-brisbane-viticon",
    "abl-perth-nsr",
    "abl-sydney-bluesox",
    "cpbl-chiayi",
    "cpbl-douliu",
    "cpbl-hualien",
    "cpbl-taitung",
    "kbo-pohang",
}


def sentences(text):
    if not text:
        return []
    flat = re.sub(r"\s+", " ", text.replace("\n", " ").strip())
    return [s.strip() for s in SENT_SPLIT.split(flat) if len(s.strip()) > 15]


def capacity_conflict(sentence, cap):
    if not cap or not sentence:
        return False
    tol = max(150, int(cap * 0.008))
    for n in intro_capacity_numbers(sentence):
        if abs(n - cap) > tol:
            return True
    return False


def pick(text, pred, limit=4, fallback=3, skip=(), cap=None):
    skip_set = set(skip)
    got = [
        s
        for s in sentences(text)
        if pred(s) and s not in skip_set and not capacity_conflict(s, cap)
    ]
    if not got:
        got = [
            s
            for s in sentences(text)[:fallback]
            if s not in skip_set and not capacity_conflict(s, cap)
        ]
    return " ".join(got[:limit])


def moment_pick(text, limit=4):
    def good(s):
        return YEAR.search(s) and re.search(
            r"(Series|no-hitter|perfect|record|final|冠軍|優勝|開幕|紀錄|プレー|우승|stroke|home run|全壘打)",
            s,
            re.I,
        )

    return pick(text, good, limit=limit, fallback=0)


def team_blurb(stadium, teams_by_id):
    names_en = []
    names_zh = []
    for tid in stadium.get("teamIds") or []:
        t = teams_by_id.get(tid)
        if not t:
            continue
        names_en.append(t["name"])
        names_zh.append(t.get("nameZh") or t["name"])
    if not names_en:
        return (
            f"{stadium['name']} hosts professional baseball in {stadium.get('city', '')}.",
            f"{stadium.get('nameZh') or stadium['name']}是{stadium.get('cityZh') or stadium.get('city','')}的棒球比賽場地。",
        )
    en = f"{' and '.join(names_en)} list {stadium['name']} as a primary home ballpark in the {stadium.get('league','')}."
    zh = f"{'、'.join(names_zh)}以{stadium.get('nameZh') or stadium['name']}作為{stadium.get('league','')}的主要主場之一。"
    return en, polish_football_intro_zh(zh)


def visiting_from_wiki(en_text, zh_text, stadium, skip=(), cap=None):
    en = pick(
        en_text,
        lambda s: re.search(
            r"(station|transit|subway|train|tour|seat|concourse|food|parking|METRO|Line)",
            s,
            re.I,
        ),
        limit=2,
        skip=skip,
        cap=cap,
    )
    if not en:
        city = stadium.get("city") or "the city"
        en = (
            f"Check the ballclub's gameday guide for recommended gates and seating; arrive early in {city} on peak weekends."
        )
    zh = pick(
        zh_text,
        lambda s: re.search(r"(捷運|地鐵|車站|看台|交通|美食|導覽|停車)", s),
        limit=2,
        skip=skip,
        cap=cap,
    )
    if not zh:
        city_zh = stadium.get("cityZh") or stadium.get("city") or "當地"
        zh = f"賽日可參考球隊官網的進場與座位建議，熱門時段建議提早抵達{city_zh}。"
    return en, polish_football_intro_zh(zh)


def architecture_pick(en_text, zh_text, stadium, skip=(), cap=None):
    en = pick(
        en_text,
        lambda s: re.search(
            r"(roof|seat|capacity|field|dimension|fence|monster|dome|stand|turf|grass|left field|right field|外野|本壘|草皮|屋頂|看台|座席)",
            s,
            re.I,
        ),
        limit=3,
        skip=skip,
        cap=cap,
    )
    zh = pick(
        zh_text,
        lambda s: re.search(r"(座席|看台|草皮|屋頂|外野|本壘|容量|穹頂|場地)", s),
        limit=3,
        skip=skip,
        cap=cap,
    )
    return en, polish_football_intro_zh(zh)


def history_pick(en_text, zh_text, stadium, cap=None):
    opened = stadium.get("opened")

    def en_pred(s):
        if opened and str(opened) in s:
            return True
        return bool(re.search(r"(opened|built|constructed|inaugurated|renovated|rebuilt)", s, re.I))

    en = pick(en_text, en_pred, limit=4, cap=cap)
    zh = pick(
        zh_text,
        lambda s: opened and str(opened) in s or re.search(r"(啟用|落成|動工|改建|重建|啟幕)", s),
        limit=4,
        cap=cap,
    )
    if not zh and zh_text:
        zh = pick(zh_text, lambda s: True, limit=4, cap=cap)
    if not zh:
        zh = f"{stadium.get('nameZh') or stadium['name']}於{opened or '資料未詳'}年起用，見證{stadium.get('cityZh') or stadium.get('city','') }的棒球發展。"
    return en, polish_football_intro_zh(zh)


def merge_curated(sections, curated_block):
    if not curated_block:
        return sections
    out = dict(sections)
    for key, block in (curated_block.get("sections") or {}).items():
        if not isinstance(block, dict):
            continue
        base = out.get(key) or {"en": "", "zh": ""}
        out[key] = {
            "en": block.get("en") or base["en"],
            "zh": polish_football_intro_zh(block.get("zh") or base["zh"]),
        }
    return out


def fill_lang(en_val, zh_val, stadium, fallback_en=None):
    en = (en_val or "").strip() or (fallback_en or "").strip()
    zh = (zh_val or "").strip()
    if not zh and en:
        zh = polish_football_intro_zh(to_traditional_zh(en[:900]))
    if not en:
        en = f"{stadium['name']} ({stadium.get('city','')})."
    return en, zh


def augment_zh_text(zh_text, en_text, stadium, cap=None):
    zh_text = (zh_text or "").strip()
    if len(re.sub(r"\s", "", zh_text)) >= 120:
        return zh_text
    intro = (stadium.get("introZh") or "").strip()
    synthesized = polish_football_intro_zh(
        to_traditional_zh(pick(en_text, lambda s: True, limit=6, fallback=4, cap=cap)),
    )
    if intro and intro in synthesized:
        return (zh_text + " " + synthesized).strip() if zh_text else synthesized
    parts = [p for p in (intro, zh_text, synthesized) if p]
    return " ".join(parts)


def build_one(stadium, teams_by_id, src, curated):
    cap = stadium.get("capacity")
    en_text = (src.get("en") or {}).get("extract") or ""
    raw_zh = (src.get("zh") or {}).get("extract") or ""
    raw_zh = polish_football_intro_zh(raw_zh)
    zh_text = augment_zh_text(raw_zh, en_text, stadium, cap=cap)
    h_en, h_zh = history_pick(en_text, zh_text, stadium, cap=cap)
    used = sentences(h_en) + sentences(h_zh)
    a_en, a_zh = architecture_pick(en_text, zh_text, stadium, skip=used, cap=cap)
    used += sentences(a_en) + sentences(a_zh)
    m_en = moment_pick(en_text, 4) or moment_pick(zh_text, 4)
    m_zh = moment_pick(zh_text, 4) or ""
    if not m_en:
        m_en = pick(en_text, lambda s: YEAR.search(s), limit=2, cap=cap)
    if not m_zh:
        m_zh = pick(zh_text, lambda s: YEAR.search(s), limit=2, cap=cap)
    ht_en, ht_zh = team_blurb(stadium, teams_by_id)
    used += sentences(m_en) + sentences(m_zh)
    v_en, v_zh = visiting_from_wiki(en_text, zh_text, stadium, skip=used, cap=cap)
    h_en, h_zh = fill_lang(h_en, h_zh, stadium, en_text[:400])
    a_en, a_zh = fill_lang(a_en, a_zh, stadium, pick(en_text, lambda s: True, limit=1))
    m_en, m_zh = fill_lang(m_en, m_zh or h_zh, stadium, h_en)
    ht_en, ht_zh = fill_lang(ht_en, ht_zh, stadium)
    v_en, v_zh = fill_lang(v_en, v_zh, stadium)
    sections = {
        "history": {"en": h_en, "zh": h_zh},
        "architecture": {"en": a_en, "zh": a_zh},
        "moments": {"en": m_en, "zh": m_zh},
        "homeTeam": {"en": ht_en, "zh": ht_zh},
        "visiting": {"en": v_en, "zh": v_zh},
    }
    sections = merge_curated(sections, curated)
    opened = stadium.get("opened")
    cap = stadium.get("capacity")
    for key in sections:
        for lang in ("en", "zh"):
            if opened is not None:
                sections[key][lang], _ = scrub_intro_years(sections[key][lang], opened)
            if cap:
                sections[key][lang], _ = scrub_intro_capacity(sections[key][lang], cap)
    short = curated.get("short") if curated else None
    if short is None:
        short = stadium["id"] in SHORT_DEFAULT
    return {
        "stadiumId": stadium["id"],
        "sources": src.get("sources") or [],
        "short": bool(short),
        "sections": sections,
    }


def main():
    blob = json.loads(DATA.read_text(encoding="utf-8"))
    teams_by_id = {t["id"]: t for t in blob["teams"]}
    curated_all = {}
    if CURATED.exists():
        curated_all = json.loads(CURATED.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for stadium in blob["stadiums"]:
        sid = stadium["id"]
        src_path = SRC_DIR / f"{sid}.json"
        if not src_path.exists():
            raise SystemExit(f"missing source {src_path}")
        src = json.loads(src_path.read_text(encoding="utf-8"))
        story = build_one(stadium, teams_by_id, src, curated_all.get(sid, {}))
        out_path = OUT_DIR / f"{sid}.json"
        out_path.write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("wrote", sid)
    print("done", len(blob["stadiums"]))


if __name__ == "__main__":
    main()