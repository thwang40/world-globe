# Combat venue `detail` authoring

Same quality bar as `scripts/BASKETBALL_DETAIL_AUTHORING.md`: **no invented atmosphere**. Shorter factual copy is better than filler.

## Workflow (required)

1. For each venue, list **verified claims** in `claims[]`: each item is `{ "text": "…", "url": "https://…" }` (official promotion/venue page or Wikipedia used only as a fact index).
2. Write `sections` **only** from that list. If a sentence is not backed by a claim, delete it.
3. Document every prose sentence in `scripts/combat_claims.md` with source URL and supporting quote.
4. Do **not** mention this repo, dataset, or catalog in prose.

## File path

`scripts/combat-stories/{stadiumId}.json`

## JSON shape

```json
{
  "stadiumId": "combat-std-msg",
  "sources": ["https://..."],
  "claims": [
    { "text": "Ali–Frazier I was held at MSG on 8 March 1971", "url": "https://en.wikipedia.org/wiki/Fight_of_the_Century" }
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

- Match `public/data/combat.json` for `opened`, `capacity`, `name`, and `nameZh`.
- **Moments:** title fights only when date and venue both appear in a cited source.
- No copy-paste between sections; no repeated sentences across venues (validator checks EN + 繁中).