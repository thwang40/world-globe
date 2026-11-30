# World Globe Explorer

A static atlas for learning about the world's countries and cities. Spin a 3D globe, open a country, and switch between a flat map, street-level photos, and a 3D view with terrain and buildings.

The interface is English by default. Traditional Chinese (`zh-TW`) is included and can be extended from `src/i18n.js`. The site is only static files: no server and no API keys.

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
| Flat map | [OpenFreeMap](https://openfreemap.org/) Liberty | OpenStreetMap data, no key. |
| 3D terrain | [Mapterhorn](https://mapterhorn.com/) | Terrarium elevation. Buildings come from the OpenFreeMap style at street zoom. |
| Street photos | [Panoramax](https://panoramax.fr/) | Public street-level photos when any exist within about 20 km. |
| Street View | Google Maps URLs | Opens in a new tab. No key. |
| Flags | [flagcdn](https://flagcdn.com/) | |

The old REST Countries API (`/v3.1`) now returns a deprecation error, and version 5 requires an API key. This site bundles the open dataset instead and refreshes narrative text from Wikipedia in the browser.

Google's old keyless Street View embed (`output=svembed`) currently returns 404, and the maps site sends `X-Frame-Options: SAMEORIGIN`, so a panorama cannot be embedded without a key. Street mode shows a Panoramax photo when one exists and always offers **Open Google Street View**.

Regenerate `public/data/` with `python3 scripts/build-data.py` after refreshing the Natural Earth, CLDR, and World Bank downloads described at the top of that script.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` builds with base path `/world-globe/` and deploys the `dist/` folder. In the repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions**. The live site is then:

https://thwang40.github.io/world-globe/

This environment cannot turn that setting on through the GitHub API. Until it is set, pushing to `main` will not publish the site.

## Layout

Phones, foldables, tablets, and laptops share one layout. Below 980px the country notes sit in a bottom sheet with a control to show the map. Search, the language switch, and the map modes stay in the top bar.
