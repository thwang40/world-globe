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
let capitalMarker = null;
let onPick = null;
let onHover = null;

export function destroyLearnMap() {
  capitalMarker?.remove();
  capitalMarker = null;
  map?.remove();
  map = null;
  ready = false;
  hoverId = "";
  selectedId = "";
  capital = null;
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

export function selectLearnCountry(id, nextCapital = null) {
  selectedId = id || "";
  capital = nextCapital && Number.isFinite(nextCapital.lat) && Number.isFinite(nextCapital.lng) ? nextCapital : null;
  if (!ready || !map?.getLayer("learn-selected")) return;
  map.setFilter("learn-selected", ["==", ["get", "id"], selectedId || "__none__"]);
  paintCapitalPin();
  if (selectedId) {
    const feature = map.querySourceFeatures("learn-countries").find((item) => item.properties?.id === selectedId);
    const center = featureCenter(feature);
    if (center) map.easeTo({ center, duration: 500, essential: true });
  }
}

function paintCapitalPin() {
  capitalMarker?.remove();
  capitalMarker = null;
  if (!map || !capital) return;
  const pin = document.createElement("div");
  pin.className = "learn-capital-pin";
  pin.innerHTML = `<i></i><em></em>`;
  pin.querySelector("em").textContent = capital.name || "";
  capitalMarker = new maplibregl.Marker({ element: pin, anchor: "bottom" })
    .setLngLat([capital.lng, capital.lat])
    .addTo(map);
}

export function paintLearnMap(colors) {
  if (!ready || !map?.getLayer("learn-fill")) return;
  const expression = ["match", ["get", "id"]];
  for (const [id, color] of Object.entries(colors)) expression.push(id, color);
  expression.push("#d5ddd8");
  map.setPaintProperty("learn-fill", "fill-color", expression);
}

export function createLearnMap(container, geojson) {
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
    maxZoom: 6,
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
    if (selectedId) selectLearnCountry(selectedId, capital);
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
