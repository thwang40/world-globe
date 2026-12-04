import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

// Vite's dependency prebundle breaks MapLibre's default worker URL.
maplibregl.setWorkerUrl(maplibreWorkerUrl);
import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { ensureGoogleSession, fetchGoogleCopyright, record2dTile } from "./google-2d.js";
import { showPlaceMarker, hidePlaceMarker } from "./photoreal.js";
import { prefersReducedMotion, primaryName } from "./format.js";
import { getLocale } from "./i18n.js";

const STYLE = "https://tiles.openfreemap.org/styles/liberty";
const BASEMAP_KEY = "wge-basemap";
const GOOGLE_LAYER = "google-2d";
const countedTiles = new WeakSet();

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
let basemap = loadBasemap();
let basemapListeners = new Set();
let hiddenBase = new Map();
let copyrightTimer = 0;
let copyrightListener = null;
let activeSession = "";

export function destroyCountryMap() {
  ready = false;
  countryId = null;
  lastSig = "";
  hiddenBase.clear();
  activeSession = "";
  clearTimeout(failTimer);
  clearTimeout(cameraTimer);
  clearTimeout(copyrightTimer);
  resizeObserver?.disconnect();
  resizeObserver = null;
  addressPopup?.remove();
  addressPopup = null;
  if (map) {
    map.remove();
    map = null;
  }
}

let placeMarker = null;

export function readMapBounds() {
  if (!map) return null;
  const bounds = map.getBounds();
  return { south: bounds.getSouth(), west: bounds.getWest(), north: bounds.getNorth(), east: bounds.getEast() };
}

export function focusPlace(lng, lat, label) {
  if (!map || lat == null || lng == null) return;
  map.easeTo({
    center: [lng, lat],
    zoom: Math.min(15.3, Math.max(map.getZoom(), 15)),
    duration: prefersReducedMotion() ? 0 : 900,
    essential: true,
  });
  placeMarker?.remove();
  const button = document.createElement("button");
  button.type = "button";
  button.className = "pin pin-place is-active";
  button.setAttribute("aria-label", label || "Place");
  button.innerHTML = "<span></span>";
  placeMarker = new maplibregl.Marker({ element: button, anchor: "center" }).setLngLat([lng, lat]).addTo(map);
  showPlaceMarker(lat, lng);
}

export function clearPlaceMarker() {
  placeMarker?.remove();
  placeMarker = null;
  hidePlaceMarker();
}

let routeClick = null;
let routeFrame = null;
let routeMarkers = [];

export function drawRoutes(routes, selected, onSelect) {
  if (!map?.isStyleLoaded?.()) return;
  routeClick = onSelect;
  const data = {
    type: "FeatureCollection",
    features: routes.map((route, index) => ({
      type: "Feature",
      properties: { index, selected: index === selected },
      geometry: { type: "LineString", coordinates: route.path },
    })),
  };
  if (map.getSource("wge-routes")) map.getSource("wge-routes").setData(data);
  else {
    map.addSource("wge-routes", { type: "geojson", data });
    map.addLayer({
      id: "wge-routes-alt-casing",
      type: "line",
      source: "wge-routes",
      filter: ["!=", ["get", "selected"], true],
      paint: { "line-color": "#ffffff", "line-width": 8, "line-opacity": 0.9 },
    });
    map.addLayer({
      id: "wge-routes-alt",
      type: "line",
      source: "wge-routes",
      filter: ["!=", ["get", "selected"], true],
      paint: { "line-color": "#80868b", "line-width": 5, "line-opacity": 0.95 },
    });
    map.addLayer({
      id: "wge-routes-casing",
      type: "line",
      source: "wge-routes",
      filter: ["==", ["get", "selected"], true],
      paint: { "line-color": "#174ea6", "line-width": 12 },
    });
    map.addLayer({
      id: "wge-routes-selected",
      type: "line",
      source: "wge-routes",
      filter: ["==", ["get", "selected"], true],
      paint: { "line-color": "#4285f4", "line-width": 7 },
    });
    for (const id of ["wge-routes-alt", "wge-routes-selected", "wge-routes-alt-casing", "wge-routes-casing"]) {
      map.on("click", id, (event) => {
        const index = event.features?.[0]?.properties?.index;
        if (index != null) routeClick?.(Number(index));
      });
      map.on("mouseenter", id, () => {
        map.getCanvas().style.cursor = "pointer";
      });
      map.on("mouseleave", id, () => {
        map.getCanvas().style.cursor = "";
      });
    }
  }
  drawRouteMarkers(routes, selected);
}

function drawRouteMarkers(routes, selected) {
  routeMarkers.forEach((marker) => marker.remove());
  routeMarkers = [];
  routes.forEach((route, index) => {
    const point = pointAlong(route.path, 0.42 + index * 0.08);
    if (!point) return;
    const button = document.createElement("button");
    button.type = "button";
    button.className = `route-bubble${index === selected ? " is-selected" : ""}`;
    button.textContent = route.duration;
    button.addEventListener("click", (event) => {
      event.stopPropagation();
      routeClick?.(index);
    });
    routeMarkers.push(new maplibregl.Marker({ element: button, anchor: "bottom", offset: [0, -6] }).setLngLat(point).addTo(map));
  });
  const chosen = routes[selected];
  if (!chosen?.path?.length) return;
  routeMarkers.push(markerDot(chosen.path[0]));
  routeMarkers.push(markerPin(chosen.path[chosen.path.length - 1]));
}

function pointAlong(path, fraction) {
  if (!path?.length) return null;
  const index = Math.min(path.length - 1, Math.max(0, Math.round((path.length - 1) * fraction)));
  return path[index];
}

function markerDot(lngLat) {
  const dot = document.createElement("span");
  dot.className = "route-origin-dot";
  return new maplibregl.Marker({ element: dot }).setLngLat(lngLat).addTo(map);
}

function markerPin(lngLat) {
  const pin = document.createElement("span");
  pin.className = "route-dest-pin";
  pin.innerHTML = `<span class="material-symbols-outlined">location_on</span>`;
  return new maplibregl.Marker({ element: pin, anchor: "bottom" }).setLngLat(lngLat).addTo(map);
}

export function clearRoutes() {
  if (!map) return;
  routeMarkers.forEach((marker) => marker.remove());
  routeMarkers = [];
  for (const id of ["wge-routes-selected", "wge-routes-casing", "wge-routes-alt", "wge-routes-alt-casing"]) {
    if (map.getLayer(id)) map.removeLayer(id);
  }
  if (map.getSource("wge-routes")) map.removeSource("wge-routes");
}

export function fitRoute(path, onFramed) {
  if (!map || path.length < 2) return;
  const bounds = path.reduce((box, [lng, lat]) => box.extend([lng, lat]), new maplibregl.LngLatBounds(path[0], path[0]));
  const token = ++suppressCamera;
  routeFrame = onFramed;
  const narrow = window.matchMedia("(max-width: 700px)").matches;
  const padding = narrow
    ? { top: 28, right: 28, bottom: 230, left: 28 }
    : { top: 56, right: 48, bottom: 48, left: 440 };
  map.fitBounds(bounds, { padding, duration: prefersReducedMotion() ? 0 : 700, maxZoom: 15 });
  map.once("moveend", () => {
    if (suppressCamera === token) {
      window.setTimeout(() => {
        if (suppressCamera === token) suppressCamera = 0;
      }, 0);
    }
    const framed = routeFrame;
    routeFrame = null;
    framed?.();
  });
}

export function mapPointAt(x, y) {
  if (!map) return null;
  const rect = map.getCanvas().getBoundingClientRect();
  const point = map.unproject([x - rect.left, y - rect.top]);
  return { lat: point.lat, lng: point.lng };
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
    height: map.getContainer().clientHeight,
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

let coneMarker = null;

let coneDrop = null;
let coverageToken = 0;

export function onViewConeDrop(listener) {
  coneDrop = listener;
}

export function showViewCone(lat, lng, heading) {
  if (!map || !Number.isFinite(lat) || !Number.isFinite(lng)) return;
  if (!coneMarker) {
    const element = document.createElement("div");
    element.className = "pegman-marker";
    element.innerHTML = `<span class="view-cone"></span>${pegmanSvg()}`;
    element.dataset.heading = "0";
    element.addEventListener("click", (event) => event.stopPropagation());
    element.addEventListener("pointerdown", (event) => event.stopPropagation());
    coneMarker = new maplibregl.Marker({ element, rotationAlignment: "map", pitchAlignment: "map", anchor: "center", draggable: true })
      .setLngLat([lng, lat])
      .addTo(map);
    coneMarker.on("dragstart", () => {
      void showStreetCoverage();
    });
    coneMarker.on("dragend", () => {
      hideStreetCoverage();
      const point = coneMarker.getLngLat();
      coneDrop?.(point.lat, point.lng);
    });
  }
  const rotation = Number.isFinite(heading) ? ((heading % 360) + 360) % 360 : 0;
  coneMarker.setLngLat([lng, lat]);
  coneMarker.setRotation(rotation);
  coneMarker.getElement().hidden = false;
  coneMarker.getElement().dataset.heading = String(Math.round(rotation));
}

export async function showStreetCoverage() {
  if (!map) return;
  const token = ++coverageToken;
  try {
    const session = await ensureGoogleSession("coverage", getLocale());
    if (token !== coverageToken || !map.isStyleLoaded()) return;
    watchGoogleTiles();
    const tiles = [googleTileUrl(session)];
    if (map.getSource("google-sv-coverage")) map.getSource("google-sv-coverage").setTiles(tiles);
    else map.addSource("google-sv-coverage", { type: "raster", tiles, tileSize: 256, maxzoom: 22 });
    if (!map.getLayer("google-sv-coverage")) {
      map.addLayer({ id: "google-sv-coverage", type: "raster", source: "google-sv-coverage", paint: { "raster-opacity": 0.72 } });
    }
    map.setLayoutProperty("google-sv-coverage", "visibility", "visible");
  } catch {
    /* Coverage tiles are optional. A failed session just skips the blue highlight. */
  }
}

export function hideStreetCoverage() {
  coverageToken += 1;
  if (map?.getLayer("google-sv-coverage")) map.setLayoutProperty("google-sv-coverage", "visibility", "none");
}

function pegmanSvg() {
  return `<svg class="pegman-fig" viewBox="0 0 32 48" aria-hidden="true"><circle cx="16" cy="9" r="6.5" fill="#fbbc04" stroke="#202124" stroke-width="1.6"/><path d="M9 20h14l-1.6 16h-3.2l-2.2-9-2.2 9H10.6z" fill="#fbbc04" stroke="#202124" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
}

export function hideViewCone() {
  coneMarker?.getElement() && (coneMarker.getElement().hidden = true);
}

let addressPopup = null;

export function showAddressPopup(lat, lng, text) {
  if (!map || !Number.isFinite(lat) || !Number.isFinite(lng)) return;
  addressPopup?.remove();
  const body = document.createElement("div");
  body.className = "addr-popup-body";
  body.textContent = text;
  addressPopup = new maplibregl.Popup({ closeButton: true, maxWidth: "300px", className: "addr-popup", offset: 12 })
    .setLngLat([lng, lat])
    .setDOMContent(body)
    .addTo(map);
}

function loadBasemap() {
  try {
    const stored = localStorage.getItem(BASEMAP_KEY);
    if (stored === "roadmap" || stored === "hybrid" || stored === "osm") return stored;
  } catch {
    /* ignore */
  }
  return "osm";
}

function saveBasemap(kind) {
  try {
    localStorage.setItem(BASEMAP_KEY, kind);
  } catch {
    /* ignore */
  }
}

export function getBasemap() {
  return basemap;
}

export function onBasemap(listener) {
  basemapListeners.add(listener);
  return () => basemapListeners.delete(listener);
}

function notifyBasemap() {
  basemapListeners.forEach((listener) => listener(basemap));
}

export function onGoogleCopyright(listener) {
  copyrightListener = listener;
}

export async function setBasemap(next) {
  const kind = next === "roadmap" || next === "hybrid" ? next : "osm";
  const previous = basemap;
  if (kind === "osm") {
    basemap = "osm";
    saveBasemap("osm");
    showOsmBase();
    notifyBasemap();
    return;
  }
  let session = "";
  try {
    session = await ensureGoogleSession(kind, getLocale());
  } catch (error) {
    basemap = previous === "roadmap" || previous === "hybrid" ? "osm" : previous;
    showOsmBase();
    notifyBasemap();
    throw error;
  }
  if (kind === basemap && session === activeSession && map?.getLayer?.(GOOGLE_LAYER)) {
    notifyBasemap();
    return;
  }
  basemap = kind;
  saveBasemap(kind);
  activeSession = session;
  showGoogleBase(session);
  notifyBasemap();
  scheduleCopyright();
}

export async function refreshBasemapLanguage() {
  if (basemap === "osm") return;
  await setBasemap(basemap);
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
  map.on("moveend", () => {
    publishCamera(true);
    scheduleCopyright();
  });
  let press = null;
  map.getCanvas().addEventListener("pointerdown", (event) => {
    const rect = map.getCanvas().getBoundingClientRect();
    press = { x: event.clientX - rect.left, y: event.clientY - rect.top };
  });
  map.on("click", (event) => {
    if (press) {
      const dx = event.point.x - press.x;
      const dy = event.point.y - press.y;
      press = null;
      if (dx * dx + dy * dy > 16) return;
    }
    const target = event.originalEvent?.target;
    if (target instanceof Element && target.closest(".pin, .pegman-marker")) return;
    const onRoute = map.queryRenderedFeatures(event.point, { layers: ["wge-routes-alt", "wge-routes-selected", "wge-routes-casing", "wge-routes-alt-casing"].filter((id) => map.getLayer(id)) });
    if (onRoute.length) return;
    pending?.onPick?.(event.lngLat.lat, event.lngLat.lng);
  });
  map.on("load", () => {
    ready = true;
    clearTimeout(failTimer);
    map.resize();
    if (pending) apply(pending);
    if (basemap !== "osm") {
      void setBasemap(basemap).catch(() => notifyBasemap());
    } else {
      notifyBasemap();
    }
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

function showOsmBase() {
  if (!map?.isStyleLoaded?.()) return;
  if (map.getLayer(GOOGLE_LAYER)) map.setLayoutProperty(GOOGLE_LAYER, "visibility", "none");
  for (const [id, visibility] of hiddenBase) {
    if (map.getLayer(id)) map.setLayoutProperty(id, "visibility", visibility);
  }
  hiddenBase.clear();
  activeSession = "";
  copyrightListener?.("");
}

function googleTileUrl(session) {
  return `https://tile.googleapis.com/v1/2dtiles/{z}/{x}/{y}?session=${encodeURIComponent(session)}&key=${encodeURIComponent(GOOGLE_MAPS_API_KEY)}`;
}

function watchGoogleTiles() {
  if (!map || map._wgeGoogleCount) return;
  map._wgeGoogleCount = true;
  map.on("data", (event) => {
    if ((event.sourceId !== GOOGLE_LAYER && event.sourceId !== "google-sv-coverage") || !event.tile || event.tile.state !== "loaded") return;
    if (countedTiles.has(event.tile)) return;
    countedTiles.add(event.tile);
    record2dTile();
  });
}

function showGoogleBase(session) {
  if (!map?.isStyleLoaded?.()) return;
  watchGoogleTiles();
  const tiles = [googleTileUrl(session)];
  if (map.getSource(GOOGLE_LAYER)) {
    map.getSource(GOOGLE_LAYER).setTiles(tiles);
  } else {
    map.addSource(GOOGLE_LAYER, { type: "raster", tiles, tileSize: 256, maxzoom: 22 });
    const first = map.getStyle().layers.find((layer) => layer.id !== "wge-country-line")?.id;
    map.addLayer({ id: GOOGLE_LAYER, type: "raster", source: GOOGLE_LAYER }, first);
  }
  for (const layer of map.getStyle().layers) {
    if (layer.id === GOOGLE_LAYER || layer.id === "google-sv-coverage" || layer.id === "wge-country-line" || layer.id.startsWith("wge-routes")) continue;
    if (!hiddenBase.has(layer.id)) hiddenBase.set(layer.id, map.getLayoutProperty(layer.id, "visibility") || "visible");
    map.setLayoutProperty(layer.id, "visibility", "none");
  }
  map.setLayoutProperty(GOOGLE_LAYER, "visibility", "visible");
}

function scheduleCopyright() {
  if (basemap === "osm" || !activeSession || !map) return;
  clearTimeout(copyrightTimer);
  copyrightTimer = window.setTimeout(() => {
    const bounds = map?.getBounds?.();
    if (!bounds) return;
    void fetchGoogleCopyright(activeSession, bounds, map.getZoom()).then((text) => copyrightListener?.(text));
  }, 450);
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
