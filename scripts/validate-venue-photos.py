#!/usr/bin/env python3
"""Validate bundled venue photo metadata. Does not fetch images."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public" / "data"
SPORTS = (
    "baseball",
    "basketball",
    "football",
    "f1",
    "motogp",
    "tabletennis",
    "tennis",
    "nfl",
    "nhl",
    "volleyball",
    "golf",
    "cricket",
    "rugby",
    "combat",
    "cycling",
    "marathon",
    "esports",
    "winter",
    "horseracing",
    "sumo",
    "badminton",
    "hosts",
)
ALLOWED = re.compile(
    r"(cc0|cc[- ]?zero|public domain|\bpd\b|"
    r"cc[- ]by(?:[- ]sa)?(?:[- ]?\d(?:\.\d)?)?)",
    re.I,
)
REJECT = re.compile(r"(fair use|non[- ]free|by-nc|by-nd|nc-|nd-)", re.I)


def license_ok(name: str) -> bool:
    text = (name or "").strip()
    if not text or REJECT.search(text):
        return False
    return bool(ALLOWED.search(text))


def main():
    errors = []
    coverage = []
    for sport in SPORTS:
        payload = json.loads((DATA / f"{sport}.json").read_text(encoding="utf-8"))
        wiki_n = photo_n = 0
        for stadium in payload.get("stadiums") or []:
            wiki = (stadium.get("wiki") or "").strip()
            photo = stadium.get("photo")
            if wiki:
                wiki_n += 1
            if photo and not wiki:
                errors.append({"sport": sport, "id": stadium["id"], "issue": "photo without wiki article"})
            if not photo:
                continue
            photo_n += 1
            for key in ("thumbUrl", "filePage", "author", "license"):
                if not str(photo.get(key) or "").strip():
                    errors.append({"sport": sport, "id": stadium["id"], "issue": f"missing {key}"})
            thumb = photo.get("thumbUrl") or ""
            page = photo.get("filePage") or ""
            if not thumb.startswith("https://upload.wikimedia.org/"):
                errors.append({"sport": sport, "id": stadium["id"], "issue": "thumbUrl not on upload.wikimedia.org"})
            decoded = page.replace("%3A", ":").replace("%3a", ":")
            if "wikipedia.org/wiki/File:" not in decoded and "wikimedia.org/wiki/File:" not in decoded:
                errors.append({"sport": sport, "id": stadium["id"], "issue": "filePage is not a File: page"})
            if not license_ok(photo.get("license") or ""):
                errors.append(
                    {
                        "sport": sport,
                        "id": stadium["id"],
                        "issue": "license not CC BY / CC BY-SA / PD",
                        "license": photo.get("license"),
                    }
                )
        coverage.append(f"{sport}: {photo_n}/{wiki_n} wiki venues")
    if errors:
        raise SystemExit("venue photo validation failed:\n" + json.dumps(errors[:40], ensure_ascii=False, indent=2))
    print("venue photos ok")
    print("\n".join(coverage))


if __name__ == "__main__":
    main()
