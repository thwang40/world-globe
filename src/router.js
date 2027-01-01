import { CITY_GUIDE_IDS } from "./city-guide.js";
import { SPORT_IDS } from "./sports-config.js";

const MODES = new Set(["2d", "street", "3d", "split", "triple"]);
const SPORTS_SET = new Set(SPORT_IDS);
const CITY_GUIDES_SET = CITY_GUIDE_IDS;
const MODE_KEY = "wge-view-mode";

export function rememberMode(mode) {
  if (!MODES.has(mode)) return;
  try {
    localStorage.setItem(MODE_KEY, mode);
  } catch {
    /* the choice still applies to this page */
  }
}

export function savedMode() {
  try {
    const saved = localStorage.getItem(MODE_KEY);
    if (MODES.has(saved)) return saved;
  } catch {
    /* ignore */
  }
  return "triple";
}

export function parseHash(hash = window.location.hash) {
  const path = hash.replace(/^#/, "") || "/";
  const parts = path.split("/").filter(Boolean).map((part) => decodeURIComponent(part));
  const route = {
    view: "globe",
    countryId: null,
    cityId: null,
    pin: null,
    mode: null,
    sportId: null,
    stadiumId: null,
    guideId: null,
    guidePinId: null,
  };
  if (parts[0] === "cities" && CITY_GUIDES_SET.has(parts[1])) {
    route.view = "cityGuide";
    route.guideId = parts[1];
    route.guidePinId = parts[2] || null;
    route.mode = savedMode();
    return route;
  }
  if (parts[0] === "sports") {
    route.view = "sports";
    route.sportId = SPORTS_SET.has(parts[1]) ? parts[1] : null;
    route.stadiumId = route.sportId && parts[2] ? parts[2] : null;
    route.mode = savedMode();
    return route;
  }
  if (!parts.length || parts[0] === "learn") {
    route.view = "learn";
    if (parts[1]) route.countryId = parts[1].toUpperCase();
    route.mode = savedMode();
    return route;
  }
  if (parts[0] === "explore") {
    route.view = "globe";
    route.mode = parts[1] === "mode" && MODES.has(parts[2]) ? parts[2] : savedMode();
    return route;
  }
  if (parts[0] === "mode" && MODES.has(parts[1])) route.mode = parts[1];
  else if (parts[0] === "country" && parts[1]) {
    route.view = "country";
    route.countryId = parts[1].toUpperCase();
    for (let i = 2; i < parts.length; i += 2) {
      const key = parts[i];
      const value = parts[i + 1];
      if (!value) break;
      if (key === "city") route.cityId = value;
      if (key === "mode" && MODES.has(value)) route.mode = value;
      if (key === "pin") {
        const [lat, lng] = value.split(",").map(Number);
        if (Number.isFinite(lat) && Number.isFinite(lng)) route.pin = { lat, lng };
      }
    }
  }
  if (!route.mode) route.mode = savedMode();
  return route;
}

export function buildHash(route) {
  if (route?.view === "learn") return route.countryId ? `#/learn/${encodeURIComponent(route.countryId)}` : "#/";
  if (route?.view === "cityGuide" && CITY_GUIDES_SET.has(route.guideId)) {
    return route.guidePinId
      ? `#/cities/${encodeURIComponent(route.guideId)}/${encodeURIComponent(route.guidePinId)}`
      : `#/cities/${encodeURIComponent(route.guideId)}`;
  }
  if (route?.view === "sports") {
    const sport = SPORTS_SET.has(route.sportId) ? route.sportId : "baseball";
    return route.stadiumId ? `#/sports/${sport}/${encodeURIComponent(route.stadiumId)}` : `#/sports/${sport}`;
  }
  if (!route || route.view !== "country" || !route.countryId) {
    if (route?.mode && route.mode !== "triple") return `#/explore/mode/${route.mode}`;
    return "#/explore";
  }
  let hash = `#/country/${encodeURIComponent(route.countryId)}`;
  if (route.pin) {
    hash += `/pin/${route.pin.lat.toFixed(4)},${route.pin.lng.toFixed(4)}`;
  } else if (route.cityId) {
    hash += `/city/${encodeURIComponent(route.cityId)}`;
  }
  if (route.mode && route.mode !== "triple") hash += `/mode/${route.mode}`;
  return hash;
}

export function sameRoute(a, b) {
  return buildHash(a) === buildHash(b);
}
