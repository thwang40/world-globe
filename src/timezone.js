import tzLookup from "tz-lookup";
import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { getLocale, t } from "./i18n.js";

/**
 * Time Zone API, SKU 91DF-9B59-4BBD, Essentials.
 * Free cap: 10,000 requests per month, then USD 5.00 per 1,000.
 * One lookup per location is cached; the clock then runs locally.
 * Checked 2026-11-30.
 * https://developers.google.com/maps/billing-and-pricing/pricing
 */
export const QUOTA_TZ_FREE = 10_000;
export const QUOTA_TZ_WARN_AT = 8_000;

const QUOTA_KEY = "wge-google-tz-quota";
const CACHE_KEY = "wge-tz-cache";
const listeners = new Set();
const inflight = new Map();
const localZones = new Map();
let timer = 0;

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

export function getTzQuota() {
  const usage = readQuota();
  return { ...usage, cap: QUOTA_TZ_FREE, warnAt: QUOTA_TZ_WARN_AT, warning: usage.count >= QUOTA_TZ_WARN_AT };
}

export function onTzQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function bump() {
  const usage = readQuota();
  usage.count += 1;
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* ignore */
  }
  const next = getTzQuota();
  listeners.forEach((listener) => listener(next));
}

function readCache() {
  try {
    const parsed = JSON.parse(localStorage.getItem(CACHE_KEY) || "null");
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

function pointKey(lat, lng) {
  return `${lat.toFixed(2)},${lng.toFixed(2)}`;
}

function classify(data, statusCode) {
  const blob = `${data?.status || ""} ${data?.errorMessage || ""} ${data?.error_message || ""}`;
  if (/cannot be used with this API|referer restrictions/i.test(blob)) return "webrestriction";
  if (/referer|referrer/i.test(blob)) return "referrer";
  if (/REQUEST_DENIED|has not been used|is disabled|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED|ACCESS_DENIED|Permission denied/i.test(blob)) return "disabled";
  if (statusCode === 403) return "disabled";
  return "generic";
}

export async function lookupTimeZone(lat, lng) {
  const key = pointKey(lat, lng);
  const cached = readCache()[key];
  if (cached?.timeZoneId && Date.now() - cached.t < 30 * 24 * 60 * 60 * 1000) return cached.timeZoneId;
  if (localZones.has(key)) return localZones.get(key);
  if (inflight.has(key)) return inflight.get(key);
  const job = request(lat, lng, key).catch((error) => {
    if (String(error?.message) !== "webrestriction") throw error;
    const zone = localZone(lat, lng);
    localZones.set(key, zone);
    return zone;
  }).finally(() => inflight.delete(key));
  inflight.set(key, job);
  return job;
}

function localZone(lat, lng) {
  try {
    return tzLookup(lat, lng) || "";
  } catch {
    return "";
  }
}

async function request(lat, lng, key) {
  const params = new URLSearchParams({
    location: `${lat},${lng}`,
    timestamp: String(Math.floor(Date.now() / 1000)),
    language: getLocale() === "zh-TW" ? "zh-TW" : "en",
    key: GOOGLE_MAPS_API_KEY,
  });
  const response = await fetch(`https://maps.googleapis.com/maps/api/timezone/json?${params}`);
  const data = await response.json().catch(() => ({}));
  if (data.status === "OK" && data.timeZoneId) {
    bump();
    const cache = readCache();
    cache[key] = { t: Date.now(), timeZoneId: data.timeZoneId };
    try {
      localStorage.setItem(CACHE_KEY, JSON.stringify(cache));
    } catch {
      /* ignore */
    }
    return data.timeZoneId;
  }
  if (data.status === "ZERO_RESULTS") {
    bump();
    return "";
  }
  throw new Error(classify(data, response.status));
}

function offsetMinutes(timeZone, date) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone,
    hourCycle: "h23",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  }).formatToParts(date);
  const pick = (type) => Number(parts.find((part) => part.type === type)?.value || 0);
  const asUtc = Date.UTC(pick("year"), pick("month") - 1, pick("day"), pick("hour"), pick("minute"), pick("second"));
  return Math.round((asUtc - date.getTime()) / 60000);
}

function gapLabel(minutes) {
  const sign = minutes < 0 ? -1 : 1;
  const abs = Math.abs(minutes);
  const hours = Math.floor(abs / 60);
  const mins = abs % 60;
  const bits = [];
  if (hours) bits.push(t(hours === 1 ? "clockHour" : "clockHours", { n: hours }));
  if (mins) bits.push(t(mins === 1 ? "clockMinute" : "clockMinutes", { n: mins }));
  const gap = bits.join(" ");
  if (!gap) return t("clockSame");
  return t(sign > 0 ? "clockAhead" : "clockBehind", { gap });
}

export function formatClock(timeZoneId, locale = getLocale(), date = new Date()) {
  const loc = locale === "zh-TW" ? "zh-Hant-TW" : "en";
  const time = new Intl.DateTimeFormat(loc, { timeZone: timeZoneId, hour: "numeric", minute: "2-digit" }).format(date);
  const name = new Intl.DateTimeFormat(loc, { timeZone: timeZoneId, timeZoneName: "long" })
    .formatToParts(date)
    .find((part) => part.type === "timeZoneName")?.value || timeZoneId;
  let versus = "";
  try {
    versus = gapLabel(offsetMinutes(timeZoneId, date) - offsetMinutes("Asia/Taipei", date));
  } catch {
    versus = "";
  }
  return [time, name, versus].filter(Boolean).join(" · ");
}

export function clockMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "disabled") return t("clockDisabled");
  if (kind === "referrer") return t("clockReferrer");
  return t("clockFail");
}

export function bindClocks(root = document) {
  root.querySelectorAll("[data-clock]").forEach((node) => {
    void paintClock(node);
  });
  if (!timer) timer = window.setInterval(() => bindClocks(document), 30000);
}

async function paintClock(node) {
  const lat = Number(node.dataset.lat);
  const lng = Number(node.dataset.lng);
  if (!Number.isFinite(lat) || !Number.isFinite(lng)) return;
  const locale = getLocale();
  node.dataset.locale = locale;
  try {
    const zone = await lookupTimeZone(lat, lng);
    if (!node.isConnected || getLocale() !== locale) return;
    node.textContent = zone ? formatClock(zone, locale) : t("clockNone");
  } catch (error) {
    if (getLocale() !== locale) return;
    node.textContent = clockMessage(error);
  }
}
