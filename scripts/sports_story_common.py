#!/usr/bin/env python3
"""Validation for venue full-story sections (offline, committed JSON)."""
import json
import re
from collections import Counter

from sports_wiki_common import (
    YEAR_RE,
    OPENING_CTX,
    find_opening_year_mismatches,
    opening_years_in_sentence,
    polish_football_intro_zh,
    zh_contains_simplified,
)

STORY_SECTION_IDS = ("history", "architecture", "moments", "homeTeam", "visiting")

STORY_ZH_MIN_CHARS = 180
STORY_ZH_SHORT_MIN_CHARS = 60
STORY_ZH_ICONIC_MIN_CHARS = 250


def story_section_text(stadium, field_suffix):
    """Collect en or zh text from fullStory sections (field_suffix 'en' or 'zh')."""
    story = stadium.get("fullStory") or {}
    sections = story.get("sections") or {}
    chunks = []
    for sid in STORY_SECTION_IDS:
        block = sections.get(sid) or {}
        t = block.get(field_suffix) or ""
        if t:
            chunks.append(t)
    return "\n".join(chunks)


def pseudo_stadium_for_intro_checks(stadium):
    """Reuse intro year/capacity validators on full-story body text."""
    en = story_section_text(stadium, "en")
    zh = story_section_text(stadium, "zh")
    return {
        "id": stadium.get("id"),
        "opened": stadium.get("opened"),
        "openedUnknown": stadium.get("openedUnknown"),
        "capacity": stadium.get("capacity"),
        "capacityUnknown": stadium.get("capacityUnknown"),
        "introEn": en,
        "introZh": zh,
    }


def assert_full_story_shape(stadiums, *, sport_label="stadium"):
    errors = []
    for rec in stadiums:
        sid = rec["id"]
        story = rec.get("fullStory")
        if not story:
            errors.append({"id": sid, "issue": "missing fullStory"})
            continue
        sources = story.get("sources")
        if not sources or not isinstance(sources, list):
            errors.append({"id": sid, "issue": "missing sources list"})
        sections = story.get("sections")
        if not isinstance(sections, dict):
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
        if story.get("short") is not True and story.get("short") is not False:
            errors.append({"id": sid, "issue": "short flag must be boolean"})
    if errors:
        raise SystemExit(
            f"{sport_label} fullStory shape errors:\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def assert_story_zh_traditional(stadiums):
    errors = []
    for rec in stadiums:
        story = rec.get("fullStory") or {}
        for key in STORY_SECTION_IDS:
            z = (story.get("sections") or {}).get(key, {}).get("zh") or ""
            if not z:
                continue
            z = polish_football_intro_zh(z)
            if zh_contains_simplified(z):
                errors.append(
                    {
                        "id": rec["id"],
                        "section": key,
                        "sample": z[:100],
                        "issue": "simplified",
                    }
                )
    if errors:
        raise SystemExit(
            "fullStory 繁中 must be Traditional Chinese (Taiwan usage):\n"
            + json.dumps(errors[:40], ensure_ascii=False, indent=2)
        )


def assert_story_zh_length(stadiums):
    errors = []
    iconic = {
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
    for rec in stadiums:
        story = rec.get("fullStory") or {}
        zh_all = story_section_text(rec, "zh")
        n = len(re.sub(r"\s", "", zh_all))
        if story.get("short"):
            if n < STORY_ZH_SHORT_MIN_CHARS:
                errors.append({"id": rec["id"], "chars": n, "issue": "short story too brief"})
        elif rec["id"] in iconic:
            if n < STORY_ZH_ICONIC_MIN_CHARS:
                errors.append({"id": rec["id"], "chars": n, "issue": "iconic venue story too brief"})
        elif n < STORY_ZH_MIN_CHARS:
            errors.append({"id": rec["id"], "chars": n, "issue": "story too brief"})
    if errors:
        raise SystemExit(
            "fullStory Chinese length check failed:\n"
            + json.dumps(errors[:30], ensure_ascii=False, indent=2)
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


def assert_story_opened_years(stadiums):
    errors = []
    for rec in stadiums:
        opened = rec.get("opened")
        if opened is None or rec.get("openedUnknown"):
            continue
        story = rec.get("fullStory") or {}
        for key in STORY_SECTION_IDS:
            for lang in ("en", "zh"):
                t = (story.get("sections") or {}).get(key, {}).get(lang) or ""
                for part in re.split(r"(?<=[.!?。！？])\s+", t.strip()):
                    for y in explicit_opening_years(part):
                        if y == opened:
                            continue
                        if abs(y - opened) <= 1:
                            continue
                        if re.search(
                            r"replac|取代|former|predecessor|前身|原球場|舊球場|舊洋基|被取代|取代了",
                            part,
                            re.I,
                        ):
                            continue
                        if re.search(r"首座|舊的|舊有", part) and y < opened:
                            continue
                        if re.search(r"僅次於|第二悠久|甲子園球場", part) and y < opened:
                            continue
                        if re.search(r"車站|新站|駅|station", part, re.I) and y != opened:
                            continue
                        if re.search(r"原址|原為|formerly|former site|前身為", part, re.I) and y < opened:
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
            "fullStory opening-year mismatches vs stadium.opened:\n"
            + json.dumps(errors[:30], ensure_ascii=False, indent=2)
        )


def assert_story_capacity_consistency(stadiums):
    from sports_wiki_common import find_intro_capacity_mismatches

    errors = []
    for rec in stadiums:
        pseudo = pseudo_stadium_for_intro_checks(rec)
        errors.extend(find_intro_capacity_mismatches(pseudo))
    if errors:
        raise SystemExit(
            "fullStory capacity mentions disagree with stadium.capacity:\n"
            + json.dumps(errors[:25], ensure_ascii=False, indent=2)
        )


def _normalize_sentence(s):
    return re.sub(r"\s+", " ", s.strip())


def assert_no_repeated_story_sentences(stadiums, min_len=30, min_venues=3):
    """Fail if the same sentence (30+ chars) appears in 3+ venues."""
    counter = Counter()
    for rec in stadiums:
        seen_here = set()
        for lang in ("en", "zh"):
            text = story_section_text(rec, lang)
            for part in re.split(r"(?<=[.!?。！？])\s+", text.strip()):
                norm = _normalize_sentence(part)
                if len(norm) < min_len:
                    continue
                if norm in seen_here:
                    continue
                seen_here.add(norm)
                counter[norm] += 1
    dupes = [(s, c) for s, c in counter.items() if c >= min_venues]
    if dupes:
        dupes.sort(key=lambda x: -x[1])
        raise SystemExit(
            "generic repeated fullStory sentences (3+ venues):\n"
            + json.dumps(
                [{"count": c, "sentence": s[:120]} for s, c in dupes[:15]],
                ensure_ascii=False,
                indent=2,
            )
        )


def validate_stadium_stories(stadiums, *, sport_label="stadium"):
    assert_full_story_shape(stadiums, sport_label=sport_label)
    assert_story_zh_traditional(stadiums)
    assert_story_zh_length(stadiums)
    assert_story_opened_years(stadiums)
    assert_story_capacity_consistency(stadiums)
    assert_no_repeated_story_sentences(stadiums)