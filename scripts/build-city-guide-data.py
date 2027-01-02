#!/usr/bin/env python3
"""Build public/data/cities/<id>.json for city travel guides."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "public/data/cities"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from adelaide_guide_content import GUIDE as ADELAIDE_GUIDE  # noqa: E402
from city_guide_common import validate_guide_payload  # noqa: E402
from melbourne_guide_content import GUIDE as MELBOURNE_GUIDE  # noqa: E402
from sydney_guide_content import GUIDE as SYDNEY_GUIDE  # noqa: E402
from sydney_pin_enrich import enrich_sydney_pins  # noqa: E402

GUIDES = {
    "sydney": SYDNEY_GUIDE,
    "melbourne": MELBOURNE_GUIDE,
    "adelaide": ADELAIDE_GUIDE,
}


def build(city_id: str) -> dict:
    if city_id not in GUIDES:
        raise SystemExit(f"unknown city guide id: {city_id}")
    payload = dict(GUIDES[city_id])
    if city_id == "sydney":
        enrich_sydney_pins(payload)
    payload["schemaVersion"] = 1
    return payload


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--city", default=None, help="specific city id; defaults to all registered guides")
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--write", action="store_true", help="write JSON (default when not validate-only)")
    args = parser.parse_args()
    targets = [args.city] if args.city else list(GUIDES.keys())
    for city_id in targets:
        payload = build(city_id)
        validate_guide_payload(payload, ROOT)
        if args.validate_only and not args.write:
            print(f"OK {city_id} guide ({len(payload.get('sections') or [])} sections, {len(payload.get('pins') or [])} pins)")
            continue
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / f"{city_id}.json"
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
