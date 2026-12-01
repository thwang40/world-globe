import { GOOGLE_MAPS_API_KEY } from "./config.js";

/**
 * Geocoding API, SKU BAC8-4E68-E261, Essentials.
 * Free cap: 10,000 requests per month, then USD 5.00 per 1,000.
 * Cached lookups are not requested again. Checked 2026-11-30.
 * https://developers.google.com/maps/billing-and-pricing/pricing
 */
export const QUOTA_GEO_FREE = 10_000;
export const QUOTA_GEO_WARN_AT = 8_000;

const QUOTA_KEY = "wge-google-geo-quota";
const CACHE_KEY = "wge-geo-cache";
const listeners = new Set();
const inflight = new Map();

function monthId(date = new Date()) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}`;
}

function readQuota() {
  const month = monthId();
  try {
    const parsed = JSON.parse(localStorage.getItem(QUOTA_KEY) || "null");
    if (parsed && parsed.month === month && Number.isFinite(parsed.count)) {
      return { month, count: Math.max(0, Math.floor(parsed.count)) };
    }
  } catch {
    /* ignore */
  }
  return { month, count: 0 };
}

function writeQuota(usage) {
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* ignore */
  }
}

export function getGeoQuota() {
  const usage = readQuota();
  return { ...usage, cap: QUOTA_GEO_FREE, warnAt: QUOTA_GEO_WARN_AT, warning: usage.count >= QUOTA_GEO_WARN_AT };
}

export function onGeoQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function bump() {
  const usage = readQuota();
  usage.count += 1;
  writeQuota(usage);
  const next = getGeoQuota();
  listeners.forEach((listener) => listener(next));
  return next;
}

function readCache() {
  try {
    const parsed = JSON.parse(localStorage.getItem(CACHE_KEY) || "null");
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

function writeCache(cache) {
  try {
    localStorage.setItem(CACHE_KEY, JSON.stringify(cache));
  } catch {
    /* ignore */
  }
}

function cacheKey(lat, lng, locale) {
  return `${locale === "zh-TW" ? "zh-TW" : "en"}:${lat.toFixed(4)},${lng.toFixed(4)}`;
}

function classify(data, statusCode) {
  const blob = `${data?.status || ""} ${data?.error_message || ""} ${data?.error?.message || ""} ${data?.error?.status || ""}`;
  if (/cannot be used with this API|referer restrictions/i.test(blob)) return "webrestriction";
  if (/referer|referrer|API_KEY_HTTP_REFERRER/i.test(blob)) return "referrer";
  if (/has not been used|is disabled|REQUEST_DENIED|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED|ACCESS_DENIED|Permission denied/i.test(blob)) return "disabled";
  if (statusCode === 403) return "disabled";
  return "generic";
}

export async function googleReverse(lat, lng, locale = "en") {
  const key = cacheKey(lat, lng, locale);
  const cached = readCache()[key];
  if (cached?.formatted && Date.now() - cached.t < 30 * 24 * 60 * 60 * 1000) return cached.value;
  if (inflight.has(key)) return inflight.get(key);
  const job = request(lat, lng, locale, key).finally(() => inflight.delete(key));
  inflight.set(key, job);
  return job;
}

async function request(lat, lng, locale, key) {
  const language = locale === "zh-TW" ? "zh-TW" : "en";
  const response = await fetch(`https://geocode.googleapis.com/v4/geocode/location/${lat},${lng}?languageCode=${encodeURIComponent(language)}`, {
    headers: { "X-Goog-Api-Key": GOOGLE_MAPS_API_KEY },
  });
  const data = await response.json().catch(() => ({}));
  const results = data.results || [];
  const best = results.find((item) => item.addressComponents?.some((part) => part.types?.includes("route"))) || results[0];
  if (response.ok && best?.formattedAddress) {
    bump();
    const result = shape(best);
    const cache = readCache();
    cache[key] = { t: Date.now(), value: result, formatted: result.formatted };
    writeCache(cache);
    return result;
  }
  if (response.ok && !results.length) {
    bump();
    return null;
  }
  throw new Error(classify(data, response.status));
}

function shape(result) {
  const components = result.addressComponents || [];
  const pick = (...types) => components.find((item) => types.some((type) => item.types?.includes(type)))?.longText || "";
  const locality = pick("locality", "postal_town", "administrative_area_level_2", "administrative_area_level_1");
  return {
    formatted: result.formattedAddress,
    title: pick("point_of_interest", "premise", "route") || locality,
    street: [pick("street_number"), pick("route")].filter(Boolean).join(" "),
    locality,
    wikiTitle: locality,
  };
}
