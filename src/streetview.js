import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { getLocale } from "./i18n.js";

/**
 * Map Tiles API Street View Tiles, SKU 2A39-565F-B3B0, Essentials.
 * Free cap: 100,000 tile requests per month, then USD 2.00 per 1,000.
 * Session creation, panorama search, and metadata are not counted here.
 * Checked 2026-11-30.
 * https://developers.google.com/maps/documentation/tile/streetview
 * https://developers.google.com/maps/billing-and-pricing/pricing
 */
export const QUOTA_SV_FREE = 100_000;
export const QUOTA_SV_WARN_AT = 80_000;

const QUOTA_KEY = "wge-google-sv-quota";
const SESSION_KEY = "wge-google-sv-session";
const listeners = new Set();
let pendingTiles = 0;
let flushTimer = 0;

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

export function getStreetQuota() {
  const usage = readQuota();
  const count = usage.count + pendingTiles;
  return { ...usage, count, cap: QUOTA_SV_FREE, warnAt: QUOTA_SV_WARN_AT, warning: count >= QUOTA_SV_WARN_AT };
}

export function onStreetQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function emit() {
  const usage = getStreetQuota();
  listeners.forEach((listener) => listener(usage));
}

function flushTiles() {
  flushTimer = 0;
  if (!pendingTiles) return;
  const usage = readQuota();
  usage.count += pendingTiles;
  pendingTiles = 0;
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* ignore */
  }
  emit();
}

export function recordStreetTile() {
  pendingTiles += 1;
  if (pendingTiles >= 8) {
    clearTimeout(flushTimer);
    flushTiles();
    return;
  }
  if (!flushTimer) flushTimer = window.setTimeout(flushTiles, 800);
  emit();
}

window.addEventListener("pagehide", flushTiles);

function googleLocale(locale = getLocale()) {
  return locale === "zh-TW" ? { language: "zh-TW", region: "TW" } : { language: "en-US", region: "US" };
}

export async function ensureStreetSession(locale = getLocale()) {
  const { language, region } = googleLocale(locale);
  let cached = null;
  try {
    cached = JSON.parse(localStorage.getItem(SESSION_KEY) || "null");
  } catch {
    cached = null;
  }
  const expiryMs = Number(cached?.expiry) * 1000;
  if (cached?.session && cached.language === language && Number.isFinite(expiryMs) && expiryMs - Date.now() > 60 * 60 * 1000) {
    return cached.session;
  }
  const response = await fetch(`https://tile.googleapis.com/v1/createSession?key=${encodeURIComponent(GOOGLE_MAPS_API_KEY)}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ mapType: "streetview", language, region }),
  });
  if (!response.ok) throw new Error(await classify(response));
  const data = await response.json();
  if (!data?.session) throw new Error("generic");
  try {
    localStorage.setItem(SESSION_KEY, JSON.stringify({ session: data.session, expiry: data.expiry, language }));
  } catch {
    /* the token still works for this page */
  }
  return data.session;
}

async function classify(response) {
  try {
    const data = await response.json();
    const blob = `${data?.error?.status || ""} ${data?.error?.message || ""} ${(data?.error?.details || []).map((item) => item.reason || "").join(" ")}`;
    if (/referer|referrer|API_KEY_HTTP_REFERRER/i.test(blob)) return "referrer";
    if (/has not been used|is disabled|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED|ACCESS_DENIED|Permission denied/i.test(blob)) return "disabled";
  } catch {
    /* fall through */
  }
  if (response.status === 403) return "disabled";
  return "generic";
}

export function panoramaGrid(meta, zoom) {
  const scale = 2 ** (5 - zoom);
  const width = meta.imageWidth / scale;
  const height = meta.imageHeight / scale;
  return {
    zoom,
    width,
    height,
    tileWidth: meta.tileWidth,
    tileHeight: meta.tileHeight,
    tilesX: Math.ceil(width / meta.tileWidth),
    tilesY: Math.ceil(height / meta.tileHeight),
  };
}

export function chooseStreetZoom(meta) {
  for (const zoom of [2, 1, 0]) {
    const grid = panoramaGrid(meta, zoom);
    if (grid.tilesX * grid.tilesY <= 12) return zoom;
  }
  return 0;
}

export function streetTileUrl(session, panoId, zoom, x, y) {
  const params = new URLSearchParams({
    session,
    key: GOOGLE_MAPS_API_KEY,
    panoId,
  });
  return `https://tile.googleapis.com/v1/streetview/tiles/${zoom}/${x}/${y}?${params}`;
}

export async function streetMetadata(session, { lat, lng, panoId, radius = 50 } = {}) {
  const params = new URLSearchParams({ session, key: GOOGLE_MAPS_API_KEY });
  if (panoId) params.set("panoId", panoId);
  else {
    params.set("lat", String(lat));
    params.set("lng", String(lng));
    params.set("radius", String(radius));
  }
  const response = await fetch(`https://tile.googleapis.com/v1/streetview/metadata?${params}`);
  if (!response.ok) {
    if (response.status === 404) return null;
    throw new Error(await classify(response));
  }
  const data = await response.json();
  if (!data?.panoId || !data.imageWidth || !data.tileWidth) return null;
  return data;
}

export async function findStreetPano(session, lat, lng) {
  for (const radius of [50, 150, 400]) {
    const meta = await streetMetadata(session, { lat, lng, radius });
    if (meta) return meta;
  }
  return null;
}
