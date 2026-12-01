import { asset, haversine, normalize } from "./format.js";

export const store = {
  countries: [],
  cities: [],
  byId: new Map(),
  byIso3: new Map(),
  featuresById: new Map(),
  citiesByCountry: new Map(),
};

export async function loadData() {
  const [countries, cities, geo] = await Promise.all([
    fetch(asset("data/countries.json")).then((response) => response.json()),
    fetch(asset("data/cities.json")).then((response) => response.json()),
    fetch(asset("data/countries.geojson")).then((response) => response.json()),
  ]);

  store.countries = countries;
  store.cities = cities;
  store.byId = new Map(countries.map((country) => [country.id, country]));
  store.byIso3 = new Map(countries.filter((country) => country.iso3).map((country) => [country.iso3, country]));
  store.featuresById = new Map(geo.features.map((feature) => [feature.properties.id, feature]));
  store.citiesByCountry = new Map();

  for (const country of countries) {
    country.search = normalize(
      [country.name, country.official, country.nameZh, country.officialZh, country.iso2, country.iso3, ...(country.alt || []), ...(country.capital || [])].join(
        " ",
      ),
    );
  }

  for (const city of cities) {
    const country = store.byId.get(city.country);
    city.search = normalize([city.name, city.nameZh, country?.name, country?.nameZh].join(" "));
    if (!store.citiesByCountry.has(city.country)) store.citiesByCountry.set(city.country, []);
    store.citiesByCountry.get(city.country).push(city);
  }
}

function scoreCountry(country, query, tokens) {
  const name = normalize(country.name);
  const zh = country.nameZh || "";
  if (country.iso2.toLowerCase() === query || (country.iso3 || "").toLowerCase() === query) return 100;
  if (name.startsWith(query) || zh.startsWith(query)) return 92;
  const cjk = /[\u3400-\u9fff]/.test(query);
  if ((query.length >= 2 || cjk) && (name.includes(query) || zh.includes(query) || country.search.includes(query))) return 74;
  if (tokens.length > 1 && tokens.every((token) => country.search.includes(token))) return 64;
  if (tokens.some((token) => token.length >= 4 && (name.includes(token) || zh.includes(token) || country.search.includes(token)))) return 60;
  return 0;
}

function scoreCity(city, query) {
  const name = normalize(city.name);
  const zh = city.nameZh || "";
  if (name === query || zh === query) return 96;
  if (name.startsWith(query) || zh.startsWith(query)) return 82;
  const cjk = /[\u3400-\u9fff]/.test(query);
  if ((query.length >= 3 || cjk) && (name.includes(query) || zh.includes(query))) return 68;
  const tokens = query.split(" ").filter((token) => token.length >= 3 || /[\u3400-\u9fff]/.test(token));
  if (tokens.some((token) => name.startsWith(token) || zh.startsWith(token) || name.includes(token) || zh.includes(token))) return 62;
  return 0;
}

export function countryAtPoint(lat, lng) {
  for (const country of store.countries) {
    if (!country.hasShape || !bboxContains(country.bbox, lat, lng)) continue;
    const feature = store.featuresById.get(country.id);
    if (feature && geometryContains(feature.geometry, lng, lat)) return country;
  }
  let best = null;
  let bestKm = 280;
  for (const country of store.countries) {
    if (country.hasShape || country.lat == null) continue;
    const km = haversine(lat, lng, country.lat, country.lng);
    if (km < bestKm) {
      best = country;
      bestKm = km;
    }
  }
  return best;
}

function bboxContains(bbox, lat, lng) {
  if (!bbox) return true;
  const [west, south, east, north] = bbox;
  if (lat < south || lat > north) return false;
  if (west <= east) return lng >= west && lng <= east;
  return lng >= west || lng <= east;
}

function geometryContains(geometry, lng, lat) {
  if (!geometry) return false;
  if (geometry.type === "Polygon") return polygonContains(geometry.coordinates, lng, lat);
  if (geometry.type === "MultiPolygon") return geometry.coordinates.some((polygon) => polygonContains(polygon, lng, lat));
  return false;
}

function polygonContains(polygon, lng, lat) {
  if (!polygon.length || !ringContains(polygon[0], lng, lat)) return false;
  for (let hole = 1; hole < polygon.length; hole += 1) {
    if (ringContains(polygon[hole], lng, lat)) return false;
  }
  return true;
}

function ringContains(ring, lng, lat) {
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i, i += 1) {
    const [xi, yi] = ring[i];
    const [xj, yj] = ring[j];
    const crosses = yi > lat !== yj > lat;
    if (crosses && lng < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

export function searchPlaces(raw) {
  const query = normalize(raw);
  if (!query) return [];
  const tokens = query.split(" ").filter(Boolean);
  const countries = [];
  for (const country of store.countries) {
    const score = scoreCountry(country, query, tokens);
    if (score) countries.push({ type: "country", score, country });
  }
  countries.sort((a, b) => b.score - a.score || a.country.name.localeCompare(b.country.name));

  const cities = [];
  for (const city of store.cities) {
    const score = scoreCity(city, query);
    if (!score) continue;
    cities.push({ type: "city", score, city, country: store.byId.get(city.country) });
  }
  cities.sort((a, b) => b.score - a.score || (b.city.pop || 0) - (a.city.pop || 0));
  return [...countries.slice(0, 6), ...cities.slice(0, 5)];
}

export function borderNames(country, locale) {
  if (!country || country.borders == null) return null;
  return country.borders.map((code) => {
    const neighbor = store.byIso3.get(code);
    if (!neighbor) return code;
    return locale === "zh-TW" && neighbor.nameZh ? neighbor.nameZh : neighbor.name;
  });
}
