#!/usr/bin/env python3
"""Fetch opened year and capacity from Wikipedia/Wikidata for football arenas."""
import json
import re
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
OUT = Path("/tmp/football-wiki-facts.json")
UA = "WorldGlobeLearn/1.0 (educational football stadium dataset)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read())
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"fetch failed: {url[:120]}")


def wiki_api(**params):
    params["format"] = "json"
    return fetch("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params))


def wd_api(**params):
    params["format"] = "json"
    return fetch("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(params))


def year_from_time_claim(value):
    t = value.get("time", "")
    m = re.match(r"([+-])(\d{4})", t)
    return int(m.group(2)) if m else None


def capacity_from_claim(value):
    amount = value.get("amount", "")
    if not amount:
        return None
    try:
        return int(float(amount.lstrip("+")))
    except ValueError:
        return None


def parse_extract_fallback(text):
    opened = None
    capacity = None
    if not text:
        return opened, capacity
    m = re.search(
        r"(?:opened|construction began|built)(?:[^.0-9]{0,40})(?:in\s+)?((?:18|19|20)\d{2})",
        text,
        re.I,
    )
    if m:
        opened = int(m.group(1))
    m2 = re.search(r"capacity(?:\s+is|\s+of)?\s+(?:about\s+)?([\d,]+)", text, re.I)
    if m2:
        capacity = int(m2.group(1).replace(",", ""))
    if capacity is None:
        m3 = re.search(r"([\d,]{3,6})[- ]seat", text, re.I)
        if m3:
            capacity = int(m3.group(1).replace(",", ""))
    return opened, capacity


def main():
    wiki_titles = sorted(
        {
            ALIASES.get(WIKI_BY_ID.get(s["id"], s["wiki"]), WIKI_BY_ID.get(s["id"], s["wiki"]))
            for s in CATALOG["stadiums"]
        }
    )
    title_to_qid = {}
    for i in range(0, len(wiki_titles), 20):
        batch = wiki_titles[i : i + 20]
        data = wiki_api(
            action="query",
            redirects=1,
            titles="|".join(batch),
            prop="pageprops|extracts",
            ppprop="wikibase_item",
            exintro=1,
            explaintext=1,
            exsentences=8,
        )
        pages = data.get("query", {}).get("pages", {})
        redirs = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
        by_title = {p.get("title"): p for p in pages.values()}
        for title in batch:
            resolved = redirs.get(title, title)
            page = by_title.get(resolved) or by_title.get(title) or {}
            qid = (page.get("pageprops") or {}).get("wikibase_item")
            extract = page.get("extract") or ""
            title_to_qid[title] = {
                "resolved": page.get("title") or resolved,
                "qid": qid,
                "extract": extract,
            }
        time.sleep(0.5)

    qids = sorted({v["qid"] for v in title_to_qid.values() if v.get("qid")})
    entities = {}
    for i in range(0, len(qids), 40):
        chunk = qids[i : i + 40]
        data = wd_api(action="wbgetentities", ids="|".join(chunk), props="claims")
        entities.update(data.get("entities", {}))
        time.sleep(0.6)

    by_catalog_wiki = {}
    for raw_title, info in title_to_qid.items():
        opened = None
        capacity = None
        opened_source = None
        capacity_source = None
        ent = entities.get(info.get("qid") or "", {})
        claims = ent.get("claims") or {}
        for pid in ("P1619", "P571", "P729"):
            for claim in claims.get(pid, []):
                snak = claim.get("mainsnak", {})
                if snak.get("snaktype") != "value":
                    continue
                val = snak.get("datavalue", {}).get("value")
                if isinstance(val, dict) and "time" in val:
                    opened = year_from_time_claim(val)
                    opened_source = pid
                    break
            if opened:
                break
        for claim in claims.get("P1083", []):
            snak = claim.get("mainsnak", {})
            if snak.get("snaktype") != "value":
                continue
            val = snak.get("datavalue", {}).get("value")
            capacity = capacity_from_claim(val)
            if capacity:
                capacity_source = "P1083"
                break
        eo, ec = parse_extract_fallback(info.get("extract"))
        if opened is None and eo is not None:
            opened = eo
            opened_source = "extract"
        if capacity is None and ec is not None:
            capacity = ec
            capacity_source = "extract"
        by_catalog_wiki[raw_title] = {
            "resolved": info.get("resolved"),
            "qid": info.get("qid"),
            "opened": opened,
            "capacity": capacity,
            "openedSource": opened_source,
            "capacitySource": capacity_source,
        }

    # Map back to catalog wiki keys (pre-alias)
    results = {}
    for stadium in CATALOG["stadiums"]:
        wiki = stadium["wiki"]
        query = ALIASES.get(wiki, wiki)
        results[wiki] = dict(by_catalog_wiki.get(query, {}))
        results[wiki]["queryTitle"] = query

    OUT.write_text(json.dumps(results, ensure_ascii=False, indent=2))
    have_opened = sum(1 for v in results.values() if v.get("opened"))
    have_cap = sum(1 for v in results.values() if v.get("capacity"))
    print("wrote", OUT, "arenas", len(results), "with opened", have_opened, "capacity", have_cap)


if __name__ == "__main__":
    main()