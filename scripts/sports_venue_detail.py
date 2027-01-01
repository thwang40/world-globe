#!/usr/bin/env python3
"""Long-form venue stories for Sports stadium cards (shared schema)."""
import re

from sports_wiki_common import zh_contains_simplified

DETAIL_KEYS = ("history", "architecture", "moments", "team", "visit")

# Whole-story length (all 繁中 sections combined), not per section.
ZH_TOTAL_MIN = 200
ZH_TOTAL_MAX = 650
ZH_TOTAL_MAX_ICONIC = 950

ICONIC_VENUE_IDS = frozenset(
    {
        "nfl-std-lambeau-field",
        "nfl-std-metlife-stadium",
        "nfl-std-sofi-stadium",
        "nfl-std-att-stadium",
        "nfl-std-arrowhead-stadium",
        "nfl-std-soldier-field",
        "nhl-std-madison-square-garden",
        "nhl-std-bell-centre",
        "nhl-std-scotiabank-saddledome",
        "golf-crs-augusta-national",
        "golf-crs-st-andrews",
        "golf-crs-pebble-beach",
    }
)

MAX_SENTENCES_PER_SECTION = 4
MAX_OPENING_YEAR_MENTIONS = 1

META_NAME_ZH_RE = re.compile(r"賽事與地圖標題使用「")
WRAPPER_ONLY_RE = re.compile(r"^\(\s*\)$")


def normalize_detail_section_text(text):
    """Strip DETAILS_EXTRA-style outer parentheses; empty wrappers become blank."""
    text = (text or "").strip()
    if not text or WRAPPER_ONLY_RE.match(text):
        return ""
    if text.startswith("(") and text.endswith(")"):
        inner = text[1:-1].strip()
        if inner and not (inner.startswith("(") and inner.endswith(")")):
            return inner
        if inner:
            return inner
    return text

FILLER_ZH_RE = re.compile(
    r"(地址本身就是吸引力|本身就是吸引力|這就是建築被建造來保護|沒有改變地址|"
    r"地址卻沒搬家|追逐新地址|仍在更新|因此成為|因此是|因此仍|這種組合讓|"
    r"建築的長壽正是重點|小市場也能擁有大傳統|公開地址|公民契約)",
    re.I,
)
FILLER_EN_RE = re.compile(
    r"(the address is the attraction|without changing the address|"
    r"did not change the address|same sacred ground|building's longevity is the point|"
    r"economic and emotional center|merely a venue)",
    re.I,
)

CONCRETE_HINT_RE = re.compile(
    r"(\d{1,4}|[%℃°]|\d+\s*月|\d+\s*日|號線|車站|轉運|Transit|Rail|"
    r"Super Bowl|FIFA|盃|碗|賽|冠軍|的比分|°F|°C|攝氏|華氏)",
    re.I,
)

YEAR_RE = re.compile(r"\b(18|19|20)\d{2}\b")
CN_YEAR_RE = re.compile(r"[一二三四五六七八九〇零]{2,}年")


def detail_field_map(detail):
    if not detail:
        return {}
    out = {}
    for key in DETAIL_KEYS:
        if f"{key}En" in detail:
            out[f"{key}En"] = normalize_detail_section_text(detail.get(f"{key}En"))
            out[f"{key}Zh"] = normalize_detail_section_text(detail.get(f"{key}Zh"))
        elif key in detail and isinstance(detail[key], dict):
            out[f"{key}En"] = normalize_detail_section_text(
                detail[key].get("en") or detail[key].get("En")
            )
            out[f"{key}Zh"] = normalize_detail_section_text(
                detail[key].get("zh") or detail[key].get("Zh")
            )
    sources = detail.get("sources")
    if sources:
        out["sources"] = list(sources)
    return out


def merge_detail_into_stadium(stadium, detail):
    if not detail:
        return
    flat = detail_field_map(detail)
    if not flat:
        return
    merged = {}
    for k, v in flat.items():
        if k == "sources":
            merged[k] = v
            continue
        if isinstance(v, str) and v.strip():
            merged[k] = v.strip()
    if merged:
        stadium["detail"] = merged


def _zh_len(text):
    return len(re.sub(r"\s+", "", text or ""))


def _split_sentences(text):
    if not text:
        return []
    parts = re.split(r"(?<=[.!?。！？])\s*", text.strip())
    return [p.strip() for p in parts if p.strip()]


def _opening_year_count(blob, opened):
    if not blob or opened is None:
        return 0
    y = str(opened)
    count = len(re.findall(r"(?<!\d)" + re.escape(y) + r"(?!\d)", blob))
    # Common Traditional Chinese year forms for detail text (avoid double-counting Arabic).
    cn_forms = {
        1957: ("一九五七年", "一九五七"),
        2009: ("二〇〇九年", "二〇〇九"),
        2010: ("二〇一〇年", "二〇一〇"),
    }
    for frag in cn_forms.get(int(opened) if opened else 0, ()):
        count += blob.count(frag)
    return count


def _filler_sentence(sentence):
    if not sentence or len(sentence) < 8:
        return False
    return bool(FILLER_ZH_RE.search(sentence) or FILLER_EN_RE.search(sentence))


def assert_venue_detail(stadium, *, require_all=True):
    errors = []
    detail = stadium.get("detail")
    if not detail:
        if require_all:
            errors.append({"stadium": stadium["id"], "issue": "missing detail"})
        return errors

    opened = stadium.get("opened")
    all_zh = ""
    all_en = ""
    for key in DETAIL_KEYS:
        en = (detail.get(f"{key}En") or "").strip()
        zh = (detail.get(f"{key}Zh") or "").strip()
        if en in ("()", "（）") or zh in ("()", "（）"):
            errors.append({"stadium": stadium["id"], "section": key, "issue": "literal empty parentheses"})
        if not en and not zh:
            continue
        if require_all and ((en and not zh) or (zh and not en)):
            errors.append({"stadium": stadium["id"], "section": key, "issue": "empty"})
            continue
        all_zh += zh
        all_en += en
        for lang, text in (("en", en), ("zh", zh)):
            if text.startswith("(") or text.endswith(")"):
                errors.append(
                    {
                        "stadium": stadium["id"],
                        "section": key,
                        "issue": f"leading/trailing parentheses in {lang}",
                    }
                )
            if META_NAME_ZH_RE.search(text):
                errors.append(
                    {
                        "stadium": stadium["id"],
                        "section": key,
                        "issue": "venue name meta sentence in detail",
                    }
                )
        if zh_contains_simplified(zh):
            errors.append({"stadium": stadium["id"], "section": key, "issue": "simplified zh"})
        if "格林貝" in zh and stadium["id"] == "nfl-std-lambeau-field":
            errors.append({"stadium": stadium["id"], "section": key, "issue": "use 綠灣 not 格林貝"})
        if "噴氣機" in zh:
            errors.append({"stadium": stadium["id"], "section": key, "issue": "use 噴射機 not 噴氣機"})
        for lang, text in (("en", en), ("zh", zh)):
            sents = _split_sentences(text)
            if len(sents) > MAX_SENTENCES_PER_SECTION:
                errors.append(
                    {
                        "stadium": stadium["id"],
                        "section": key,
                        "issue": f"{lang} has {len(sents)} sentences (max {MAX_SENTENCES_PER_SECTION})",
                    }
                )
            for s in sents:
                if _filler_sentence(s):
                    errors.append(
                        {
                            "stadium": stadium["id"],
                            "section": key,
                            "issue": f"filler {lang} sentence",
                            "sample": s[:80],
                        }
                    )

    total_zh = _zh_len(all_zh)
    zmax = ZH_TOTAL_MAX_ICONIC if stadium["id"] in ICONIC_VENUE_IDS else ZH_TOTAL_MAX
    if require_all and total_zh < ZH_TOTAL_MIN:
        errors.append({"stadium": stadium["id"], "issue": f"total zh {total_zh} < {ZH_TOTAL_MIN}"})
    if require_all and total_zh > zmax:
        errors.append({"stadium": stadium["id"], "issue": f"total zh {total_zh} > {zmax}"})

    blob = all_zh + all_en
    oy = _opening_year_count(blob, opened)
    if require_all and oy > MAX_OPENING_YEAR_MENTIONS:
        errors.append(
            {
                "stadium": stadium["id"],
                "issue": f"opening year {opened} mentioned {oy} times (max {MAX_OPENING_YEAR_MENTIONS})",
            }
        )

    sources = detail.get("sources") or []
    if require_all and len(sources) < 2:
        errors.append({"stadium": stadium["id"], "issue": "detail.sources need >= 2"})

    return errors


def assert_all_venue_details(stadiums, *, require_all=True):
    errors = []
    for stadium in stadiums:
        errors.extend(assert_venue_detail(stadium, require_all=require_all))
    return errors


def format_zh_story_for_display(stadium):
    """Concatenate 繁中 sections with headings for review."""
    d = stadium.get("detail") or {}
    labels = {
        "history": "歷史",
        "architecture": "建築與特色",
        "moments": "經典時刻",
        "team": "主場球隊故事",
        "visit": "造訪建議",
    }
    blocks = []
    for key, label in labels.items():
        zh = (d.get(f"{key}Zh") or "").strip()
        if zh:
            blocks.append(f"【{label}】\n{zh}")
    return "\n\n".join(blocks)