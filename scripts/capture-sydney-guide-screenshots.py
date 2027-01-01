#!/usr/bin/env python3
"""Capture official-site screenshots for the Sydney city guide (Playwright)."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public/img/cities/sydney"
META_PATH = OUT_DIR / "screenshots.json"
CAPTURE_DATE = date.today().isoformat()

# id -> capture spec
SHOTS = [
    {
        "id": "flights-china-airlines-ci51",
        "file": "flights-china-airlines-ci51.webp",
        "url": "https://flights.china-airlines.com/zh-tw/flights-from-taipei-to-sydney",
        "wait_ms": 10000,
        "full_page": False,
    },
    {
        "id": "flights-ci051-schedule",
        "file": "flights-ci051-schedule.webp",
        "url": "https://flybeyond.china-airlines.com/destination/oceania/expansion-travel",
        "wait_ms": 10000,
        "full_page": False,
        "anchor_text": "CI051",
    },
    {
        "id": "flights-starlux-sydney",
        "file": "flights-starlux-sydney.webp",
        "url": "https://www.starlux-airlines.com/flights/en-tw/flights-from-taipei-to-sydney",
        "wait_ms": 10000,
        "full_page": False,
    },
    {
        "id": "flights-eva-brisbane",
        "file": "flights-eva-brisbane.webp",
        "url": "https://flights.evaair.com/en-au/flights-from-brisbane-to-taipei",
        "wait_ms": 10000,
        "full_page": False,
    },
    {
        "id": "airport-terminal-maps",
        "file": "airport-terminal-maps.webp",
        "url": "https://www.sydneyairport.com.au/airport-guide/arriving/international/maps",
        "wait_ms": 6000,
        "full_page": False,
    },
    {
        "id": "airport-t1-arrivals",
        "file": "airport-t1-arrivals.webp",
        "url": "https://www.sydneyairport.com.au/airport-guide/arriving/international",
        "wait_ms": 6000,
        "full_page": False,
    },
    {
        "id": "abf-food",
        "file": "abf-food.webp",
        "url": "https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in",
        "wait_ms": 10000,
        "full_page": False,
    },
    {
        "id": "airport-trs",
        "file": "airport-trs.webp",
        "url": "https://www.sydneyairport.com.au/info-sheet/tourist-refund-scheme-article",
        "wait_ms": 6000,
        "full_page": False,
    },
    {
        "id": "airportlink-fares",
        "file": "airportlink-fares.webp",
        "url": "https://www.airportlink.com.au/",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "transport-trip-planner",
        "file": "transport-trip-planner.webp",
        "url": "https://transportnsw.info/trip",
        "wait_ms": 12000,
        "trip_planner": True,
        "full_page": False,
    },
    {
        "id": "opal-network-map",
        "file": "opal-network-map.webp",
        "url": "https://transportnsw.info/document/6027/opal-network-map-2026.pdf",
        "wait_ms": 4000,
        "is_pdf": True,
        "full_page": False,
    },
    {
        "id": "opal-fare-caps",
        "file": "opal-fare-caps.webp",
        "url": "https://transportnsw.info/tickets-fares/fares/adult-opal-fares",
        "wait_ms": 12000,
        "full_page": False,
        "scroll_y": 900,
    },
    {
        "id": "opal-airport-access-fee",
        "file": "opal-airport-access-fee.webp",
        "url": "https://transportnsw.info/tickets-fares/getting-to-from-sydney-airport",
        "wait_ms": 12000,
        "expand_all": True,
        "full_page": False,
    },
    {
        "id": "sight-opera-house",
        "file": "sight-opera-house.webp",
        "url": "https://www.sydneyoperahouse.com/visit-us",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "sight-bridgeclimb",
        "file": "sight-bridgeclimb.webp",
        "url": "https://www.bridgeclimb.com/",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "sight-taronga",
        "file": "sight-taronga.webp",
        "url": "https://taronga.org.au/sydney-zoo",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "sight-blue-mountains",
        "file": "sight-blue-mountains.webp",
        "url": "https://www.sydney.com/destinations/blue-mountains",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "sight-bondi-walk",
        "file": "sight-bondi-walk.webp",
        "url": "https://www.waverley.nsw.gov.au/our-city/walks/bondi-to-coogee-coastal-walk",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "food-fish-market",
        "file": "food-fish-market.webp",
        "url": "https://www.infrastructure.nsw.gov.au/projects-nsw/completed/new-sydney-fish-market/",
        "wait_ms": 8000,
        "full_page": False,
    },
    {
        "id": "food-sydney",
        "file": "food-sydney.webp",
        "url": "https://www.sydney.com/things-to-do/food-and-drink",
        "wait_ms": 8000,
        "full_page": False,
    },
]

COOKIE_SELECTORS = [
    "button:has-text('Accept')",
    "button:has-text('Accept all')",
    "button:has-text('I agree')",
    "button:has-text('Agree')",
    "button:has-text('OK')",
    "button:has-text('Got it')",
    "button:has-text('Allow all')",
    "button:has-text('我同意')",
    "#onetrust-accept-btn-handler",
    "[data-testid='uc-accept-all-button']",
]


def dismiss_cookies(page):
    for sel in COOKIE_SELECTORS:
        try:
            loc = page.locator(sel).first
            if loc.is_visible(timeout=800):
                loc.click(timeout=2000)
                page.wait_for_timeout(500)
        except Exception:
            pass


def run_trip_planner(page):
    """Best-effort: open trip page and trigger a visible planner UI."""
    page.goto("https://transportnsw.info/trip", wait_until="domcontentloaded", timeout=90000)
    dismiss_cookies(page)
    page.wait_for_timeout(4000)
    # Try embedded trip planner inputs
    for sel in [
        "input[placeholder*='From']",
        "input[aria-label*='From']",
        "input[name*='from']",
        "textarea[placeholder*='From']",
    ]:
        try:
            loc = page.locator(sel).first
            if loc.is_visible(timeout=2000):
                loc.fill("International Airport")
                break
        except Exception:
            pass
    for sel in [
        "input[placeholder*='To']",
        "input[aria-label*='To']",
        "input[name*='to']",
        "textarea[placeholder*='To']",
    ]:
        try:
            loc = page.locator(sel).first
            if loc.is_visible(timeout=2000):
                loc.fill("Circular Quay")
                break
        except Exception:
            pass
    for sel in ["button:has-text('Go')", "button:has-text('Plan')", "button[type='submit']"]:
        try:
            btn = page.locator(sel).first
            if btn.is_visible(timeout=1500):
                btn.click()
                break
        except Exception:
            pass
    page.wait_for_timeout(8000)


def render_pdf_to_webp(url: str, out_path: Path) -> None:
    """Transport for NSW serves the Opal network map as a PDF (Playwright triggers a download)."""
    import io
    import urllib.request

    import fitz  # PyMuPDF

    with urllib.request.urlopen(url, timeout=120) as resp:
        data = resp.read()
    doc = fitz.open(stream=data, filetype="pdf")
    page = doc.load_page(0)
    pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
    png_bytes = pix.tobytes("png")
    doc.close()
    try:
        from PIL import Image

        img = Image.open(io.BytesIO(png_bytes))
        img.save(out_path, format="WEBP", quality=82, method=6)
    except ImportError:
        out_path.write_bytes(png_bytes)


def capture_one(page, spec: dict) -> dict:
    url = spec["url"]
    if spec.get("trip_planner"):
        run_trip_planner(page)
    elif spec.get("is_pdf"):
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUT_DIR / spec["file"]
        render_pdf_to_webp(url, out_path)
        return {
            "id": spec["id"],
            "file": spec["file"],
            "sourceUrl": url,
            "captured": CAPTURE_DATE,
            "method": "pdf_render",
        }
    else:
        page.goto(url, wait_until="domcontentloaded", timeout=90000)
        dismiss_cookies(page)
        page.wait_for_timeout(spec.get("wait_ms", 5000))
        if spec.get("expand_all"):
            try:
                page.get_by_role("button", name="Expand all").click(timeout=3000)
                page.wait_for_timeout(1500)
            except Exception:
                pass
        if spec.get("scroll_y"):
            page.evaluate(f"window.scrollTo(0, {int(spec['scroll_y'])})")
            page.wait_for_timeout(800)
        anchor = spec.get("anchor_text")
        if anchor:
            try:
                page.get_by_text(anchor, exact=False).first.scroll_into_view_if_needed(timeout=5000)
                page.wait_for_timeout(800)
            except Exception:
                pass

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / spec["file"]
    viewport = page.viewport_size or {"width": 1280, "height": 900}
    clip = {
        "x": 0,
        "y": 0,
        "width": min(viewport["width"], 1200),
        "height": min(viewport["height"], 900),
    }
    page.screenshot(path=str(out_path), type="webp", quality=82, clip=clip, full_page=bool(spec.get("full_page")))
    return {
        "id": spec["id"],
        "file": spec["file"],
        "sourceUrl": url,
        "captured": CAPTURE_DATE,
    }


def main():
    from playwright.sync_api import sync_playwright

    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 900},
            locale="en-AU",
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()
        for spec in SHOTS:
            print("Capturing", spec["id"], spec["url"], flush=True)
            try:
                meta = capture_one(page, spec)
                results.append(meta)
            except Exception as exc:
                print("FAIL", spec["id"], exc, flush=True)
                results.append(
                    {
                        "id": spec["id"],
                        "file": spec["file"],
                        "sourceUrl": spec["url"],
                        "captured": CAPTURE_DATE,
                        "error": str(exc),
                    }
                )
        browser.close()

    META_PATH.write_text(json.dumps({"captured": CAPTURE_DATE, "shots": results}, indent=2) + "\n")
    failed = [r for r in results if r.get("error")]
    if failed:
        raise SystemExit(f"{len(failed)} screenshot(s) failed; see {META_PATH}")
    print("Wrote", len(results), "screenshots to", OUT_DIR)


if __name__ == "__main__":
    main()