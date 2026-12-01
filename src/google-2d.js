import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { getLocale } from "./i18n.js";

/**
 * Map Tiles API: 2D Map Tiles, SKU 0164-F76D-680A, Essentials category.
 * Free cap: 100,000 tile requests per month. After that, USD 0.60 per 1,000
 * up to 1,000,000. Session and viewport calls are not billable tile requests.
 *
 * Sources, checked 2026-11-30:
 * https://developers.google.com/maps/billing-and-pricing/pricing
 * https://developers.google.com/maps/billing-and-pricing/pricing-categories
 * https://developers.google.com/maps/documentation/tile/usage-and-billing
 * https://developers.google.com/maps/documentation/tile/session_tokens
 */
export const QUOTA_2D_FREE = 100_000;
export const QUOTA_2D_WARN_AT = 80_000;

const QUOTA_KEY = "wge-google-2d-quota";
const SESSION_KEY = "wge-google-2d-sessions";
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
    /* ignore a broken value */
  }
  return { month, count: 0 };
}

function writeQuota(usage) {
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* private mode or a full disk */
  }
}

export function get2dQuota() {
  const usage = readQuota();
  const count = usage.count + pendingTiles;
  return {
    ...usage,
    count,
    cap: QUOTA_2D_FREE,
    warnAt: QUOTA_2D_WARN_AT,
    warning: count >= QUOTA_2D_WARN_AT,
  };
}

export function on2dQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function emitQuota() {
  const usage = get2dQuota();
  listeners.forEach((listener) => listener(usage));
}

function flushTiles() {
  flushTimer = 0;
  if (!pendingTiles) return;
  const usage = readQuota();
  usage.count += pendingTiles;
  pendingTiles = 0;
  writeQuota(usage);
  emitQuota();
}

/** Count one successful 2D tile response. Failures are not counted. */
export function record2dTile() {
  pendingTiles += 1;
  if (pendingTiles >= 25) {
    clearTimeout(flushTimer);
    flushTiles();
    return;
  }
  if (!flushTimer) flushTimer = window.setTimeout(flushTiles, 1200);
  emitQuota();
}

window.addEventListener("pagehide", flushTiles);

function readSessions() {
  try {
    const parsed = JSON.parse(localStorage.getItem(SESSION_KEY) || "null");
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

function googleLocale(locale = getLocale()) {
  if (locale === "zh-TW") return { language: "zh-TW", region: "TW" };
  return { language: "en", region: "US" };
}

function sessionKey(kind, locale) {
  const { language } = googleLocale(locale);
  return `${kind}:${language}`;
}

export async function ensureGoogleSession(kind, locale = getLocale()) {
  const mapType = kind === "hybrid" ? "satellite" : "roadmap";
  const key = sessionKey(kind, locale);
  const cached = readSessions()[key];
  const expiryMs = Number(cached?.expiry) * 1000;
  if (cached?.session && Number.isFinite(expiryMs) && expiryMs - Date.now() > 60 * 60 * 1000) {
    return cached.session;
  }
  const { language, region } = googleLocale(locale);
  const body = { mapType, language, region };
  if (kind === "coverage") body.layerTypes = ["layerStreetview"];
  else if (kind === "hybrid") body.layerTypes = ["layerRoadmap"];
  const response = await fetch(`https://tile.googleapis.com/v1/createSession?key=${encodeURIComponent(GOOGLE_MAPS_API_KEY)}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(`Google map session ${response.status}`);
  const data = await response.json();
  if (!data?.session) throw new Error("Google map session was empty");
  const sessions = readSessions();
  sessions[key] = { session: data.session, expiry: data.expiry };
  try {
    localStorage.setItem(SESSION_KEY, JSON.stringify(sessions));
  } catch {
    /* the token still works for this page */
  }
  return data.session;
}

export async function fetchGoogleCopyright(session, bounds, zoom) {
  if (!session || !bounds) return "";
  const params = new URLSearchParams({
    session,
    key: GOOGLE_MAPS_API_KEY,
    zoom: String(Math.max(0, Math.round(zoom || 0))),
    north: String(bounds.getNorth()),
    south: String(bounds.getSouth()),
    east: String(bounds.getEast()),
    west: String(bounds.getWest()),
  });
  const response = await fetch(`https://tile.googleapis.com/tile/v1/viewport?${params}`);
  if (!response.ok) return "";
  const data = await response.json();
  return typeof data?.copyright === "string" ? data.copyright : "";
}
