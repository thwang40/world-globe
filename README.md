# World Globe Explorer

A static atlas for learning about the world's countries and cities. It opens on a split view: a flat map beside a free Cesium globe. Zoom to a country or city and the globe switches to Google’s photorealistic 3D tiles. You can also switch to a single map, a single 3D view, or street photos.

The interface is English by default. Traditional Chinese (`zh-TW`) is included and can be extended from `src/i18n.js`. The site is static files. The only key is a public Map Tiles browser key, restricted to `https://thwang40.github.io/*`. It is used only after the 3D view is zoomed to country or city level.

## Run locally

```bash
npm install
npm run dev
```

Open the URL Vite prints (usually http://localhost:5173/).

```bash
npm run build
npm run preview
```

## Maps and reference data

| Piece | Source | Notes |
| --- | --- | --- |
| Globe countries | [Natural Earth](https://www.naturalearthdata.com/) 110m | Public domain. Small countries without a shape are gold dots. |
| Country facts | [mledoze/countries](https://github.com/mledoze/countries) | The open dataset behind REST Countries. |
| Population | [World Bank](https://data.worldbank.org/indicator/SP.POP.TOTL) `SP.POP.TOTL` | Latest year in the bundle. Places the Bank does not publish, including Taiwan, use Natural Earth. |
| Cities | Natural Earth 10m populated places | Capitals plus major cities, up to 12 per country. |
| Articles | Wikipedia action API | Lead, history, and geography. Cached in the browser. |
| Addresses | [Photon](https://photon.komoot.io/) | Reverse geocoding when you pick a city or click the map. |
| Globe engine | [CesiumJS](https://cesium.com/platform/cesiumjs/) | No Cesium ion token. |
| Globe imagery | Natural Earth II via [OpenFreeMap](https://openfreemap.org/) | Keyless shaded relief, zoom 0–6. Does not call Google. |
| Flat map | [OpenFreeMap](https://openfreemap.org/) Liberty | OpenStreetMap data, no key. This is the default basemap. |
| Flat map, Google | [Map Tiles API 2D tiles](https://developers.google.com/maps/documentation/tile/2d-tiles-overview) | Optional OSM / Google / Satellite switch. One session is reused for about two weeks. Each tile image counts toward the 2D quota. |
| 3D view | [Google Photorealistic 3D Tiles](https://developers.google.com/maps/documentation/tile/3d-tiles) | Loaded only after the split or 3D view is zoomed to country or city level. One root request per page visit. |
| Street photos | [Panoramax](https://panoramax.fr/) | Public street-level photos when any exist within about 20 km. |
| Street View | Google Maps URLs | Opens in a new tab. No key. |
| Flags | [flagcdn](https://flagcdn.com/) | |

The old REST Countries API (`/v3.1`) now returns a deprecation error, and version 5 requires an API key. This site bundles the open dataset instead and refreshes narrative text from Wikipedia in the browser.

Google's old keyless Street View embed (`output=svembed`) currently returns 404, and the maps site sends `X-Frame-Options: SAMEORIGIN`, so a panorama cannot be embedded without a key. Street mode shows a Panoramax photo when one exists and always offers **Open Google Street View**.

## Google 3D quota

The 3D pane requests `https://tile.googleapis.com/v1/3dtiles/root.json` only after you zoom to a country or city (map zoom about 5.5 or closer). At world scale the pane is a free globe image and does not call Google. That root request is the billable event. It starts a session of at least three hours of tile streaming, and the tiles inside the session are not billed again. This app requests the root once per page, the first time the view gets that close, then reuses that tileset if you zoom back out and in again.

The free cap is **1,000 root requests per calendar month** for the Enterprise SKU **Map Tiles API: Photorealistic 3D Tiles** (`C6E1-98B2-DBD0`). Above that, the list price is USD 6.00 per 1,000. Sources, checked 2026-11-30:

- [Google Maps Platform pricing list](https://developers.google.com/maps/billing-and-pricing/pricing) (Maps — 3D Tiles)
- [Pricing categories](https://developers.google.com/maps/billing-and-pricing/pricing-categories) (Enterprise SKUs include 1,000 free monthly events)
- [Map Tiles API usage and billing](https://developers.google.com/maps/documentation/tile/usage-and-billing)

The 3D counter stores `{ month, count }` in `localStorage` under `wge-google-3d-quota`. It is this browser only. A warning appears at 800 loads, 80% of the free cap. A root request that fails is not counted. The counter and the warning both link to the Map Tiles usage and quota pages for GCP project `bjcadweb` (BJCadWeb).

The optional Google 2D basemap uses a different SKU, **Map Tiles API: 2D Map Tiles** (`0164-F76D-680A`, Essentials). The free cap is **100,000 tile requests per month**. Above that, the list price starts at USD 0.60 per 1,000. Creating a session and asking for the viewport copyright are not tile requests. This browser counts successful tile images under `wge-google-2d-quota` and warns at 80,000. The choice of OSM, Google, or Satellite is stored under `wge-basemap`. OSM stays the default. Sources are the same pricing pages, checked 2026-11-30. A project can also hit Google's default daily cap of 15,000 2D tile queries.

Directions on a place card stay in the site. Drive, transit, walk, and bicycle use Compute Routes Essentials (`9EFF-679A-9B16`, 10,000 free a month). Scooter routes use Compute Routes Enterprise (`6EBD-08E5-319A`, 1,000 free). Traffic-aware routing is not requested. This browser stores the counts under `wge-google-routes-quota` and warns at 80%. A link still opens turn-by-turn navigation in Google Maps.

Street mode uses Map Tiles API Street View tiles (`2A39-565F-B3B0`, Essentials, 100,000 free a month, then USD 2.00 per 1,000). Drag to look around, and step to a linked panorama. The panorama id is not stored. Tile images are counted under `wge-google-sv-quota` and the page warns at 80,000. Metadata and the Street View session are not counted. If Google has no coverage nearby, the page falls back to Panoramax.

Country, city, and place cards show a live local clock and how far that zone is from Taiwan (UTC+8). The page asks the Time Zone API (`91DF-9B59-4BBD`, Essentials, 10,000 free a month). A successful id is cached under `wge-tz-cache` and counted in `wge-google-tz-quota`. Google rejects that web service when the key is restricted to a website, which this key is, so the clock then uses the IANA zone for the coordinates and does not count a failed call.

Clicking the flat map asks Geocoding API v4 (`BAC8-4E68-E261`, the same Essentials Geocoding SKU, 10,000 free a month) for a formatted address and shows it in a popup. The legacy Geocoding URL rejects this website-restricted key, so the page uses `geocode.googleapis.com/v4`. The same lookup fills Nearest address, with Photon as a fallback when Google has no result or the API is not enabled. Successful lookups are cached under `wge-geo-cache`. The count is `wge-google-geo-quota`. Both clocks and addresses warn at 8,000.

The place panel on the map is a side sheet in the style of the Google Maps web app: a search pill, place overview, and directions. Reviews and the About summary are requested only after those tabs are opened, so they are separate Place Details calls. The place box on the map uses Places API (New). Typing and then opening a place share one session token. Because the place panel asks for rating, hours, phone, and website, Google bills that finishing Place Details call as **Place Details Enterprise + Atmosphere** (1,000 free per month). Abandoned searches, where nobody picks a suggestion, are billed per **Autocomplete Request** (10,000 free). Each photo is a **Place Details Photos** request (1,000 free). This browser stores `{ month, sessions, details, photos, autocomplete }` under `wge-google-places-quota` and warns at 80% of each of those caps. Sources, checked 2026-11-30: [session pricing](https://developers.google.com/maps/documentation/places/web-service/session-pricing), [place data fields](https://developers.google.com/maps/documentation/places/web-service/data-fields), and the [pricing list](https://developers.google.com/maps/billing-and-pricing/pricing).

The homepage is that split view. The flat map is on the left and the globe or 3D tiles are on the right (stacked on a narrow phone). Panning, zooming, or rotating the flat map moves the 3D camera to the same center. Dragging in 3D moves the flat map as well. Zooming out returns to the free globe without another root request.

3D place names come from OpenStreetMap through public Overpass servers. They are not part of the Google tiles. The Labels control hides them. Names use `name:en` or `name:zh-Hant` when those tags exist, and the query is cached while you pan.

The browser key in `src/config.js` is restricted to `https://thwang40.github.io/*`. 3D tiles will not load from localhost; the 3D view explains that.

Regenerate `public/data/` with `python3 scripts/build-data.py` after refreshing the Natural Earth, CLDR, and World Bank downloads described at the top of that script.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` builds with base path `/world-globe/` and deploys the `dist/` folder from `main`. Pages is set to **GitHub Actions**. The live site is:

https://thwang40.github.io/world-globe/

## Layout

Triple, in the header next to Split, shows the flat map, Google Street View, and the 3D view together. Street View loads only after you stop moving and only at street zoom (about 15 or closer). Drag a pane header to reorder it, drag a divider to resize, and double-click a divider to reset. The order and widths are stored under `wge-triple`. Split stays the default.

Phones, foldables, tablets, and laptops share one layout. Below 980px the country notes sit in a bottom sheet with a control to show the map. Search, the language switch, and the map modes stay in the top bar. Below 700px, Split stacks the flat map above the 3D view, and the divider between them can be dragged up or down.

Hide details collapses the profile so the map panes use the full width. Drag the divider between the flat map and the 3D view, or between the 3D view and the profile, to resize them. Double-click a divider to reset it. Widths and the hidden state are stored under `wge-layout`.
