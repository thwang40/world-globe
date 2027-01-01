#!/usr/bin/env python3
"""Fetch Wikipedia coordinates, images, and short extracts for football stadiums."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "scripts/football-catalog.json").read_text())
ALIASES = json.loads((ROOT / "scripts/football-wiki-aliases.json").read_text())
WIKI_BY_ID = json.loads(
    (ROOT / "scripts/football-stadium-wiki-by-id.json").read_text(encoding="utf-8")
)
OUT = Path("/tmp/football-wiki.json")
UA = "WorldGlobeLearn/1.0 (educational football stadium dataset)"


def wiki(host, params):
    params = {**params, "format": "json"}
    url = f"https://{host}/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except Exception:
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"wiki failed {host}")


def fetch_en_batch(batch):
    data = wiki(
        "en.wikipedia.org",
        {
            "action": "query",
            "redirects": "1",
            "prop": "coordinates|pageimages|extracts|info|langlinks",
            "exintro": "1",
            "explaintext": "1",
            "exsentences": "5",
            "lllang": "zh",
            "piprop": "thumbnail|name",
            "pithumbsize": "640",
            "inprop": "url",
            "titles": "|".join(batch),
        },
    )
    pages = data.get("query", {}).get("pages", {})
    norm = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
    redirs = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
    by_title = {page.get("title"): page for page in pages.values()}
    chunk = {}
    for title in batch:
        resolved = redirs.get(norm.get(title, title), norm.get(title, title))
        page = by_title.get(resolved) or by_title.get(title) or {}
        coord = (page.get("coordinates") or [{}])[0]
        zh_title = None
        for link in page.get("langlinks") or []:
            if link.get("lang") == "zh":
                zh_title = link.get("*")
                break
        chunk[title] = {
            "resolved": page.get("title"),
            "missing": "missing" in page or not page,
            "lat": coord.get("lat"),
            "lng": coord.get("lon"),
            "thumb": (page.get("thumbnail") or {}).get("source"),
            "image": page.get("pageimage"),
            "extract": page.get("extract") or "",
            "url": page.get("fullurl") or "",
            "zhTitle": zh_title,
            "extractZh": "",
        }
        print(title, "->", chunk[title]["resolved"], "zh", zh_title, "coord", chunk[title]["lat"])
    return chunk


def fetch_zh_batch(titles):
    if not titles:
        return {}
    data = wiki(
        "zh.wikipedia.org",
        {
            "action": "query",
            "redirects": "1",
            "prop": "extracts",
            "exintro": "1",
            "explaintext": "1",
            "exsentences": "5",
            "titles": "|".join(titles),
        },
    )
    pages = data.get("query", {}).get("pages", {})
    redirs = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
    by_title = {page.get("title"): page for page in pages.values()}
    out = {}
    for title in titles:
        resolved = redirs.get(title, title)
        page = by_title.get(resolved) or by_title.get(title) or {}
        if "missing" not in page:
            out[title] = page.get("extract") or ""
    return out


def stadium_wiki_title(stadium):
    return WIKI_BY_ID.get(stadium["id"], stadium["wiki"])


def main():
    catalog_titles = sorted({stadium_wiki_title(s) for s in CATALOG.get("stadiums", [])})
    query_titles = sorted({ALIASES.get(t, t) for t in catalog_titles})
    alias_to_results = {}
    for i in range(0, len(query_titles), 10):
        alias_to_results.update(fetch_en_batch(query_titles[i : i + 10]))
        time.sleep(0.8)

    results = {}
    zh_titles = set()
    for cat_title in catalog_titles:
        q = ALIASES.get(cat_title, cat_title)
        info = dict(alias_to_results.get(q, {}))
        info["queryTitle"] = q
        results[cat_title] = info
        if info.get("zhTitle"):
            zh_titles.add(info["zhTitle"])

    extra_zh = {
        "新竹御嵿攻城獅": "新竹御嵿攻城獅",
        "新竹縣體育館": "新竹縣體育館",
        "臺中洲際籃球館": "臺中洲際籃球館",
        "新莊體育館": "新莊體育館",
        "高雄巨蛋": "高雄巨蛋",
    }
    for s in CATALOG.get("stadiums", []):
        nz = s.get("nameZh") or ""
        if any("\u4e00" <= ch <= "\u9fff" for ch in nz) and nz != s.get("name"):
            extra_zh[nz] = nz
    zh_titles.update(extra_zh.values())

    zh_extracts = {}
    zlist = sorted(zh_titles)
    for i in range(0, len(zlist), 12):
        zh_extracts.update(fetch_zh_batch(zlist[i : i + 12]))
        time.sleep(0.8)

    for cat_title, info in results.items():
        st = next(
            (s for s in CATALOG["stadiums"] if stadium_wiki_title(s) == cat_title),
            None,
        )
        zt = info.get("zhTitle")
        if not zt and st and st.get("nameZh") and st["nameZh"] != st.get("name"):
            if any("\u4e00" <= ch <= "\u9fff" for ch in st["nameZh"]):
                zt = st["nameZh"]
        if zt and zt in zh_extracts:
            info["zhTitle"] = zt
            info["extractZh"] = zh_extracts[zt]

    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2))
    missing = [k for k, v in results.items() if v.get("missing") or v.get("lat") is None]
    missing_no_extract = [k for k, v in results.items() if not (v.get("extract") or "").strip()]
    print("missing coords", missing)
    print("missing extract", missing_no_extract)


if __name__ == "__main__":
    main()