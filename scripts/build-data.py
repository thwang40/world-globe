#!/usr/bin/env python3
"""Build the bundled country, city, and globe datasets.

Sources (all keyless, redistributable):
- Natural Earth 110m admin-0 countries and 10m populated places (public domain)
- mledoze/countries, the open dataset behind REST Countries (ODbL)
- World Bank SP.POP.TOTL (most recent year)
- Unicode CLDR zh-Hant territory names

The live REST Countries v3 API was removed. v5 requires an API key, which this
static site cannot keep. The app therefore ships this snapshot and refreshes
narrative content from Wikipedia at runtime.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/wge-src")
WB_PATH = Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/wb.json")
CLDR_PATH = Path(sys.argv[3] if len(sys.argv) > 3 else "/tmp/territories.json")
OUT = ROOT / "public" / "data"

# Territories learners expect that are not separate shapes on the 110m globe
# and are not flagged independent in the country dataset.
EXTRA_IDS = {"HK", "MO", "GL"}

# ADM0_A3 values that are not ISO3 codes used by the country dataset.
A3_ALIASES = {
    "KOS": "XKX",
}


def load(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def round_coords(node, places=3):
    if isinstance(node, (int, float)):
        return node
    if node and isinstance(node[0], (int, float)):
        return [round(float(node[0]), places), round(float(node[1]), places)]
    return [round_coords(part, places) for part in node]


def walk_coords(node, xs, ys):
    if isinstance(node, (int, float)):
        return
    if node and isinstance(node[0], (int, float)):
        xs.append(float(node[0]))
        ys.append(float(node[1]))
        return
    for part in node:
        walk_coords(part, xs, ys)


def bbox_of(geometry):
    xs, ys = [], []
    walk_coords(geometry["coordinates"], xs, ys)
    if not xs:
        return None
    return [round(min(xs), 3), round(min(ys), 3), round(max(xs), 3), round(max(ys), 3)]


def valid_iso2(value):
    if not value or not isinstance(value, str):
        return None
    code = value.strip().upper()
    if len(code) == 2 and code.isalpha():
        return code
    return None


def iso2_from_feature(props):
    return valid_iso2(props.get("ISO_A2_EH")) or valid_iso2(props.get("ISO_A2"))


def native_names(country):
    names = []
    native = (country.get("name") or {}).get("native") or {}
    if isinstance(native, dict):
        for value in native.values():
            if isinstance(value, dict):
                names.extend([value.get("common") or "", value.get("official") or ""])
    return [name for name in names if name]


def currency_list(currencies):
    items = []
    for code, info in (currencies or {}).items():
        if not isinstance(info, dict):
            continue
        items.append(
            {
                "code": code,
                "name": info.get("name") or code,
                "symbol": info.get("symbol") or "",
            }
        )
    return items


def main():
    countries_raw = load(SRC / "countries.json")
    shapes = load(SRC / "ne_110m.geojson")
    places = load(SRC / "ne_10m_places.geojson")
    wb_meta, wb_rows = load(WB_PATH)
    cldr = load(CLDR_PATH)
    zh_names = cldr["main"]["zh-Hant"]["localeDisplayNames"]["territories"]

    by_iso2 = {}
    by_iso3 = {}
    for country in countries_raw:
        by_iso2[country["cca2"]] = country
        by_iso3[country["cca3"]] = country

    population = {}
    for row in wb_rows:
        if row.get("value"):
            population[row["country"]["id"]] = {
                "value": int(row["value"]),
                "year": int(row["date"]),
            }

    features = []
    used_iso2 = set()
    records = []

    for feature in shapes["features"]:
        props = feature["properties"]
        adm0 = props.get("ADM0_A3")
        iso3 = props.get("ISO_A3")
        if iso3 in (None, "-99"):
            iso3 = A3_ALIASES.get(adm0, adm0)
        iso2 = iso2_from_feature(props)
        source = None
        if iso2 and iso2 in by_iso2:
            source = by_iso2[iso2]
        elif iso3 in by_iso3:
            source = by_iso3[iso3]
            iso2 = iso2 or source["cca2"]
        if not iso2:
            iso2 = adm0  # Somaliland, Northern Cyprus
        if iso2 in used_iso2:
            continue
        used_iso2.add(iso2)
        geometry = {
            "type": feature["geometry"]["type"],
            "coordinates": round_coords(feature["geometry"]["coordinates"]),
        }
        record = make_record(iso2, source, props, zh_names, population)
        record["bbox"] = bbox_of(geometry)
        record["hasShape"] = True
        records.append(record)
        features.append(
            {
                "type": "Feature",
                "properties": {
                    "id": record["id"],
                    "name": record["name"],
                    "nameZh": record["nameZh"],
                },
                "geometry": geometry,
            }
        )

    for country in countries_raw:
        iso2 = country["cca2"]
        if iso2 in used_iso2:
            continue
        keep = bool(country.get("independent")) or bool(country.get("unMember")) or iso2 in EXTRA_IDS
        if not keep or not country.get("latlng"):
            continue
        record = make_record(iso2, country, None, zh_names, population)
        record["bbox"] = None
        record["hasShape"] = False
        records.append(record)
        used_iso2.add(iso2)

    records.sort(key=lambda item: item["name"])
    by_id = {item["id"]: item for item in records}

    adm_to_id = {}
    for feature in shapes["features"]:
        props = feature["properties"]
        iso2 = iso2_from_feature(props) or props.get("ADM0_A3")
        # Prefer the id we actually kept.
        if iso2 in by_id:
            adm_to_id[props.get("ADM0_A3")] = iso2
            continue
        iso3 = props.get("ISO_A3")
        if iso3 in (None, "-99"):
            iso3 = A3_ALIASES.get(props.get("ADM0_A3"), props.get("ADM0_A3"))
        source = by_iso3.get(iso3) or by_iso2.get(iso2)
        if source and source["cca2"] in by_id:
            adm_to_id[props.get("ADM0_A3")] = source["cca2"]

    # Places whose country was matched only through the dataset, not a polygon.
    for country in records:
        if country["iso3"]:
            adm_to_id.setdefault(country["iso3"], country["id"])

    grouped = defaultdict(list)
    for feature in places["features"]:
        props = feature["properties"]
        country_id = adm_to_id.get(props.get("ADM0_A3"))
        if not country_id and valid_iso2(props.get("ISO_A2")) in by_id:
            country_id = valid_iso2(props.get("ISO_A2"))
        if not country_id:
            continue
        pop = int(props.get("POP_MAX") or 0)
        name = props.get("NAMEASCII") or props.get("NAME") or ""
        if not name:
            continue
        grouped[country_id].append(
            {
                "id": f"p{props.get('NE_ID')}",
                "country": country_id,
                "name": name,
                "nameZh": props.get("NAME_ZHT") or props.get("NAME_ZH") or "",
                "lat": round(float(props.get("LATITUDE")), 4),
                "lng": round(float(props.get("LONGITUDE")), 4),
                "pop": pop,
                "capital": int(props.get("ADM0CAP") or 0) == 1,
                "wikidata": props.get("WIKIDATAID") or "",
            }
        )

    cities = []
    for country_id, items in grouped.items():
        chosen = pick_cities(items)
        country = by_id[country_id]
        capital = next((city for city in chosen if city["capital"]), None)
        if capital is None:
            targets = [item.lower() for item in country.get("capital") or []]
            for city in chosen:
                if city["name"].lower() in targets:
                    city["capital"] = True
                    capital = city
                    break
        if capital is None:
            for city in chosen:
                if city["name"].lower() == country["name"].lower():
                    city["capital"] = True
                    capital = city
                    break
        if capital is None and len(chosen) == 1:
            chosen[0]["capital"] = True
            capital = chosen[0]
        if capital and country.get("capital"):
            known = {city["name"].lower() for city in chosen}
            if country["capital"][0].lower() not in known:
                country["capital"] = [capital["name"]]
        elif capital and not country.get("capital"):
            country["capital"] = [capital["name"]]
        if not country.get("population") and capital and capital.get("pop"):
            country["population"] = capital["pop"]
            country["populationYear"] = 2019
            country["populationSource"] = "natural-earth"
        if capital:
            country["capitalLat"] = capital["lat"]
            country["capitalLng"] = capital["lng"]
            country["capitalId"] = capital["id"]
        cities.extend(chosen)

    # Countries with a named capital but no Natural Earth point get a coarse pin
    # at the country latitude/longitude so the cities list is never empty.
    have = {city["country"] for city in cities}
    for country in records:
        if country["id"] in have or not country.get("capital"):
            continue
        city = {
            "id": f"cap-{country['id']}",
            "country": country["id"],
            "name": country["capital"][0],
            "nameZh": "",
            "lat": country["lat"],
            "lng": country["lng"],
            "pop": 0,
            "capital": True,
            "wikidata": "",
            "approximate": True,
        }
        country["capitalId"] = city["id"]
        country["capitalLat"] = city["lat"]
        country["capitalLng"] = city["lng"]
        cities.append(city)

    cities.sort(key=lambda city: (city["country"], not city["capital"], -city["pop"], city["name"]))

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "countries.json").write_text(
        json.dumps(records, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    (OUT / "cities.json").write_text(
        json.dumps(cities, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    (OUT / "countries.geojson").write_text(
        json.dumps({"type": "FeatureCollection", "features": features}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    (OUT / "meta.json").write_text(
        json.dumps(
            {
                "generated": "2026-11-30",
                "countries": len(records),
                "shapes": len(features),
                "cities": len(cities),
                "population": "World Bank SP.POP.TOTL, most recent year (dataset updated "
                + str(wb_meta.get("lastupdated"))
                + "). Missing values use Natural Earth POP_EST.",
                "countriesDataset": "mledoze/countries (REST Countries open data)",
                "citiesDataset": "Natural Earth 10m populated places",
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"countries {len(records)} shapes {len(features)} cities {len(cities)}")
    for sample in ("TW", "JP", "FR", "NO", "XK", "US", "SG", "VA", "HK"):
        row = by_id.get(sample)
        if not row:
            print(" MISSING", sample)
            continue
        n_cities = sum(1 for city in cities if city["country"] == sample)
        print(
            f" {sample} {row['name']} / {row['nameZh']} pop={row.get('population')} "
            f"{row.get('populationSource')} {row.get('populationYear')} cities={n_cities} "
            f"shape={row['hasShape']} capital={row.get('capital')}"
        )


def make_record(iso2, source, props, zh_names, population):
    props = props or {}
    source = source or {}
    name_block = source.get("name") or {}
    name = name_block.get("common") or props.get("NAME") or props.get("ADMIN") or iso2
    official = name_block.get("official") or props.get("FORMAL_EN") or name
    zho = (source.get("translations") or {}).get("zho") or {}
    # CLDR zh-Hant is Traditional Chinese. A few territory names are the long
    # official form; keep that as the official name and show the common name.
    # The dataset's zho official names are often Simplified, so keep one only
    # when it does not use common Simplified-only characters.
    common_zh = {"HK": "香港", "MO": "澳門"}
    simplified_hints = set("国门东岛湾尔兰亚卢韦冈乌贝车长马万与时对发经华汉")
    official_source = zho.get("official") or ""
    official_zh = (
        zh_names.get(iso2)
        if iso2 in common_zh
        else ("" if any(char in simplified_hints for char in official_source) else official_source)
    )
    name_zh = common_zh.get(iso2) or zh_names.get(iso2) or props.get("NAME_ZHT") or ""
    latlng = source.get("latlng") or [props.get("LABEL_Y"), props.get("LABEL_X")]
    lat = latlng[0] if latlng and latlng[0] is not None else None
    lng = latlng[1] if latlng and len(latlng) > 1 and latlng[1] is not None else None
    wb = population.get(iso2)
    if wb:
        pop = wb["value"]
        pop_year = wb["year"]
        pop_source = "worldbank"
    else:
        raw_pop = props.get("POP_EST")
        pop = int(raw_pop) if raw_pop else None
        pop_year = int(props["POP_YEAR"]) if props.get("POP_YEAR") else None
        pop_source = "natural-earth" if pop else None
    alts = list(source.get("altSpellings") or [])
    alts.extend(native_names(source))
    return {
        "id": iso2,
        "iso2": iso2 if len(iso2) == 2 else "",
        "iso3": source.get("cca3") or (props.get("ISO_A3") if props.get("ISO_A3") not in (None, "-99") else props.get("ADM0_A3") or ""),
        "name": name,
        "official": official,
        "nameZh": name_zh,
        "officialZh": official_zh,
        "alt": [item for item in alts if item and item not in (name, official)],
        "capital": source.get("capital") or [],
        "region": source.get("region") or props.get("CONTINENT") or "",
        "subregion": source.get("subregion") or props.get("SUBREGION") or "",
        "area": source.get("area") or None,
        "population": pop,
        "populationYear": pop_year,
        "populationSource": pop_source,
        "languages": list((source.get("languages") or {}).values()),
        "currencies": currency_list(source.get("currencies")),
        "borders": source.get("borders") if source.get("borders") is not None else None,
        "lat": None if lat is None else round(float(lat), 4),
        "lng": None if lng is None else round(float(lng), 4),
        "landlocked": bool(source.get("landlocked")) if source else None,
        "independent": source.get("independent"),
        "unMember": source.get("unMember"),
        "flag": source.get("flag") or "",
        "wikidata": props.get("WIKIDATAID") or "",
        "bbox": None,
        "hasShape": False,
        "capitalLat": None,
        "capitalLng": None,
        "capitalId": None,
    }


def pick_cities(items):
    capitals = [dict(city) for city in items if city["capital"]]
    rest = sorted((city for city in items if not city["capital"]), key=lambda city: (-city["pop"], city["name"]))
    chosen = []
    seen = set()

    def add(city):
        key = city["name"].lower()
        if key in seen:
            return
        seen.add(key)
        chosen.append(dict(city))

    for city in capitals:
        add(city)
    for city in rest:
        if len(chosen) >= 12:
            break
        if city["pop"] >= 100000 or len(chosen) < 4:
            add(city)
    if not chosen and rest:
        add(rest[0])
    chosen.sort(key=lambda city: (not city["capital"], -city["pop"], city["name"]))
    return chosen[:12]


if __name__ == "__main__":
    main()
