# Football venue `detail` authoring

Same claims-first bar as basketball and baseball: **no invented atmosphere**. Shorter factual copy beats filler.

## Workflow

1. List verified `claims[]`: `{ "text": "…", "url": "https://…" }` (league, club, government venue, or Wikipedia as fact index only).
2. Write `sections` only from claims. Drop any sentence you cannot cite.
3. No 本專案 / 本資料 / “this project” / “this dataset” in prose.

## Path

`scripts/football-stories/{stadiumId}.json`

## JSON shape

```json
{
  "stadiumId": "std-anfield",
  "nameZh": "安菲爾德球場",
  "nameZhAliases": ["安菲爾德"],
  "sources": ["https://..."],
  "claims": [
    { "text": "Opened 1884", "url": "https://en.wikipedia.org/wiki/Anfield" }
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

Claims are stripped at merge time.

## Rules

- Match `public/data/football.json` for `opened`, `capacity`, `name`, home club(s).
- Card title `nameZh` uses Taiwan 繁中 (no HK variants). Story `sections.*.zh` must mention `nameZh` or a listed `nameZhAliases` entry; merge copies both onto the stadium record. Run `scripts/reconcile_football_stadium_name_zh.py` after bulk edits to sync labels and prose.
- 繁中: 公尺、網際網路、捷運、計程車; no 互聯網/软件/米 for meters.
- **TFPL:** semi-pro shared municipal/university grounds — cite TFPL/club or government pages; no invented ULTRAS or crowd scenes.
- **Flagship European/South American grounds:** 2–4 specific sentences per section with dated moments when possible.
- **Minor grounds:** brief factual blocks are fine.
- Transit: station names and lines must match official or Wikipedia sources.

## PR batches (from `main`)

1. **Europe** — EPL, LaLiga, Bundesliga, Serie A, Ligue 1, Eredivisie, Primeira Liga, Pro League, Süper Lig, Premiership.
2. **Americas** — MLS, Liga MX, Liga Profesional, Série A (Brazil).
3. **Asia–Pacific** — J1, K League 1, A-League Men, Chinese Super League, Saudi Pro League, **TFPL**.