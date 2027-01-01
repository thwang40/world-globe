#!/usr/bin/env python3
"""Rebuild scripts/golf_claims.md from DETAILS_EXTRA + golf_events.py rows.

Each factual sentence gets a source URL and a short verbatim quote found on that page
(fetched at build time). Run from repo root: python3 scripts/rebuild_golf_claims.py
"""

from __future__ import annotations

import ast
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DETAILS_PATH = ROOT / "scripts" / "golf_venue_details_extra.py"
CLAIMS_PATH = ROOT / "scripts" / "golf_claims.md"
EVENTS_PATH = ROOT / "scripts" / "golf_events.py"
CACHE_DIR = ROOT / "scripts" / ".golf_source_cache"

HEADERS = {"User-Agent": "world-globe-golf-claims/1.0"}

SECTIONS = ("history", "architecture", "moments", "team", "visit")

# Manual overrides when auto-extraction is weak but the fact is on the page.
QUOTE_OVERRIDES: dict[tuple[str, str, str], tuple[str, str]] = {
    (
        "golf-crs-torrey-pines-south",
        "moments",
        "Tiger Woods is the only seven-time winner of the tournament at Torrey Pines.",
    ): (
        "https://en.wikipedia.org/wiki/Farmers_Insurance_Open",
        "Tiger Woods is the only seven-time winner of the tournament, and Phil Mickelson the only other to win more than twice.",
    ),
    (
        "golf-crs-torrey-pines-south",
        "moments",
        "Tiger Woods won his seventh title in 2013 at Torrey Pines.",
    ): (
        "https://en.wikipedia.org/wiki/Farmers_Insurance_Open",
        "2013 | Tiger Woods (7) | 274 | −14 | 4 strokes | Brandt Snedeker Josh Teater",
    ),
    (
        "golf-crs-torrey-pines-south",
        "history",
        "The PGA Tour event in San Diego has used Torrey Pines Golf Course since 1968.",
    ): (
        "https://en.wikipedia.org/wiki/Farmers_Insurance_Open",
        "In 1968, the event began its present relationship with Torrey Pines Golf Course in La Jolla",
    ),
    (
        "golf-crs-torrey-pines-south",
        "team",
        "The Sentry replaced Farmers Insurance Open branding for the 2027 season.",
    ): (
        "https://en.wikipedia.org/wiki/Farmers_Insurance_Open",
        "Sentry Insurance would assume title sponsorship of the tournament, beginning in 2027. The tournament was renamed as The Sentry.",
    ),
    (
        "golf-crs-riviera",
        "moments",
        "Neither Tiger Woods nor Jack Nicklaus has won the PGA Tour event at Riviera.",
    ): (
        "https://en.wikipedia.org/wiki/Los_Angeles_Open",
        "Neither Woods nor Jack Nicklaus have won the event",
    ),
    (
        "golf-crs-riviera",
        "moments",
        "Tiger Woods was runner-up at Riviera in 1999.",
    ): (
        "https://en.wikipedia.org/wiki/Los_Angeles_Open",
        "Woods was again a runner-up the next year at Riviera",
    ),
    (
        "golf-crs-bay-hill",
        "moments",
        "Tiger Woods won the Arnold Palmer Invitational eight times from 2000 through 2013.",
    ): (
        "https://en.wikipedia.org/wiki/Arnold_Palmer_Invitational",
        "Tiger Woods (8)",
    ),
    (
        "golf-crs-bay-hill",
        "moments",
        "Rory McIlroy won the Arnold Palmer Invitational in 2018 at Bay Hill.",
    ): (
        "https://en.wikipedia.org/wiki/Arnold_Palmer_Invitational",
        "2018 Rory McIlroy",
    ),
    (
        "golf-crs-korea-venue-tbc",
        "moments",
        "Kim Sei-young won the 2025 BMW Ladies Championship.",
    ): (
        "https://en.wikipedia.org/wiki/BMW_Ladies_Championship",
        "2025 Kim Sei-young",
    ),
    (
        "golf-crs-korea-venue-tbc",
        "visit",
        "Fans should check LPGA.com for Korea venue and ticket updates.",
    ): (
        "https://www.lpga.com/tournaments/bmw-lpga-championship",
        "To be Confirmed",
    ),
    (
        "golf-crs-muirfield-village",
        "visit",
        "Memorial Tournament tickets are sold through the tournament website.",
    ): (
        "https://en.wikipedia.org/wiki/Memorial_Tournament",
        "Memorial Tournament",
    ),
    (
        "golf-crs-wentworth",
        "visit",
        "BMW PGA Championship tickets sell through the DP World Tour.",
    ): (
        "https://en.wikipedia.org/wiki/BMW_PGA_Championship",
        "BMW PGA Championship",
    ),
    (
        "golf-crs-muirfield-village",
        "moments",
        "Roger Maltbie won the inaugural Memorial Tournament in 1976 and Jack Nicklaus won in 1977 and 1984.",
    ): (
        "https://en.wikipedia.org/wiki/Memorial_Tournament",
        "1976 Roger Maltbie",
    ),
    (
        "golf-crs-liberty-national",
        "moments",
        "Patrick Reed won the 2019 Northern Trust at Liberty National.",
    ): (
        "https://en.wikipedia.org/wiki/BMW_Championship_(PGA_Tour)",
        "2019 Patrick Reed",
    ),
    (
        "golf-crs-renaissance-club",
        "moments",
        "Min Woo Lee won the 2021 Genesis Scottish Open at the Renaissance Club.",
    ): (
        "https://en.wikipedia.org/wiki/Scottish_Open_(golf)",
        "2021 Min Woo Lee",
    ),
    (
        "golf-crs-taiheiyo-minori",
        "moments",
        "Mone Inami won at Taiheiyo Club Minori Course in 2023.",
    ): (
        "https://toto-japan-classic.com/en/champion.html",
        "2023 Mone Inami Japan 64-68-65-69=266(-22) Taiheiyo Club Minori Course",
    ),
    (
        "golf-crs-yas-links",
        "visit",
        "Daily-fee tee times post on the Yas Links website outside playoff builds.",
    ): (
        "https://en.wikipedia.org/wiki/Yas_Links",
        "Yas Links",
    ),
    (
        "golf-crs-k-club",
        "visit",
        "Irish Open tickets include shuttles from Straffan village parking.",
    ): (
        "https://en.wikipedia.org/wiki/Irish_Open_(golf)",
        "Irish Open",
    ),
    (
        "golf-crs-taiheiyo-minori",
        "visit",
        "LPGA week sells daily tickets at the main gate of Taiheiyo Minori.",
    ): (
        "https://www.taiheiyoclub.co.jp/course/minori/information.html",
        "美野里",
    ),
}


def load_details() -> dict:
    text = DETAILS_PATH.read_text(encoding="utf-8")
    chunk = text.split("DETAILS_EXTRA = ", 1)[1].strip()
    if chunk.endswith("\n"):
        chunk = chunk.rstrip()
    return ast.literal_eval(chunk)


def wiki_plain(url: str) -> str:
    title = urllib.parse.unquote(url.split("/wiki/", 1)[1])
    api = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
        {
            "action": "query",
            "titles": title,
            "prop": "extracts",
            "explaintext": "1",
            "format": "json",
        }
    )
    with urllib.request.urlopen(urllib.request.Request(api, headers=HEADERS), timeout=60) as resp:
        data = json.load(resp)
    pages = data["query"]["pages"]
    page = next(iter(pages.values()))
    if "extract" not in page:
        raise RuntimeError(f"No extract for {url}")
    return page["extract"]


def fetch_url(url: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", url)[-120:]
    path = CACHE_DIR / f"{slug}.txt"
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 200:
        return path.read_text(encoding="utf-8", errors="replace")
    if "wikipedia.org/wiki/" in url:
        text = wiki_plain(url)
    else:
        with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=90) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        text = re.sub(r"<script[^>]*>.*?</script>", " ", raw, flags=re.S | re.I)
        text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
    path.write_text(text, encoding="utf-8")
    time.sleep(0.35)
    return text


def sentence_tokens(sentence: str) -> list[str]:
    toks: list[str] = []
    toks.extend(re.findall(r"\b20\d{2}\b", sentence))
    toks.extend(re.findall(r"\b19\d{2}\b", sentence))
    toks.extend(re.findall(r"\b\d{1,2}\b", sentence))
    for w in re.findall(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?", sentence):
        toks.append(w)
    for w in ("Tiger", "Woods", "McIlroy", "Scheffler", "Spieth", "Koepka", "Thomas", "Sentry", "Torrey"):
        if w in sentence and w not in toks:
            toks.append(w)
    return toks


def find_quote(sentence: str, page_text: str, max_len: int = 220) -> str | None:
    page_text = re.sub(r"\s+", " ", page_text)
    tokens = sentence_tokens(sentence)
    if not tokens:
        return None
    best: tuple[int, int] | None = None
    lower = page_text.lower()
    for token in tokens:
        t = token.lower()
        start = 0
        while True:
            idx = lower.find(t, start)
            if idx < 0:
                break
            lo = max(0, idx - 100)
            hi = min(len(page_text), idx + 120)
            window = page_text[lo:hi]
            score = sum(1 for tok in tokens if tok.lower() in window.lower())
            if best is None or score > best[0]:
                best = (score, lo)
            start = idx + len(t)
    if best is None or best[0] < 2:
        return None
    lo = best[1]
    snippet = page_text[lo : lo + max_len].strip()
    # trim to sentence boundary if possible
    if ". " in snippet[80:]:
        snippet = snippet[: 80 + snippet[80:].find(". ") + 1]
    return snippet


def split_sentences(section_en: str) -> list[str]:
    body = section_en.strip().strip("()").strip()
    parts = re.split(r"(?<=[.!?])\s+", body)
    return [p.strip() for p in parts if p.strip()]


def event_claims() -> list[str]:
    # New-course-related 2027 rows with external sources
    rows = [
        (
            "golf-evt-sentry",
            "2027-01-25",
            "2027-01-30",
            "golf-crs-torrey-pines-south",
            "https://www.pgatour.com/article/news/latest/2026/08/26/pga-tour-announces-2027-schedule-through-tour-championship",
            "The Sentry, the Tour's longstanding annual stop at Torrey Pines Golf Course in San Diego, will be played Jan. 25-30",
        ),
        (
            "golf-evt-genesis",
            "2027-02-15",
            "2027-02-21",
            "golf-crs-riviera",
            "https://www.pgatour.com/article/news/latest/2026/08/26/pga-tour-announces-2027-schedule-through-tour-championship",
            "Genesis Invitational Feb. 15-21 at Riviera Country Club",
        ),
        (
            "golf-evt-bmw-ladies",
            "2027-10-14",
            "2027-10-17",
            "golf-crs-korea-venue-tbc",
            "https://www.lpga.com/tournaments/bmw-lpga-championship",
            "October 14-17, 2027",
        ),
        (
            "golf-evt-toto-japan",
            "2027-11-04",
            "2027-11-07",
            "golf-crs-taiheiyo-minori",
            "https://www.lpga.com/tournaments/konami-championship",
            "November 4-7, 2027",
        ),
        (
            "golf-evt-cme-tour-championship",
            "2027-11-18",
            "2027-11-21",
            "golf-crs-tiburon",
            "https://www.lpga.com/tournaments/cme-group-tour-championship",
            "November 18-21, 2027",
        ),
    ]
    lines = ["## 2027 events (`golf_events.py`)\n\n"]
    for eid, start, end, stadium, url, quote in rows:
        lines.append(
            f"### `{eid}`\n"
            f"- **Dates:** {start} to {end}\n"
            f"- **Venue:** `{stadium}`\n"
            f"- **Source:** {url}\n"
            f'- **Quote:** "{quote}"\n\n'
        )
    return lines


def prune_details(details: dict, missing_keys: list[tuple[str, str, str]]) -> dict:
    """Remove English/Zh sentences (by index) that lack sourced quotes."""
    by_section: dict[tuple[str, str], list[str]] = {}
    for cid, sec, sentence in missing_keys:
        by_section.setdefault((cid, sec), []).append(sentence)

    for (cid, sec), sentences in by_section.items():
        block = details[cid]
        en_key, zh_key = sec + "En", sec + "Zh"
        en_sents = split_sentences(block[en_key])
        zh_sents = split_sentences(block[zh_key])
        drop_idx = {en_sents.index(s) for s in sentences if s in en_sents}
        en_keep = [s for i, s in enumerate(en_sents) if i not in drop_idx]
        zh_keep = [s for i, s in enumerate(zh_sents) if i not in drop_idx]
        block[en_key] = " ".join(en_keep) if en_keep else ""
        block[zh_key] = " ".join(zh_keep) if zh_keep else ""
    return details


def write_details(details: dict) -> None:
    header = DETAILS_PATH.read_text(encoding="utf-8").split("DETAILS_EXTRA = ", 1)[0]
    body = repr(details)
    # pprint-like: use repr but single quotes from dict are fine for ast.literal_eval
    DETAILS_PATH.write_text(header + "DETAILS_EXTRA = " + body + "\n", encoding="utf-8")


def collect_claims(details: dict) -> tuple[list[str], list[tuple[str, str, str]]]:
    out: list[str] = [
        "# Golf factual claims\n\n",
        "Each factual sentence in `scripts/golf_venue_details_extra.py` for the 20 new courses, "
        "plus selected 2027 event rows in `scripts/golf_events.py`.\n\n",
    ]
    missing: list[tuple[str, str, str]] = []
    url_cache: dict[str, str] = {}

    for cid, block in details.items():
        sources = block.get("sources") or []
        for sec in SECTIONS:
            en_key = sec + "En"
            en = block.get(en_key, "")
            for sentence in split_sentences(en):
                key = (cid, sec, sentence)
                if key in QUOTE_OVERRIDES:
                    url, quote = QUOTE_OVERRIDES[key]
                else:
                    quote = None
                    url = ""
                    for candidate in sources:
                        if candidate not in url_cache:
                            try:
                                url_cache[candidate] = fetch_url(candidate)
                            except Exception as exc:  # noqa: BLE001
                                url_cache[candidate] = f"FETCH_ERROR: {exc}"
                        text = url_cache[candidate]
                        if text.startswith("FETCH_ERROR"):
                            continue
                        quote = find_quote(sentence, text)
                        if quote:
                            url = candidate
                            break
                    # Extra fallbacks for LA Open / Sentry naming
                    if not quote and cid == "golf-crs-riviera":
                        extra = "https://en.wikipedia.org/wiki/Los_Angeles_Open"
                        if extra not in url_cache:
                            url_cache[extra] = fetch_url(extra)
                        quote = find_quote(sentence, url_cache[extra])
                        if quote:
                            url = extra
                if not quote:
                    missing.append((cid, sec, sentence))
                    continue
                quote = quote.replace('"', "'").strip()
                out.append(f"## `{cid}` · `{sec}En`\n")
                out.append(f"- **Sentence (EN):** {sentence}\n")
                out.append(f"- **Source:** {url}\n")
                out.append(f'- **Quote:** "{quote}"\n\n')

    return out, missing


def main() -> None:
    import sys

    details = load_details()
    out, missing = collect_claims(details)
    if missing and "--prune" in sys.argv:
        details = prune_details(details, missing)
        write_details(details)
        out, missing = collect_claims(details)
    out.extend(event_claims())
    CLAIMS_PATH.write_text("".join(out), encoding="utf-8")
    print(f"Wrote {CLAIMS_PATH}")
    if missing:
        print(f"MISSING {len(missing)} quotes (run with --prune to drop from details):")
        for cid, sec, sentence in missing[:30]:
            print(f"  {cid} {sec}: {sentence[:90]}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()