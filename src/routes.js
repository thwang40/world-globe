import { GOOGLE_MAPS_API_KEY } from "./config.js";

/**
 * Routes API Compute Routes, checked 2026-11-30.
 * https://developers.google.com/maps/billing-and-pricing/pricing
 * https://developers.google.com/maps/billing-and-pricing/sku-details/routes
 *
 * Drive, transit, walk, and bicycle without traffic stay on
 * Compute Routes Essentials, SKU 9EFF-679A-9B16, 10,000 free requests a month.
 * Traffic-aware routing is Pro, so it is not requested.
 * Two-wheeler routing is Enterprise, SKU 6EBD-08E5-319A, 1,000 free a month.
 */
export const ROUTES_ESSENTIALS_FREE = 10_000;
export const ROUTES_ENTERPRISE_FREE = 1_000;

const QUOTA_KEY = "wge-google-routes-quota";
const listeners = new Set();
const FIELD_MASK = [
  "routes.duration",
  "routes.distanceMeters",
  "routes.description",
  "routes.routeLabels",
  "routes.polyline.encodedPolyline",
  "routes.localizedValues.duration.text",
  "routes.localizedValues.distance.text",
  "routes.legs.steps.travelMode",
  "routes.legs.steps.navigationInstruction.instructions",
  "routes.legs.steps.localizedValues.distance.text",
  "routes.legs.steps.localizedValues.staticDuration.text",
  "routes.legs.steps.transitDetails.transitLine.nameShort",
  "routes.legs.steps.transitDetails.transitLine.vehicle.type",
  "routes.legs.steps.transitDetails.stopDetails.arrivalStop.name",
  "routes.legs.steps.transitDetails.stopDetails.departureStop.name",
].join(",");

function monthId(date = new Date()) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}`;
}

function readQuota() {
  const month = monthId();
  try {
    const parsed = JSON.parse(localStorage.getItem(QUOTA_KEY) || "null");
    if (parsed && parsed.month === month) {
      return { month, essentials: parsed.essentials || 0, enterprise: parsed.enterprise || 0 };
    }
  } catch {
    /* ignore */
  }
  return { month, essentials: 0, enterprise: 0 };
}

function writeQuota(usage) {
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* ignore */
  }
}

export function getRoutesQuota() {
  const usage = readQuota();
  return {
    ...usage,
    essentialsCap: ROUTES_ESSENTIALS_FREE,
    enterpriseCap: ROUTES_ENTERPRISE_FREE,
    essentialsWarn: usage.essentials >= ROUTES_ESSENTIALS_FREE * 0.8,
    enterpriseWarn: usage.enterprise >= ROUTES_ENTERPRISE_FREE * 0.8,
  };
}

export function onRoutesQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function bump(kind) {
  const usage = readQuota();
  usage[kind] += 1;
  writeQuota(usage);
  const next = getRoutesQuota();
  listeners.forEach((listener) => listener(next));
}

export function decodePolyline(encoded) {
  const coords = [];
  let index = 0;
  let lat = 0;
  let lng = 0;
  while (index < encoded.length) {
    let shift = 0;
    let result = 0;
    let byte = 0;
    do {
      byte = encoded.charCodeAt(index++) - 63;
      result |= (byte & 0x1f) << shift;
      shift += 5;
    } while (byte >= 0x20);
    lat += result & 1 ? ~(result >> 1) : result >> 1;
    shift = 0;
    result = 0;
    do {
      byte = encoded.charCodeAt(index++) - 63;
      result |= (byte & 0x1f) << shift;
      shift += 5;
    } while (byte >= 0x20);
    lng += result & 1 ? ~(result >> 1) : result >> 1;
    coords.push([lng / 1e5, lat / 1e5]);
  }
  return coords;
}

function endpoint(point) {
  if (point.placeId) return { placeId: point.placeId };
  return { location: { latLng: { latitude: point.lat, longitude: point.lng } } };
}

export async function computeRoutes(origin, destination, mode, language, { intermediates = [], schedule = null } = {}) {
  const travelMode = mode === "two" ? "TWO_WHEELER" : mode.toUpperCase();
  const body = {
    origin: endpoint(origin),
    destination: endpoint(destination),
    travelMode,
    computeAlternativeRoutes: true,
    languageCode: language === "zh-TW" ? "zh-TW" : "en",
    units: "METRIC",
  };
  const stops = intermediates.filter((stop) => stop?.lat != null);
  if (stops.length) body.intermediates = stops.map(endpoint);
  // departureTime on DRIVE requires traffic-aware routing, which is a Pro SKU.
  // Transit can take a time and stay on Essentials.
  if (travelMode === "TRANSIT" && schedule?.time && schedule.kind === "depart") body.departureTime = schedule.time;
  if (travelMode === "TRANSIT" && schedule?.time && schedule.kind === "arrive") body.arrivalTime = schedule.time;
  const response = await fetch("https://routes.googleapis.com/directions/v2:computeRoutes", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-Goog-Api-Key": GOOGLE_MAPS_API_KEY,
      "X-Goog-FieldMask": FIELD_MASK,
    },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    const kind = await routeError(response);
    throw new Error(kind);
  }
  const data = await response.json();
  const routes = (data.routes || []).slice(0, 3).map((route, index) => ({
    duration: route.localizedValues?.duration?.text || formatDuration(route.duration),
    durationSeconds: seconds(route.duration),
    distance: route.localizedValues?.distance?.text || formatDistance(route.distanceMeters),
    description: route.description || "",
    labels: route.routeLabels || [],
    fastest: index === 0 || (route.routeLabels || []).includes("FASTEST") || (route.routeLabels || []).includes("DEFAULT_ROUTE"),
    path: decodePolyline(route.polyline?.encodedPolyline || ""),
    transit: transitSummary(route),
    steps: stepsOf(route),
  })).filter((route) => route.path.length > 1);
  if (!routes.length) throw new Error("none");
  bump(travelMode === "TWO_WHEELER" ? "enterprise" : "essentials");
  return routes;
}

function seconds(value) {
  const parsed = Number(String(value || "").replace(/s$/, ""));
  return Number.isFinite(parsed) ? parsed : Number.POSITIVE_INFINITY;
}

function stepsOf(route) {
  const steps = [];
  for (const leg of route.legs || []) {
    for (const step of leg.steps || []) {
      const line = step.transitDetails?.transitLine;
      const text = step.navigationInstruction?.instructions
        || [line?.nameShort, step.transitDetails?.stopDetails?.arrivalStop?.name].filter(Boolean).join(" · ")
        || "";
      if (!text) continue;
      steps.push({
        text,
        distance: step.localizedValues?.distance?.text || "",
        duration: step.localizedValues?.staticDuration?.text || "",
      });
    }
  }
  return steps;
}

function transitSummary(route) {
  const names = [];
  for (const leg of route.legs || []) {
    for (const step of leg.steps || []) {
      const line = step.transitDetails?.transitLine;
      const name = line?.nameShort || line?.vehicle?.type || "";
      if (name && !names.includes(name)) names.push(name);
    }
  }
  return names.slice(0, 4).join(" · ");
}

function formatDuration(value) {
  const seconds = Number(String(value || "").replace("s", ""));
  if (!Number.isFinite(seconds)) return "";
  const minutes = Math.round(seconds / 60);
  if (minutes < 60) return `${minutes} min`;
  return `${Math.floor(minutes / 60)} hr ${minutes % 60} min`;
}

function formatDistance(meters) {
  if (!Number.isFinite(meters)) return "";
  if (meters < 1000) return `${Math.round(meters)} m`;
  return `${(meters / 1000).toFixed(1)} km`;
}

async function routeError(response) {
  try {
    const data = await response.json();
    const message = data?.error?.message || "";
    const status = data?.error?.status || "";
    const reason = (data?.error?.details || []).map((item) => item.reason || "").join(" ");
    const blob = `${status} ${message} ${reason}`;
    if (/not found|ZERO_RESULTS|no route/i.test(blob)) return "none";
    if (/referer|referrer/i.test(blob)) return "referrer";
    if (/has not been used|is disabled|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED|ACCESS_DENIED|Permission denied/i.test(blob)) return "disabled";
    return "generic";
  } catch {
    return response.status === 403 ? "disabled" : "generic";
  }
}
