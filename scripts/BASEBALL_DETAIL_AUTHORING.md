# Baseball venue `detail` authoring

Write **original** prose (do not paste Wikipedia sentences). Read sources for facts, then compose.

## File path

`scripts/baseball-stories/{stadiumId}.json`

## JSON shape

```json
{
  "stadiumId": "mlb-fenway",
  "sources": ["https://...", "https://..."],
  "sections": {
    "history": { "en": "...", "zh": "..." },
    "architecture": { "en": "...", "zh": "..." },
    "moments": { "en": "...", "zh": "..." },
    "homeTeam": { "en": "...", "zh": "..." },
    "visiting": { "en": "...", "zh": "..." }
  }
}
```

## Rules

- Use `public/data/baseball.json` for `opened`, `capacity`, `name`, `nameZh`, `city`, teams — opening/seating years and listed capacity must agree.
- 繁中: Taiwan usage (公尺, 網際網路, 計程車, 捷運). No HK/PRC wording (互聯網, 米 for meters, 软件).
- Each section must be **different** (no copy-paste between history/moments/etc.).
- Visiting must be **venue-specific** (real stations/lines, local food, seat tips, tours if any).
- Famous moments: 2–4 verifiable events with years when possible.
- Sources: at least one en + zh Wikipedia or official team/venue URL when they exist.

## Do not overwrite

`mlb-fenway.json` and all `cpbl-*.json` are already hand-authored.