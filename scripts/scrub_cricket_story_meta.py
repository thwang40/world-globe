#!/usr/bin/env python3
"""Remove source-meta sentences from cricket venue story JSON (authoring)."""
import json
import re
from pathlib import Path

STORY_DIR = Path(__file__).resolve().parent / "cricket-stories"

META_ZH = re.compile(
    r"(維基|記載|官方表格|路線頁|資料顯示|資訊欄記載|測試賽場地列表|維基百科)"
)
META_EN = re.compile(
    r"(Wikipedia(?:'s| lists| records| says| writes)|"
    r"according to Wikipedia|Test[- ]ground list)",
    re.I,
)

IPL_ZH_DROP = re.compile(
    r"維基百科.*?(?:2027|印度超級聯賽|IPL).*?[。！？]"
)


def _split_sents(text):
    return [p for p in re.split(r"(?<=[.!?。！？])\s+", (text or "").strip()) if p.strip()]


def _join_sents(parts, lang):
    if not parts:
        return ""
    sep = " " if lang == "en" else ""
    out = sep.join(parts)
    if lang == "zh" and out and not out.endswith(("。", "！", "？")):
        out += "。"
    return out


def scrub_field(text, lang):
    parts = _split_sents(text)
    kept = []
    for p in parts:
        if lang == "zh" and META_ZH.search(p):
            continue
        if lang == "en" and META_EN.search(p):
            continue
        kept.append(p)
    return _join_sents(kept, lang)


def patch_ipl_home_zh(zh, team_hint):
    if META_ZH.search(zh or ""):
        return zh
    if "印度超級聯賽主場" in (zh or "") and "維基" not in (zh or ""):
        return zh
    return zh


# Per-file homeTeam 繁中 fixes after scrub (ipl venue wording)
IPL_HOME_ZH = {
    "cricket-std-eden-gardens": "加爾各答騎士以伊甸花園為印度超級聯賽主場。",
    "cricket-std-wankhede": "孟買印度人以萬克赫德球場為印度超級聯賽主場。",
    "cricket-std-arun-jaitley": "德里首都以亞魯德·賈特利球場為印度超級聯賽主場。",
    "cricket-std-narendra-modi": "古吉拉特泰坦以納倫德拉·莫迪球場為印度超級聯賽主場。",
    "cricket-std-chinnaswamy": "班加羅爾皇家挑戰者在欽納斯瓦米舉辦印度超級聯賽主場賽事；2027年另於賴布爾設定第二主場。",
    "cricket-std-hpca": "旁遮普國王2027年印度超級聯賽亦在達蘭薩拉HPCA球場出賽。",
    "cricket-std-mullanpur": "旁遮普國王以穆蘭普爾新昌迪加爾球場為印度超級聯賽主場；2027年另於達蘭薩拉出賽。",
    "cricket-std-sawai-mansingh": "拉賈斯坦皇家以齋浦爾薩瓦伊·曼辛格球場為印度超級聯賽主場；2027年另於古瓦哈提出賽。",
    "cricket-std-barsapara": "拉賈斯坦皇家2027年印度超級聯賽在古瓦哈提巴薩帕拉球場設定主場。",
    "cricket-std-raipur": "班加羅爾皇家挑戰者2027年印度超級聯賽在賴布爾出賽。",
}


def main():
    for path in sorted(STORY_DIR.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        sid = raw.get("stadiumId") or path.stem
        sections = raw.get("sections") or {}
        for key, block in sections.items():
            if not isinstance(block, dict):
                continue
            for lang in ("en", "zh"):
                val = (block.get(lang) or "").strip()
                if not val:
                    continue
                block[lang] = scrub_field(val, lang)
        ht = sections.get("homeTeam") or {}
        if sid in IPL_HOME_ZH:
            ht["zh"] = IPL_HOME_ZH[sid]
            en_map = {
                "cricket-std-eden-gardens": "Kolkata Knight Riders play IPL home matches at Eden Gardens.",
                "cricket-std-wankhede": "Mumbai Indians play IPL home matches at Wankhede Stadium.",
                "cricket-std-arun-jaitley": "Delhi Capitals play IPL home matches at Arun Jaitley Stadium.",
                "cricket-std-narendra-modi": "Gujarat Titans play IPL home matches at Narendra Modi Stadium.",
                "cricket-std-chinnaswamy": "Royal Challengers Bengaluru play IPL home matches at M. Chinnaswamy Stadium, with Raipur as a 2027 second venue.",
                "cricket-std-hpca": "Punjab Kings use HPCA Stadium in Dharamshala for 2027 IPL matches.",
                "cricket-std-mullanpur": "Punjab Kings play IPL home matches in Mullanpur, with Dharamshala as a 2027 second venue.",
                "cricket-std-sawai-mansingh": "Rajasthan Royals play IPL home matches in Jaipur, with Guwahati as a 2027 second venue.",
                "cricket-std-barsapara": "Rajasthan Royals use Barsapara in Guwahati for 2027 IPL home matches.",
                "cricket-std-raipur": "Royal Challengers Bengaluru use Raipur for 2027 IPL home matches.",
            }
            if sid in en_map:
                ht["en"] = en_map[sid]
            sections["homeTeam"] = ht
        raw["sections"] = sections
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("scrubbed", len(list(STORY_DIR.glob("*.json"))), "cricket stories")


if __name__ == "__main__":
    main()