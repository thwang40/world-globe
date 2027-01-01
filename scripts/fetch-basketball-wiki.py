#!/usr/bin/env python3
"""Fetch Wikipedia coordinates, images, and short extracts for basketball stadiums."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "scripts/basketball-catalog.json").read_text())
OUT = Path("/tmp/basketball-wiki.json")
UA = "WorldGlobeLearn/1.0 (educational basketball stadium dataset)"


def wiki(params):
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except Exception:
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("wiki failed")


def main():
    results = {}
    titles = sorted({item["wiki"] for item in CATALOG.get("stadiums", [])})
    for i in range(0, len(titles), 15):
        batch = titles[i : i + 15]
        data = wiki(
            {
                "action": "query",
                "format": "json",
                "redirects": "1",
                "prop": "coordinates|pageimages|extracts|info",
                "exintro": "1",
                "explaintext": "1",
                "exsentences": "4",
                "piprop": "thumbnail|name",
                "pithumbsize": "640",
                "inprop": "url",
                "titles": "|".join(batch),
            }
        )
        pages = data.get("query", {}).get("pages", {})
        norm = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
        redirs = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
        by_title = {page.get("title"): page for page in pages.values()}
        for title in batch:
            resolved = redirs.get(norm.get(title, title), norm.get(title, title))
            page = by_title.get(resolved) or by_title.get(title) or {}
            coord = (page.get("coordinates") or [{}])[0]
            results[title] = {
                "resolved": page.get("title"),
                "missing": "missing" in page or not page,
                "lat": coord.get("lat"),
                "lng": coord.get("lon"),
                "thumb": (page.get("thumbnail") or {}).get("source"),
                "image": page.get("pageimage"),
                "extract": page.get("extract") or "",
                "url": page.get("fullurl") or "",
            }
            print(title, "->", results[title]["resolved"], "missing" if results[title]["missing"] else "ok", results[title]["lat"], results[title]["lng"])
        time.sleep(0.4)
    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2))
    missing = [k for k, v in results.items() if v["missing"] or v["lat"] is None]
    print("missing", missing)


if __name__ == "__main__":
    main()
