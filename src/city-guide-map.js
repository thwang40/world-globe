import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

const STYLE = "https://tiles.openfreemap.org/styles/positron";
let map = null;
let ready = false;
let onPick = null;
let pendingPins = [];
let pendingSelected = "";

export function destroyCityGuideMap() {
  map?.remove();
  map = null;
  ready = false;
}

export function resizeCityGuideMap() {
  map?.resize();
}

export function setCityGuidePick(handler) {
  onPick = handler;
}

export function createCityGuideMap(container) {
  if (!container || map) return;
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center: [151.2093, -33.8688],
    zoom: 11,
    attributionControl: false,
  });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
  map.addControl(new maplibregl.AttributionControl({ compact: true }), "bottom-right");
  map.on("load", () => {
    ready = true;
    map.addSource("city-guide-pins", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    map.addLayer({
      id: "city-guide-pin-dot",
      type: "circle",
      source: "city-guide-pins",
      paint: {
        "circle-radius": ["case", [">", ["get", "selected"], 0], 9, 6],
        "circle-color": "#0f5c62",
        "circle-stroke-width": 2,
        "circle-stroke-color": "#ffffff",
      },
    });
    map.on("click", "city-guide-pin-dot", (event) => {
      const id = event.features?.[0]?.properties?.id;
      if (id) onPick?.(id);
    });
    map.on("mouseenter", "city-guide-pin-dot", () => {
      map.getCanvas().style.cursor = "pointer";
    });
    map.on("mouseleave", "city-guide-pin-dot", () => {
      map.getCanvas().style.cursor = "";
    });
    paintCityGuidePins(pendingPins, pendingSelected);
  });
}

export function paintCityGuidePins(pins, selectedId) {
  pendingPins = pins || [];
  pendingSelected = selectedId || "";
  if (!ready || !map?.getSource("city-guide-pins")) return;
  map.getSource("city-guide-pins").setData({
    type: "FeatureCollection",
    features: pins.map((pin) => ({
      type: "Feature",
      properties: { id: pin.id, selected: pin.id === selectedId ? 1 : 0 },
      geometry: { type: "Point", coordinates: [pin.lng, pin.lat] },
    })),
  });
}

export function fitCityGuidePins(pins) {
  if (!ready || !map || !pins?.length) return;
  const bounds = new maplibregl.LngLatBounds();
  for (const pin of pins) bounds.extend([pin.lng, pin.lat]);
  map.fitBounds(bounds, { padding: 56, duration: 500, maxZoom: 13 });
}

export function flyCityGuidePin(pin) {
  if (!ready || !map || !pin) return;
  map.flyTo({ center: [pin.lng, pin.lat], zoom: 14, duration: 600, essential: true });
}