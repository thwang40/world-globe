#!/usr/bin/env python3
"""Scrub marathon story prose: facts only, no source-meta or unsourced colour."""
import json
import re
from pathlib import Path

STORY_DIR = Path(__file__).resolve().parent / "marathon-stories"

ZH_POLISH = (
    (re.compile(r"官方總覽"), "賽事總覽"),
    (re.compile(r"官方頁"), "賽事頁面"),
    (re.compile(r"官方路線"), "路線"),
    (re.compile(r"官方問答"), "賽事安排"),
    (re.compile(r"官方數字頁"), "賽事紀錄頁"),
    (re.compile(r"官方馬拉松頁"), "馬拉松賽事頁"),
    (re.compile(r"官方資訊頁"), "賽事資訊"),
    (re.compile(r"官方成績表"), "成績公告"),
    (re.compile(r"維基百科[^。]*。"), ""),
    (re.compile(r"紅色路面與宮殿背景讓終點成為轉播固定畫面。"), "通往白金漢宮的儀典軸線讓終點長年成為轉播鏡頭。"),
)

EN_POLISH = (
    (re.compile(r"The red surface and the palace backdrop made the finish a television fixture\. ?"), ""),
    (re.compile(r"listed on Wikipedia, "), ""),
    (re.compile(r"Both marks still stand on the Wikipedia race infobox\. ?"), ""),
    (re.compile(r"The official FAQ says "), "Organisers schedule "),
    (re.compile(r"Wikipedia"), ""),
)


def polish(text, lang):
    if not text:
        return text
    pairs = ZH_POLISH if lang == "zh" else EN_POLISH
    for pat, repl in pairs:
        text = pat.sub(repl, text)
    return text.strip()


def main():
    for path in sorted(STORY_DIR.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        sections = raw.get("sections") or {}
        for key in sections:
            for lang in ("en", "zh"):
                block = sections[key]
                if isinstance(block, dict):
                    block[lang] = polish(block.get(lang) or "", lang)
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("polished", len(list(STORY_DIR.glob("*.json"))), "marathon stories")


if __name__ == "__main__":
    main()