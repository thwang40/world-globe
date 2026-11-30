import { asset, normalize } from "./format.js";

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
  return 0;
}

function scoreCity(city, query) {
  const name = normalize(city.name);
  const zh = city.nameZh || "";
  if (name === query || zh === query) return 96;
  if (name.startsWith(query) || zh.startsWith(query)) return 82;
  const cjk = /[\u3400-\u9fff]/.test(query);
  if ((query.length >= 3 || cjk) && (name.includes(query) || zh.includes(query))) return 68;
  return 0;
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
