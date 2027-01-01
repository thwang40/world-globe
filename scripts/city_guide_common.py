#!/usr/bin/env python3
"""Shared validation for city guide JSON builds."""
import re
from pathlib import Path

from sports_wiki_common import zh_contains_simplified

BANNED_ZH = (
    "維基",
    "記載",
    "資料顯示",
    "官方表格",
    "賽事與地圖",
    "本圖以",
)
BANNED_EN = ("according to our data",)


def assert_no_banned_phrases(text: str, label: str, errors: list):
    if not text:
        return
    for phrase in BANNED_ZH:
        if phrase in text:
            errors.append(f"{label}: banned phrase {phrase!r}")
    for phrase in BANNED_EN:
        if phrase.lower() in text.lower():
            errors.append(f"{label}: banned phrase {phrase!r}")


def assert_no_edge_parens(text: str, label: str, errors: list):
    if not text:
        return
    t = text.strip()
    if t.startswith("(") or t.startswith("（") or t.endswith(")") or t.endswith("）"):
        errors.append(f"{label}: leading/trailing parentheses")


def walk_strings(obj, path: str, out: list):
    if isinstance(obj, str):
        out.append((path, obj))
    elif isinstance(obj, dict):
        for key, val in obj.items():
            walk_strings(val, f"{path}.{key}" if path else key, out)
    elif isinstance(obj, list):
        for i, val in enumerate(obj):
            walk_strings(val, f"{path}[{i}]", out)


def validate_guide_payload(payload: dict, root: Path) -> None:
    errors = []
    for path, text in []:
        pass
    strings = []
    walk_strings(payload, "", strings)
    for path, text in strings:
        if path.endswith(".zh") or path.endswith("Zh") or "Zh" in path.split(".")[-1]:
            if zh_contains_simplified(text):
                errors.append(f"{path}: simplified Chinese")
        if path.endswith("nameZh") or path.endswith("nameEn"):
            assert_no_edge_parens(text, path, errors)
        assert_no_banned_phrases(text, path, errors)

    video = payload.get("video")
    if video is not None:
        if not isinstance(video, dict):
            errors.append("video must be an object")
        else:
            for field in ("src", "poster"):
                rel = video.get(field) or ""
                if not rel.startswith("video/cities/"):
                    errors.append(f"video.{field} must be under video/cities/: {rel}")
                elif not (root / "public" / rel).is_file():
                    errors.append(f"missing video file: public/{rel}")
            if not str(video.get("src", "")).endswith(".mp4"):
                errors.append("video.src must be an .mp4")
            for field in ("titleZh", "titleEn", "creditsZh", "creditsEn"):
                if not video.get(field):
                    errors.append(f"video.{field} missing")

    sections = payload.get("sections") or []
    if len(sections) < 6:
        errors.append(f"expected >= 6 sections, got {len(sections)}")

    img_root = root / "public"
    for sec in sections:
        sid = sec.get("id", "?")
        blocks = sec.get("blocks") or []
        imgs = [b for b in blocks if b.get("type") == "image"]
        if not imgs:
            errors.append(f"section {sid}: missing image block")
        sources = sec.get("sources") or []
        if not sources:
            errors.append(f"section {sid}: missing reader sources")
        for src in sources:
            if not src.get("url") or not src.get("checked"):
                errors.append(f"section {sid}: incomplete source entry")

    for pin in payload.get("pins") or []:
        if pin.get("kind") not in ("sight", "food", "hub", None):
            errors.append(f"pin {pin.get('id')}: invalid kind {pin.get('kind')!r}")
        for field in ("nameEn", "nameZh", "summaryEn", "summaryZh", "transitEn", "transitZh"):
            z = pin.get(field) or ""
            if field.endswith("Zh") and z and zh_contains_simplified(z):
                errors.append(f"pin {pin.get('id')}.{field}: simplified")

    for block in []:
        pass
    for sec in sections:
        for block in sec.get("blocks") or []:
            if block.get("type") != "image":
                continue
            rel = block.get("src", "")
            if not rel.startswith("img/cities/"):
                errors.append(f"image src must be under img/cities/: {rel}")
                continue
            if not (img_root / rel).is_file():
                errors.append(f"missing image file: public/{rel}")

    for sec in sections:
        for block in sec.get("blocks") or []:
            for photo in block.get("photos") or []:
                rel = photo.get("src", "")
                if not rel.startswith("img/cities/"):
                    errors.append(f"card photo src must be under img/cities/: {rel}")
                    continue
                if not (img_root / rel).is_file():
                    errors.append(f"missing card photo: public/{rel}")
                if not photo.get("sourceUrl"):
                    errors.append(f"card photo missing sourceUrl: {rel}")

    if errors:
        raise SystemExit("city guide validation:\n" + "\n".join(errors[:40]))