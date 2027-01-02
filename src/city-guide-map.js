import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

const STYLE = "https://tiles.openfreemap.org/styles/positron";
const PIN_COLORS = { sight: "#0f5c62", food: "#c45c26", hub: "#245394" };
let map = null;
let ready = false;
let onPick = null;
let onPopupClose = null;
let popup = null;
let pendingPins = [];
let pendingSelected = "";
let pendingLocale = "en";
let pendingFitPins = null;
let pendingFlyPin = null;
let pendingPopup = null;

function labelMinZoom() {
  return window.matchMedia("(max-width: 768px)").matches ? 12 : 10;
}

export function destroyCityGuideMap() {
  closeCityGuidePopup();
  map?.remove();
  map = null;
  ready = false;
}

export function resizeCityGuideMap() {
  map?.resize();
  updateLabelZoom();
}

export function setCityGuidePick(handler) {
  onPick = handler;
}

export function setCityGuidePopupClose(handler) {
  onPopupClose = handler;
}

export function closeCityGuidePopup() {
  popup?.remove();
  popup = null;
}

export function showCityGuidePopup(content, lngLat) {
  if (!map || !ready || !content) return;
  if (window.matchMedia("(max-width: 768px)").matches) return;
  closeCityGuidePopup();
  popup = new maplibregl.Popup({
    closeButton: true,
    maxWidth: "min(320px, 92vw)",
    className: "city-guide-map-popup",
    offset: 14,
    anchor: "bottom",
    focusAfterOpen: false,
  })
    .setLngLat(lngLat)
    .setDOMContent(content)
    .addTo(map);
  popup.on("close", () => {
    popup = null;
    onPopupClose?.();
  });
}

function updateLabelZoom() {
  if (!map?.getLayer("city-guide-pin-label")) return;
  map.setLayerZoomRange("city-guide-pin-label", labelMinZoom(), 24);
}

function bindPinClicks() {
  if (!map) return;
  for (const layer of ["city-guide-pin-dot", "city-guide-pin-label"]) {
    map.off("click", layer, handlePinClick);
    map.on("click", layer, handlePinClick);
    map.off("mouseenter", layer, handlePinEnter);
    map.on("mouseenter", layer, handlePinEnter);
    map.off("mouseleave", layer, handlePinLeave);
    map.on("mouseleave", layer, handlePinLeave);
  }
}

function handlePinClick(event) {
  const id = event.features?.[0]?.properties?.id;
  if (id) onPick?.(id);
}

function handlePinEnter() {
  if (map) map.getCanvas().style.cursor = "pointer";
}

function handlePinLeave() {
  if (map) map.getCanvas().style.cursor = "";
}

export function createCityGuideMap(container, initialCenter) {
  if (!container || map) return;
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center: Array.isArray(initialCenter) && initialCenter.length === 2 ? initialCenter : [151.2093, -33.8688],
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
        "circle-radius": ["case", [">", ["get", "selected"], 0], 10, 7],
        "circle-color": [
          "match",
          ["get", "kind"],
          "food",
          PIN_COLORS.food,
          "hub",
          PIN_COLORS.hub,
          PIN_COLORS.sight,
        ],
        "circle-stroke-width": ["case", [">", ["get", "selected"], 0], 3, 2],
        "circle-stroke-color": "#ffffff",
      },
    });
    map.addLayer({
      id: "city-guide-pin-label",
      type: "symbol",
      source: "city-guide-pins",
      minzoom: labelMinZoom(),
      layout: {
        "text-field": ["get", "name"],
        "text-size": 11,
        "text-offset": [0, 1.15],
        "text-anchor": "top",
        "text-max-width": 9,
        "text-optional": true,
        "text-allow-overlap": false,
        "text-ignore-placement": false,
        "text-font": ["Open Sans Regular", "Arial Unicode MS Regular"],
      },
      paint: {
        "text-color": "#14202b",
        "text-halo-color": "#fffdf8",
        "text-halo-width": 1.25,
      },
    });
    bindPinClicks();
    paintCityGuidePins(pendingPins, pendingSelected, pendingLocale);
    if (pendingFlyPin) {
      const p = pendingFlyPin;
      pendingFlyPin = null;
      flyCityGuidePin(p);
    } else if (pendingFitPins) {
      const ps = pendingFitPins;
      pendingFitPins = null;
      fitCityGuidePins(ps);
    }
    if (pendingPopup) {
      const pp = pendingPopup;
      pendingPopup = null;
      showCityGuidePopup(pp.pin, pp.domNode);
    }
  });
}

export function paintCityGuidePins(pins, selectedId, locale = "en") {
  pendingPins = pins || [];
  pendingSelected = selectedId || "";
  pendingLocale = locale;
  if (!ready || !map?.getSource("city-guide-pins")) return;
  const zh = locale === "zh-TW";
  map.getSource("city-guide-pins").setData({
    type: "FeatureCollection",
    features: pins.map((pin) => ({
      type: "Feature",
      properties: {
        id: pin.id,
        kind: pin.kind || "sight",
        name: zh ? pin.nameZh || pin.nameEn : pin.nameEn || pin.nameZh,
        selected: pin.id === selectedId ? 1 : 0,
      },
      geometry: { type: "Point", coordinates: [pin.lng, pin.lat] },
    })),
  });
  updateLabelZoom();
}

export function fitCityGuidePins(pins) {
  if (!pins?.length) return;
  if (!ready || !map) { pendingFitPins = pins; pendingFlyPin = null; return; }
  const bounds = new maplibregl.LngLatBounds();
  const fitPins = pins.filter((pin) => !pin.excludeFromBounds);
  const targetPins = fitPins.length ? fitPins : pins;
  for (const pin of targetPins) bounds.extend([pin.lng, pin.lat]);
  map.fitBounds(bounds, { padding: 56, duration: 500, maxZoom: 13 });
}

export function flyCityGuidePin(pin) {
  if (!pin) return;
  if (!ready || !map) { pendingFlyPin = pin; pendingFitPins = null; return; }
  map.flyTo({ center: [pin.lng, pin.lat], zoom: Math.max(map.getZoom(), 13), duration: 600, essential: true, offset: [0, Math.min(180, map.getContainer().clientHeight * 0.25)] });
}