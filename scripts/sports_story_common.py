#!/usr/bin/env python3
"""Validation for venue detail sections (offline, committed JSON)."""
import json
import re
from collections import Counter
from difflib import SequenceMatcher

from sports_wiki_common import (
    find_intro_capacity_mismatches,
    polish_football_intro_zh,
    zh_contains_simplified,
)

OPENED_YEAR_EXPLICIT = re.compile(
    r"(?:opened|opening|built|constructed|inaugurated|completed|啟用|開幕|落成|建成)"
    r"(?:\s+(?:in|on|as))?\s*((?:18|19|20)\d{2})|"
    r"((?:18|19|20)\d{2})\s*年\s*(?:啟用|開幕|落成|建成)",
    re.I,
)


def explicit_opening_years(sentence):
    years = []
    for m in OPENED_YEAR_EXPLICIT.finditer(sentence or ""):
        y = m.group(1) or m.group(2)
        if y:
            years.append(int(y))
    return years

STORY_SECTION_IDS = ("history", "architecture", "moments", "homeTeam", "visiting")
# Flat public JSON keys (NFL/NHL/baseball): historyEn/historyZh … visitEn/visitZh
FLAT_TO_LEGACY = (
    ("history", "history"),
    ("architecture", "architecture"),
    ("moments", "moments"),
    ("team", "homeTeam"),
    ("visit", "visiting"),
)


def flatten_story_sections(nested_detail):
    """Convert authored {sections:{homeTeam:{en,zh}}} to flat detail for public JSON."""
    sections = nested_detail.get("sections") or {}
    flat = {"sources": list(nested_detail.get("sources") or [])}
    for src_key, dst_key in (
        ("history", "history"),
        ("architecture", "architecture"),
        ("moments", "moments"),
        ("homeTeam", "team"),
        ("visiting", "visit"),
    ):
        block = sections.get(src_key) or {}
        flat[f"{dst_key}En"] = (block.get("en") or "").strip()
        flat[f"{dst_key}Zh"] = (block.get("zh") or "").strip()
    return flat


def normalized_story_sections(detail):
    """Support flat stadium.detail in JSON or nested sections (authoring)."""
    if not detail:
        return {}
    sections = detail.get("sections")
    if isinstance(sections, dict) and sections:
        return sections
    out = {}
    for flat_key, leg_key in FLAT_TO_LEGACY:
        en = (detail.get(f"{flat_key}En") or "").strip()
        zh = (detail.get(f"{flat_key}Zh") or "").strip()
        if en or zh:
            out[leg_key] = {"en": en, "zh": zh}
    return out

STORY_ZH_MIN_CHARS = 200
STORY_ZH_ICONIC_MIN_CHARS = 280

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
    "nba-msg",
    "nba-chase",
    "tpbl-xinzhuang",
    "tpbl-heping-tpbl",
    "tpbl-taichung",
    "el-sef",
}

WIKI_ARTIFACT_RE = re.compile(
    r"(參考文獻|外部連結|頁面存檔|互聯網檔案館|互联网档案馆|"
    r"References|External links|Wayback Machine|"
    r"\[\d{1,2}\]|图片|圖片\s*參考|info,\s*pictures|"
    r"Fenway Park info|\. \d+\s*(公尺|m|米|ft))",
    re.I,
)

BANNED_ZH_PHRASES = re.compile(
    r"(互聯網|互联网|讯息|信息|解决方案|部分用户|\d+\s*米(?!表)|米\s*高)",
)

# Wrong CJK for Pauian / PLG Pilots (U+748F 璏); correct sponsor glyph is U+749E 璞.
BANNED_ZH_WRONG_PUIAN = re.compile(r"\u748f")

# Football card titles: 亀 (U+4E80) often appears as a bad substitute for 亞 in venue names.
FOOTBALL_NAMEZH_WRONG_KAME = re.compile(r"\u4e80")
FOOTBALL_NAMEZH_PARENS = re.compile(r"[（(]")
FOOTBALL_NAMEZH_CJK = re.compile(r"[\u4e00-\u9fff]")

BANNED_META_PHRASES = re.compile(
    r"(本專案|本資料|本資料登錄|依本專案|this project|this dataset|"
    r"in this project|in this dataset|this catalog|listed capacity is [\d,]+ for this dataset|"
    r"listed seating capacity is|sports globe catalog|see .+ on wikipedia for location|"
    r"請以聯盟與球隊官網為準|出發前請查球隊)",
    re.I,
)

# Detail prose must state facts; sources live in ``sources``, not narrative meta.
BANNED_ZH_DETAIL_SOURCE_META = re.compile(
    r"(維基|記載|官方表格|路線頁|資料顯示|資訊欄記載|測試賽場地列表)",
)

BANNED_EN_DETAIL_SOURCE_META = re.compile(
    r"(Wikipedia|Wikimedia|"
    r"according to|"
    r"lists a capacity|"
    r"per the official|"
    r"official (?:route )?page lists|"
    r"official table|"
    r"Test[- ]ground list records|"
    r"the (?:data|dataset) shows)",
    re.I,
)

BANNED_ZH_CARD_DATE_FILLER = re.compile(
    r"(終點日是\d|2027年第\d+站排在|第\d+站排在\d+月|"
    r"賽段終點日為\d+月\d+日)",
)

BANNED_ZH_BOILERPLATE = re.compile(
    r"(常用比賽場地|公開資料登錄足球容量|"
    r"媒體席與看台配置依聯賽安全規範|"
    r"重要賽事檔次以賽程表與新聞報導為準|"
    r"主場賽事資訊以俱樂部公告為準|"
    r"建議查詢當地大眾運輸或地圖路線，賽日提早出發較為保險|"
    r"依.{0,12}聯賽賽程舉行聯賽或盃賽主場比賽|"
    r"建成年份可追溯到.{0,6}年前後，其後逐年因應聯賽與安全規範調整看台與媒體席|"
    r"足球賽事登錄容量約.+席，數字會因座椅用途與賽事等級略為變動|"
    r"主場賽事緊密跟隨.{0,24}官方賽程公布|"
    r"皆載於公開賽事檔案|"
    r"比賽日宜提早出發)",
)

FOOTBALL_OPTIONAL_SECTIONS = frozenset({"architecture", "moments", "homeTeam", "visiting"})


def stadium_detail(stadium):
    return stadium.get("detail") or {}


def detail_section_text(stadium, field_suffix):
    sections = normalized_story_sections(stadium_detail(stadium))
    chunks = []
    for sid in STORY_SECTION_IDS:
        block = sections.get(sid) or {}
        t = block.get(field_suffix) or ""
        if t:
            chunks.append(t.strip())
    return "\n".join(chunks)


def pseudo_stadium_for_intro_checks(stadium):
    en = detail_section_text(stadium, "en")
    zh = detail_section_text(stadium, "zh")
    return {
        "id": stadium.get("id"),
        "opened": stadium.get("opened"),
        "openedUnknown": stadium.get("openedUnknown"),
        "capacity": stadium.get("capacity"),
        "capacityUnknown": stadium.get("capacityUnknown"),
        "introEn": en,
        "introZh": zh,
    }


def assert_detail_shape(stadiums, *, sport_label="stadium"):
    errors = []
    for rec in stadiums:
        sid = rec["id"]
        detail = rec.get("detail")
        if not detail:
            errors.append({"id": sid, "issue": "missing detail"})
            continue
        sources = detail.get("sources")
        if not sources or not isinstance(sources, list) or not all(sources):
            errors.append({"id": sid, "issue": "missing sources list"})
        sections = normalized_story_sections(detail)
        if not sections:
            errors.append({"id": sid, "issue": "missing sections"})
            continue
        for key in STORY_SECTION_IDS:
            block = sections.get(key)
            if not block:
                errors.append({"id": sid, "issue": f"missing section {key}"})
                continue
            for lang in ("en", "zh"):
                t = block.get(lang)
                if t is None or not str(t).strip():
                    errors.append({"id": sid, "issue": f"empty {key}.{lang}"})
    if errors:
        raise SystemExit(
            f"{sport_label} detail shape errors:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def _stadiums_with_detail(stadiums, only_with_detail):
    if not only_with_detail:
        return stadiums
    return [rec for rec in stadiums if stadium_detail(rec)]


def assert_detail_zh_traditional(stadiums):
    errors = []
    for rec in stadiums:
        detail = stadium_detail(rec)
        sections = normalized_story_sections(detail)
        for key in STORY_SECTION_IDS:
            z = (sections.get(key) or {}).get("zh") or ""
            if not z:
                continue
            z = polish_football_intro_zh(z)
            if zh_contains_simplified(z):
                errors.append({"id": rec["id"], "section": key, "issue": "simplified"})
            if BANNED_ZH_PHRASES.search(z):
                errors.append(
                    {"id": rec["id"], "section": key, "sample": z[:80], "issue": "non-TW wording"}
                )
            if BANNED_ZH_WRONG_PUIAN.search(z):
                errors.append(
                    {"id": rec["id"], "section": key, "sample": z[:80], "issue": "wrong Pauian char U+748F"}
                )
        for key in STORY_SECTION_IDS:
            for lang in ("en", "zh"):
                t = (sections.get(key) or {}).get(lang) or ""
                if BANNED_META_PHRASES.search(t):
                    errors.append({"id": rec["id"], "section": key, "lang": lang, "issue": "meta phrase"})
    if errors:
        raise SystemExit(
            "detail 繁中 validation failed:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def assert_detail_zh_length(
    stadiums,
    *,
    zh_min_chars=STORY_ZH_MIN_CHARS,
    iconic_min_chars=STORY_ZH_ICONIC_MIN_CHARS,
    extra_iconic_ids=None,
    min_chars_for_id=None,
):
    errors = []
    iconic_set = ICONIC | set(extra_iconic_ids or [])
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        zh_all = detail_section_text(rec, "zh")
        n = len(re.sub(r"\s", "", zh_all))
        if min_chars_for_id:
            needed = min_chars_for_id(rec["id"])
        elif rec["id"] in iconic_set:
            needed = iconic_min_chars
        else:
            needed = zh_min_chars
        if n < needed:
            label = "iconic too brief" if needed >= iconic_min_chars else "too brief"
            errors.append({"id": rec["id"], "chars": n, "issue": label})
    if errors:
        raise SystemExit(
            "detail Chinese length check failed:\n"
            + json.dumps(errors[:30], ensure_ascii=False, indent=2)
        )


def assert_detail_opened_years(stadiums):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        opened = rec.get("opened")
        if opened is None or rec.get("openedUnknown"):
            continue
        detail = stadium_detail(rec)
        sections = normalized_story_sections(detail)
        for key in STORY_SECTION_IDS:
            for lang in ("en", "zh"):
                t = (sections.get(key) or {}).get(lang) or ""
                for part in re.split(r"(?<=[.!?。！？])\s+", t.strip()):
                    for y in explicit_opening_years(part):
                        if y == opened:
                            continue
                        if abs(y - opened) <= 1:
                            continue
                        if re.search(
                            r"replac|取代|former|predecessor|前身|原球場|舊球場|舊洋基|被取代|取代了|"
                            r"首座|原址|原為|僅次於|第二悠久|甲子園球場|車站|新站|駅|station|"
                            r"rebuil|renovat|overhaul|remodel|擴建|翻新|重建|改修|現址",
                            part,
                            re.I,
                        ):
                            continue
                        errors.append(
                            {
                                "id": rec["id"],
                                "section": key,
                                "lang": lang,
                                "year": y,
                                "opened": opened,
                                "sentence": part[:100],
                            }
                        )
    if errors:
        raise SystemExit(
            "detail opening-year mismatches vs stadium.opened:\n"
            + json.dumps(errors[:30], ensure_ascii=False, indent=2)
        )


def assert_detail_capacity(stadiums):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        errors.extend(find_intro_capacity_mismatches(pseudo_stadium_for_intro_checks(rec)))
    if errors:
        raise SystemExit(
            "detail capacity mismatches:\n" + json.dumps(errors[:25], ensure_ascii=False, indent=2)
        )


def assert_no_wiki_artifacts(stadiums):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        detail = stadium_detail(rec)
        sections = normalized_story_sections(detail)
        for key in STORY_SECTION_IDS:
            for lang in ("en", "zh"):
                t = (sections.get(key) or {}).get(lang) or ""
                if WIKI_ARTIFACT_RE.search(t):
                    errors.append({"id": rec["id"], "section": key, "lang": lang})
    if errors:
        raise SystemExit(
            "wiki artifacts in detail text:\n" + json.dumps(errors[:30], ensure_ascii=False, indent=2)
        )


def assert_section_distinct_within_venue(stadiums, threshold=0.6):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        detail = stadium_detail(rec)
        sections = normalized_story_sections(detail)
        for lang in ("en", "zh"):
            texts = {
                k: ((sections.get(k) or {}).get(lang) or "").strip()
                for k in STORY_SECTION_IDS
            }
            keys = [k for k, v in texts.items() if v]
            for i, a in enumerate(keys):
                for b in keys[i + 1 :]:
                    ratio = SequenceMatcher(None, texts[a], texts[b]).ratio()
                    if texts[a] == texts[b] or ratio >= threshold:
                        errors.append(
                            {
                                "id": rec["id"],
                                "lang": lang,
                                "a": a,
                                "b": b,
                                "ratio": round(ratio, 2),
                            }
                        )
    if errors:
        raise SystemExit(
            "detail sections too similar within venue:\n"
            + json.dumps(errors[:30], ensure_ascii=False, indent=2)
        )


def _normalize_sentence(s):
    return re.sub(r"\s+", " ", s.strip())


def _normalize_sentence_fingerprint(s, *, name_variants=None):
    """Collapse digits and venue tokens so templated prose fails duplicate checks."""
    norm = _normalize_sentence(s)
    norm = re.sub(r"\d[\d,.]*\d|\d+", "N", norm)
    for name in name_variants or ():
        n = (name or "").strip()
        if len(n) < 2:
            continue
        norm = norm.replace(n, "VENUE")
    norm = re.sub(r"VENUE[。.、，\s]*", "VENUE ", norm)
    norm = re.sub(r"\s+", " ", norm).strip()
    return norm


def stadium_name_zh_variants(rec):
    """Display name plus optional aliases; story 繁中 must mention at least one."""
    nz = (rec.get("nameZh") or "").strip()
    aliases = rec.get("nameZhAliases") or []
    if isinstance(aliases, str):
        aliases = [aliases]
    names = []
    if nz:
        names.append(nz)
    for a in aliases:
        a = (a or "").strip()
        if a and a not in names:
            names.append(a)
    return names


_AMERICAS_LEAGUES = frozenset({"MLS", "Liga MX", "Liga Profesional", "Série A"})


def assert_football_stadium_name_zh_catalog(stadiums):
    """Football card titles: no parentheses or U+4E80 typos globally; Latin-only banned when detail exists or Americas."""
    errors = []
    for rec in stadiums:
        sid = rec.get("id") or ""
        if not sid.startswith("std-"):
            continue
        nz = (rec.get("nameZh") or "").strip()
        if not nz:
            errors.append({"id": sid, "issue": "missing nameZh"})
            continue
        strict_latin = bool(stadium_detail(rec)) or rec.get("league") in _AMERICAS_LEAGUES
        if strict_latin and not FOOTBALL_NAMEZH_CJK.search(nz):
            errors.append({"id": sid, "issue": "latin-only nameZh", "nameZh": nz})
        if FOOTBALL_NAMEZH_PARENS.search(nz):
            errors.append({"id": sid, "issue": "parentheses in nameZh", "nameZh": nz})
        if FOOTBALL_NAMEZH_WRONG_KAME.search(nz):
            errors.append({"id": sid, "issue": "U+4E80 typo in nameZh", "nameZh": nz})
        for a in rec.get("nameZhAliases") or []:
            a = (a or "").strip()
            if FOOTBALL_NAMEZH_WRONG_KAME.search(a):
                errors.append({"id": sid, "issue": "U+4E80 typo in alias", "alias": a})
    if errors:
        raise SystemExit(
            "football stadium nameZh catalog errors:\n"
            + json.dumps(errors[:50], ensure_ascii=False, indent=2)
        )


def assert_detail_uses_stadium_name_zh(stadiums):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        names = stadium_name_zh_variants(rec)
        if not names:
            continue
        zh = detail_section_text(rec, "zh")
        if not any(n in zh for n in names):
            errors.append(
                {
                    "id": rec["id"],
                    "nameZh": rec.get("nameZh"),
                    "nameZhAliases": rec.get("nameZhAliases"),
                }
            )
    if errors:
        raise SystemExit(
            "detail 繁中 must include stadium nameZh or a listed nameZhAliases:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def assert_no_repeated_detail_sentences(stadiums, min_len=30, min_venues=3):
    counter = Counter()
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        seen = set()
        for lang in ("en", "zh"):
            text = detail_section_text(rec, lang)
            for part in re.split(r"(?<=[.!?。！？])\s+", text.strip()):
                norm = _normalize_sentence(part)
                if len(norm) < min_len:
                    continue
                if norm in seen:
                    continue
                seen.add(norm)
                counter[norm] += 1
    dupes = [(s, c) for s, c in counter.items() if c >= min_venues]
    if dupes:
        dupes.sort(key=lambda x: -x[1])
        raise SystemExit(
            f"repeated detail sentences ({min_venues}+ venues):\n"
            + json.dumps(
                [{"count": c, "sentence": s[:120]} for s, c in dupes[:15]],
                ensure_ascii=False,
                indent=2,
            )
        )


def assert_no_repeated_detail_zh_field_sentences(stadiums, min_len=24, min_venues=4):
    """Fail when the same sentence appears in one detail section's zh across too many venues."""
    counter = Counter()
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        names = stadium_name_zh_variants(rec)
        en_name = (rec.get("name") or "").strip()
        if en_name and len(en_name) > 3:
            names = list(names) + [en_name]
        sections = normalized_story_sections(stadium_detail(rec))
        for key in STORY_SECTION_IDS:
            zh = (sections.get(key) or {}).get("zh") or ""
            if not zh.strip():
                continue
            for part in re.split(r"(?<=[.!?。！？])\s+", zh.strip()):
                norm = _normalize_sentence(part)
                if len(norm) < min_len:
                    continue
                fp = _normalize_sentence_fingerprint(norm, name_variants=names)
                if len(fp) < min_len - 8:
                    continue
                counter[(key, fp)] += 1
    dupes = [(k, s, c) for (k, s), c in counter.items() if c >= min_venues]
    if dupes:
        dupes.sort(key=lambda x: -x[2])
        raise SystemExit(
            f"repeated detail section 繁中 sentences ({min_venues}+ venues):\n"
            + json.dumps(
                [
                    {"section": k, "count": c, "sentence": s[:120]}
                    for k, s, c in dupes[:20]
                ],
                ensure_ascii=False,
                indent=2,
            )
        )


def assert_no_zh_boilerplate(stadiums):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        sections = normalized_story_sections(stadium_detail(rec))
        for key in STORY_SECTION_IDS:
            zh = (sections.get(key) or {}).get("zh") or ""
            if BANNED_ZH_BOILERPLATE.search(zh):
                errors.append({"id": rec["id"], "section": key})
    if errors:
        raise SystemExit(
            "conservative-template 繁中 boilerplate:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def _detail_zh_field_text(detail):
    for flat_key, _leg in FLAT_TO_LEGACY:
        zh = (detail.get(f"{flat_key}Zh") or "").strip()
        if zh:
            yield flat_key, zh
    sections = normalized_story_sections(detail)
    for key in STORY_SECTION_IDS:
        zh = (sections.get(key) or {}).get("zh") or ""
        if zh.strip():
            yield key, zh


def _detail_en_field_text(detail):
    for flat_key, _leg in FLAT_TO_LEGACY:
        en = (detail.get(f"{flat_key}En") or "").strip()
        if en:
            yield flat_key, en
    sections = normalized_story_sections(detail)
    for key in STORY_SECTION_IDS:
        en = (sections.get(key) or {}).get("en") or ""
        if en.strip():
            yield key, en


def assert_no_detail_source_meta(stadiums):
    errors = []
    for rec in stadiums:
        detail = stadium_detail(rec)
        if not detail:
            continue
        sid = rec.get("id")
        for field, zh in _detail_zh_field_text(detail):
            if BANNED_ZH_DETAIL_SOURCE_META.search(zh):
                errors.append({"id": sid, "field": f"{field}Zh", "issue": "source-meta-zh"})
            if BANNED_ZH_CARD_DATE_FILLER.search(zh):
                errors.append({"id": sid, "field": f"{field}Zh", "issue": "card-date-filler-zh"})
        for field, en in _detail_en_field_text(detail):
            if BANNED_EN_DETAIL_SOURCE_META.search(en):
                errors.append({"id": sid, "field": f"{field}En", "issue": "source-meta-en"})
    if errors:
        raise SystemExit(
            "detail prose must not cite sources or duplicate card dates:\n"
            + json.dumps(errors[:50], ensure_ascii=False, indent=2)
        )


def assert_football_detail_shape(stadiums, *, sport_label="football"):
    errors = []
    for rec in stadiums:
        if not stadium_detail(rec):
            continue
        sid = rec["id"]
        detail = stadium_detail(rec)
        sources = detail.get("sources")
        if not sources or not isinstance(sources, list) or not all(sources):
            errors.append({"id": sid, "issue": "missing sources list"})
        sections = normalized_story_sections(detail)
        hist = sections.get("history") or {}
        if not (hist.get("en") or "").strip() or not (hist.get("zh") or "").strip():
            errors.append({"id": sid, "issue": "history must have en and zh"})
        for key in STORY_SECTION_IDS:
            if key == "history":
                continue
            block = sections.get(key) or {}
            en = (block.get("en") or "").strip()
            zh = (block.get("zh") or "").strip()
            if key in FOOTBALL_OPTIONAL_SECTIONS:
                if (en and not zh) or (zh and not en):
                    errors.append({"id": sid, "issue": f"{key} en/zh mismatch"})
                continue
            if not en or not zh:
                errors.append({"id": sid, "issue": f"empty {key}"})
    if errors:
        raise SystemExit(
            f"{sport_label} detail shape errors:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def validate_stadium_stories(
    stadiums,
    *,
    sport_label="stadium",
    zh_min_chars=STORY_ZH_MIN_CHARS,
    iconic_min_chars=STORY_ZH_ICONIC_MIN_CHARS,
    section_similarity_threshold=0.6,
    repeated_sentence_min_venues=3,
    extra_iconic_ids=None,
    min_chars_for_id=None,
    only_with_detail=False,
    football_loose_shape=False,
    check_zh_boilerplate=False,
    check_zh_field_duplicates=False,
    check_detail_source_meta=False,
):
    targets = _stadiums_with_detail(stadiums, only_with_detail) if only_with_detail else stadiums
    if football_loose_shape:
        assert_football_detail_shape(targets, sport_label=sport_label)
    elif only_with_detail:
        assert_detail_shape(targets, sport_label=sport_label)
    else:
        assert_detail_shape(stadiums, sport_label=sport_label)
    assert_no_wiki_artifacts(targets)
    assert_detail_zh_traditional(targets)
    assert_detail_zh_length(
        targets,
        zh_min_chars=zh_min_chars,
        iconic_min_chars=iconic_min_chars,
        extra_iconic_ids=extra_iconic_ids,
        min_chars_for_id=min_chars_for_id,
    )
    assert_section_distinct_within_venue(targets, threshold=section_similarity_threshold)
    assert_detail_opened_years(targets)
    assert_detail_capacity(targets)
    assert_detail_uses_stadium_name_zh(targets)
    assert_no_repeated_detail_sentences(targets, min_venues=repeated_sentence_min_venues)
    if check_zh_field_duplicates:
        assert_no_repeated_detail_zh_field_sentences(
            targets, min_venues=repeated_sentence_min_venues
        )
    if check_zh_boilerplate:
        assert_no_zh_boilerplate(targets)
    if check_detail_source_meta:
        assert_no_detail_source_meta(targets)


# Back-compat alias
validate_stadium_details = validate_stadium_stories