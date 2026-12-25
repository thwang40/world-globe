import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

const STYLE = "https://tiles.openfreemap.org/styles/positron";

let map = null;
let ready = false;
let hoverId = "";
let selectedId = "";
let capital = null;
let cities = [];
let countryGeo = null;
let capitalMarker = null;
let cityMarkers = [];
let onPick = null;
let onHover = null;
let onPin = null;

export function destroyLearnMap() {
  clearMarkers();
  map?.remove();
  map = null;
  ready = false;
  hoverId = "";
  selectedId = "";
  capital = null;
  cities = [];
  countryGeo = null;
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

export function selectLearnCountry(id, nextCapital = null, nextCities = []) {
  selectedId = id || "";
  capital = nextCapital && Number.isFinite(nextCapital.lat) && Number.isFinite(nextCapital.lng) ? nextCapital : null;
  cities = Array.isArray(nextCities) ? nextCities.filter((city) => Number.isFinite(city?.lat) && Number.isFinite(city?.lng)) : [];
  if (!ready || !map?.getLayer("learn-selected")) return;
  map.setFilter("learn-selected", ["==", ["get", "id"], selectedId || "__none__"]);
  paintPins();
  if (selectedId) fitSelectedCountry();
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
  markActivePin(lat, lng);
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

function markActivePin(lat, lng) {
  cityMarkers.forEach((marker) => {
    const point = marker.getLngLat();
    marker.getElement().classList.toggle("is-on", Math.abs(point.lat - lat) < 0.02 && Math.abs(point.lng - lng) < 0.02);
  });
  capitalMarker?.getElement().classList.toggle("is-on", Boolean(capital && Math.abs(capital.lat - lat) < 0.02 && Math.abs(capital.lng - lng) < 0.02));
}

function clearMarkers() {
  capitalMarker?.remove();
  capitalMarker = null;
  cityMarkers.forEach((marker) => marker.remove());
  cityMarkers = [];
}

function makePin(kind, name) {
  const pin = document.createElement("div");
  pin.className = kind === "capital" ? "learn-capital-pin" : "learn-city-pin";
  pin.innerHTML = `<i></i><em></em>`;
  pin.querySelector("em").textContent = name || "";
  return pin;
}

function paintPins() {
  clearMarkers();
  if (!map) return;
  if (capital) {
    const pin = makePin("capital", capital.name);
    pin.addEventListener("click", (event) => {
      event.stopPropagation();
      onPin?.("capital", -1);
    });
    capitalMarker = new maplibregl.Marker({ element: pin, anchor: "bottom" })
      .setLngLat([capital.lng, capital.lat])
      .addTo(map);
  }
  cities.forEach((city, index) => {
    const pin = makePin("city", city.name);
    pin.addEventListener("click", (event) => {
      event.stopPropagation();
      onPin?.("city", index);
    });
    const marker = new maplibregl.Marker({ element: pin, anchor: "bottom" })
      .setLngLat([city.lng, city.lat])
      .addTo(map);
    cityMarkers.push(marker);
  });
}

export function paintLearnMap(colors) {
  if (!ready || !map?.getLayer("learn-fill")) return;
  const expression = ["match", ["get", "id"]];
  for (const [id, color] of Object.entries(colors)) expression.push(id, color);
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
      paint: { "line-color": "#e2a53a", "line-width": 2.4 },
      filter: ["==", ["get", "id"], selectedId || "__none__"],
    });
    map.on("mousemove", "learn-fill", (event) => {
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
      const id = event.features?.[0]?.properties?.id;
      if (id) onPick?.(id);
    });
    map.resize();
    if (selectedId) selectLearnCountry(selectedId, capital, cities);
  });
}

function featureCenter(feature) {
  const geometry = feature?.geometry;
  if (!geometry) return null;
  const ring = geometry.type === "Polygon" ? geometry.coordinates[0] : geometry.coordinates?.[0]?.[0];
  if (!ring?.length) return null;
  let lng = 0;
  let lat = 0;
  for (const point of ring) {
    lng += point[0];
    lat += point[1];
  }
  return [lng / ring.length, lat / ring.length];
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
