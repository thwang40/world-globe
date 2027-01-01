#!/usr/bin/env python3
"""Validate stored venue video metadata. Does not invent or fetch new IDs."""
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
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def main():
    errors = []
    count = 0
    for sport in SPORTS:
        payload = json.loads((DATA / f"{sport}.json").read_text(encoding="utf-8"))
        for stadium in payload.get("stadiums") or []:
            video = stadium.get("video")
            if not video:
                continue
            count += 1
            if not VIDEO_ID.match(video.get("videoId") or ""):
                errors.append({"sport": sport, "id": stadium["id"], "issue": "bad videoId"})
            if not (video.get("title") or "").strip() or not (video.get("channel") or "").strip():
                errors.append({"sport": sport, "id": stadium["id"], "issue": "missing title or channel"})
    if count < 50:
        errors.append({"issue": "expected about 60 verified official videos", "count": count})
    if errors:
        raise SystemExit("venue video validation failed:\n" + json.dumps(errors, ensure_ascii=False, indent=2))
    print("venue videos ok", count)


if __name__ == "__main__":
    main()
