#!/usr/bin/env python3
"""Remove calendar-meta filler and unverified 2026 lap-record claims from MotoGP stories."""
import json
import re
from pathlib import Path

STORY_DIR = Path(__file__).resolve().parent / "motogp-stories"

ZH_STRIP = [
    re.compile(r"[，。]2027年第\d+站[^。]*。"),
    re.compile(r"[，。]第\d+站排在[^。]*。"),
    re.compile(r"[，。]2027年第\d+站改在[^。]*。"),
    re.compile(r"[，。]2027年[^。]{0,40}第\d+站[^。]*。"),
    re.compile(r"[，。]motogp\.com[^。]*。"),
    re.compile(r"motogp\.com把[^。]*。"),
    re.compile(r"motogp\.com的2027年賽曆說明[^。]*。"),
]

EN_STRIP = [
    re.compile(r" Round \d+ of 2027 is dated [^.]*\.", re.I),
    re.compile(r" The 2027 [^.]* is Round \d+ on \d+ [A-Za-z]+\.", re.I),
    re.compile(
        r"( stays)? for Round \d+ of 2027 on \d+ [A-Za-z]+\.",
        re.I,
    ),
    re.compile(r"The 2027 calendar note from motogp\.com says[^.]*\. ?", re.I),
    re.compile(r"calendar note from motogp\.com[^.]*\. ?", re.I),
    re.compile(r" motogp\.com [^.]*\.", re.I),
]

LAP_CLAIM_2026 = re.compile(r"MotoGP lap record.*2026", re.I)


def strip_calendar_filler(text, lang):
    if not text:
        return text
    patterns = ZH_STRIP if lang == "zh" else EN_STRIP
    for pat in patterns:
        text = pat.sub("", text)
    return text.strip()


def scrub_claims(raw):
    claims = raw.get("claims") or []
    raw["claims"] = [c for c in claims if not LAP_CLAIM_2026.search(c.get("text") or "")]


def scrub_goiania_moments(raw):
    if raw.get("stadiumId") != "motogp-circ-goiania":
        return
    moments = (raw.get("sections") or {}).get("moments") or {}
    moments["en"] = (
        "The 1980s Brazilian rounds were part of the 500cc era before the championship "
        "moved elsewhere in South America. MotoGP's modern return began in 2026."
    )
    moments["zh"] = (
        "1980年代巴西站屬於500c.c.時代，其後錦標賽轉往南美洲其他場地。"
        "MotoGP現代化回歸自2026年開始。"
    )


def main():
    n = 0
    for path in sorted(STORY_DIR.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        scrub_claims(raw)
        scrub_goiania_moments(raw)
        for sec in (raw.get("sections") or {}).values():
            if not isinstance(sec, dict):
                continue
            for lang in ("en", "zh"):
                sec[lang] = strip_calendar_filler(sec.get(lang) or "", lang)
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n += 1
    print("polished", n, "motogp stories")


if __name__ == "__main__":
    main()