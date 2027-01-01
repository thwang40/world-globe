#!/usr/bin/env python3
"""Fetch Wikipedia EN + ZH leads for baseball venues (run online; commit output)."""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "scripts" / "baseball-story-sources"
DATA = ROOT / "public" / "data" / "baseball.json"

ZH_TITLES_PATH = ROOT / "scripts" / "baseball-wiki-zh-titles.json"


def api(host, params):
    q = urllib.parse.urlencode(params)
    url = f"https://{host}/w/api.php?{q}"
    req = urllib.request.Request(url, headers={"User-Agent": "world-globe-story-bot/1.0"})
    delay = 1.0
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as err:
            if err.code == 429 and attempt < 7:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise


def fetch_page(host, title):
    params = {
        "action": "query",
        "format": "json",
        "redirects": "1",
        "titles": title,
        "prop": "extracts|info",
        "explaintext": "1",
        "exsectionformat": "plain",
    }
    if host.startswith("en."):
        params["exintro"] = "0"
    payload = api(host, params)
    pages = payload.get("query", {}).get("pages", {})
    page = next(iter(pages.values()), {})
    if page.get("missing"):
        return None
    extract = page.get("extract") or ""
    resolved = page.get("title") or title
    pageid = page.get("pageid")
    return {
        "title": resolved,
        "pageid": pageid,
        "extract": extract[:12000],
        "url": f"https://{host}/wiki/{urllib.parse.quote(resolved.replace(' ', '_'))}",
    }


def main():
    if not DATA.exists():
        raise SystemExit(f"missing {DATA}")
    zh_by_id = {}
    if ZH_TITLES_PATH.exists():
        zh_by_id = json.loads(ZH_TITLES_PATH.read_text(encoding="utf-8"))
    blob = json.loads(DATA.read_text(encoding="utf-8"))
    refresh_zh = "--refresh-zh" in sys.argv
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for stadium in blob["stadiums"]:
        sid = stadium["id"]
        wiki_en = stadium["wiki"]
        path = OUT_DIR / f"{sid}.json"
        if path.exists() and "--refresh" not in sys.argv and not refresh_zh:
            print("skip", sid)
            continue
        existing = {}
        if path.exists():
            existing = json.loads(path.read_text(encoding="utf-8"))
        if refresh_zh and existing:
            en = existing.get("en")
            sources = list(existing.get("sources") or [])
        else:
            en = fetch_page("en.wikipedia.org", wiki_en)
            time.sleep(0.35)
            sources = []
            if en:
                sources.append(en["url"])
        zh_title = zh_by_id.get(sid)
        zh = None
        if zh_title:
            zh = fetch_page("zh.wikipedia.org", zh_title)
            time.sleep(0.35)
            if zh and zh["url"] not in sources:
                sources.append(zh["url"])
        if not zh and stadium.get("wikiHost") == "zh.wikipedia.org":
            zh = fetch_page("zh.wikipedia.org", wiki_en)
            time.sleep(0.35)
        if not sources and en:
            sources = [en["url"]]
        out = {
            "stadiumId": sid,
            "name": stadium["name"],
            "nameZh": stadium.get("nameZh"),
            "opened": stadium.get("opened"),
            "capacity": stadium.get("capacity"),
            "wikiEn": wiki_en,
            "sources": sources,
            "en": en,
            "zh": zh,
        }
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("wrote", sid, len(sources), "sources")
    print("done", len(blob["stadiums"]), "venues")


if __name__ == "__main__":
    main()