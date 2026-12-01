const MODES = new Set(["2d", "street", "3d", "split", "triple"]);

export function parseHash(hash = window.location.hash) {
  const path = hash.replace(/^#/, "") || "/";
  const parts = path.split("/").filter(Boolean).map((part) => decodeURIComponent(part));
  const route = { view: "globe", countryId: null, cityId: null, pin: null, mode: "split" };
  if (parts[0] === "mode" && MODES.has(parts[1])) {
    route.mode = parts[1];
    return route;
  }
  if (parts[0] !== "country" || !parts[1]) return route;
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
  return route;
}

export function buildHash(route) {
  if (!route || route.view !== "country" || !route.countryId) {
    return route?.mode && route.mode !== "split" ? `#/mode/${route.mode}` : "#/";
  }
  let hash = `#/country/${encodeURIComponent(route.countryId)}`;
  if (route.pin) {
    hash += `/pin/${route.pin.lat.toFixed(4)},${route.pin.lng.toFixed(4)}`;
  } else if (route.cityId) {
    hash += `/city/${encodeURIComponent(route.cityId)}`;
  }
  if (route.mode && route.mode !== "split") hash += `/mode/${route.mode}`;
  return hash;
}

export function sameRoute(a, b) {
  return buildHash(a) === buildHash(b);
}
