#!/usr/bin/env python3
"""Fetch freely licensed Wikipedia/Commons lead photos into sports JSON.

Only venues with a Wikipedia article are queried. Images themselves are not
downloaded; the JSON stores a Wikimedia thumb URL plus credit metadata.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public" / "data"
CACHE = ROOT / "scripts" / "venue-photos.json"
REPORT = ROOT / "scripts" / "venue-photo-coverage.json"
UA = "WorldGlobeExplorer/1.0 (educational sports venue atlas; https://github.com/thwang40/world-globe)"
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
THUMB_WIDTH = "960"
ALLOWED_LICENSE = re.compile(
    r"(cc0|cc[- ]?zero|public domain|\bpd\b|"
    r"cc[- ]by(?:[- ]sa)?(?:[- ]?\d(?:\.\d)?)?)",
    re.I,
)
REJECT_LICENSE = re.compile(
    r"(fair use|non[- ]free|copyright|all rights reserved|by-nc|by-nd|nc-|nd-)",
    re.I,
)
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def api(host: str, params: dict) -> dict:
    url = f"https://{host}/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    last_err = None
    for attempt in range(7):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
            last_err = err
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"{host} API failed: {last_err}")


def clean_text(value: str) -> str:
    text = html.unescape(TAG_RE.sub(" ", value or ""))
    return WS_RE.sub(" ", text).strip(" \t\n\r,;")


LOGO_RE = re.compile(r"(logo|wordmark|crest|icon|seal|badge|coat[_ ]of[_ ]arms)", re.I)


def license_ok(short_name: str, usage: str = "", license_url: str = "") -> bool:
    blob = f"{short_name} {usage} {license_url}".strip()
    if not blob or REJECT_LICENSE.search(blob):
        return False
    if ALLOWED_LICENSE.search(blob):
        return True
    url = (license_url or "").lower()
    if "creativecommons.org/publicdomain" in url or "creativecommons.org/licenses/zero" in url:
        return True
    if "creativecommons.org/licenses/by-sa/" in url:
        return True
    if "creativecommons.org/licenses/by/" in url and "by-sa" not in url:
        return True
    return False


def looks_like_logo(name: str) -> bool:
    filename = (name or "").rsplit("/", 1)[-1]
    if filename.lower().endswith(".svg"):
        return True
    return bool(LOGO_RE.search(filename))


def canonical_thumb(url: str) -> str:
    url = (url or "").split("?", 1)[0]
    url = url.replace("https://thumb.wikimedia.org/", "https://upload.wikimedia.org/")
    return url


def file_title(name: str) -> str:
    name = (name or "").replace("_", " ").strip()
    if not name:
        return ""
    if name.lower().startswith("file:"):
        return "File:" + name.split(":", 1)[1]
    return "File:" + name


def resolve_title(title: str, normalized: dict, redirects: dict) -> str:
    current = normalized.get(title, title)
    seen = set()
    while current in redirects and current not in seen:
        seen.add(current)
        current = redirects[current]
    return current


def wiki_pageimages(host: str, titles: list[str]) -> dict[str, dict]:
    out = {}
    for i in range(0, len(titles), 40):
        batch = titles[i : i + 40]
        data = api(
            host,
            {
                "action": "query",
                "format": "json",
                "redirects": "1",
                "prop": "pageimages|pageprops",
                "piprop": "thumbnail|name|original",
                "pithumbsize": THUMB_WIDTH,
                "pilicense": "any",
                "titles": "|".join(batch),
            },
        )
        query = data.get("query") or {}
        pages = query.get("pages") or {}
        normalized = {n["from"]: n["to"] for n in query.get("normalized") or []}
        redirects = {r["from"]: r["to"] for r in query.get("redirects") or []}
        by_title = {page.get("title"): page for page in pages.values()}
        for title in batch:
            resolved = resolve_title(title, normalized, redirects)
            page = by_title.get(resolved) or by_title.get(title) or {}
            out[title] = {
                "resolved": page.get("title") or resolved,
                "missing": (not page) or ("missing" in page),
                "pageimage": page.get("pageimage") or "",
                "thumb": ((page.get("thumbnail") or {}).get("source") or ""),
                "wikibase": ((page.get("pageprops") or {}).get("wikibase_item") or ""),
            }
        time.sleep(0.15)
    return out


def wikidata_images(ids: list[str]) -> dict[str, str]:
    out = {}
    ids = [qid for qid in ids if qid]
    for i in range(0, len(ids), 40):
        batch = ids[i : i + 40]
        data = api(
            "www.wikidata.org",
            {
                "action": "wbgetentities",
                "format": "json",
                "ids": "|".join(batch),
                "props": "claims",
            },
        )
        for qid, entity in (data.get("entities") or {}).items():
            claims = ((entity.get("claims") or {}).get("P18") or [])
            filename = ""
            for claim in claims:
                snak = (claim.get("mainsnak") or {}).get("datavalue") or {}
                if snak.get("type") == "string" and snak.get("value"):
                    filename = snak["value"]
                    break
            if filename:
                out[qid] = filename
        time.sleep(0.15)
    return out


def commons_info(filenames: list[str]) -> dict[str, dict]:
    out = {}
    titles = [file_title(name) for name in filenames if name]
    uniq = []
    seen = set()
    for title in titles:
        if title not in seen:
            seen.add(title)
            uniq.append(title)
    for i in range(0, len(uniq), 40):
        batch = uniq[i : i + 40]
        data = api(
            "commons.wikimedia.org",
            {
                "action": "query",
                "format": "json",
                "prop": "imageinfo",
                "iiprop": "url|user|extmetadata",
                "iiurlwidth": THUMB_WIDTH,
                "titles": "|".join(batch),
            },
        )
        pages = (data.get("query") or {}).get("pages") or {}
        for page in pages.values():
            title = page.get("title") or ""
            info = ((page.get("imageinfo") or [None])[0]) or {}
            meta = info.get("extmetadata") or {}
            license_short = clean_text((meta.get("LicenseShortName") or {}).get("value") or "")
            usage = clean_text((meta.get("UsageTerms") or {}).get("value") or "")
            license_url = clean_text((meta.get("LicenseUrl") or {}).get("value") or "")
            artist = clean_text((meta.get("Artist") or {}).get("value") or "") or clean_text(info.get("user") or "")
            thumb = canonical_thumb(info.get("thumburl") or info.get("url") or "")
            file_page = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe=":/")
            rec = {
                "thumbUrl": thumb,
                "filePage": file_page,
                "author": artist or "Unknown",
                "license": license_short or usage,
                "ok": bool(
                    thumb.startswith("https://upload.wikimedia.org/")
                    and license_ok(license_short, usage, license_url)
                    and not looks_like_logo(title)
                ),
            }
            out[title] = rec
            out[title.replace(" ", "_")] = rec
        time.sleep(0.15)
    return out


def local_file_info(host: str, filenames: list[str]) -> dict[str, dict]:
    """Fallback for freely licensed files that live on a Wikipedia wiki, not Commons."""
    out = {}
    titles = [file_title(name) for name in filenames if name]
    for i in range(0, len(titles), 40):
        batch = titles[i : i + 40]
        data = api(
            host,
            {
                "action": "query",
                "format": "json",
                "prop": "imageinfo",
                "iiprop": "url|user|extmetadata",
                "iiurlwidth": THUMB_WIDTH,
                "titles": "|".join(batch),
            },
        )
        pages = (data.get("query") or {}).get("pages") or {}
        for page in pages.values():
            title = page.get("title") or ""
            info = ((page.get("imageinfo") or [None])[0]) or {}
            meta = info.get("extmetadata") or {}
            license_short = clean_text((meta.get("LicenseShortName") or {}).get("value") or "")
            usage = clean_text((meta.get("UsageTerms") or {}).get("value") or "")
            license_url = clean_text((meta.get("LicenseUrl") or {}).get("value") or "")
            artist = clean_text((meta.get("Artist") or {}).get("value") or "") or clean_text(info.get("user") or "")
            thumb = canonical_thumb(info.get("thumburl") or info.get("url") or "")
            file_page = f"https://{host}/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe=":/")
            rec = {
                "thumbUrl": thumb,
                "filePage": file_page,
                "author": artist or "Unknown",
                "license": license_short or usage,
                "ok": bool(
                    thumb.startswith("https://upload.wikimedia.org/")
                    and license_ok(license_short, usage, license_url)
                    and not looks_like_logo(title)
                ),
            }
            out[title] = rec
        time.sleep(0.15)
    return out


def photo_from_info(info: dict | None) -> dict | None:
    if not info or not info.get("ok"):
        return None
    return {
        "thumbUrl": info["thumbUrl"],
        "filePage": info["filePage"],
        "author": info["author"],
        "license": info["license"],
    }


def load_sport(sport: str) -> tuple[Path, dict, bool]:
    path = DATA / f"{sport}.json"
    raw = path.read_text(encoding="utf-8")
    pretty = raw.startswith("{\n") or raw.startswith("[\n")
    return path, json.loads(raw), pretty


def dump_sport(path: Path, payload: dict, pretty: bool) -> None:
    if pretty:
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def collect_venues():
    venues = []
    for sport in SPORTS:
        _path, payload, _pretty = load_sport(sport)
        for stadium in payload.get("stadiums") or []:
            venues.append(
                {
                    "sport": sport,
                    "id": stadium["id"],
                    "wiki": (stadium.get("wiki") or "").strip(),
                    "wikiHost": (stadium.get("wikiHost") or "en.wikipedia.org").strip() or "en.wikipedia.org",
                }
            )
    return venues


def wiki_page_images(host: str, titles: list[str]) -> dict[str, list[str]]:
    out = {title: [] for title in titles}
    for title in titles:
        data = api(
            host,
            {
                "action": "query",
                "format": "json",
                "redirects": "1",
                "prop": "images",
                "imlimit": "40",
                "titles": title,
            },
        )
        pages = (data.get("query") or {}).get("pages") or {}
        names = []
        for page in pages.values():
            for image in page.get("images") or []:
                name = image.get("title") or ""
                if name and not looks_like_logo(name):
                    names.append(name)
        out[title] = names
        time.sleep(0.08)
    return out


def lookup_file(name: str, host: str, commons: dict, local_maps: dict) -> dict | None:
    title = file_title(name)
    info = commons.get(title) or commons.get(title.replace(" ", "_"))
    if info:
        return info
    local = local_maps.get(host) or {}
    return local.get(title)


def fetch_all() -> dict:
    venues = collect_venues()
    by_host = defaultdict(list)
    for venue in venues:
        if venue["wiki"]:
            by_host[venue["wikiHost"]].append(venue["wiki"])
    pages_by_host = {}
    for host, titles in by_host.items():
        uniq = list(dict.fromkeys(titles))
        print(f"pageimages {host}: {len(uniq)} titles", flush=True)
        pages_by_host[host] = wiki_pageimages(host, uniq)

    qids = []
    for venue in venues:
        if not venue["wiki"]:
            continue
        page = pages_by_host.get(venue["wikiHost"], {}).get(venue["wiki"]) or {}
        if page.get("wikibase"):
            qids.append(page["wikibase"])
    print(f"wikidata P18: {len(set(qids))} items", flush=True)
    p18 = wikidata_images(list(dict.fromkeys(qids)))

    candidates = {}
    filenames = []
    for venue in venues:
        key = f"{venue['sport']}:{venue['id']}"
        if not venue["wiki"]:
            candidates[key] = []
            continue
        page = pages_by_host.get(venue["wikiHost"], {}).get(venue["wiki"]) or {}
        if page.get("missing"):
            candidates[key] = []
            continue
        names = []
        pageimage = page.get("pageimage") or ""
        if pageimage and not looks_like_logo(pageimage):
            names.append(pageimage)
        p18_name = p18.get(page.get("wikibase") or "")
        if p18_name and p18_name not in names and not looks_like_logo(p18_name):
            names.append(p18_name)
        candidates[key] = names
        filenames.extend(names)

    print(f"commons imageinfo: {len(set(filenames))} files", flush=True)
    commons = commons_info(filenames)

    missing_local = defaultdict(list)
    for venue in venues:
        key = f"{venue['sport']}:{venue['id']}"
        for name in candidates.get(key) or []:
            title = file_title(name)
            if title not in commons and title.replace(" ", "_") not in commons:
                missing_local[venue["wikiHost"]].append(name)
    local_maps = {}
    for host, names in missing_local.items():
        print(f"local file fallback {host}: {len(set(names))}", flush=True)
        local_maps[host] = local_file_info(host, names)

    resolved = {}
    misses = []
    for venue in venues:
        key = f"{venue['sport']}:{venue['id']}"
        photo = None
        for name in candidates.get(key) or []:
            photo = photo_from_info(lookup_file(name, venue["wikiHost"], commons, local_maps))
            if photo:
                break
        resolved[key] = photo
    return resolved


def apply_photos(photos: dict) -> dict:
    coverage = {}
    for sport in SPORTS:
        path, payload, pretty = load_sport(sport)
        with_wiki = 0
        with_photo = 0
        for stadium in payload.get("stadiums") or []:
            stadium.pop("photo", None)
            wiki = (stadium.get("wiki") or "").strip()
            if wiki:
                with_wiki += 1
            photo = photos.get(f"{sport}:{stadium['id']}")
            if photo:
                stadium["photo"] = photo
                with_photo += 1
        dump_sport(path, payload, pretty)
        coverage[sport] = {
            "venues": len(payload.get("stadiums") or []),
            "withWiki": with_wiki,
            "withPhoto": with_photo,
        }
        print(
            f"{sport}: {with_photo}/{with_wiki} wiki venues have photos "
            f"({coverage[sport]['venues']} total)",
            flush=True,
        )
    return coverage


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply-cache", action="store_true", help="Apply scripts/venue-photos.json without fetching")
    args = parser.parse_args()
    if args.apply_cache:
        photos = json.loads(CACHE.read_text(encoding="utf-8"))
    else:
        photos = fetch_all()
        CACHE.write_text(json.dumps(photos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    coverage = apply_photos(photos)
    REPORT.write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total_wiki = sum(v["withWiki"] for v in coverage.values())
    total_photo = sum(v["withPhoto"] for v in coverage.values())
    print(f"coverage {total_photo}/{total_wiki} wiki venues", flush=True)


if __name__ == "__main__":
    main()
