#!/usr/bin/env python3
"""Audit Learn passport covers against Wikipedia images and stored colors."""
from __future__ import annotations

import colorsys
import io
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
UA = "WorldGlobeExplorer/1.0 (passport color audit; educational)"
OUT = Path("/tmp/passport-audit.json")
THUMBS = Path("/tmp/passport-thumbs")
THUMBS.mkdir(exist_ok=True)


def request(url: str, retries: int = 6) -> bytes:
    delay = 2
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=40) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise
    raise RuntimeError("request failed")


def wiki(params: dict) -> dict:
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"format": "json", **params})
    return json.loads(request(url))


def usable_cover(src: str) -> bool:
    return bool(src) and not re.search(
        r"Flag_of|flag_of|Visa_requirements|Commons-logo|EPassport[_-]?logo|Us-passport|PassportMeme|\.oga|\.ogg|icon\.png|colonial passport|coat[_ ]of[_ ]arms|data-page|biographical|specimen|especimen|proposed|former[_ ]cover|passport[_ ]types|New_paraguayan_passport",
        src,
        re.I,
    )


def score_image(title: str) -> int:
    name = str(title or "")
    if not re.search(r"passport|passaport|reisepass|pasaporte|護照", name, re.I):
        return -1
    if re.search(r"flag|visa|logo|commons|symbol|map|stamp|interior|biopage|page \d|voting|refugee|certificate of identity|dominion|us-passport|meme|\.oga|\.ogg|icon|colonial|coat of arms|data-page|biographical|specimen|especimen|proposed|former cover|passport types|sample", name, re.I):
        return -1
    score = 1
    if re.search(r"cover|front|outside", name, re.I):
        score += 3
    if re.search(r"202[0-9]|201[5-9]|biometric|e-?passport", name, re.I):
        score += 4
    if re.search(r"\bnz passport\b|nz passport\.jpg|nzE-passport", name, re.I):
        score += 5
    if re.search(r"191[0-9]|192[0-9]|193[0-9]|194[0-9]|195[0-9]|196[0-9]|197[0-9]|198[0-9]|diplomatic|official|emergency|temporary|service", name, re.I):
        score -= 8
    return score


def classify(rgb: tuple[int, int, int]) -> str:
    r, g, b = [c / 255 for c in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    hue = h * 360
    if v < 0.16:
        return "black"
    if s < 0.16:
        return "black" if v < 0.38 else "gray"
    if 155 <= hue <= 200:
        return "teal"
    if 80 <= hue < 155:
        return "green"
    if 200 <= hue <= 265:
        return "navy" if v < 0.62 else "blue"
    if hue >= 345 or hue <= 10:
        if v < 0.38:
            return "burgundy"
        if s > 0.5 and v > 0.5:
            return "red"
        return "crimson"
    if 10 < hue <= 22:
        return "maroon" if v < 0.55 else "red"
    if 22 < hue < 45:
        return "brown"
    if 265 < hue < 345:
        return "burgundy" if v < 0.55 else "crimson"
    return "other"


def dominant_color(image_bytes: bytes) -> dict:
    image = Image.open(io.BytesIO(image_bytes)).convert("RGBA")
    image.thumbnail((180, 260))
    width, height = image.size
    pixels = []
    for y in range(int(height * 0.10), int(height * 0.90)):
        for x in range(int(width * 0.10), int(width * 0.90)):
            r, g, b, a = image.getpixel((x, y))
            if a < 40:
                continue
            if r > 210 and g > 180 and b > 120:
                continue  # gold foil
            if r > 230 and g > 230 and b > 230:
                continue  # white backdrop
            pixels.append((r, g, b))
    if not pixels:
        pixels = [image.convert("RGB").getpixel((width // 2, height // 2))]
    buckets = Counter((r // 12 * 12, g // 12 * 12, b // 12 * 12) for r, g, b in pixels)
    (r, g, b), _ = buckets.most_common(1)[0]
    near = [p for p in pixels if abs(p[0] - r) <= 18 and abs(p[1] - g) <= 18 and abs(p[2] - b) <= 18]
    if near:
        r = round(sum(p[0] for p in near) / len(near))
        g = round(sum(p[1] for p in near) / len(near))
        b = round(sum(p[2] for p in near) / len(near))
    return {"hex": f"#{r:02x}{g:02x}{b:02x}", "rgb": [r, g, b], "family": classify((r, g, b)), "size": [width, height]}


def family_of_stored(name: str) -> str:
    text = (name or "").lower()
    if "black" in text:
        return "black"
    if "teal" in text:
        return "teal"
    if "green" in text:
        return "green"
    if "navy" in text or "blue" in text:
        return "navy"
    if "maroon" in text:
        return "maroon"
    if "burgundy" in text:
        return "burgundy"
    if "crimson" in text:
        return "crimson"
    if "red" in text:
        return "red"
    return "other"


def families_compatible(stored: str, detected: str) -> bool:
    if stored == detected:
        return True
    reds = {"red", "crimson", "burgundy", "maroon"}
    blues = {"navy", "blue"}
    greens = {"green", "teal"}
    darks = {"navy", "black"}
    if stored in reds and detected in reds:
        return True
    if stored in blues and detected in blues:
        return True
    if stored in greens and detected in greens:
        return True
    if stored in darks and detected in darks:
        return True
    return False


def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i : i + size]


def main() -> None:
    countries = json.loads((ROOT / "public/data/learn-countries.json").read_text())
    passports = json.loads((ROOT / "public/data/learn-passports.json").read_text())
    titles = [passports[c["id"]]["wikiTitle"] for c in countries]
    pages_by_title = {}
    for batch in chunks(titles, 20):
        data = wiki({
            "action": "query",
            "redirects": 1,
            "titles": "|".join(batch),
            "prop": "pageimages|extracts|info",
            "piprop": "thumbnail|name",
            "pithumbsize": 400,
            "exintro": 1,
            "explaintext": 1,
            "exchars": 500,
        })
        normalized = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
        redirects = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
        by_title = {p.get("title"): p for p in data.get("query", {}).get("pages", {}).values()}
        for title in batch:
            canon = redirects.get(normalized.get(title, title), normalized.get(title, title))
            pages_by_title[title] = by_title.get(canon) or by_title.get(title) or {}
        time.sleep(1.1)

    rows = []
    for index, country in enumerate(countries, 1):
        cid = country["id"]
        info = passports[cid]
        page = pages_by_title.get(info["wikiTitle"], {})
        src = (page.get("thumbnail") or {}).get("source") or ""
        file_hint = page.get("pageimage") or ""
        source = "pageimages" if usable_cover(src) else "none"
        if not usable_cover(src):
            src = ""
            images = wiki({
                "action": "query",
                "redirects": 1,
                "titles": info["wikiTitle"],
                "prop": "images",
                "imlimit": 200,
            })
            page_images = next(iter(images.get("query", {}).get("pages", {}).values()), {})
            ranked = []
            for item in page_images.get("images") or []:
                title = item.get("title") or ""
                score = score_image(title)
                if score > 0:
                    ranked.append((score, title))
            ranked.sort(reverse=True)
            if ranked:
                file_hint = ranked[0][1]
                info_data = wiki({
                    "action": "query",
                    "titles": file_hint,
                    "prop": "imageinfo",
                    "iiprop": "url",
                    "iiurlwidth": 400,
                })
                image_page = next(iter(info_data.get("query", {}).get("pages", {}).values()), {})
                imageinfo = (image_page.get("imageinfo") or [{}])[0]
                candidate = imageinfo.get("thumburl") or imageinfo.get("url") or ""
                if usable_cover(candidate):
                    src = candidate
                    source = "images"
            time.sleep(0.7)
        detected = None
        if src:
            thumb_path = THUMBS / f"{cid}.img"
            thumb_path.write_bytes(request(src))
            detected = dominant_color(thumb_path.read_bytes())
            time.sleep(0.15)
        stored_family = family_of_stored(info["coverColorName"])
        row = {
            "id": cid,
            "name": country["name"],
            "wikiTitle": info["wikiTitle"],
            "pageMissing": "missing" in page,
            "extract": (page.get("extract") or "")[:400],
            "storedName": info["coverColorName"],
            "storedHex": info["coverColorHex"],
            "storedFamily": stored_family,
            "colorStory": info["colorStory"],
            "appSrc": src,
            "source": source if src else "none",
            "fileHint": file_hint,
            "detected": detected,
            "familyMatch": families_compatible(stored_family, detected["family"]) if detected else None,
        }
        rows.append(row)
        det = detected or {}
        print(f"{index:3}/{len(countries)} {cid} {row['source']:10} {det.get('family')} {det.get('hex')} stored={stored_family} match={row['familyMatch']} {file_hint[:48]}")

    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=2))
    mismatches = [r for r in rows if r.get("familyMatch") is False]
    missing = [r for r in rows if not r.get("appSrc")]
    print(f"wrote {OUT}")
    print(f"photos={sum(1 for r in rows if r.get('appSrc'))} missing={len(missing)} mismatches={len(mismatches)}")
    for row in mismatches:
        det = row.get("detected") or {}
        print(f"MISMATCH {row['id']} stored={row['storedName']} detected={det.get('family')} {det.get('hex')} file={row.get('fileHint')}")
    for row in missing:
        print(f"MISSING {row['id']} {row['wikiTitle']} pageMissing={row.get('pageMissing')}")


if __name__ == "__main__":
    main()
