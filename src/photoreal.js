import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { haversine, prefersReducedMotion } from "./format.js";
import { recordRootLoad } from "./quota.js";
import { loadCesium, plainViewerOptions } from "./cesium-runtime.js";
import { bindOsmLabels, focusOsmLabels, refreshOsmLabels } from "./osm-labels.js";

const OBLIQUE_PITCH = -42;
const MERCATOR_MPP = 156543.03392;
const HALF_FOV = Math.PI / 6;

let viewer = null;
let tileset = null;
let loading = null;
let lastFly = "";
let failedKind = "";
let flightToken = 0;
let ignoreMoveEnd = false;
let onUserCamera = null;
let resizeObserver = null;

export function getTileState() {
  if (tileset) return { phase: "ready", errorKind: "" };
  if (loading) return { phase: "loading", errorKind: "" };
  if (failedKind) return { phase: "error", errorKind: failedKind };
  return { phase: "idle", errorKind: "" };
}

function errorKind(error) {
  const status = error?.statusCode || error?.response?.status || error?.target?.statusCode;
  const message = String(error?.message || error || "");
  if (status === 401 || status === 403 || /401|403|denied|referer|referrer|api key/i.test(message)) return "restricted";
  return "generic";
}

export async function showPhotoreal(container, target, { skipFly = false } = {}) {
  container.hidden = false;
  const Cesium = await loadCesium();
  if (!viewer || viewer.isDestroyed?.()) {
    viewer = new Cesium.Viewer(container, plainViewerOptions(Cesium, false));
    viewer.resolutionScale = window.innerWidth < 800 ? 0.7 : 0.9;
    viewer.scene.globe.show = false;
    viewer.scene.backgroundColor = Cesium.Color.fromCssColorString("#102028");
    viewer.scene.skyAtmosphere.show = true;
    bindOsmLabels(viewer);
    viewer.camera.moveEnd.addEventListener(onCameraIdle);
    resizeObserver?.disconnect();
    resizeObserver = new ResizeObserver(() => resizePhotoreal());
    resizeObserver.observe(container);
  }
  viewer.useDefaultRenderLoop = true;
  viewer.resize();
  if (!tileset && !loading) {
    loading = Cesium.createGooglePhotorealistic3DTileset(
      { key: GOOGLE_MAPS_API_KEY },
      {
        showCreditsOnScreen: true,
        cacheBytes: window.innerWidth < 800 ? 96 * 1024 * 1024 : 256 * 1024 * 1024,
        maximumCacheOverflowBytes: window.innerWidth < 800 ? 48 * 1024 * 1024 : 128 * 1024 * 1024,
      },
    )
      .then((created) => {
        tileset = created;
        viewer.scene.primitives.add(tileset);
        recordRootLoad();
        tileset.tileFailed.addEventListener((event) => {
          const kind = errorKind(event?.error || event);
          if (kind === "restricted") {
            failedKind = kind;
            tileset.show = false;
          }
        });
        failedKind = "";
        tileset.initialTilesLoaded.addEventListener(() => refreshOsmLabels());
        viewer.scene.requestRender();
      })
      .catch((error) => {
        failedKind = errorKind(error);
        loading = null;
        throw error;
      });
  }
  if (!skipFly) fly(Cesium, target);
  else if (target) focusOsmLabels(target.lat, target.lng);
  try {
    await loading;
  } catch {
    /* status is read from getTileState */
  }
  viewer.resize();
  viewer.scene.requestRender();
}

function fly(Cesium, target) {
  if (!viewer || target?.lat == null) return;
  const key = `${target.lat.toFixed(4)},${target.lng.toFixed(4)},${target.close ? 1 : 0}`;
  if (key === lastFly) {
    viewer.scene.requestRender();
    return;
  }
  lastFly = key;
  const range = target.close ? 1700 : 9000;
  const pitch = target.close ? -38 : -48;
  viewer.camera.flyToBoundingSphere(new Cesium.BoundingSphere(Cesium.Cartesian3.fromDegrees(target.lng, target.lat, 0), 120), {
    offset: new Cesium.HeadingPitchRange(Cesium.Math.toRadians(28), Cesium.Math.toRadians(pitch), range),
    duration: prefersReducedMotion() ? 0 : 1.5,
  });
}

export function rangeForZoom(zoom, lat, width) {
  const metersPerPixel = (MERCATOR_MPP * Math.cos((lat * Math.PI) / 180)) / 2 ** zoom;
  const ground = Math.max(240, width || 640) * metersPerPixel;
  const range = ground / 2 / Math.tan(HALF_FOV);
  return Math.min(2_400_000, Math.max(260, range));
}

export function zoomForRange(range, lat, width) {
  const ground = 2 * range * Math.tan(HALF_FOV);
  const metersPerPixel = ground / Math.max(240, width || 640);
  const cos = Math.max(0.2, Math.cos((lat * Math.PI) / 180));
  const zoom = Math.log2((MERCATOR_MPP * cos) / metersPerPixel);
  return Math.min(18, Math.max(2, zoom));
}

export function readPhotorealCamera(width) {
  const look = lookAtScreenCenter();
  if (!look) return null;
  return {
    lng: look.lng,
    lat: look.lat,
    zoom: zoomForRange(look.range, look.lat, width),
    bearing: look.bearing,
    width,
  };
}

export function watchPhotorealCamera(listener) {
  onUserCamera = listener;
}

export function aimPhotoreal(camera, { animate = true } = {}) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || camera?.lat == null) return;
  const width = camera.width || viewer.scene.canvas.clientWidth;
  const current = readPhotorealCamera(width);
  if (current && nearlySame(camera, current)) return;
  const range = rangeForZoom(camera.zoom, camera.lat, width);
  const token = ++flightToken;
  const node = document.querySelector("#photoreal");
  if (node) node.dataset.aim = `${camera.lat.toFixed(4)},${camera.lng.toFixed(4)},${(camera.zoom || 0).toFixed(2)},${Math.round(camera.bearing || 0)}`;
  focusOsmLabels(camera.lat, camera.lng);
  viewer.camera.flyToBoundingSphere(new Cesium.BoundingSphere(Cesium.Cartesian3.fromDegrees(camera.lng, camera.lat, 0), 30), {
    offset: new Cesium.HeadingPitchRange(Cesium.Math.toRadians(camera.bearing || 0), Cesium.Math.toRadians(OBLIQUE_PITCH), range),
    duration: animate && !prefersReducedMotion() ? 0.6 : 0,
    complete: () => {
      if (token !== flightToken) return;
      ignoreMoveEnd = true;
      window.setTimeout(() => {
        if (ignoreMoveEnd && token === flightToken) ignoreMoveEnd = false;
      }, 800);
    },
  });
}

function onCameraIdle() {
  if (ignoreMoveEnd) {
    ignoreMoveEnd = false;
    return;
  }
  const look = lookAtScreenCenter();
  if (look) focusOsmLabels(look.lat, look.lng);
  onUserCamera?.();
}

function lookAtScreenCenter() {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return null;
  const canvas = viewer.scene.canvas;
  const hit = viewer.camera.pickEllipsoid(new Cesium.Cartesian2(canvas.clientWidth / 2, canvas.clientHeight / 2), Cesium.Ellipsoid.WGS84);
  if (!hit) return null;
  const carto = Cesium.Cartographic.fromCartesian(hit);
  return {
    lat: Cesium.Math.toDegrees(carto.latitude),
    lng: Cesium.Math.toDegrees(carto.longitude),
    range: Cesium.Cartesian3.distance(viewer.camera.positionWC, hit),
    bearing: Cesium.Math.toDegrees(viewer.camera.heading),
  };
}

function nearlySame(a, b) {
  return haversine(a.lat, a.lng, b.lat, b.lng) < 0.02 && Math.abs(a.zoom - b.zoom) < 0.06 && bearingGap(a.bearing, b.bearing) < 3;
}

function bearingGap(a, b) {
  const raw = Math.abs((a || 0) - (b || 0)) % 360;
  return raw > 180 ? 360 - raw : raw;
}

export function pausePhotoreal() {
  if (viewer && !viewer.isDestroyed?.()) viewer.useDefaultRenderLoop = false;
}

export function resizePhotoreal() {
  if (!viewer || viewer.isDestroyed?.()) return;
  viewer.resize();
  viewer.scene.requestRender();
}

export async function retryPhotoreal(container, target, options) {
  failedKind = "";
  loading = null;
  if (tileset && viewer) {
    viewer.scene.primitives.remove(tileset);
    tileset = null;
  }
  lastFly = "";
  await showPhotoreal(container, target, options);
}
