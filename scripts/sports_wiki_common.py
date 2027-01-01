#!/usr/bin/env python3
"""Shared Wikipedia intro/fact helpers for sports data builds."""
import json
import re
import subprocess
import sys
from pathlib import Path

YEAR_RE = re.compile(r"\b((?:18|19|20)\d{2})\b")
OPENING_CTX = re.compile(
    r"(opened|opening|built|constructed|completed|inaugurated|"
    r"啟用|開幕|落成|啟幕|完工|建成|興建)",
    re.I,
)
CAPACITY_CTX = re.compile(r"([\d,]{3,6})\s*(?:seat|seats|席|人)", re.I)

_CC = None


def opencc():
    global _CC
    if _CC is not None:
        return _CC
    try:
        from opencc import OpenCC

        _CC = OpenCC("s2twp")
    except ImportError:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "opencc-python-reimplemented", "-q"]
        )
        from opencc import OpenCC

        _CC = OpenCC("s2twp")
    return _CC


def to_traditional_zh(text):
    if not text:
        return ""
    cc = opencc()
    return cc.convert(text) if cc else text


_S2T = None


def opencc_s2t():
    global _S2T
    if _S2T is not None:
        return _S2T
    try:
        from opencc import OpenCC

        _S2T = OpenCC("s2t")
    except ImportError:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "opencc-python-reimplemented", "-q"]
        )
        from opencc import OpenCC

        _S2T = OpenCC("s2t")
    return _S2T


# Proper nouns that OpenCC s2t rewrites character by character although the
# original spelling is standard Traditional Chinese: (rewritten, standard).
_ZH_PROPER_NOUN_PAIRS = (
    ("特倫託", "特倫托"),
    ("卡託維", "卡托維"),
    ("羅韋雷託", "羅韋雷托"),
    ("安納託利亞", "安納托利亞"),
    ("於斯屈達爾", "于斯屈達爾"),
    ("佈雷西亞", "布雷西亞"),
    ("波利採", "波利采"),
    ("正官莊", "正官庄"),
    ("秋田莊內", "秋田庄內"),
    ("鳥棲", "鳥栖"),
    # OpenCC s2t maps 松起→鬆起; Taiwan keeps 馬拉松起點.
    ("馬拉鬆起", "馬拉松起"),
    ("拉茨瓦維採", "拉茨瓦維采"),
    # OpenCC s2t maps 托→託; Taiwan transliterations keep 托 (Toluca, Torreón, etc.).
    ("託盧卡", "托盧卡"),
    ("託雷翁", "托雷翁"),
    ("託馬蓋洛", "托馬蓋洛"),
    ("蒂託", "蒂托"),
    ("布拉幹蒂諾", "布拉干蒂諾"),
    ("勒佈萊", "勒布萊"),
    ("佈雷斯特", "布雷斯特"),
    ("樸泰俊", "朴泰俊"),
)


def _zh_norm_variant_pairs(text):
    text = str(text)
    for rewritten, standard in _ZH_PROPER_NOUN_PAIRS:
        text = text.replace(rewritten, standard)
    return (
        text
        .replace("裡", "里")
        .replace("裏", "里")
        .replace("臺", "台")
        .replace("巖", "岩")
        .replace("牀", "床")
        .replace("羣", "群")
        .replace("喫", "吃")
        .replace("託", "托")
        .replace("纔", "才")
        .replace("樸", "朴")
    )


def zh_contains_simplified(text):
    """True when OpenCC s2t would still change the string (mainland simplified glyphs present)."""
    if not text or not re.search(r"[\u4e00-\u9fff]", str(text)):
        return False
    raw = str(text)
    converted = opencc_s2t().convert(raw)
    if converted == raw:
        return False
    if _zh_norm_variant_pairs(converted) == _zh_norm_variant_pairs(raw):
        return False
    return True


def polish_football_intro_zh(text):
    """Traditional Chinese for stadium intros (s2t; avoids s2twp 里/裡 flips)."""
    return opencc_s2t().convert(text or "")


BAD_ZH_CLUB_FRAGMENT_RE = re.compile(
    r"板球与|板球與|"
    r"体育协会|體育協會|体育俱乐部|體育俱樂部|体育联合会|體育聯合會|"
    r"闪电|閃電|社会体育|社會體育|"
    r"\(\s*葡萄牙\s*\)|\(\s*巴西\s*\)"
)


def zh_club_name_artifact(text):
    if not text:
        return None
    if BAD_ZH_CLUB_FRAGMENT_RE.search(text):
        return "wiki truncation, sport suffix, or disambiguation parenthetical"
    if re.search(r"板球", text):
        return "truncated cricket-and-football club name"
    if re.search(r"(体育|體育)(联合会|聯合會|协会|協會|俱乐部|俱樂部)$", text):
        return "formal club suffix"
    return None


def polish_tw_zh(text):
    if not text:
        return ""
    return to_traditional_zh(text)


def assert_football_zh_tw_ui(teams, stadiums, team_name_zh_fn):
    errors = []
    for team in teams:
        z = team.get("nameZh") or ""
        if not z:
            continue
        expected = team_name_zh_fn(team["id"], team.get("name"), z)
        if z != expected:
            errors.append(
                {
                    "team": team["id"],
                    "field": "nameZh",
                    "value": z,
                    "expected": expected,
                }
            )
        art = zh_club_name_artifact(z)
        if art:
            errors.append({"team": team["id"], "field": "nameZh", "value": z, "issue": art})
    for stadium in stadiums:
        for field in ("nameZh", "introZh"):
            z = stadium.get(field) or ""
            if not z or not re.search(r"[\u4e00-\u9fff]", z):
                continue
            if zh_contains_simplified(z):
                errors.append(
                    {
                        "stadium": stadium["id"],
                        "field": field,
                        "value": z[:120],
                        "issue": "simplified",
                    }
                )
        z = stadium.get("nameZh") or ""
        art = zh_club_name_artifact(z)
        if art:
            errors.append(
                {"stadium": stadium["id"], "field": "nameZh", "value": z, "issue": art}
            )
    if errors:
        raise SystemExit(
            "Traditional Chinese (繁中) fields must use Taiwan forms without simplified "
            "characters or wiki club suffixes:\n"
            + json.dumps(errors[:50], ensure_ascii=False, indent=2)
        )


IPA_CHARS_RE = re.compile(r"[ˈˌːʔɪəɔʁɑʃɡɐβ̃\u032F\u0329]")
LANGUAGE_GLOSS_RE = re.compile(
    r"\([^()]*(?:"
    r"German:|Spanish:|Turkish:|Catalan:|Chinese:|simplified Chinese:|"
    r"traditional Chinese:|pinyin:|pronunciation:|Czech:|French:|Dutch:|Italian:|"
    r"Turkish language:"
    r")[^()]*\)",
    re.IGNORECASE,
)


def _paren_is_gloss(inner):
    if IPA_CHARS_RE.search(inner):
        return True
    if re.search(
        r"(German|Spanish|Turkish|Catalan|Chinese|simplified Chinese|"
        r"traditional Chinese|pinyin|pronunciation|French|Dutch|Italian)\s*:",
        inner,
        re.I,
    ):
        return True
    return False


def _strip_gloss_parentheticals(text):
    out = []
    i = 0
    while i < len(text):
        if text[i] != "(":
            out.append(text[i])
            i += 1
            continue
        depth = 1
        j = i + 1
        while j < len(text) and depth:
            if text[j] == "(":
                depth += 1
            elif text[j] == ")":
                depth -= 1
            j += 1
        inner = text[i + 1 : j - 1]
        if not _paren_is_gloss(inner):
            out.append(text[i:j])
        i = j
    return "".join(out)


def scrub_wiki_lead_artifacts(text):
    """Remove empty parens, IPA brackets, and Chinese/pinyin glosses from wiki leads."""
    if not text:
        return text
    for _ in range(4):
        text = _strip_gloss_parentheticals(text)
        text = re.sub(
            r"\([^()]*(?:simplified Chinese:|traditional Chinese:|pinyin:)[^()]*\)",
            "",
            text,
            flags=re.IGNORECASE,
        )
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = re.sub(
        r"（[^）]*(?:英語|英语|德語|德语|法語|法语|西班牙|意大利|土耳其語|土耳其语)[：:][^）]*）",
        "",
        text,
    )
    text = re.sub(r"\s{2,}", " ", text).strip()
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)
    text = re.sub(r"\s+\.", ".", text)
    return text


def intro_has_artifacts(text, lang="en"):
    if not text:
        return False
    if IPA_CHARS_RE.search(text):
        return True
    if re.search(r"\bpinyin\b|拼音", text, re.I):
        return True
    if "()" in text or "( )" in text:
        return True
    if LANGUAGE_GLOSS_RE.search(text):
        return True
    if re.search(
        r"\((?:German|Spanish|Turkish|Catalan|Chinese|French|Italian|Czech)\s*:",
        text,
        re.I,
    ):
        return True
    if lang.startswith("zh") and re.search(
        r"（[^）]*(?:英語|英语|德語|德语|法語|法语|西班牙|意大利|土耳其語|土耳其语)[：:]",
        text,
    ):
        return True
    return False


CAPACITY_IN_INTRO_RE = re.compile(
    r"(?:capacity(?:\s+is|\s+of)?\s+(?:about\s+)?([\d,]{3,6})|"
    r"With a capacity of\s+([\d,]{3,6})|"
    r"([\d,]{3,6})\s+seating capacity|"
    r"capacity for\s+(?:about\s+)?([\d,]{3,6})|"
    r"seats?\s+(?:about\s+)?([\d,]{3,6}))",
    re.I,
)


def intro_capacity_numbers(intro):
    if not intro:
        return []
    nums = []
    for m in CAPACITY_IN_INTRO_RE.finditer(intro):
        for g in m.groups():
            if g:
                nums.append(int(g.replace(",", "")))
    for m in CAPACITY_CTX.finditer(intro):
        nums.append(int(m.group(1).replace(",", "")))
    return nums


def find_intro_capacity_mismatches(stadium):
    capacity = stadium.get("capacity")
    if not capacity or stadium.get("capacityUnknown"):
        return []
    tol = max(150, int(capacity * 0.008))
    out = []
    for field in ("introEn",):
        intro = stadium.get(field) or ""
        for n in intro_capacity_numbers(intro):
            if abs(n - capacity) > tol:
                out.append(
                    {
                        "id": stadium["id"],
                        "field": field,
                        "introCapacity": n,
                        "capacity": capacity,
                    }
                )
    return out


def trim_sentences(text, max_n=4, min_n=2):
    if not text:
        return ""
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?。！？])\s+", text)
    parts = [p.strip() for p in parts if p.strip() and len(p) > 12]
    if not parts:
        return text[:600]
    chosen = []
    for p in parts:
        if len(chosen) >= max_n:
            break
        if p[-1] in ".!?。！？" or len(chosen) < max_n - 1:
            chosen.append(p)
    while len(chosen) < min_n and len(chosen) < len(parts):
        nxt = parts[len(chosen)]
        if nxt not in chosen:
            chosen.append(nxt)
    return " ".join(chosen[:max_n])


def zh_has_cjk(text, min_chars=8):
    return sum(1 for c in text if "\u4e00" <= c <= "\u9fff") >= min_chars


def opening_years_in_sentence(sentence):
    if not sentence:
        return []
    scrubbed = re.sub(r"20\d{2}[-–]\d{2}\s*季", " ", sentence)
    scrubbed = re.sub(r"20\d{2}[-–]\d{2}\s*season", " ", scrubbed, flags=re.I)
    if re.search(r"(動工|動土|groundbreaking|construction began)", scrubbed, re.I):
        m = re.search(
            r"((?:18|19|20)\d{2})\s*年?\s*(?:啟用|開幕|啟幕|落成|opened|opening|inaugurated)",
            scrubbed,
            re.I,
        )
        if m:
            return [int(m.group(1))]
        m = re.search(
            r"(?:啟用|開幕|啟幕|落成|opened|opening|inaugurated)\s*(?:in\s+)?((?:18|19|20)\d{2})",
            scrubbed,
            re.I,
        )
        return [int(m.group(1))] if m else []
    if not OPENING_CTX.search(scrubbed):
        return []
    years = [int(m) for m in YEAR_RE.findall(scrubbed)]
    reno = re.compile(
        r"((?:18|19|20)\d{2})\s*年[^。；]*?(?:整修|翻新|改建|擴建|升級|修繕|renov|refurb)",
        re.I,
    )
    reno_years = {int(m.group(1)) for m in reno.finditer(scrubbed)}
    return [y for y in years if y not in reno_years]


def scrub_intro_years(intro, opened):
    if not intro or opened is None:
        return intro, False
    parts = re.split(r"(?<=[.!?。！？])\s+", intro.strip())
    kept = []
    changed = False
    for part in parts:
        if not part:
            continue
        years = opening_years_in_sentence(part)
        if years and any(y != opened for y in years):
            changed = True
            continue
        kept.append(part)
    if not kept:
        return intro, False
    return " ".join(kept), changed


def scrub_intro_capacity(intro, capacity):
    if not intro or not capacity:
        return intro, False
    changed = False
    parts = []
    for part in re.split(r"(?<=[.!?。！？，])\s*", intro.strip()):
        if not part:
            continue
        conflict = False
        for n in intro_capacity_numbers(part):
            if abs(n - capacity) > max(150, int(capacity * 0.008)):
                conflict = True
                break
        if conflict:
            changed = True
            continue
        parts.append(part)
    if not parts:
        return intro, False
    return " ".join(parts), changed


def opening_override_ok(text, opened):
    if not text or opened is None:
        return True
    for part in re.split(r"(?<=[.!?。！？])\s+", text.strip()):
        years = opening_years_in_sentence(part)
        if years and any(y != opened for y in years):
            return False
    return True


def find_opening_year_mismatches(stadium):
    opened = stadium.get("opened")
    if opened is None:
        return []
    allowed_years = {opened}
    event_here = stadium.get("eventHereSince")
    if event_here is not None:
        allowed_years.add(event_here)
    out = []
    for field in ("introEn", "introZh"):
        intro = stadium.get(field) or ""
        for part in re.split(r"(?<=[.!?。！？])\s+", intro.strip()):
            years = opening_years_in_sentence(part)
            for y in years:
                if y in allowed_years:
                    continue
                if y != opened:
                    out.append(
                        {
                            "id": stadium["id"],
                            "field": field,
                            "year": y,
                            "opened": opened,
                            "sentence": part[:120],
                        }
                    )
    return out


def sane_wiki_capacity(value):
    return value is not None and 500 <= value <= 90000


def should_apply_opened(current, wiki_opened, source):
    if wiki_opened is None:
        return False
    if current is None:
        return True
    if wiki_opened == current:
        return False
    if current and abs(wiki_opened - current) > 12:
        if source != "P1619":
            return False
    return source in ("P1619", "P571", "P729", "extract")


def should_apply_capacity(current, wiki_cap, source):
    if not sane_wiki_capacity(wiki_cap):
        return False
    if current is None:
        return True
    if wiki_cap == current:
        return False
    if wiki_cap > current * 2.5 or wiki_cap < current * 0.35:
        return False
    if wiki_cap > 90000:
        return False
    return source in ("P1083", "extract")


def intro_from_wiki(info):
    return trim_sentences(scrub_wiki_lead_artifacts(info.get("extract") or ""), 4, 2)


def intro_zh_from_wiki(info):
    raw = info.get("extractZh") or ""
    return trim_sentences(scrub_wiki_lead_artifacts(to_traditional_zh(raw)), 4, 2)


VENUE_NAME_HINTS = (
    "stadium",
    "park",
    "arena",
    "field",
    "ground",
    "stade",
    "estádio",
    "estadio",
    "stadion",
    "coliseum",
    "dome",
    "bowl",
    "kompleks",
    "complex",
    "Centre",
    "Center",
)


def looks_like_venue_display_name(name):
    if not name:
        return False
    low = name.lower()
    return any(h.lower() in low for h in VENUE_NAME_HINTS)


CITY_INVALID_RE = re.compile(
    r"\||=|rowspan|colspan|data-sort-value|style=|scope=|!!|wikitable",
    re.I,
)


def clean_location_cell(raw):
    if not raw:
        return ""
    t = raw.strip()
    t = re.sub(r"^\|+", "", t)
    if "|" in t and re.search(r"rowspan|colspan|data-sort-value|style=", t, re.I):
        t = t.split("|")[-1].strip()
    t = re.sub(r"\{\{[^}]*\}\}", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<ref[^/]*/>", "", t)
    t = re.sub(r"'''+?", "", t)
    t = re.sub(r"\[\[([^|\]]+)(?:\|[^\]]+)?\]\]", r"\1", t)
    t = re.sub(r"\{\{nowrap\|([^}]+)\}\}", r"\1", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    return t.strip()


def city_field_invalid(value):
    if not value or not str(value).strip():
        return True
    v = str(value).strip()
    return bool(CITY_INVALID_RE.search(v))


def load_json(path, default=None):
    p = Path(path)
    if not p.exists():
        return default if default is not None else {}
    return json.loads(p.read_text())

