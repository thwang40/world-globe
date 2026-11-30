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

export function destroyCountryMap() {
  ready = false;
  countryId = null;
  lastSig = "";
  clearTimeout(failTimer);
  resizeObserver?.disconnect();
  resizeObserver = null;
  if (map) {
    map.remove();
    map = null;
  }
}

export function resizeCountryMap() {
  map?.resize();
}

export function updateCountryMap(view) {
  pending = view;
  if (!map || countryId !== view.country.id) {
    createMap(view);
    return;
  }
  if (ready) apply(view);
}

function createMap(view) {
  destroyCountryMap();
  countryId = view.country.id;
  const container = view.container;
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center: [view.country.lng || 0, view.country.lat || 0],
    zoom: 3,
    attributionControl: true,
    hash: false,
    maxPitch: 78,
    pitchWithRotate: true,
    localIdeographFontFamily: '"PingFang TC", "Noto Sans TC", "Noto Sans CJK TC", "Microsoft JhengHei", sans-serif',
    fadeDuration: prefersReducedMotion() ? 0 : 180,
  });
  map.addControl(new maplibregl.NavigationControl({ visualizePitch: true, showCompass: true }), "top-right");
  map.addControl(new maplibregl.ScaleControl({ unit: "metric", maxWidth: 120 }), "bottom-left");
  map.on("click", (event) => {
    const target = event.originalEvent?.target;
    if (target instanceof Element && target.closest(".pin")) return;
    pending?.onPick?.(event.lngLat.lat, event.lngLat.lng);
  });
  map.on("load", () => {
    ready = true;
    clearTimeout(failTimer);
    addTerrain();
    addOutline(view.feature);
    map.resize();
    if (pending) apply(pending);
  });
  failTimer = setTimeout(() => {
    if (!ready) pending?.onProblem?.();
  }, 12000);
  resizeObserver = new ResizeObserver(() => map?.resize());
  resizeObserver.observe(container);
}

function addTerrain() {
  if (map.getSource("wge-terrain")) return;
  map.addSource("wge-terrain", {
    type: "raster-dem",
    tiles: ["https://tiles.mapterhorn.com/{z}/{x}/{y}.webp"],
    tileSize: 512,
    encoding: "terrarium",
    maxzoom: 12,
    attribution: '<a href="https://mapterhorn.com/attribution">© Mapterhorn</a>',
  });
}

function addOutline(feature) {
  if (!feature || map.getSource("wge-country")) return;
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
  const duration = prefersReducedMotion() ? 0 : 850;
  const mode = view.mode === "3d" ? "3d" : "2d";
  if (mode === "3d") {
    map.setMaxPitch(78);
    try {
      map.setTerrain({ source: "wge-terrain", exaggeration: 1.35 });
    } catch {
      /* terrain source can still be loading */
    }
    try {
      map.setSky({ "atmosphere-blend": 0.7 });
    } catch {
      /* sky is optional */
    }
  } else {
    try {
      map.setTerrain(null);
    } catch {
      /* ignore */
    }
    map.setMaxPitch(0);
  }

  const target = view.focus;
  if (target) {
    map.easeTo({
      center: [target.lng, target.lat],
      zoom: mode === "3d" ? 15.05 : 12.1,
      pitch: mode === "3d" ? 68 : 0,
      bearing: mode === "3d" ? -22 : 0,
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
        pitch: mode === "3d" ? 52 : 0,
        bearing: mode === "3d" ? -16 : 0,
        maxZoom: mode === "3d" ? 8.5 : 7.5,
      },
    );
    return;
  }
  map.easeTo({
    center: [country.lng || 0, country.lat || 20],
    zoom: zoomFor(country),
    pitch: mode === "3d" ? 48 : 0,
    bearing: mode === "3d" ? -16 : 0,
    duration,
  });
}

function signature(view) {
  const focus = view.focus ? `${view.focus.lat.toFixed(4)},${view.focus.lng.toFixed(4)}` : "";
  const camera = view.mode === "3d" ? "3d" : "flat";
  return `${view.country.id}|${focus}|${camera}|${view.fitRequest}|${view.locale}`;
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
  for (const city of view.cities) {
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
