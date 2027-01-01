# Basketball arena `detail` authoring

Same quality bar as `scripts/BASEBALL_DETAIL_AUTHORING.md`: **no invented atmosphere**. Shorter factual copy is better than filler.

## Workflow (required)

1. For each venue, list **verified claims** in `claims[]`: each item is `{ "text": "…", "url": "https://…" }` (official league/team/venue page, government venue site, or Wikipedia used only as a fact index).
2. Write `sections` **only** from that list. If a sentence is not backed by a claim, delete it.
3. Do **not** mention this repo, dataset, or catalog in prose (no 本專案 / 本資料 / “this project” / “this dataset”).

## File path

`scripts/basketball-stories/{stadiumId}.json`

## JSON shape

```json
{
  "stadiumId": "tpbl-xinzhuang",
  "sources": ["https://..."],
  "claims": [
    { "text": "2002年5月18日啟用", "url": "https://zh.wikipedia.org/wiki/..." }
  ],
  "sections": {
    "history": { "en": "...", "zh": "..." },
    "architecture": { "en": "...", "zh": "..." },
    "moments": { "en": "...", "zh": "..." },
    "homeTeam": { "en": "...", "zh": "..." },
    "visiting": { "en": "...", "zh": "..." }
  }
}
```

`claims` are authoring metadata; merge strips them before writing public JSON.

## Rules

- Match `public/data/basketball.json` for `opened`, `capacity`, `name`, `nameZh`, and home team(s) from the catalog.
- Taiwan 繁中: 公尺、網際網路、捷運；no 互聯網/软件/米 for meters.
- **Transit:** station names, lines, and bus routes must match official team or venue pages (not blogs).
- **Moments:** dated events only when year + venue appear in a cited source.
- **TPBL/PLG:** verify 2026–27 home arena on `tpbl.basketball` / `pleagueofficial.com` team pages.
- No copy-paste between sections; no repeated sentences across venues (validator checks EN + 繁中).