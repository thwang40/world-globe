#!/usr/bin/env python3
"""Align circuit stories with verified lap records; drop impressionistic filler."""
import json
import re
from pathlib import Path

from motogp_lap_records import CALENDAR_URL, VERIFIED_RACE_LAPS

STORY_DIR = Path(__file__).resolve().parent / "motogp-stories"

# Whole sentences to drop (both langs checked with overlapping intent).
BAN_SENT_EN = re.compile(
    r"(GP26|RS-GP26|Desmosedici GP26|"
    r"paired European test|treat the two circuits as a paired|"
    r"fill the hillsides|pilgrimage|"
    r"championship battleground|Andalusian spring weather is usually dry|"
    r"often produces close premier-class finishes|"
    r"fans fill the hills|stronghold on race weekends|"
    r"last Asian stop before the 2027 championship reaches Australia|"
    r"announced his retirement from MotoGP|clinched the 2026 world championship|"
    r"home crowd round even though the premier class)",
    re.I,
)
BAN_SENT_ZH = re.compile(
    r"(GP26|車隊把兩條賽道當成極速與循跡的歐洲對照|"
    r"義大利車迷擠滿山坡|托斯卡尼朝聖站|"
    r"季末冠軍戰場|安達魯西亞春季通常乾燥|"
    r"常出現膠著的頂級組完賽|"
    r"比賽週末也是杜卡迪的重鎮|"
    r"抵達澳洲前的最後一個亞洲分站|"
    r"宣佈從MotoGP退役|於波爾蒂芒封王)",
)

LAP_IN_SENT = re.compile(r"1:\d{2}\.\d{3}|lap record|單圈紀錄|MotoGP單圈|比賽單圈", re.I)


def split_sents(text):
    if not text:
        return []
    parts = re.split(r"(?<=[.!?。])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def scrub_paragraph(text, lang):
    if not text:
        return text
    ban = BAN_SENT_ZH if lang == "zh" else BAN_SENT_EN
    kept = []
    for sent in split_sents(text):
        if LAP_IN_SENT.search(sent):
            continue
        if ban.search(sent):
            continue
        kept.append(sent)
    return " ".join(kept).strip()


def sync_claims(raw, cid):
    claims = [c for c in (raw.get("claims") or []) if "lap record" not in (c.get("text") or "").lower()]
    if cid in VERIFIED_RACE_LAPS:
        lr, _, url = VERIFIED_RACE_LAPS[cid]
        time = lr.split(" (")[0]
        rider = lr.split("(")[1].rstrip(")")
        claims.append({"text": f"MotoGP best race lap {time} {rider}", "url": url})
    import motogp_seed as seed

    race = next((r for r in seed.RACES if r["circuitId"] == cid), None)
    if race and not any(CALENDAR_URL in (c.get("url") or "") for c in claims):
        claims.append(
            {
                "text": f"2027 Round {race['round']} on the published MotoGP calendar",
                "url": CALENDAR_URL,
            }
        )
    raw["claims"] = claims


def balance_sections(raw):
    """Drop a section block if scrub emptied one language only."""
    for key, sec in list((raw.get("sections") or {}).items()):
        if not isinstance(sec, dict):
            continue
        en = (sec.get("en") or "").strip()
        zh = (sec.get("zh") or "").strip()
        if (en and not zh) or (zh and not en):
            sec["en"] = ""
            sec["zh"] = ""


def main():
    for path in sorted(STORY_DIR.glob("motogp-circ-*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        cid = raw["stadiumId"]
        sync_claims(raw, cid)
        for sec in (raw.get("sections") or {}).values():
            if not isinstance(sec, dict):
                continue
            for lang in ("en", "zh"):
                sec[lang] = scrub_paragraph(sec.get(lang) or "", lang)
        balance_sections(raw)
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("scrubbed", len(list(STORY_DIR.glob("motogp-circ-*.json"))), "circuit stories")


if __name__ == "__main__":
    main()