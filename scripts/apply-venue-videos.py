#!/usr/bin/env python3
"""Attach oEmbed-verified official YouTube videos to famous venue records."""
import json
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public" / "data"
IDS = ROOT / "scripts" / "venue-video-ids.json"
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
UA = "WorldGlobeExplorer/1.0 (educational sports venue atlas; https://github.com/thwang40/world-globe)"


def oembed(video_id: str) -> dict:
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(
        f"https://www.youtube.com/watch?v={video_id}"
    )
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def load_sport(sport: str):
    path = DATA / f"{sport}.json"
    raw = path.read_text(encoding="utf-8")
    pretty = raw.startswith("{\n")
    return path, json.loads(raw), pretty


def dump_sport(path: Path, payload: dict, pretty: bool) -> None:
    if pretty:
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    mapping = json.loads(IDS.read_text(encoding="utf-8"))
    verified = {}
    for stadium_id, video_id in mapping.items():
        meta = oembed(video_id)
        verified[stadium_id] = {
            "videoId": video_id,
            "title": meta.get("title") or "",
            "channel": meta.get("author_name") or "",
        }
        if not verified[stadium_id]["title"] or not verified[stadium_id]["channel"]:
            raise SystemExit(f"oEmbed missing title/channel for {stadium_id} {video_id}")
        print(stadium_id, video_id, verified[stadium_id]["channel"], "|", verified[stadium_id]["title"][:70])

    found = set()
    for sport in SPORTS:
        path, payload, pretty = load_sport(sport)
        changed = False
        for stadium in payload.get("stadiums") or []:
            stadium.pop("video", None)
            video = verified.get(stadium["id"])
            if video:
                stadium["video"] = video
                found.add(stadium["id"])
                changed = True
        if changed:
            dump_sport(path, payload, pretty)
    missing = sorted(set(mapping) - found)
    if missing:
        raise SystemExit(f"stadium ids not found: {missing}")
    print("attached", len(found), "venue videos")


if __name__ == "__main__":
    main()
