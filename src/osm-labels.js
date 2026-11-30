import { getLocale } from "./i18n.js";
import { haversine } from "./format.js";

const ENDPOINTS = [
  "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
  "https://overpass-api.de/api/interpreter",
  "https://overpass.kumi.systems/api/interpreter",
];

const CACHE_LIMIT = 24;
const cache = new Map();

let viewer = null;
let pinned = null;
let enabled = true;
let held = false;
let timer = 0;
let queuedAt = 0;
let flight = null;
let wantedKey = "";
let features = [];
let creditAdded = false;

try {
  enabled = localStorage.getItem("wge-3d-labels") !== "0";
} catch {
  enabled = true;
}

export function osmLabelsEnabled() {
  return enabled;
}

export function setOsmLabelHold(next) {
  const value = Boolean(next);
  if (value === held) return;
  held = value;
  if (held) clearLabels();
  else scheduleRefresh(120);
}

export function setOsmLabelsEnabled(next) {
  enabled = Boolean(next);
  try {
    localStorage.setItem("wge-3d-labels", enabled ? "1" : "0");
  } catch {
    /* ignore */
  }
  if (!viewer || viewer.isDestroyed?.()) return;
  if (!enabled) {
    clearLabels();
    return;
  }
  scheduleRefresh(0);
}

export function focusOsmLabels(lat, lng) {
  if (lat == null || lng == null) return;
  pinned = { lat, lng };
  scheduleRefresh(1700);
}

export function refreshOsmLabels() {
  scheduleRefresh(200);
}

export function refreshOsmLabelLanguage() {
  if (!viewer || viewer.isDestroyed?.() || !enabled) return;
  draw(features);
}

export function bindOsmLabels(cesiumViewer) {
  if (viewer === cesiumViewer) return;
  viewer = cesiumViewer;
  viewer.camera.moveEnd.addEventListener(() => scheduleRefresh(650));
  if (!creditAdded) {
    creditAdded = true;
    viewer.creditDisplay.addStaticCredit(new window.Cesium.Credit("Place names © OpenStreetMap contributors", true));
  }
  scheduleRefresh(900);
}

function scheduleRefresh(delay) {
  if (!enabled || held) return;
  const now = Date.now();
  if (!queuedAt) queuedAt = now;
  clearTimeout(timer);
  const wait = now - queuedAt > 1600 ? 0 : delay;
  timer = window.setTimeout(() => {
    queuedAt = 0;
    timer = 0;
    void refresh();
  }, wait);
}

function clearLabels() {
  if (!viewer || viewer.isDestroyed?.()) return;
  viewer.entities.removeAll();
  viewer.scene.requestRender();
}

function viewCenter() {
  const Cesium = window.Cesium;
  const height = viewer.camera.positionCartographic.height;
  const canvas = viewer.scene.canvas;
  const hit = viewer.camera.pickEllipsoid(new Cesium.Cartesian2(canvas.clientWidth / 2, canvas.clientHeight / 2), Cesium.Ellipsoid.WGS84);
  const carto = hit ? Cesium.Cartographic.fromCartesian(hit) : null;
  const lat = carto ? Cesium.Math.toDegrees(carto.latitude) : null;
  const lng = carto ? Cesium.Math.toDegrees(carto.longitude) : null;
  const pickedIsNear = pinned && lat != null && haversine(pinned.lat, pinned.lng, lat, lng) < 1.5;
  if (pinned && !pickedIsNear) return { lat: pinned.lat, lng: pinned.lng, height: Math.min(height, 1800) };
  return {
    lat: lat ?? pinned?.lat ?? Cesium.Math.toDegrees(viewer.camera.positionCartographic.latitude),
    lng: lng ?? pinned?.lng ?? Cesium.Math.toDegrees(viewer.camera.positionCartographic.longitude),
    height,
  };
}

function bandFor(height) {
  if (height < 2200) return "near";
  if (height < 8000) return "mid";
  return "far";
}

function bboxAround(lat, lng, height) {
  const meters = Math.min(Math.max(height, 500), 14000);
  const halfLat = Math.min(0.06, (meters * 0.7) / 111000);
  const halfLng = halfLat / Math.max(0.2, Math.cos((lat * Math.PI) / 180));
  return {
    south: +(lat - halfLat).toFixed(5),
    west: +(lng - halfLng).toFixed(5),
    north: +(lat + halfLat).toFixed(5),
    east: +(lng + halfLng).toFixed(5),
  };
}

function queryFor(band, box) {
  const b = `${box.south},${box.west},${box.north},${box.east}`;
  const landmarks = `
    node["tourism"~"^(attraction|museum|viewpoint|zoo|theme_park)$"]["name"](${b});
    way["tourism"~"^(attraction|museum|viewpoint|zoo|theme_park)$"]["name"](${b});
    node["historic"="monument"]["name"](${b});
    way["historic"="monument"]["name"](${b});
    node["man_made"="tower"]["name"](${b});
    way["man_made"="tower"]["name"](${b});
    node["place"~"^(suburb|quarter|neighbourhood)$"]["name"](${b});
  `;
  const transit = `
    node["railway"="station"]["name"](${b});
    node["station"="subway"]["name"](${b});
  `;
  const roads = `way["highway"~"^(motorway|trunk|primary)$"]["name"](${b});`;
  const buildings = `
    node["building"]["name"]["wikidata"](${b});
    way["building"]["name"]["wikidata"](${b});
  `;
  let body = landmarks;
  if (band !== "far") body += transit + roads;
  if (band === "near") body += buildings;
  return `[out:json][timeout:18];(${body});out tags center 120;`;
}

async function fetchOverpass(query) {
  for (const endpoint of ENDPOINTS) {
    const controller = new AbortController();
    const timerId = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(endpoint, {
        method: "POST",
        signal: controller.signal,
        headers: { Accept: "application/json", "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({ data: query }),
      });
      if (!response.ok) continue;
      const data = await response.json();
      if (Array.isArray(data.elements)) return data.elements;
    } catch {
      /* try the next public instance */
    } finally {
      clearTimeout(timerId);
    }
  }
  return null;
}

function score(tags) {
  const tourism = tags.tourism || "";
  const historic = tags.historic || "";
  if (tourism === "information" || tourism === "hotel" || tourism === "guest_house" || tourism === "artwork") return 0;
  if (historic === "memorial" && !tags.wikidata) return 0;
  if ((tourism === "attraction" || tourism === "museum" || tourism === "viewpoint" || historic === "monument" || tags.man_made === "tower") && tags.wikidata) return 100;
  if (["attraction", "museum", "viewpoint", "zoo", "theme_park"].includes(tourism) && (tags["name:en"] || tags.wikidata)) return 90;
  if (tags.man_made === "tower" && tags.name) return 86;
  if (tags.railway === "station" || tags.station === "subway") {
    if (tags.station === "subway" || tags.subway === "yes" || /metro|mrt|捷運|subway/i.test(`${tags.network || ""} ${tags.name || ""}`)) return 82;
    return 58;
  }
  if (["suburb", "quarter", "neighbourhood"].includes(tags.place)) return 74;
  if (tags.building && tags.wikidata && tags.name) return 66;
  if (["motorway", "trunk", "primary"].includes(tags.highway) && tags.name) return 46;
  return 0;
}

function kindOf(tags, priority) {
  if (tags.highway) return "road";
  if (tags.railway === "station" || tags.station === "subway") return "station";
  if (["suburb", "quarter", "neighbourhood"].includes(tags.place)) return "district";
  if (tags.building && priority < 90) return "building";
  return "landmark";
}

function parseElements(elements, center) {
  const parsed = [];
  for (const element of elements) {
    const tags = element.tags || {};
    const priority = score(tags);
    if (!priority || !tags.name) continue;
    const lat = element.lat ?? element.center?.lat;
    const lon = element.lon ?? element.center?.lon;
    if (lat == null || lon == null) continue;
    parsed.push({
      id: `${element.type}/${element.id}`,
      lat,
      lon,
      priority,
      kind: kindOf(tags, priority),
      name: tags.name,
      nameEn: tags["name:en"] || "",
      nameZh: tags["name:zh-Hant"] || tags["name:zh"] || "",
      wikidata: tags.wikidata || "",
      distance: haversine(center.lat, center.lng, lat, lon),
    });
  }
  parsed.sort((a, b) => b.priority - a.priority || a.distance - b.distance);
  const kept = [];
  for (const feature of parsed) {
    const sameWiki = feature.wikidata && kept.some((item) => item.wikidata === feature.wikidata);
    const sameName = kept.some((item) => {
      if (normalize(displayKey(item)) !== normalize(displayKey(feature))) return false;
      const radius = Math.max(NAME_RADIUS[item.kind] || 0.25, NAME_RADIUS[feature.kind] || 0.25);
      return haversine(item.lat, item.lon, feature.lat, feature.lon) < radius;
    });
    const sameRoad = feature.kind === "road" && kept.some((item) => item.kind === "road" && normalize(item.name) === normalize(feature.name));
    if (sameWiki || sameName || sameRoad) continue;
    kept.push(feature);
  }
  return kept.slice(0, 80);
}

const NAME_RADIUS = { landmark: 0.9, district: 1.2, station: 0.4, building: 0.22, road: 0.25 };

function displayKey(feature) {
  return String(feature.nameEn || feature.name)
    .replace(/^(the|national)\s+/i, "")
    .replace(/\s+/g, " ")
    .trim();
}

function normalize(value) {
  return String(value || "").trim().toLowerCase();
}

function displayName(feature) {
  if (getLocale() === "zh-TW") return feature.nameZh || feature.name || feature.nameEn;
  return feature.nameEn || feature.name;
}

const RANGES = { landmark: 14000, station: 4500, district: 16000, road: 2600, building: 2000 };
const COLORS = { landmark: "#fff8ea", station: "#b7e3ff", district: "#f3d7a1", road: "#e7eef2", building: "#ffffff" };

function draw(list) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return;
  viewer.entities.removeAll();
  if (!enabled) {
    viewer.scene.requestRender();
    return;
  }
  const ranked = declutter(list);
  const limit = window.innerWidth < 800 ? 14 : 26;
  const shown = ranked.slice(0, limit);
  const button = document.querySelector("#label-toggle");
  if (button) button.dataset.count = `${list.length}:${shown.length}`;
  for (const feature of shown) {
    const text = displayName(feature);
    if (!text) continue;
    viewer.entities.add({
      position: Cesium.Cartesian3.fromDegrees(feature.lon, feature.lat, 90),
      label: {
        text,
        font: '700 18px Outfit, "PingFang TC", "Noto Sans TC", "Microsoft JhengHei", sans-serif',
        fillColor: Cesium.Color.WHITE,
        outlineWidth: 0,
        style: Cesium.LabelStyle.FILL,
        showBackground: true,
        backgroundColor: Cesium.Color.fromCssColorString(feature.kind === "station" ? "rgba(14, 74, 110, 0.88)" : "rgba(16, 32, 40, 0.86)"),
        backgroundPadding: new Cesium.Cartesian2(8, 5),
        verticalOrigin: Cesium.VerticalOrigin.BOTTOM,
        pixelOffset: new Cesium.Cartesian2(0, -8),
        heightReference: Cesium.HeightReference.NONE,
        scaleByDistance: new Cesium.NearFarScalar(400, 1.05, 18000, 0.78),
        translucencyByDistance: new Cesium.NearFarScalar(900, 1, Math.max(RANGES[feature.kind], 18000), 0.72),
        distanceDisplayCondition: new Cesium.DistanceDisplayCondition(0, RANGES[feature.kind]),
        disableDepthTestDistance: Number.POSITIVE_INFINITY,
      },
    });
  }
  viewer.scene.requestRender();
  void liftLabels();
}

async function liftLabels() {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.()) return;
  const entities = viewer.entities.values.slice();
  if (!entities.length) return;
  const now = Cesium.JulianDate.now();
  const positions = entities.map((entity) => entity.position.getValue(now));
  let clamped = [];
  try {
    clamped = await viewer.scene.clampToHeightMostDetailed(positions);
  } catch {
    return;
  }
  clamped.forEach((position, index) => {
    if (!position || !entities[index]) return;
    const carto = Cesium.Cartographic.fromCartesian(position);
    carto.height += 14;
    entities[index].position = Cesium.Cartesian3.fromRadians(carto.longitude, carto.latitude, carto.height);
  });
  viewer.scene.requestRender();
}

function labelBox(feature) {
  const text = displayName(feature);
  const cjk = /[\u3400-\u9fff]/.test(text);
  return {
    width: Math.min(300, text.length * (cjk ? 18 : 9.4) + 22),
    height: 30,
  };
}

function declutter(list) {
  const Cesium = window.Cesium;
  const canvas = viewer.scene.canvas;
  const center = viewCenter();
  const ranked = [...list].sort((a, b) => b.priority - a.priority || haversine(center.lat, center.lng, a.lat, a.lon) - haversine(center.lat, center.lng, b.lat, b.lon));
  const kept = [];
  const placed = [];
  const pad = window.innerWidth < 800 ? 10 : 8;
  for (const feature of ranked) {
    const position = Cesium.Cartesian3.fromDegrees(feature.lon, feature.lat, 40);
    const screen = Cesium.SceneTransforms.worldToWindowCoordinates(viewer.scene, position);
    if (!screen) continue;
    if (screen.x < -30 || screen.y < -30 || screen.x > canvas.clientWidth + 30 || screen.y > canvas.clientHeight + 30) continue;
    const box = labelBox(feature);
    const overlaps = placed.some((point) => {
      const dx = Math.abs(point.x - screen.x);
      const dy = Math.abs(point.y - screen.y);
      return dx < (point.width + box.width) / 2 + pad && dy < (point.height + box.height) / 2 + pad;
    });
    if (overlaps) continue;
    placed.push({ x: screen.x, y: screen.y, ...box });
    kept.push(feature);
  }
  if (!kept.length) return ranked.slice(0, window.innerWidth < 800 ? 14 : 26);
  return kept;
}

async function refresh() {
  if (!viewer || viewer.isDestroyed?.() || !enabled || held) return;
  const center = viewCenter();
  const band = bandFor(center.height);
  const box = bboxAround(center.lat, center.lng, center.height);
  const key = `${band}|${box.south.toFixed(2)}|${box.west.toFixed(2)}|${box.north.toFixed(2)}|${box.east.toFixed(2)}`;
  wantedKey = key;
  if (cache.has(key)) {
    features = cache.get(key);
    draw(features);
    noteCount(box, center, "cache", features.length);
    return;
  }
  if (flight) return;
  const query = queryFor(band, box);
  flight = fetchOverpass(query).finally(() => {
    flight = null;
  });
  const elements = await flight;
  if (!enabled) return;
  if (!elements) {
    if (wantedKey !== key) void refresh();
    return;
  }
  const next = parseElements(elements, center);
  cache.set(key, next);
  if (cache.size > CACHE_LIMIT) cache.delete(cache.keys().next().value);
  features = next;
  draw(features);
  noteCount(box, center, elements.length, next.length);
  if (wantedKey !== key) void refresh();
}

function noteCount(box, center, raw, kept) {
  const button = document.querySelector("#label-toggle");
  if (!button) return;
  button.dataset.count = `${box.south.toFixed(3)},${box.west.toFixed(3)} h=${Math.round(center.height)} raw=${raw} kept=${kept} shown=${viewer?.entities?.values?.length ?? 0}`;
}
