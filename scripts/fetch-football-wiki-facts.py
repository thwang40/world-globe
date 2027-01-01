#!/usr/bin/env python3
"""Fetch opened year and capacity from Wikipedia/Wikidata for football arenas."""
import json
import re
import sys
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

sys.path.insert(0, str(ROOT / "scripts"))
from sports_wiki_common import to_traditional_zh  # noqa: E402

BROAD_LOCATION_RE = re.compile(
    r"\b("
    r"prefecture|province|region|county|department|state|territory|"
    r"autonomous community|metropolitan|district|partido"
    r")\b",
    re.I,
)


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


def entity_label(entity, lang="en"):
    labels = entity.get("labels") or {}
    item = labels.get(lang)
    if item:
        return item.get("value")
    return None


def pick_city_from_entity(ent, entities):
    claims = ent.get("claims") or {}
    for pid in ("P276", "P131"):
        for claim in claims.get(pid, []):
            snak = claim.get("mainsnak", {})
            if snak.get("snaktype") != "value":
                continue
            val = snak.get("datavalue", {}).get("value")
            if not isinstance(val, dict) or val.get("entity-type") != "item":
                continue
            qid = val.get("id")
            loc = entities.get(qid) or {}
            en = entity_label(loc, "en")
            zh = (
                entity_label(loc, "zh-hant")
                or entity_label(loc, "zh")
                or entity_label(loc, "zh-cn")
            )
            if not en:
                continue
            if BROAD_LOCATION_RE.search(en):
                inner = pick_city_from_entity(loc, entities)
                if inner:
                    return inner
                continue
            city_zh = to_traditional_zh(zh) if zh else ""
            return en, city_zh
    return None, None


def city_from_extract(text):
    if not text:
        return None
    m = re.search(
        r"\b(?:in|at)\s+([A-Z][A-Za-z .'-]{2,40}?)(?:,|\s+England|\s+Germany|\.\s)",
        text,
    )
    if m:
        cand = m.group(1).strip()
        if not BROAD_LOCATION_RE.search(cand):
            return cand
    return None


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
    extra_qids = set()
    for i in range(0, len(qids), 40):
        chunk = qids[i : i + 40]
        data = wd_api(
            action="wbgetentities", ids="|".join(chunk), props="claims", languages="en|zh"
        )
        entities.update(data.get("entities", {}))
        time.sleep(0.6)
    for ent in list(entities.values()):
        if ent.get("missing"):
            continue
        for pid in ("P276", "P131"):
            for claim in (ent.get("claims") or {}).get(pid, []):
                snak = claim.get("mainsnak", {})
                val = snak.get("datavalue", {}).get("value") if snak.get("snaktype") == "value" else None
                if isinstance(val, dict) and val.get("id"):
                    extra_qids.add(val["id"])
    missing = [q for q in extra_qids if q not in entities]
    for i in range(0, len(missing), 40):
        chunk = missing[i : i + 40]
        data = wd_api(
            action="wbgetentities", ids="|".join(chunk), props="claims|labels", languages="en|zh"
        )
        entities.update(data.get("entities", {}))
        time.sleep(0.5)
    for i in range(0, len(qids), 40):
        chunk = qids[i : i + 40]
        data = wd_api(
            action="wbgetentities",
            ids="|".join(chunk),
            props="claims|labels",
            languages="en|zh",
        )
        entities.update(data.get("entities", {}))
        time.sleep(0.4)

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
        city = None
        city_zh = None
        city_source = None
        if ent and not ent.get("missing"):
            city, city_zh = pick_city_from_entity(ent, entities)
            if city:
                city_source = "wikidata"
        if city is None:
            city = city_from_extract(info.get("extract"))
            if city:
                city_source = "extract"
        by_catalog_wiki[raw_title] = {
            "resolved": info.get("resolved"),
            "qid": info.get("qid"),
            "opened": opened,
            "capacity": capacity,
            "openedSource": opened_source,
            "capacitySource": capacity_source,
            "city": city,
            "cityZh": city_zh or "",
            "citySource": city_source,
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