# Basketball arena `detail` authoring

Same JSON shape and rules as `scripts/BASEBALL_DETAIL_AUTHORING.md`:

- Path: `scripts/basketball-stories/{stadiumId}.json`
- Sections: `history`, `architecture`, `moments`, `homeTeam`, `visiting` with `en` / `zh`
- Flat merged fields: `teamEn/Zh` (from homeTeam), `visitEn/Zh` (from visiting)
- Taiwan 繁中 (公尺, 網際網路, 捷運, 台灣大賽 for P.LEAGUE+ finals if applicable)
- Match `public/data/basketball.json` for opened, capacity, names
- **TPBL/PLG:** verify team-home claims per catalog intros; shared arenas get distinct team/visiting text per `stadiumId`
- Original prose only; delete unverified claims