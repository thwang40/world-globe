#!/usr/bin/env python3
"""Rebuild scripts/esports_claims.md from scripts/esports-stories/*.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "esports-stories"
OUT = ROOT / "scripts" / "esports_claims.md"


def main():
    lines = ["# Esports factual claims", "", "Sourced claims from per-venue story JSON under `scripts/esports-stories/`.", ""]
    for path in sorted(STORY_DIR.glob("*.json")):
        raw = json.loads(path.read_text(encoding="utf-8"))
        sid = raw.get("stadiumId") or path.stem
        lines.append(f"## `{sid}`")
        lines.append("")
        for claim in raw.get("claims") or []:
            text = claim.get("text", "").strip()
            url = claim.get("url", "").strip()
            lines.append(f"- **Claim:** {text}")
            lines.append(f"  **Source:** {url}")
        lines.append("")
    OUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(list(STORY_DIR.glob('*.json')))} venues)")


if __name__ == "__main__":
    main()