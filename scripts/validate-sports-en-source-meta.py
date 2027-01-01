#!/usr/bin/env python3
"""Fail CI when sports English prose cites sources instead of stating facts."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from sports_story_common import BANNED_EN_DETAIL_SOURCE_META  # noqa: E402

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

SKIP_KEYS = {
    "sourceUrl",
    "wiki",
    "wikiZh",
    "wikiHost",
    "sources",
    "lapRecordSource",
    "courseRecordMenSource",
    "courseRecordWomenSource",
}


def walk(obj, path, hits, sport):
    if isinstance(obj, dict):
        for key, value in obj.items():
            # Required attribution must retain the photographer's credited name.
            if key == "author" and len(path) >= 1 and path[-1] == "photo":
                continue
            walk(value, path + [str(key)], hits, sport)
        return
    if isinstance(obj, list):
        for index, value in enumerate(obj):
            walk(value, path + [str(index)], hits, sport)
        return
    if not isinstance(obj, str):
        return
    key = path[-1] if path else ""
    if key in SKIP_KEYS or key.endswith("Zh") or obj.startswith("http"):
        return
    match = BANNED_EN_DETAIL_SOURCE_META.search(obj)
    if match:
        hits.append(
            {
                "sport": sport,
                "path": ".".join(path),
                "phrase": match.group(0),
                "sample": obj[:160],
            }
        )


def main():
    hits = []
    for sport in SPORTS:
        path = ROOT / "public" / "data" / f"{sport}.json"
        if not path.is_file():
            raise SystemExit(f"missing {path}")
        payload = json.loads(path.read_text(encoding="utf-8"))
        walk(payload, [], hits, sport)
    if hits:
        raise SystemExit(
            "English sports prose must state facts without source-meta wording:\n"
            + json.dumps(hits[:40], ensure_ascii=False, indent=2)
        )
    print("sports EN source-meta ok", "sports", len(SPORTS))


if __name__ == "__main__":
    main()
