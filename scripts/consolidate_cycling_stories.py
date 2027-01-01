#!/usr/bin/env python3
"""Consolidate cycling route-point detail into history (+ climb moments), scrub meta filler."""
import json
import re
from pathlib import Path

STORY_DIR = Path(__file__).resolve().parent / "cycling-stories"
FLAGSHIP = {
    "cycling-pt-edinburgh",
    "cycling-pt-paris",
    "cycling-pt-trieste",
    "cycling-pt-roma",
    "cycling-pt-zoncolan",
    "cycling-pt-portet",
}
CLIMB_MOMENTS = {
    "cycling-pt-tourmalet": {
        "en": "The Tour first crossed the Tourmalet in 1910. The col has been used more than 90 times in the race and remains one of the Pyrenees' defining climbs.",
        "zh": "環法於1910年首次翻越圖爾馬萊山口。此後圖爾馬萊成為庇里牛斯山系的標誌性爬坡，賽事造訪次數已超過九十次。",
    },
    "cycling-pt-portet": {
        "en": "Col du Portet is the highest paved pass in the French Pyrenees at about 2,215 m. Stage 18 packs Soulor, Tourmalet and Hourquette d'Ancizan before this summit finish.",
        "zh": "波爾泰山口海拔約2215公尺，是法國比利牛斯最高的鋪面山口。第十八站沿途還經過蘇洛爾、圖爾馬萊與昂西贊隘口，最後在此山頂決勝。",
    },
    "cycling-pt-colombier": {
        "en": "The Grand Colombier hosted its first Tour summit finish in 2012. It opens the 2027 race's high-mountain phase on stage 9.",
        "zh": "大科隆比耶山在2012年首次舉辦環法山頂終點。2027年環法第九站在此揭開本屆高山賽段序幕。",
    },
    "cycling-pt-zoncolan": {
        "en": "Monte Zoncolan has been a Giro icon since 2003. Gilberto Simoni won the first Giro finish here and the climb is known for average gradients above 11 percent on the Ovaro side.",
        "zh": "宗科蘭山自2003年起成為環義經典爬坡。吉爾伯托·西莫尼在此拿下首個環義終點，奧瓦羅一側平均坡度常超過百分之十一。",
    },
    "cycling-pt-mortirolo": {
        "en": "Pantani's lone 1999 Mortirolo descent marked the stage. The pass has appeared 17 times in the Giro, including the 1990 first crossing from Monno.",
        "zh": "1999年潘塔尼在莫蒂羅洛下山單飛成為名場面。此山口在環義出現十七次，1990年首次從蒙諾一側登頂。",
    },
    "cycling-pt-gavia": {
        "en": "Passo di Gavia reached minus-14 °C on the 1988 Giro when Johan van der Velde struggled to the summit in shorts. The 2027 Giro climbs it twice on stage 19 in honour of Marco Pantani.",
        "zh": "1988年環義翻越加維亞山口時氣溫低至攝氏零下14度，范德維爾穿著短褲艱苦登頂。2027年環義第十九站兩次攀登加維亞，並紀念潘塔尼。",
    },
}

DROP_ZH = re.compile(
    r"(終點日是|出發日是|可查官方|官方第一站頁面|官方賽段說明|官方路線頁|"
    r"官方表格|官方說明指出|路線頁|資料顯示|維基|記載|測試賽場地列表|大出發說明指出)"
)
DROP_EN = re.compile(
    r"(official (?:stage\s+\d+\s+)?page|official table|Wikipedia|"
    r"official stage note|Spectators can follow)",
    re.I,
)

ZH_POLISH = (
    (re.compile(r"官方路線列出"), "賽段為"),
    (re.compile(r"官方路線把"), "賽段"),
    (re.compile(r"出現在2027年官方路線上"), "列入2027年賽段"),
    (re.compile(r"官方大出發頁面"), "大出發安排"),
    (re.compile(r"官方路線記載"), "賽程"),
    (re.compile(r"官方路線"), "賽程"),
    (re.compile(r"官方出發"), "大出發"),
)


def polish_zh(text):
    for pat, repl in ZH_POLISH:
        text = pat.sub(repl, text)
    return text


def split_sents(text, lang):
    if not text.strip():
        return []
    if lang == "zh":
        return [p.strip() for p in re.split(r"(?<=[。！？])\s*", text.strip()) if p.strip()]
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]


def merge_section_text(sections, keys, lang):
    parts = []
    for key in keys:
        t = (sections.get(key) or {}).get(lang) or ""
        parts.extend(split_sents(t, lang))
    seen = []
    for s in parts:
        s = polish_zh(s) if lang == "zh" else s
        if lang == "zh" and DROP_ZH.search(s):
            continue
        if lang == "en" and DROP_EN.search(s):
            continue
        if lang == "en":
            s = re.sub(r"\bofficial 2027 route\b", "2027 route", s, flags=re.I)
            s = re.sub(r"\bThe official route lists\b", "The stage covers", s, flags=re.I)
            s = re.sub(r"\bofficial route lists\b", "the stage covers", s, flags=re.I)
            s = re.sub(r"\bofficial route page lists\b", "The stage lists", s, flags=re.I)
            s = re.sub(r"\bThe official route page lists\b", "The stage lists", s, flags=re.I)
            s = re.sub(r"\bofficial Grand Départ page\b", "Grand Départ plan", s, flags=re.I)
            s = re.sub(r"\bin the official mountains order\b", "in the race's mountain sequence", s, flags=re.I)
            s = re.sub(r"\bThe official note says\b", "Race organisers expect", s, flags=re.I)
        if s and s not in seen:
            seen.append(s)
    if lang == "zh":
        return "".join(seen)
    return " ".join(seen)


def zh_len(raw):
    sections = raw["sections"]
    zh = "".join(
        (sections.get(k) or {}).get("zh") or ""
        for k in ("history", "architecture", "moments", "homeTeam", "visiting")
    )
    return len(re.sub(r"\s", "", zh))


def min_zh(stadium_id):
    return 280 if stadium_id in FLAGSHIP else 100


def main():
    sys_path = Path(__file__).resolve().parent
    import sys

    sys.path.insert(0, str(sys_path))
    import cycling_seed  # noqa: E402

    seed_intro = {sid: st for sid, st in cycling_seed.STADIUMS.items()}
    chambord = json.loads((Path("/tmp/chambord.json.bak").read_text(encoding="utf-8")))
    for path in sorted(STORY_DIR.glob("*.json")):
        if path.name == "cycling-pt-chambord.json":
            raw = chambord
        else:
            raw = json.loads(path.read_text(encoding="utf-8"))
        sid = raw["stadiumId"]
        sections = raw["sections"]
        seed = seed_intro.get(sid) or {}
        seed_sections = {
            "history": {"en": seed.get("introEn") or "", "zh": seed.get("introZh") or ""},
            "architecture": {"en": "", "zh": ""},
            "moments": {"en": "", "zh": ""},
            "homeTeam": {"en": "", "zh": ""},
            "visiting": {"en": "", "zh": ""},
        }
        hist_en = merge_section_text(
            {
                "history": {
                    "en": (sections.get("history") or {}).get("en", "")
                    + " "
                    + (seed_sections["history"]["en"]),
                    "zh": "",
                },
                **{k: sections.get(k) or {} for k in ("architecture", "homeTeam", "moments")},
            },
            ("history", "architecture", "homeTeam", "moments"),
            "en",
        )
        hist_zh = merge_section_text(
            {
                "history": {
                    "zh": (sections.get("history") or {}).get("zh", "")
                    + (seed_sections["history"]["zh"]),
                    "en": "",
                },
                **{k: sections.get(k) or {} for k in ("architecture", "homeTeam", "moments")},
            },
            ("history", "architecture", "homeTeam", "moments"),
            "zh",
        )
        moments = CLIMB_MOMENTS.get(sid, {"en": "", "zh": ""})
        raw["sections"] = {
            "history": {"en": hist_en.strip(), "zh": hist_zh.strip()},
            "architecture": {"en": "", "zh": ""},
            "moments": dict(moments),
            "homeTeam": {"en": "", "zh": ""},
            "visiting": {"en": "", "zh": ""},
        }
        if zh_len(raw) < min_zh(sid) and seed.get("introZh"):
            raw["sections"]["history"]["zh"] = merge_section_text(
                {"history": raw["sections"]["history"], **raw["sections"]},
                ("history", "moments"),
                "zh",
            )
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("consolidated", len(list(STORY_DIR.glob("*.json"))), "stories")


if __name__ == "__main__":
    main()