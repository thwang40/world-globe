import { clip, htmlToText } from "./format.js";

const memory = new Map();
const WEEK = 3 * 24 * 60 * 60 * 1000;

function cacheGet(key) {
  if (memory.has(key)) return memory.get(key);
  try {
    const raw = localStorage.getItem(`wge:${key}`);
    if (!raw) return null;
    const parsed = JSON.parse(raw);
    if (!parsed || Date.now() - parsed.t > WEEK) return null;
    memory.set(key, parsed.v);
    return parsed.v;
  } catch {
    return null;
  }
}

function cacheSet(key, value) {
  memory.set(key, value);
  try {
    localStorage.setItem(`wge:${key}`, JSON.stringify({ t: Date.now(), v: value }));
  } catch {
    /* quota or private mode */
  }
}

async function fetchJson(url, timeout = 12000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeout);
  try {
    const response = await fetch(url, {
      signal: controller.signal,
      headers: { Accept: "application/json" },
    });
    if (!response.ok) throw new Error(String(response.status));
    return await response.json();
  } finally {
    clearTimeout(timer);
  }
}

function wikiHost(locale) {
  return locale === "zh-TW" ? "zh.wikipedia.org" : "en.wikipedia.org";
}

function variant(locale) {
  return locale === "zh-TW" ? "&variant=zh-tw" : "";
}

function pageFromQuery(data) {
  const pages = data?.query?.pages;
  if (!pages) return null;
  const page = Object.values(pages)[0];
  // A missing page is `"missing": ""`, which is falsy, so test the key.
  if (!page || Object.prototype.hasOwnProperty.call(page, "missing")) return null;
  return page;
}

async function searchTitle(locale, query) {
  const url = `https://${wikiHost(locale)}/w/api.php?action=query&list=search&srsearch=${encodeURIComponent(query)}&srlimit=1&utf8=1&format=json&origin=*${variant(locale)}`;
  const data = await fetchJson(url);
  return data?.query?.search?.[0]?.title || "";
}

async function intro(locale, title) {
  const url = `https://${wikiHost(locale)}/w/api.php?action=query&format=json&origin=*&redirects=1&prop=extracts|pageimages|info&inprop=url&exintro=1&explaintext=1&piprop=thumbnail&pithumbsize=640&titles=${encodeURIComponent(title)}${variant(locale)}`;
  const data = await fetchJson(url);
  const page = pageFromQuery(data);
  if (!page) return null;
  return {
    title: page.title,
    lead: clip(page.extract || "", 780),
    thumbnail: page.thumbnail?.source || "",
    url: page.fullurl || "",
  };
}

async function sections(locale, title) {
  const url = `https://${wikiHost(locale)}/w/api.php?action=parse&format=json&origin=*&redirects=1&prop=sections&page=${encodeURIComponent(title)}${variant(locale)}`;
  const data = await fetchJson(url);
  return data?.parse?.sections || [];
}

async function sectionText(locale, title, index) {
  if (index == null) return "";
  const url = `https://${wikiHost(locale)}/w/api.php?action=parse&format=json&origin=*&redirects=1&prop=text&formatversion=2&section=${encodeURIComponent(index)}&page=${encodeURIComponent(title)}${variant(locale)}`;
  const data = await fetchJson(url);
  return clip(htmlToText(data?.parse?.text || ""), 900);
}

function findSection(list, patterns, maxLevel = 1) {
  return list.find((section) => Number(section.toclevel) <= maxLevel && patterns.some((pattern) => pattern.test(section.line || "")));
}

const HISTORY = [/history/i, /歷史/, /历史/];
const GEOGRAPHY = [/geography/i, /地理/];
const CLIMATE = [/climate/i, /氣候/, /气候/];

export async function loadArticle(locale, title, { history = true, geography = true } = {}) {
  const key = `wiki2:${locale}:${title}:${history}:${geography}`;
  const cached = cacheGet(key);
  if (cached) return cached;

  let page = await intro(locale, title).catch(() => null);
  if (!page) {
    const found = await searchTitle(locale, title).catch(() => "");
    if (found) page = await intro(locale, found).catch(() => null);
  }
  if (!page) return null;

  let historyText = "";
  let geographyText = "";
  if (history || geography) {
    const list = await sections(locale, page.title).catch(() => []);
    if (history) {
      const section = findSection(list, HISTORY, 1);
      historyText = section ? await sectionText(locale, page.title, section.index).catch(() => "") : "";
    }
    if (geography) {
      const geo = findSection(list, GEOGRAPHY, 1);
      const climate = findSection(list, CLIMATE, 2);
      const parts = await Promise.all([
        geo ? sectionText(locale, page.title, geo.index).catch(() => "") : "",
        climate && climate.index !== geo?.index ? sectionText(locale, page.title, climate.index).catch(() => "") : "",
      ]);
      geographyText = parts.filter(Boolean).join("\n\n");
    }
  }

  const article = { ...page, history: historyText, geography: geographyText };
  cacheSet(key, article);
  return article;
}

export async function reverseGeocode(lat, lng, locale = "en") {
  const lang = locale === "zh-TW" ? "local" : "en";
  const key = `geo:${lang}:${lat.toFixed(4)},${lng.toFixed(4)}`;
  const cached = cacheGet(key);
  if (cached) return cached;
  const langQuery = lang === "en" ? "&lang=en" : "";
  const data = await fetchJson(`https://photon.komoot.io/reverse?lat=${lat}&lon=${lng}${langQuery}`);
  const props = data?.features?.[0]?.properties;
  if (!props) return null;
  const street = [props.housenumber, props.street].filter(Boolean).join(" ");
  const parts = [props.district, props.city, props.state, props.postcode, props.country].filter(Boolean);
  const locality = [...new Set(parts)].join(", ");
  const result = {
    title: props.name || props.street || props.city || "",
    street,
    locality,
    wikiTitle: props.city || props.locality || props.name || "",
  };
  cacheSet(key, result);
  return result;
}

function normalizePhoto(feature) {
  const props = feature.properties || {};
  const assets = feature.assets || {};
  const picture = assets.sd?.href || assets.hd?.href || assets.thumb?.href || "";
  if (!picture) return null;
  return {
    id: feature.id,
    picture,
    thumb: assets.thumb?.href || picture,
    heading: props["view:azimuth"],
    datetime: props.datetime || "",
    author: props["geovisio:producer"] || "",
    license: props.license || "CC BY-SA",
    panorama: !props["pers:interior_orientation"],
  };
}

export async function nearestPhotos(lat, lng) {
  const key = `pano:${lat.toFixed(3)},${lng.toFixed(3)}`;
  const cached = cacheGet(key);
  if (cached) return cached;
  const radii = ["0-500", "0-3000", "0-20000"];
  let photos = [];
  for (const radius of radii) {
    const url = `https://api.panoramax.xyz/api/search?place_distance=${radius}&place_position=${lng},${lat}&limit=6`;
    const data = await fetchJson(url).catch(() => null);
    photos = (data?.features || []).map(normalizePhoto).filter(Boolean);
    if (photos.length) break;
  }
  cacheSet(key, photos);
  return photos;
}

export function streetViewUrl(lat, lng) {
  return `https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${lat},${lng}&fov=80`;
}

export function mapillaryUrl(lat, lng) {
  return `https://www.mapillary.com/app/?lat=${lat}&lng=${lng}&z=17`;
}
