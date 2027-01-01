#!/usr/bin/env python3
"""Shared validation for offline sports JSON builds."""
import re

from sports_wiki_common import (
    BAD_ZH_CLUB_FRAGMENT_RE,
    find_opening_year_mismatches,
    zh_club_name_artifact,
    zh_contains_simplified,
)


def assert_no_trailing_paren_name(stadiums):
    errors = []
    for rec in stadiums:
        name = rec.get("name") or ""
        if name.rstrip().endswith(")"):
            errors.append({"id": rec["id"], "name": name})
    if errors:
        raise SystemExit(
            "stadium names must not have Wikipedia disambiguation parentheses:\n"
            + str(errors[:20])
        )


def assert_sport_zh_tw(teams, stadiums, *, require_intro=True):
    errors = []
    for team in teams:
        for field in ("nameZh",):
            z = team.get(field) or ""
            if not z:
                errors.append({"team": team["id"], "field": field, "issue": "missing"})
                continue
            if zh_contains_simplified(z):
                errors.append({"team": team["id"], "field": field, "issue": "simplified"})
            art = zh_club_name_artifact(z)
            if art:
                errors.append({"team": team["id"], "field": field, "issue": art})
    for stadium in stadiums:
        for field in ("nameZh", "introZh"):
            z = stadium.get(field) or ""
            if not z and require_intro:
                if field == "nameZh" or (field == "introZh" and require_intro):
                    errors.append({"stadium": stadium["id"], "field": field, "issue": "missing"})
                continue
            if not z:
                continue
            if zh_contains_simplified(z):
                errors.append({"stadium": stadium["id"], "field": field, "issue": "simplified"})
        z = stadium.get("nameZh") or ""
        art = zh_club_name_artifact(z)
        if art:
            errors.append({"stadium": stadium["id"], "field": "nameZh", "issue": art})
    if errors:
        raise SystemExit(
            "Traditional Chinese fields failed validation:\n" + str(errors[:40])
        )


def assert_intro_opened_match(stadiums):
    errors = []
    for stadium in stadiums:
        if stadium.get("openedUnknown"):
            continue
        errors.extend(find_opening_year_mismatches(stadium))
    if errors:
        raise SystemExit("intro opening year mismatches:\n" + str(errors[:30]))


def assert_required_fields(teams, stadiums, team_fields, stadium_fields):
    errors = []
    for team in teams:
        for key in team_fields:
            if team.get(key) is None or team.get(key) == "":
                errors.append({"team": team["id"], "missing": key})
    for stadium in stadiums:
        for key in stadium_fields:
            if stadium.get(key) is None or stadium.get(key) == "":
                if key == "capacity" and stadium.get("capacityUnknown"):
                    continue
                errors.append({"stadium": stadium["id"], "missing": key})
    if errors:
        raise SystemExit("missing required fields:\n" + str(errors[:40]))


def assert_name_no_paren(text, item_id, kind="stadium"):
    if not text:
        return
    if text.rstrip().endswith(")") or "(" in text:
        if BAD_ZH_CLUB_FRAGMENT_RE.search(text) or re.search(r"\([^)]+\)$", text):
            raise SystemExit(f"{kind} {item_id} name has parenthetical suffix: {text}")