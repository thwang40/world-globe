#!/usr/bin/env python3
"""Long-form venue stories for Sports stadium cards (shared schema)."""
import re

from sports_wiki_common import zh_contains_simplified

DETAIL_KEYS = ("history", "architecture", "moments", "team", "visit")
ZH_MIN = 250
ZH_MAX = 450


def detail_field_map(detail):
    """Flatten detail dict to {historyEn, historyZh, ...}."""
    if not detail:
        return {}
    out = {}
    for key in DETAIL_KEYS:
        if f"{key}En" in detail:
            out[f"{key}En"] = detail.get(f"{key}En") or ""
            out[f"{key}Zh"] = detail.get(f"{key}Zh") or ""
        elif key in detail and isinstance(detail[key], dict):
            out[f"{key}En"] = detail[key].get("en") or detail[key].get("En") or ""
            out[f"{key}Zh"] = detail[key].get("zh") or detail[key].get("Zh") or ""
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
    stadium["detail"] = flat


def _zh_len(text):
    return len(re.sub(r"\s+", "", text or ""))


def assert_venue_detail(stadium, *, require_all=True):
    """Validate long-form detail on a stadium record."""
    errors = []
    detail = stadium.get("detail")
    if not detail:
        if require_all:
            errors.append({"stadium": stadium["id"], "issue": "missing detail"})
        return errors
    seen_zh = []
    for key in DETAIL_KEYS:
        en = detail.get(f"{key}En") or ""
        zh = detail.get(f"{key}Zh") or ""
        if require_all and (not en.strip() or not zh.strip()):
            errors.append({"stadium": stadium["id"], "section": key, "issue": "empty"})
            continue
        zlen = _zh_len(zh)
        if require_all and (zlen < ZH_MIN or zlen > ZH_MAX):
            errors.append(
                {
                    "stadium": stadium["id"],
                    "section": key,
                    "issue": f"zh length {zlen} (want {ZH_MIN}-{ZH_MAX})",
                }
            )
        if zh_contains_simplified(zh):
            errors.append({"stadium": stadium["id"], "section": key, "issue": "simplified zh"})
        if zh.strip():
            seen_zh.append(zh.strip())
    sources = detail.get("sources") or []
    if require_all and len(sources) < 1:
        errors.append({"stadium": stadium["id"], "issue": "detail.sources empty"})
    if len(seen_zh) != len(set(seen_zh)):
        errors.append({"stadium": stadium["id"], "issue": "duplicate zh section text"})
    opened = stadium.get("opened")
    if opened and require_all:
        year = str(opened)
        for key in DETAIL_KEYS:
            blob = (detail.get(f"{key}En") or "") + (detail.get(f"{key}Zh") or "")
            if year in blob and key == "history":
                continue
    return errors


def assert_all_venue_details(stadiums, *, require_all=True):
    errors = []
    for stadium in stadiums:
        errors.extend(assert_venue_detail(stadium, require_all=require_all))
    return errors