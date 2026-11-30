import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

// Vite's dependency prebundle breaks MapLibre's default worker URL.
maplibregl.setWorkerUrl(maplibreWorkerUrl);
import { prefersReducedMotion, primaryName } from "./format.js";
import { getLocale } from "./i18n.js";

const STYLE = "https://tiles.openfreemap.org/styles/liberty";

let map = null;
let ready = false;
let countryId = null;
let lastSig = "";
let pending = null;
let failTimer = 0;
let resizeObserver = null;
let cameraListener = null;
let cameraTimer = 0;
let suppressCamera = 0;

export function destroyCountryMap() {
  ready = false;
  countryId = null;
  lastSig = "";
  clearTimeout(failTimer);
  clearTimeout(cameraTimer);
  resizeObserver?.disconnect();
  resizeObserver = null;
  if (map) {
    map.remove();
    map = null;
  }
}

export function readMapCamera() {
  if (!map) return null;
  const center = map.getCenter();
  return {
    lng: center.lng,
    lat: center.lat,
    zoom: map.getZoom(),
    bearing: map.getBearing(),
    width: map.getContainer().clientWidth,
  };
}

export function watchMapCamera(listener) {
  cameraListener = listener;
}

export function easeMapCamera(camera, { animate = true } = {}) {
  if (!map || camera?.lat == null || camera?.lng == null) return;
  clearTimeout(cameraTimer);
  const token = ++suppressCamera;
  const finish = () => {
    if (suppressCamera !== token) return;
    window.setTimeout(() => {
      if (suppressCamera === token) suppressCamera = 0;
    }, 0);
  };
  map.stop();
  map.easeTo({
    center: [camera.lng, camera.lat],
    zoom: camera.zoom,
    bearing: camera.bearing || 0,
    pitch: 0,
    duration: animate && !prefersReducedMotion() ? 450 : 0,
    essential: true,
  });
  if (map.isMoving()) map.once("moveend", finish);
  else finish();
}

export function resizeCountryMap() {
  map?.resize();
}

export function updateCountryMap(view) {
  pending = view;
  const nextId = view.country?.id || "";
  if (!map) {
    createMap(view);
    return;
  }
  countryId = nextId;
  if (ready) apply(view);
}

function createMap(view) {
  destroyCountryMap();
  countryId = view.country?.id || "";
  const container = view.container;
  const center = view.country ? [view.country.lng || 0, view.country.lat || 0] : [12, 18];
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center,
    zoom: view.country ? 3 : 2,
    minZoom: 1,
    attributionControl: true,
    hash: false,
    maxPitch: 78,
    pitchWithRotate: true,
    localIdeographFontFamily: '"PingFang TC", "Noto Sans TC", "Noto Sans CJK TC", "Microsoft JhengHei", sans-serif',
    fadeDuration: prefersReducedMotion() ? 0 : 180,
  });
  map.addControl(new maplibregl.NavigationControl({ visualizePitch: false, showCompass: true }), "top-right");
  map.addControl(new maplibregl.ScaleControl({ unit: "metric", maxWidth: 120 }), "bottom-left");
  map.setMaxPitch(0);
  map.on("move", () => publishCamera(false));
  map.on("moveend", () => publishCamera(true));
  map.on("click", (event) => {
    const target = event.originalEvent?.target;
    if (target instanceof Element && target.closest(".pin")) return;
    pending?.onPick?.(event.lngLat.lat, event.lngLat.lng);
  });
  map.on("load", () => {
    ready = true;
    clearTimeout(failTimer);
    map.resize();
    if (pending) apply(pending);
  });
  failTimer = setTimeout(() => {
    if (!ready) pending?.onProblem?.();
  }, 12000);
  resizeObserver = new ResizeObserver(() => map?.resize());
  resizeObserver.observe(container);
}

function publishCamera(immediate) {
  if (suppressCamera || !cameraListener || !map) return;
  clearTimeout(cameraTimer);
  const emit = () => {
    if (suppressCamera || !cameraListener || !map) return;
    cameraListener(readMapCamera());
  };
  if (immediate) emit();
  else cameraTimer = window.setTimeout(emit, 220);
}

function syncOutline(feature) {
  if (!map?.isStyleLoaded?.()) return;
  const existing = map.getSource("wge-country");
  if (!feature) {
    if (map.getLayer("wge-country-line")) map.removeLayer("wge-country-line");
    if (existing) map.removeSource("wge-country");
    return;
  }
  if (existing) {
    existing.setData(feature);
    return;
  }
  map.addSource("wge-country", { type: "geojson", data: feature });
  const before = map.getStyle().layers.find((layer) => layer.type === "symbol")?.id;
  const layer = {
    id: "wge-country-line",
    type: "line",
    source: "wge-country",
    paint: {
      "line-color": "#8a4b12",
      "line-width": 2.2,
    },
  };
  if (before) map.addLayer(layer, before);
  else map.addLayer(layer);
}

function apply(view) {
  const sig = signature(view);
  if (sig === lastSig) return;
  lastSig = sig;
  syncMarkers(view);
  syncOutline(view.feature);
  if (view.preserveView) return;
  const duration = prefersReducedMotion() ? 0 : 850;
  map.setMaxPitch(0);
  if (!view.country) {
    map.easeTo({
      center: [12, 18],
      zoom: 2,
      pitch: 0,
      bearing: 0,
      duration,
      essential: true,
    });
    return;
  }
  const target = view.focus;
  if (target) {
    map.easeTo({
      center: [target.lng, target.lat],
      zoom: 12.1,
      pitch: 0,
      bearing: 0,
      duration,
      essential: true,
    });
    return;
  }

  const country = view.country;
  const bbox = country.bbox;
  const crosses = bbox && bbox[2] - bbox[0] > 180;
  if (bbox && !crosses) {
    map.fitBounds(
      [
        [bbox[0], bbox[1]],
        [bbox[2], bbox[3]],
      ],
      {
        padding: 36,
        duration,
        pitch: 0,
        bearing: 0,
        maxZoom: 7.5,
      },
    );
    return;
  }
  map.easeTo({
    center: [country.lng || 0, country.lat || 20],
    zoom: zoomFor(country),
    pitch: 0,
    bearing: 0,
    duration,
  });
}

function signature(view) {
  const focus = view.focus ? `${view.focus.lat.toFixed(4)},${view.focus.lng.toFixed(4)}` : "";
  return `${view.country?.id || "world"}|${focus}|${view.fitRequest}|${view.locale}`;
}

function zoomFor(country) {
  const area = country.area || 0;
  if (area < 50) return 12;
  if (area < 1000) return 10;
  if (area < 20000) return 8;
  if (area < 200000) return 6;
  return 4.2;
}

function syncMarkers(view) {
  const markers = map._wgeMarkers || [];
  markers.forEach((marker) => marker.remove());
  const next = [];
  const locale = getLocale();
  for (const city of view.cities || []) {
    const active = view.activeCityId === city.id;
    const button = document.createElement("button");
    button.type = "button";
    button.className = `pin${city.capital ? " pin-capital" : ""}${active ? " is-active" : ""}`;
    button.setAttribute("aria-label", primaryName(city, locale));
    button.innerHTML = "<span></span>";
    if (active) {
      const label = document.createElement("em");
      label.textContent = primaryName(city, locale);
      button.append(label);
    }
    button.addEventListener("click", (event) => {
      event.preventDefault();
      event.stopPropagation();
      pending?.onCity?.(city.id);
    });
    const marker = new maplibregl.Marker({ element: button, anchor: "center" }).setLngLat([city.lng, city.lat]).addTo(map);
    next.push(marker);
  }
  if (view.pin) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "pin pin-drop is-active";
    button.innerHTML = "<span></span>";
    const marker = new maplibregl.Marker({ element: button, anchor: "center" }).setLngLat([view.pin.lng, view.pin.lat]).addTo(map);
    next.push(marker);
  }
  map._wgeMarkers = next;
}
