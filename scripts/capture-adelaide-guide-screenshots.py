#!/usr/bin/env python3
"""Capture official website screenshots and download verified Wikimedia Commons photos for the Adelaide city guide."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/img/cities/adelaide"
OUT.mkdir(parents=True, exist_ok=True)
CAPTURED_DATE = "2027-01-02"
UA = "WorldGlobeExplorer/1.0 (https://github.com/thwang40/world-globe)"

OFFICIAL_SHOTS = [
    ("flights-adl-airlines.webp", "https://adelaideairport.com.au/airlines/", 120),
    ("flights-cathay-adl.webp", "https://adelaideairport.com.au/news/cathay-pacific-returns-to-south-australia", 150),
    ("flights-eta-homeaffairs.webp", "https://immi.homeaffairs.gov.au/help-text/eta/pages/en/information.aspx", 0),
    ("airport-arrivals.webp", "https://adelaideairport.com.au/arrivals/", 120),
    ("transfer-airport-bus.webp", "https://adelaideairport.com.au/arrivals/departing-by-public-transport/", 120),
    ("transfer-metro-airport-bus.webp", "https://www.adelaidemetro.com.au/plan-a-trip/visiting-adelaide/adelaide-airport-bus", 100),
    ("sight-agsa.webp", "https://www.agsa.sa.gov.au/visit/", 0),
    ("sight-samuseum.webp", "https://www.samuseum.sa.gov.au/visit/plan-your-visit/opening-times-location", 0),
    ("sight-central-market.webp", "https://adelaidecentralmarket.com.au/trading-hours/", 120),
    ("sight-botanic-garden.webp", "https://www.botanicgardens.sa.gov.au/visit/adelaide-botanic-garden", 0),
    ("sight-barossa.webp", "https://www.barossa.com/", 0),
    ("sight-hahndorf.webp", "https://southaustralia.com/guides/the-ultimate-guide-to-hahndorf", 0),
    ("sight-kangaroo-island.webp", "https://www.sealink.com.au/kangaroo-island/", 0),
    ("transit-fares.webp", "https://www.adelaidemetro.com.au/fares-and-passes/adelaide-metro-fares", 160),
    ("transit-city-connector.webp", "https://www.adelaidemetro.com.au/plan-a-trip/free-and-special-transport/city-connector", 100),
    ("transit-visiting.webp", "https://www.adelaidemetro.com.au/visiting-adelaide", 140),
    ("food-fruchocs-official.webp", "https://www.fruchocs.com.au/", 120),
    ("food-coopers-official.webp", "https://coopers.com.au/pages/our-story", 0),
    ("food-haighs-official.webp", "https://www.haighschocolates.com.au/", 0),
]

COMMONS_PHOTOS = [
    ("airport-terminal-photo.webp", "File:Adelaide International Airport 1.jpg"),
    ("food-pie-floater.webp", "File:Pie floater in Adelaide SA.jpg"),
    ("food-farmers-union.webp", "File:Farmers Union Iced Coffee 2026.jpg"),
    ("food-haighs.webp", "File:Haighs Easter Bilby Nicole Kearney.jpg"),
    ("food-barossa-wine.webp", "File:Tanunda.jpg"),
    ("food-coopers.webp", "File:COOPERS PALE ALE FROM ADELAIDE AUSTRALIA IN THE BIER GARDEN SAIGON VIETNAM JAN 2012 (6964050205).jpg"),
    ("food-yiros.webp", "File:Pita giros.JPG"),
    ("food-frog-cake.webp", "File:Frog cakes.jpg"),
    ("food-kitchener-bun.webp", "File:Kitchener bun.jpg"),
    ("food-central-market.webp", "File:Adelaide Central Market building in Adelaide, July 2026 (028A8380).jpg"),
    ("food-oysters.webp", "File:Crassostrea gigas p1040848.jpg"),
    ("food-hahndorf-pork.webp", "File:00ane Haxen.jpg"),
    ("photo-skyline.webp", "File:Adelaide CBD skyline across the River Torrens, July 2026 (028A8463).jpg"),
    ("photo-adelaide-oval.webp", "File:Adelaide Oval, East view 20230207.jpg"),
    ("photo-glenelg-tram.webp", "File:AECExtensionCitadisFlexity.jpg"),
    ("photo-glenelg-beach.webp", "File:Glenelg Town Hall 2015.jpg"),
    ("photo-slsa.webp", "File:State Library of South Australia, October 2026 (028A5169).jpg"),
    ("photo-botanic-palm.webp", "File:Palm House, Adelaide Botanic Gardens.jpg"),
    ("photo-hahndorf.webp", "File:HahndorfSA.JPG"),
    ("photo-remarkable-rocks.webp", "File:Remarkable Rocks 02.jpg"),
    ("photo-sa-museum.webp", "File:South Australian Museum on 27 February 2025.jpg"),
]

def dismiss_overlays(page):
    selectors = [
        "button:has-text('Accept')",
        "button:has-text('Accept all')",
        "button:has-text('I agree')",
        "button:has-text('Got it')",
        "button:has-text('Close')",
        "button:has-text('Yes, I am')",
        "button:has-text('Enter')",
        "[aria-label='Close']",
    ]
    for sel in selectors:
        try:
            loc = page.locator(sel).first
            if loc.is_visible(timeout=500):
                loc.click(timeout=1000)
                page.wait_for_timeout(300)
        except Exception:
            pass

def capture_official(meta):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            headless=True,
            args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 800},
            locale="en-AU",
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = context.new_page()
        for fname, url, scroll_y in OFFICIAL_SHOTS:
            out_path = OUT / fname
            tmp_png = OUT / (fname + ".png")
            try:
                resp = page.goto(url, wait_until="domcontentloaded", timeout=35000)
                page.wait_for_timeout(2500)
                dismiss_overlays(page)
                if scroll_y:
                    page.evaluate(f"window.scrollTo(0, {scroll_y})")
                    page.wait_for_timeout(600)
                page.screenshot(path=str(tmp_png))
                img = Image.open(tmp_png).convert("RGB")
                img.save(out_path, "WEBP", quality=84)
                tmp_png.unlink(missing_ok=True)
                status = resp.status if resp else 0
                title = page.title()
                meta[fname] = {"url": url, "status": status, "title": title, "captured": CAPTURED_DATE, "kind": "screenshot"}
                print(f"[OK] {fname} ({status}) {title[:50]}")
            except Exception as e:
                print(f"[ERR] {fname} ({url}): {e}")
                meta[fname] = {"url": url, "error": str(e), "captured": CAPTURED_DATE, "kind": "screenshot"}
        browser.close()

def download_commons(meta):
    # Fetch imageinfo in one batched API call
    titles = "|".join(t for _, t in COMMONS_PHOTOS)
    api = f"https://commons.wikimedia.org/w/api.php?action=query&titles={urllib.parse.quote(titles)}&prop=imageinfo&iiprop=url|extmetadata|size&iiurlwidth=1280&format=json"
    req = urllib.request.Request(api, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode("utf-8"))
    by_title = {}
    for p in data.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [None])[0]
        if ii:
            by_title[p["title"]] = ii

    for fname, file_title in COMMONS_PHOTOS:
        ii = by_title.get(file_title)
        if not ii:
            print(f"[MISS] {fname}: {file_title}")
            continue
        img_url = ii.get("thumburl") or ii.get("url")
        out_path = OUT / fname
        tmp_path = OUT / (fname + ".tmp")
        try:
            req = urllib.request.Request(img_url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                tmp_path.write_bytes(r.read())
            img = Image.open(tmp_path).convert("RGB")
            img.thumbnail((1280, 1280), Image.Resampling.LANCZOS)
            img.save(out_path, "WEBP", quality=85)
            tmp_path.unlink(missing_ok=True)
            ext = ii.get("extmetadata") or {}
            import re
            strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
            meta[fname] = {
                "url": ii.get("descriptionurl"),
                "file": file_title,
                "author": strip(ext.get("Artist", {}).get("value")),
                "license": strip(ext.get("LicenseShortName", {}).get("value")),
                "captured": CAPTURED_DATE,
                "kind": "commons",
            }
            print(f"[OK] {fname} ({img.size[0]}x{img.size[1]})")
            time.sleep(0.25)
        except Exception as e:
            print(f"[ERR] {fname}: {e}")
            tmp_path.unlink(missing_ok=True)

def make_contact_sheets():
    files = sorted(p for p in OUT.glob("*.webp"))
    cols = 4
    tw, th = 360, 240
    per_sheet = 20
    for si in range(0, len(files), per_sheet):
        chunk = files[si:si+per_sheet]
        rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (24, 24, 28))
        from PIL import ImageDraw
        draw = ImageDraw.Draw(sheet)
        for idx, fp in enumerate(chunk):
            r, c = divmod(idx, cols)
            im = Image.open(fp).convert("RGB")
            im.thumbnail((tw - 8, th - 8), Image.Resampling.LANCZOS)
            x = c * tw + (tw - im.width) // 2
            y = r * (th + 24) + 22 + (th - im.height) // 2
            sheet.paste(im, (x, y))
            draw.text((c * tw + 6, r * (th + 24) + 4), fp.name, fill=(240, 240, 240))
        out_s = Path(f"/workspace/adlvideo/images-sheet-{si//per_sheet + 1}.jpg")
        sheet.save(out_s, "JPEG", quality=85)
        print(f"Saved contact sheet: {out_s} ({len(chunk)} images)")

if __name__ == "__main__":
    meta = {}
    capture_official(meta)
    download_commons(meta)
    (OUT / "screenshots.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    make_contact_sheets()
