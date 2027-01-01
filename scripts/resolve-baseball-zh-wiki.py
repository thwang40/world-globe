#!/usr/bin/env python3
"""Resolve zh.wikipedia titles for baseball venues; write baseball-wiki-zh-titles.json."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public" / "data" / "baseball.json"
OUT = ROOT / "scripts" / "baseball-wiki-zh-titles.json"

MANUAL = {
    "Taipei Dome": "台北大巨蛋",
    "Taichung Intercontinental Baseball Stadium": "臺中洲際棒球場",
    "Tianmu Baseball Stadium": "天母棒球場",
    "Xinzhuang Baseball Stadium": "新莊棒球場",
    "Taoyuan International Baseball Stadium": "桃園國際棒球場",
    "Taitung Baseball Stadium": "臺東棒球村",
    "Asia-Pacific International Baseball Training Center": "亞太國際棒球訓練中心",
    "Fenway Park": "芬威球場",
    "Wrigley Field": "瑞格利場",
    "Dodger Stadium": "道奇體育場",
    "Yankee Stadium": "洋基體育場",
    "Oracle Park": "甲骨文球場",
    "Rogers Centre": "羅傑斯中心",
    "Tokyo Dome": "東京巨蛋",
    "Hanshin Koshien Stadium": "阪神甲子園球場",
    "Jamsil Baseball Stadium": "蠶室棒球場",
}


def api(params):
    q = urllib.parse.urlencode(params)
    url = f"https://en.wikipedia.org/w/api.php?{q}"
    req = urllib.request.Request(url, headers={"User-Agent": "world-globe-story-bot/1.0"})
    delay = 1.0
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except Exception:
            time.sleep(delay)
            delay *= 2
    return {}


def zh_link(title):
    payload = api(
        {
            "action": "query",
            "format": "json",
            "titles": title,
            "prop": "langlinks",
            "lllang": "zh",
            "redirects": "1",
        }
    )
    pages = payload.get("query", {}).get("pages", {})
    page = next(iter(pages.values()), {})
    for link in page.get("langlinks") or []:
        if link.get("lang") == "zh":
            return link.get("*")
    return None


def main():
    blob = json.loads(DATA.read_text(encoding="utf-8"))
    titles = {}
    for stadium in blob["stadiums"]:
        wiki = stadium["wiki"]
        titles[stadium["id"]] = MANUAL.get(wiki) or MANUAL.get(stadium["name"]) or zh_link(wiki)
        time.sleep(0.25)
        print(stadium["id"], "->", titles[stadium["id"]])
    OUT.write_text(json.dumps(titles, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()