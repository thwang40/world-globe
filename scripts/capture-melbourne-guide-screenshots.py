#!/usr/bin/env python3
"""Capture official-site screenshots for the Melbourne city guide (Playwright)."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public/img/cities/melbourne"
META_PATH = OUT_DIR / "screenshots.json"
CAPTURE_DATE = date.today().isoformat()

SHOTS = [
    {
        "id": "flights-ci057-schedule",
        "file": "flights-ci057-schedule.webp",
        "url": "https://flybeyond.china-airlines.com/destination/oceania/expansion-travel",
        "wait_ms": 6000,
        "anchor_text": "CI057",
    },
    {
        "id": "flights-china-airlines-mel",
        "file": "flights-china-airlines-mel.webp",
        "url": "https://flights.china-airlines.com/zh-tw/flights-from-taipei-to-melbourne",
        "wait_ms": 7000,
    },
    {
        "id": "airport-mel-t2",
        "file": "airport-mel-t2.webp",
        "url": "https://www.melbourneairport.com.au/terminal-2-guide",
        "wait_ms": 6000,
    },
    {
        "id": "airport-mel-pickup",
        "file": "airport-mel-pickup.webp",
        "url": "https://www.melbourneairport.com.au/pick-up-zones",
        "wait_ms": 6000,
    },
    {
        "id": "skybus-fares",
        "file": "skybus-fares.webp",
        "url": "https://www.skybus.com.au/melbourne-city-express/fares/",
        "wait_ms": 6000,
        "scroll_y": 240,
    },
    {
        "id": "airport-rail-status",
        "file": "airport-rail-status.webp",
        "url": "https://bigbuild.vic.gov.au/projects/melbourne-airport-rail",
        "wait_ms": 6000,
        "scroll_y": 320,
    },
    {
        "id": "sight-ao2027-tickets",
        "file": "sight-ao2027-tickets.webp",
        "url": "https://ausopen.com/ticket-info",
        "wait_ms": 7000,
        "scroll_y": 200,
    },
    {
        "id": "sight-ao2027-whatson",
        "file": "sight-ao2027-whatson.webp",
        "url": "https://ausopen.com/whats-on",
        "wait_ms": 7000,
    },
    {
        "id": "sight-fedsquare",
        "file": "sight-fedsquare.webp",
        "url": "https://fedsquare.com/",
        "wait_ms": 6000,
    },
    {
        "id": "sight-qvm",
        "file": "sight-qvm.webp",
        "url": "https://qvm.com.au/",
        "wait_ms": 6000,
    },
    {
        "id": "sight-mcg",
        "file": "sight-mcg.webp",
        "url": "https://www.mcg.org.au/things-to-do/mcg-tour",
        "wait_ms": 6000,
    },
    {
        "id": "sight-rbg",
        "file": "sight-rbg.webp",
        "url": "https://www.rbg.vic.gov.au/melbourne-gardens/",
        "wait_ms": 6000,
    },
    {
        "id": "sight-great-ocean-road",
        "file": "sight-great-ocean-road.webp",
        "url": "https://www.parks.vic.gov.au/places-to-see/parks/port-campbell-national-park",
        "wait_ms": 6000,
    },
    {
        "id": "sight-penguin-parade",
        "file": "sight-penguin-parade.webp",
        "url": "https://www.penguins.org.au/attractions/penguin-parade/",
        "wait_ms": 6000,
    },
    {
        "id": "transit-fares-2027",
        "file": "transit-fares-2027.webp",
        "url": "https://transport.vic.gov.au/news-and-resources/news/annual-fare-change",
        "wait_ms": 6000,
        "scroll_y": 240,
    },
    {
        "id": "transit-contactless",
        "file": "transit-contactless.webp",
        "url": "https://transport.vic.gov.au/tickets-and-myki/contactless-payments",
        "wait_ms": 6000,
        "scroll_y": 120,
    },
    {
        "id": "transit-free-tram-zone",
        "file": "transit-free-tram-zone.webp",
        "url": "https://transport.vic.gov.au/tickets-and-payments/myki/cheaper-travel-with-myki",
        "wait_ms": 6000,
        "scroll_y": 320,
    },
    {
        "id": "transit-metro-tunnel",
        "file": "transit-metro-tunnel.webp",
        "url": "https://bigbuild.vic.gov.au/projects/metro-tunnel",
        "wait_ms": 6000,
        "scroll_y": 200,
    },
]

DISMISS_JS = """
() => {
  const sels = [
    '#onetrust-accept-btn-handler',
    'button[aria-label*="Accept"]',
    'button[aria-label*="Close"]',
    'button[aria-label*="close"]',
    '.cookie-accept',
    '[data-testid="cookie-accept"]',
  ];
  for (const s of sels) {
    const el = document.querySelector(s);
    if (el) { try { el.click(); } catch {} }
  }
  const btns = Array.from(document.querySelectorAll('button, a'));
  for (const b of btns) {
    const txt = (b.innerText || '').trim().toLowerCase();
    if (['accept all', 'accept cookies', 'got it', 'i agree', 'agree', 'allow all', 'ok', 'close', '同意', '接受全部', '接受'].includes(txt)) {
      try { b.click(); } catch {}
    }
  }
}
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    meta = []
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            headless=True,
            args=["--disable-blink-features=AutomationControlled", "--no-sandbox"],
        )
        ctx = browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            locale="en-AU",
        )
        for spec in SHOTS:
            page = ctx.new_page()
            status = 0
            title = ""
            err = ""
            try:
                resp = page.goto(spec["url"], wait_until="domcontentloaded", timeout=30000)
                status = resp.status if resp else 0
                page.wait_for_timeout(spec.get("wait_ms", 5000))
                page.evaluate(DISMISS_JS)
                page.wait_for_timeout(600)
                if spec.get("anchor_text"):
                    loc = page.get_by_text(spec["anchor_text"], exact=False).first
                    if loc.count() > 0:
                        loc.scroll_into_view_if_needed()
                        page.wait_for_timeout(400)
                elif spec.get("scroll_y"):
                    page.evaluate(f"window.scrollTo(0, {spec['scroll_y']})")
                    page.wait_for_timeout(400)
                title = page.title()
                png_path = OUT_DIR / (spec["id"] + ".png")
                webp_path = OUT_DIR / spec["file"]
                page.screenshot(path=str(png_path), full_page=False)
                im = Image.open(png_path).convert("RGB")
                im.save(webp_path, "WEBP", quality=84)
                png_path.unlink(missing_ok=True)
                print(f"OK [{status}] {spec['file']} ({webp_path.stat().st_size} B) title={title[:60]!r}")
            except Exception as exc:
                err = str(exc)
                print(f"FAIL {spec['file']}: {err[:120]}")
            finally:
                page.close()
            meta.append({
                "id": spec["id"],
                "file": spec["file"],
                "url": spec["url"],
                "status": status,
                "title": title,
                "captured": CAPTURE_DATE,
                "error": err,
            })
        browser.close()
    META_PATH.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print(f"Saved metadata to {META_PATH}")


if __name__ == "__main__":
    main()
