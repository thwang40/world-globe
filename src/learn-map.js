import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

const STYLE = "https://tiles.openfreemap.org/styles/positron";
const EMPTY = { type: "FeatureCollection", features: [] };

let map = null;
let ready = false;
let hoverId = "";
let selectedId = "";
let capital = null;
let cities = [];
let wikiPin = null;
let activePlace = null;
let countryGeo = null;
let onPick = null;
let onHover = null;
let onPin = null;
let selectedAccent = "#e2a53a";
let lastColors = null;
let autoFit = true;

export function destroyLearnMap() {
  map?.remove();
  map = null;
  ready = false;
  hoverId = "";
  selectedId = "";
  capital = null;
  cities = [];
  wikiPin = null;
  activePlace = null;
  countryGeo = null;
  lastColors = null;
  autoFit = true;
}

export function resizeLearnMap() {
  map?.resize();
}

export function setLearnPick(handler) {
  onPick = handler;
}

export function setLearnHover(handler) {
  onHover = handler;
}

export function setLearnPinPick(handler) {
  onPin = handler;
}

export function setLearnAccent(color) {
  selectedAccent = color || "#e2a53a";
  if (ready && map?.getLayer("learn-selected")) {
    map.setPaintProperty("learn-selected", "line-color", selectedAccent);
  }
}

export function selectLearnCountry(id, nextCapital = null, nextCities = [], nextWiki = null) {
  selectedId = id || "";
  capital = nextCapital && Number.isFinite(nextCapital.lat) && Number.isFinite(nextCapital.lng) ? nextCapital : null;
  cities = Array.isArray(nextCities) ? nextCities.filter((city) => Number.isFinite(city?.lat) && Number.isFinite(city?.lng)) : [];
  wikiPin = nextWiki && Number.isFinite(nextWiki.lat) && Number.isFinite(nextWiki.lng) ? nextWiki : null;
  if (!ready || !map?.getLayer("learn-selected")) return;
  map.setFilter("learn-selected", ["==", ["get", "id"], selectedId || "__none__"]);
  paintPins();
  if (selectedId && autoFit) fitSelectedCountry();
}

export function setLearnAutoFit(enabled) {
  autoFit = enabled !== false;
}

export function fitLearnWorld() {
  if (!ready || !map) return;
  map.easeTo({ center: [12, 18], zoom: 1.35, duration: 650, essential: true });
}

function fitSelectedCountry() {
  if (!ready || !map || !selectedId) return;
  const feature =
    countryGeo?.features?.find((item) => item.properties?.id === selectedId) ||
    map.querySourceFeatures("learn-countries").find((item) => item.properties?.id === selectedId);
  const bounds = featureBounds(feature);
  if (bounds) map.fitBounds(bounds, { padding: 56, duration: 550, maxZoom: 5.6, essential: true });
}

export function focusLearnPlace(lat, lng) {
  highlightLearnPlace(lat, lng);
}

export function highlightLearnPlace(lat, lng, padding) {
  if (!ready || !map || !Number.isFinite(lat) || !Number.isFinite(lng)) return;
  activePlace = { lat, lng };
  paintPins();
  const feature =
    countryGeo?.features?.find((item) => item.properties?.id === selectedId) ||
    map.querySourceFeatures("learn-countries").find((item) => item.properties?.id === selectedId);
  const bounds = featureBounds(feature);
  if (bounds) {
    map.fitBounds(bounds, {
      padding: padding || { top: 56, right: 40, bottom: 40, left: 40 },
      duration: 650,
      maxZoom: 6.2,
      essential: true,
    });
  } else {
    map.easeTo({ center: [lng, lat], duration: 650, essential: true });
  }
}

function isActive(lat, lng) {
  return Boolean(activePlace && Math.abs(activePlace.lat - lat) < 0.02 && Math.abs(activePlace.lng - lng) < 0.02);
}

function placesGeojson() {
  const features = [];
  if (capital) {
    features.push({
      type: "Feature",
      geometry: { type: "Point", coordinates: [capital.lng, capital.lat] },
      properties: { kind: "capital", index: -1, name: capital.name || "", active: isActive(capital.lat, capital.lng) ? 1 : 0 },
    });
  }
  cities.forEach((city, index) => {
    features.push({
      type: "Feature",
      geometry: { type: "Point", coordinates: [city.lng, city.lat] },
      properties: { kind: "city", index, name: city.name || "", active: isActive(city.lat, city.lng) ? 1 : 0 },
    });
  });
  if (wikiPin) {
    features.push({
      type: "Feature",
      geometry: { type: "Point", coordinates: [wikiPin.lng, wikiPin.lat] },
      properties: { kind: "wiki", index: -2, name: wikiPin.name || "", active: 1 },
    });
  }
  return { type: "FeatureCollection", features };
}

function paintPins() {
  if (!map?.getSource("learn-places")) return;
  map.getSource("learn-places").setData(placesGeojson());
}

function addPlaceLayers() {
  if (!map || map.getSource("learn-places")) return;
  map.addSource("learn-places", { type: "geojson", data: EMPTY });
  map.addLayer({
    id: "learn-place-dot",
    type: "circle",
    source: "learn-places",
    paint: {
      "circle-radius": ["case", ["==", ["get", "active"], 1], 8, ["==", ["get", "kind"], "capital"], 7, 5.5],
      "circle-color": [
        "case",
        ["==", ["get", "active"], 1],
        "#e2a53a",
        ["==", ["get", "kind"], "wiki"],
        "#0f5c62",
        ["==", ["get", "kind"], "capital"],
        "#c2410c",
        "#1f6f8b",
      ],
      "circle-stroke-width": 2,
      "circle-stroke-color": "#ffffff",
    },
  });
  map.addLayer({
    id: "learn-place-label",
    type: "symbol",
    source: "learn-places",
    filter: ["!=", ["get", "active"], 1],
    layout: {
      "text-field": ["get", "name"],
      "text-font": ["Noto Sans Regular"],
      "text-size": 11,
      "text-offset": [0, 1.05],
      "text-anchor": "top",
      "text-optional": true,
      "text-allow-overlap": false,
      "text-ignore-placement": false,
      "symbol-sort-key": ["case", ["==", ["get", "kind"], "capital"], 0, 1],
    },
    paint: {
      "text-color": "#14202b",
      "text-halo-color": "#fffdf8",
      "text-halo-width": 1.5,
    },
  });
  map.addLayer({
    id: "learn-place-label-active",
    type: "symbol",
    source: "learn-places",
    filter: ["==", ["get", "active"], 1],
    layout: {
      "text-field": ["get", "name"],
      "text-font": ["Noto Sans Bold"],
      "text-size": 12,
      "text-offset": [0, 1.15],
      "text-anchor": "top",
      "text-allow-overlap": true,
      "text-ignore-placement": true,
    },
    paint: {
      "text-color": "#ffffff",
      "text-halo-color": "#14202b",
      "text-halo-width": 1.8,
    },
  });
}

function bindPlaceClicks() {
  const pickPin = (event) => {
    const feature = event.features?.[0];
    if (!feature) return;
    event.preventDefault();
    const kind = feature.properties?.kind;
    const index = Number(feature.properties?.index);
    onPin?.(kind, index);
  };
  map.on("click", "learn-place-dot", pickPin);
  map.on("click", "learn-place-label", pickPin);
  map.on("click", "learn-place-label-active", pickPin);
  map.on("mouseenter", "learn-place-dot", () => {
    map.getCanvas().style.cursor = "pointer";
  });
  map.on("mouseleave", "learn-place-dot", () => {
    map.getCanvas().style.cursor = hoverId ? "pointer" : "";
  });
}

export function paintLearnMap(colors) {
  lastColors = colors || lastColors;
  if (!ready || !map?.getLayer("learn-fill") || !lastColors) return;
  const expression = ["match", ["get", "id"]];
  for (const [id, color] of Object.entries(lastColors)) expression.push(id, color);
  expression.push("#d5ddd8");
  map.setPaintProperty("learn-fill", "fill-color", expression);
}

export function createLearnMap(container, geojson) {
  countryGeo = geojson || countryGeo;
  if (map) {
    map.resize();
    return;
  }
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center: [12, 18],
    zoom: 1.35,
    minZoom: 1,
    maxZoom: 8,
    attributionControl: true,
    renderWorldCopies: false,
  });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
  map.on("load", () => {
    ready = true;
    map.addSource("learn-countries", { type: "geojson", data: geojson, promoteId: "id" });
    map.addLayer({
      id: "learn-fill",
      type: "fill",
      source: "learn-countries",
      paint: { "fill-color": "#d5ddd8", "fill-opacity": 0.88 },
    });
    map.addLayer({
      id: "learn-line",
      type: "line",
      source: "learn-countries",
      paint: { "line-color": "#ffffff", "line-width": 0.6 },
    });
    map.addLayer({
      id: "learn-hover",
      type: "line",
      source: "learn-countries",
      paint: { "line-color": "#14202b", "line-width": 1.6 },
      filter: ["==", ["get", "id"], "__none__"],
    });
    map.addLayer({
      id: "learn-selected",
      type: "line",
      source: "learn-countries",
      paint: { "line-color": selectedAccent, "line-width": 2.4 },
      filter: ["==", ["get", "id"], selectedId || "__none__"],
    });
    addPlaceLayers();
    bindPlaceClicks();
    if (lastColors) paintLearnMap(lastColors);
    map.on("mousemove", "learn-fill", (event) => {
      const pins = map.queryRenderedFeatures(event.point, { layers: ["learn-place-dot", "learn-place-label", "learn-place-label-active"] });
      if (pins.length) {
        map.getCanvas().style.cursor = "pointer";
        return;
      }
      const id = event.features?.[0]?.properties?.id || "";
      map.getCanvas().style.cursor = id ? "pointer" : "";
      if (id === hoverId) return;
      hoverId = id;
      map.setFilter("learn-hover", ["==", ["get", "id"], id || "__none__"]);
      onHover?.(id, event.point);
    });
    map.on("mouseleave", "learn-fill", () => {
      hoverId = "";
      map.getCanvas().style.cursor = "";
      map.setFilter("learn-hover", ["==", ["get", "id"], "__none__"]);
      onHover?.("", null);
    });
    map.on("click", "learn-fill", (event) => {
      const pins = map.queryRenderedFeatures(event.point, { layers: ["learn-place-dot", "learn-place-label", "learn-place-label-active"] });
      if (pins.length) return;
      const id = event.features?.[0]?.properties?.id;
      if (id) onPick?.(id);
    });
    map.resize();
    if (selectedId) selectLearnCountry(selectedId, capital, cities, wikiPin);
  });
}

function featureBounds(feature) {
  const geometry = feature?.geometry;
  if (!geometry) return null;
  const points = [];
  const walk = (node) => {
    if (!Array.isArray(node) || !node.length) return;
    if (typeof node[0] === "number") points.push(node);
    else node.forEach(walk);
  };
  walk(geometry.coordinates);
  if (!points.length) return null;
  let minLng = points[0][0];
  let maxLng = points[0][0];
  let minLat = points[0][1];
  let maxLat = points[0][1];
  for (const [lng, lat] of points) {
    minLng = Math.min(minLng, lng);
    maxLng = Math.max(maxLng, lng);
    minLat = Math.min(minLat, lat);
    maxLat = Math.max(maxLat, lat);
  }
  return [
    [minLng, minLat],
    [maxLng, maxLat],
  ];
}
