import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { asset, haversine, prefersReducedMotion } from "./format.js";
import { recordRootLoad } from "./quota.js";
import { loadCesium, plainViewerOptions } from "./cesium-runtime.js";
import { bindOsmLabels, focusOsmLabels, refreshOsmLabels } from "./osm-labels.js";

export const CITY_TILE_ZOOM = 5.5;

const MERCATOR_MPP = 156543.03392;
const HALF_FOV = Math.PI / 6;

let viewer = null;
let tileset = null;
let loading = null;
let tilesWanted = false;
let tilesPainted = false;
let failedKind = "";
let flightToken = 0;
let aimedAt = 0;
let ignoreMoveEnd = false;
let onUserCamera = null;
let resizeObserver = null;
let suppressUserSync = 0;
let liveSyncTimer = 0;
let endKick = 0;
let framedOnce = false;

export function getTileState() {
  if (!tilesWanted) return { phase: "idle", errorKind: "" };
  if (tileset) return { phase: "ready", errorKind: "" };
  if (loading) return { phase: "loading", errorKind: "" };
  if (failedKind) return { phase: "error", errorKind: failedKind };
  return { phase: "idle", errorKind: "" };
}

export function cityTilesWanted() {
  return tilesWanted;
}

function errorKind(error) {
  const status = error?.statusCode || error?.response?.status || error?.target?.statusCode;
  const message = String(error?.message || error || "");
  if (status === 401 || status === 403 || /401|403|denied|referer|referrer|api key/i.test(message)) return "restricted";
  return "generic";
}

export async function showEarth(container) {
  container.hidden = false;
  const Cesium = await loadCesium();
  if (!viewer || viewer.isDestroyed?.()) {
    const imagery = await Cesium.SingleTileImageryProvider.fromUrl(asset("textures/earth-day.jpg"), {
      credit: "NASA Visible Earth",
    });
    viewer = new Cesium.Viewer(container, plainViewerOptions(Cesium, new Cesium.ImageryLayer(imagery)));
    viewer.resolutionScale = window.innerWidth < 800 ? 0.7 : 0.9;
    viewer.scene.globe.enableLighting = false;
    viewer.scene.globe.show = true;
    viewer.scene.globe.baseColor = Cesium.Color.fromCssColorString("#1a4c7c");
    viewer.scene.backgroundColor = Cesium.Color.fromCssColorString("#07141c");
    viewer.scene.skyAtmosphere.show = true;
    viewer.camera.percentageChanged = 0.01;
    viewer.camera.setView({ destination: Cesium.Cartesian3.fromDegrees(12, 18, 18_000_000) });
    viewer.scene.globe.tileLoadProgressEvent.addEventListener(() => viewer.scene.requestRender());
    bindOsmLabels(viewer);
    viewer.camera.moveEnd.addEventListener(onCameraIdle);
    viewer.camera.changed.addEventListener(onCameraChanged);
    bindCameraGestures(viewer.scene.canvas);
    resizeObserver?.disconnect();
    resizeObserver = new ResizeObserver(() => resizePhotoreal());
    resizeObserver.observe(container);
  }
  if (!tilesWanted || !tileset?.show) viewer.scene.globe.show = true;
  viewer.useDefaultRenderLoop = true;
  viewer.resize();
  frameGlobe();
  window.setTimeout(frameGlobe, 120);
  window.setTimeout(frameGlobe, 500);
  markTiles();
  rememberMarkers();
}

function frameGlobe() {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return;
  const canvas = viewer.scene.canvas;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (width < 2 || height < 2) return;
  viewer.resize();
  if (!framedOnce) {
    const hit = viewer.camera.pickEllipsoid(new Cesium.Cartesian2(width / 2, height / 2), Cesium.Ellipsoid.WGS84);
    const recentlyAimed = Date.now() - aimedAt < 1200;
    if (!hit && !recentlyAimed) {
      viewer.camera.setView({ destination: Cesium.Cartesian3.fromDegrees(12, 18, 18_000_000) });
    }
    framedOnce = true;
  }
  if (!tilesWanted || !tileset?.show || !tilesPainted) viewer.scene.globe.show = true;
  viewer.scene.requestRender();
}

function markTiles() {
  const node = document.querySelector("#photoreal");
  if (!node) return;
  node.dataset.tiles = tileset?.show ? "google" : tilesWanted ? (failedKind ? "error" : "loading") : "globe";
}

export function setCityTiles(enabled) {
  tilesWanted = Boolean(enabled);
  if (viewer && !viewer.isDestroyed?.()) {
    if (!tilesWanted) {
      if (tileset) tileset.show = false;
      viewer.scene.globe.show = true;
    } else {
      ensureTiles();
      if (tileset) {
        tileset.show = failedKind !== "restricted";
        viewer.scene.globe.show = !(tileset.show && tilesPainted);
      } else {
        viewer.scene.globe.show = true;
      }
    }
    viewer.scene.requestRender();
  }
  markTiles();
}

function ensureTiles() {
  const Cesium = window.Cesium;
  if (!Cesium || !viewer || tileset || loading || failedKind) return;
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
      tilesPainted = false;
      viewer.scene.primitives.add(tileset);
      recordRootLoad();
      tileset.show = tilesWanted && failedKind !== "restricted";
      viewer.scene.globe.show = true;
      markTiles();
      tileset.tileFailed.addEventListener((event) => {
        const kind = errorKind(event?.error || event);
        if (kind === "restricted") {
          failedKind = kind;
          tilesPainted = false;
          tileset.show = false;
          viewer.scene.globe.show = true;
          viewer.scene.requestRender();
        }
      });
      failedKind = "";
      tileset.initialTilesLoaded.addEventListener(() => {
        tilesPainted = true;
        if (tilesWanted && tileset?.show) viewer.scene.globe.show = false;
        if (tilesWanted) refreshOsmLabels();
        rememberMarkers();
        viewer.scene.requestRender();
      });
      viewer.scene.requestRender();
    })
    .catch((error) => {
      failedKind = errorKind(error);
      loading = null;
      if (viewer && !viewer.isDestroyed?.()) {
        viewer.scene.globe.show = true;
        viewer.scene.requestRender();
      }
      markTiles();
    });
}

export function rangeForZoom(zoom, lat, width) {
  const metersPerPixel = (MERCATOR_MPP * Math.cos((lat * Math.PI) / 180)) / 2 ** zoom;
  const ground = Math.max(240, width || 640) * metersPerPixel;
  const range = ground / 2 / Math.tan(HALF_FOV);
  return Math.min(42_000_000, Math.max(260, range));
}

const EARTH_RADIUS = 6_378_137;

function add3(a, b) {
  return [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
}

function sub3(a, b) {
  return [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
}

function scale3(a, s) {
  return [a[0] * s, a[1] * s, a[2] * s];
}

function dot3(a, b) {
  return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

function norm3(a) {
  const length = Math.hypot(a[0], a[1], a[2]) || 1;
  return scale3(a, 1 / length);
}

function surfacePoint(lat, lng) {
  const phi = (lat * Math.PI) / 180;
  const lambda = (lng * Math.PI) / 180;
  return [
    EARTH_RADIUS * Math.cos(phi) * Math.cos(lambda),
    EARTH_RADIUS * Math.cos(phi) * Math.sin(lambda),
    EARTH_RADIUS * Math.sin(phi),
  ];
}

function localUp(lat, lng) {
  return norm3(surfacePoint(lat, lng));
}

function localNorth(lat, lng) {
  const phi = (lat * Math.PI) / 180;
  const lambda = (lng * Math.PI) / 180;
  return norm3([
    -Math.sin(phi) * Math.cos(lambda),
    -Math.sin(phi) * Math.sin(lambda),
    Math.cos(phi),
  ]);
}

function sphereHit(origin, direction) {
  const toward = norm3(direction);
  const projection = dot3(origin, toward);
  const offset = dot3(origin, origin) - EARTH_RADIUS * EARTH_RADIUS;
  const disc = projection * projection - offset;
  if (disc < 0) return null;
  const root = Math.sqrt(disc);
  const near = -projection - root;
  const far = -projection + root;
  const distance = near > 1 ? near : far > 1 ? far : null;
  if (distance == null) return null;
  return add3(origin, scale3(toward, distance));
}

function arcMeters(a, b) {
  const cosine = Math.min(1, Math.max(-1, dot3(norm3(a), norm3(b))));
  return Math.acos(cosine) * EARTH_RADIUS;
}

export function spanAtRange(range, lat, lng, pitchDeg, fovyRad) {
  const depression = (-pitchDeg * Math.PI) / 180;
  const half = fovyRad / 2;
  const up = localUp(lat, lng);
  const north = localNorth(lat, lng);
  const target = surfacePoint(lat, lng);
  const camera = add3(target, scale3(sub3(scale3(up, Math.sin(depression)), scale3(north, Math.cos(depression))), range));
  const view = norm3(sub3(target, camera));
  const screenUp = norm3(sub3(up, scale3(view, dot3(up, view))));
  const ray = (sign) => norm3(add3(scale3(view, Math.cos(half)), scale3(screenUp, sign * Math.sin(half))));
  const top = sphereHit(camera, ray(1));
  const bottom = sphereHit(camera, ray(-1));
  if (!top || !bottom) return null;
  return arcMeters(top, bottom);
}

function flatRange(span, pitchDeg, fovyRad) {
  const depression = (-pitchDeg * Math.PI) / 180;
  const half = fovyRad / 2;
  if (depression <= half + 0.04) return span / (2 * Math.tan(half));
  const cot = (angle) => 1 / Math.tan(angle);
  const height = span / Math.abs(cot(depression - half) - cot(depression + half));
  return height / Math.sin(depression);
}

export function rangeForSpan(span, lat, lng, pitchDeg, fovyRad) {
  const guess = flatRange(span, pitchDeg, fovyRad);
  let low = Math.max(260, guess * 0.15);
  let high = Math.min(42_000_000, Math.max(guess * 4, low * 2));
  let best = Math.min(42_000_000, Math.max(260, guess));
  for (let step = 0; step < 24; step += 1) {
    const mid = (low + high) / 2;
    const seen = spanAtRange(mid, lat, lng, pitchDeg, fovyRad);
    if (seen == null) {
      high = mid;
      continue;
    }
    best = mid;
    if (seen < span) low = mid;
    else high = mid;
  }
  return Math.min(42_000_000, Math.max(260, best));
}

function groundSpan(zoom, lat, pixels) {
  const metersPerPixel = (MERCATOR_MPP * Math.cos((lat * Math.PI) / 180)) / 2 ** zoom;
  return Math.max(40, metersPerPixel * Math.max(32, pixels || 640));
}

function zoomForSpan(span, lat, pixels) {
  const metersPerPixel = span / Math.max(32, pixels || 640);
  const cos = Math.max(0.2, Math.cos((lat * Math.PI) / 180));
  const zoom = Math.log2((MERCATOR_MPP * cos) / metersPerPixel);
  return Math.min(20, Math.max(1, zoom));
}

function pitchForZoom(zoom) {
  if (zoom >= 6) return -42;
  if (zoom <= 2.2) return -70;
  return -70 + ((zoom - 2.2) / (6 - 2.2)) * 28;
}

export function zoomForRange(range, lat, width) {
  const ground = 2 * range * Math.tan(HALF_FOV);
  const metersPerPixel = ground / Math.max(240, width || 640);
  const cos = Math.max(0.2, Math.cos((lat * Math.PI) / 180));
  const zoom = Math.log2((MERCATOR_MPP * cos) / metersPerPixel);
  return Math.min(18, Math.max(2, zoom));
}

export function readPhotorealCamera(width, height) {
  const look = lookAtScreenCenter();
  if (!look) return null;
  const map = document.querySelector("#map");
  const pixels = height || map?.clientHeight || 640;
  const span = verticalGroundSpan();
  const zoom = span ? zoomForSpan(span, look.lat, pixels) : zoomForRange(look.range, look.lat, width || pixels);
  return {
    lng: look.lng,
    lat: look.lat,
    zoom,
    bearing: look.bearing,
    width: width || map?.clientWidth || pixels,
    height: pixels,
  };
}

export function watchPhotorealCamera(listener) {
  onUserCamera = listener;
}

export function aimPhotoreal(camera, { animate = true } = {}) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || camera?.lat == null) return;
  aimedAt = Date.now();
  const width = camera.width || viewer.scene.canvas.clientWidth;
  if (width < 2 || viewer.scene.canvas.clientHeight < 2) {
    window.setTimeout(() => aimPhotoreal(camera, { animate: false }), 80);
    return;
  }
  const current = readPhotorealCamera(width, camera.height);
  if (current && nearlySame(camera, current)) return;
  const pitch = pitchForZoom(camera.zoom || 2);
  const fovy = viewer.camera.frustum?.fovy || Math.PI / 3;
  const span = groundSpan(camera.zoom, camera.lat, camera.height || viewer.scene.canvas.clientHeight);
  const range = rangeForSpan(span, camera.lat, camera.lng, pitch, fovy);
  const token = ++flightToken;
  const node = document.querySelector("#photoreal");
  if (node) node.dataset.aim = `${camera.lat.toFixed(4)},${camera.lng.toFixed(4)},${(camera.zoom || 0).toFixed(2)},${Math.round(camera.bearing || 0)}`;
  if (tilesWanted) focusOsmLabels(camera.lat, camera.lng);
  const release = holdProgrammatic(animate && !prefersReducedMotion() ? 1000 : 220);
  viewer.camera.flyToBoundingSphere(new Cesium.BoundingSphere(Cesium.Cartesian3.fromDegrees(camera.lng, camera.lat, 0), 30), {
    offset: new Cesium.HeadingPitchRange(Cesium.Math.toRadians(camera.bearing || 0), Cesium.Math.toRadians(pitch), range),
    duration: animate && !prefersReducedMotion() ? 0.6 : 0,
    complete: () => {
      if (token !== flightToken) {
        release();
        return;
      }
      ignoreMoveEnd = true;
      window.setTimeout(() => {
        if (ignoreMoveEnd && token === flightToken) ignoreMoveEnd = false;
        release();
      }, 120);
    },
    cancel: () => {
      ignoreMoveEnd = false;
      release();
    },
  });
}

function onCameraChanged() {
  if (suppressUserSync > 0 || ignoreMoveEnd || !userDriving()) return;
  armMoveEnd();
  scheduleLiveSync();
}

function onCameraIdle() {
  if (ignoreMoveEnd || suppressUserSync > 0 || !userDriving()) {
    ignoreMoveEnd = false;
    return;
  }
  const look = lookAtScreenCenter();
  if (look) focusOsmLabels(look.lat, look.lng);
  onUserCamera?.({ settled: true });
}

function scheduleLiveSync() {
  if (liveSyncTimer || suppressUserSync > 0 || !userDriving()) return;
  liveSyncTimer = window.setTimeout(() => {
    liveSyncTimer = 0;
    if (suppressUserSync > 0 || ignoreMoveEnd || !userDriving()) return;
    onUserCamera?.({ settled: false });
  }, 90);
}

function armMoveEnd() {
  if (!viewer || viewer.isDestroyed?.()) return;
  window.clearTimeout(endKick);
  const wait = (viewer.scene.cameraEventWaitTime || 500) + 40;
  endKick = window.setTimeout(() => {
    if (!viewer || viewer.isDestroyed?.()) return;
    viewer.scene.requestRender();
  }, wait);
}

let extentSync = null;
let extentTimer = 0;
let lastGesture = 0;

export function bindExtentSync(listener) {
  extentSync = listener;
}

function queueExtentSync() {
  if (userDriving()) return;
  window.clearTimeout(extentTimer);
  extentTimer = window.setTimeout(() => extentSync?.(), 80);
}

function userDriving() {
  return Date.now() - lastGesture < 1400;
}

function bindCameraGestures(canvas) {
  const poke = () => {
    if (suppressUserSync > 0) return;
    lastGesture = Date.now();
    viewer?.scene.requestRender();
    armMoveEnd();
    scheduleLiveSync();
  };
  canvas.addEventListener("wheel", poke, { passive: true });
  canvas.addEventListener("pointerdown", poke);
  canvas.addEventListener("pointermove", (event) => {
    if (event.buttons) poke();
  });
}

function holdProgrammatic(ms) {
  suppressUserSync += 1;
  let released = false;
  const release = () => {
    if (released) return;
    released = true;
    suppressUserSync = Math.max(0, suppressUserSync - 1);
  };
  const timer = window.setTimeout(release, ms);
  return () => {
    window.clearTimeout(timer);
    release();
  };
}

function lookAtScreenCenter() {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return null;
  const canvas = viewer.scene.canvas;
  const ground = pickGround(canvas.clientWidth / 2, canvas.clientHeight / 2);
  if (!ground) return null;
  const center = new Cesium.Cartesian2(canvas.clientWidth / 2, canvas.clientHeight / 2);
  const hit = viewer.camera.pickEllipsoid(center, Cesium.Ellipsoid.WGS84);
  const range = hit ? Cesium.Cartesian3.distance(viewer.camera.positionWC, hit) : viewer.camera.positionCartographic?.height || 0;
  return {
    lat: ground.lat,
    lng: ground.lng,
    range,
    bearing: Cesium.Math.toDegrees(viewer.camera.heading),
  };
}

function verticalGroundSpan() {
  const Cesium = window.Cesium;
  if (!viewer || !Cesium) return null;
  const canvas = viewer.scene.canvas;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (width < 2 || height < 2) return null;
  for (const fraction of [0.46, 0.32, 0.18]) {
    const above = pickGround(width / 2, height / 2 - fraction * height);
    const below = pickGround(width / 2, height / 2 + fraction * height);
    if (!above || !below) continue;
    const distance = haversine(above.lat, above.lng, below.lat, below.lng) * 1000;
    if (distance > 5) return distance / (2 * fraction);
  }
  return null;
}

function pickGround(x, y) {
  const Cesium = window.Cesium;
  if (!viewer || !Cesium) return null;
  const point = new Cesium.Cartesian2(x, y);
  let hit = viewer.camera.pickEllipsoid(point, Cesium.Ellipsoid.WGS84);
  if (!hit && viewer.scene.globe?.pick) {
    const ray = viewer.camera.getPickRay(point);
    if (ray) {
      try {
        hit = viewer.scene.globe.pick(ray, viewer.scene);
      } catch {
        hit = null;
      }
    }
  }
  if (!hit) return null;
  const carto = Cesium.Cartographic.fromCartesian(hit);
  return {
    lat: Cesium.Math.toDegrees(carto.latitude),
    lng: Cesium.Math.toDegrees(carto.longitude),
  };
}

function nearlySame(a, b) {
  const zoom = Math.min(a.zoom || 2, b.zoom || 2);
  const km = zoom >= 10 ? 0.03 : zoom >= 6 ? 0.4 : 40;
  const zoomGap = zoom >= 8 ? 0.08 : 0.2;
  return haversine(a.lat, a.lng, b.lat, b.lng) < km && Math.abs(a.zoom - b.zoom) < zoomGap && bearingGap(a.bearing, b.bearing) < 4;
}

function bearingGap(a, b) {
  const raw = Math.abs((a || 0) - (b || 0)) % 360;
  return raw > 180 ? 360 - raw : raw;
}

let routeEntities = [];
let flyTimer = 0;
let flyToken = 0;

export function showRoute3d(path) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || path.length < 2) return;
  clearRoute3d();
  const positions = Cesium.Cartesian3.fromDegreesArray(path.flat());
  routeEntities.push(viewer.entities.add({
    polyline: {
      positions,
      clampToGround: true,
      classificationType: Cesium.ClassificationType.BOTH,
      width: 8,
      material: Cesium.Color.fromCssColorString("#1a73e8"),
    },
  }));
  const start = path[0];
  const end = path[path.length - 1];
  for (const [lng, lat, color] of [[start[0], start[1], "#188038"], [end[0], end[1], "#d93025"]]) {
    routeEntities.push(viewer.entities.add({
      position: Cesium.Cartesian3.fromDegrees(lng, lat),
      point: {
        pixelSize: 14,
        color: Cesium.Color.fromCssColorString(color),
        outlineColor: Cesium.Color.WHITE,
        outlineWidth: 2,
        disableDepthTestDistance: Number.POSITIVE_INFINITY,
      },
    }));
  }
  viewer.scene.requestRender();
}

export function frameRoute3d(path) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || path.length < 2) return;
  stopFlyAlong();
  const sphere = Cesium.BoundingSphere.fromPoints(Cesium.Cartesian3.fromDegreesArray(path.flat()));
  viewer.camera.flyToBoundingSphere(sphere, {
    offset: new Cesium.HeadingPitchRange(viewer.camera.heading, Cesium.Math.toRadians(-48), Math.max(sphere.radius * 2.6, 800)),
    duration: prefersReducedMotion() ? 0 : 1.1,
  });
}

export function flyAlongRoute(path, speed = 1) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || path.length < 2) return;
  stopFlyAlong();
  const token = ++flyToken;
  const step = Math.max(1, Math.round(path.length / (240 / speed)));
  let index = 0;
  const tick = () => {
    if (token !== flyToken || !viewer || viewer.isDestroyed?.()) return;
    const here = path[index];
    const ahead = path[Math.min(path.length - 1, index + step)];
    const heading = Math.atan2(
      Math.sin(((ahead[0] - here[0]) * Math.PI) / 180) * Math.cos((ahead[1] * Math.PI) / 180),
      Math.cos((here[1] * Math.PI) / 180) * Math.sin((ahead[1] * Math.PI) / 180) -
        Math.sin((here[1] * Math.PI) / 180) * Math.cos((ahead[1] * Math.PI) / 180) * Math.cos(((ahead[0] - here[0]) * Math.PI) / 180),
    );
    viewer.camera.setView({
      destination: Cesium.Cartesian3.fromDegrees(here[0], here[1], 520),
      orientation: { heading, pitch: Cesium.Math.toRadians(-38), roll: 0 },
    });
    viewer.scene.requestRender();
    index += step;
    if (index < path.length) flyTimer = window.setTimeout(tick, 70);
  };
  tick();
}

export function stopFlyAlong() {
  flyToken += 1;
  clearTimeout(flyTimer);
}

export function clearRoute3d() {
  stopFlyAlong();
  if (!viewer || viewer.isDestroyed?.()) {
    routeEntities = [];
    return;
  }
  routeEntities.forEach((entity) => viewer.entities.remove(entity));
  routeEntities = [];
  viewer.scene.requestRender();
}

export function pausePhotoreal() {
  if (viewer && !viewer.isDestroyed?.()) viewer.useDefaultRenderLoop = false;
}

let streetDot = null;
let streetHeading = null;
let placeDot = null;
let pendingStreet = null;
let pendingPlace = null;
const markerTokens = { street: 0, place: 0, streetSample: 0, placeSample: 0 };

function markerEntities() {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return false;
  if (!streetDot) {
    streetDot = viewer.entities.add({
      show: false,
      point: {
        pixelSize: 14,
        color: Cesium.Color.fromCssColorString("#1f8a78"),
        outlineColor: Cesium.Color.WHITE,
        outlineWidth: 3,
        disableDepthTestDistance: Number.POSITIVE_INFINITY,
      },
    });
    streetHeading = viewer.entities.add({
      show: false,
      polyline: {
        positions: [],
        width: 5,
        material: Cesium.Color.fromCssColorString("#1a73e8"),
        depthFailMaterial: new Cesium.ColorMaterialProperty(Cesium.Color.fromCssColorString("#1a73e8").withAlpha(0.9)),
      },
    });
  }
  if (!placeDot) {
    placeDot = viewer.entities.add({
      show: false,
      point: {
        pixelSize: 18,
        color: Cesium.Color.fromCssColorString("#1f8a78"),
        outlineColor: Cesium.Color.WHITE,
        outlineWidth: 3,
        disableDepthTestDistance: Number.POSITIVE_INFINITY,
      },
    });
  }
  return true;
}

function rememberMarkers() {
  if (pendingStreet) showStreetMarker(pendingStreet.lat, pendingStreet.lng, pendingStreet.heading, { force: true });
  if (pendingPlace) showPlaceMarker(pendingPlace.lat, pendingPlace.lng, { force: true });
}

function movedMeters(prev, lat, lng) {
  if (!prev) return Infinity;
  const north = (lat - prev.lat) * 111320;
  const east = (lng - prev.lng) * 111320 * Math.cos((lat * Math.PI) / 180);
  return Math.hypot(north, east);
}

async function seatOnGround(kind, entity, lat, lng, onHeight) {
  const Cesium = window.Cesium;
  const token = ++markerTokens[kind];
  let height = 0;
  let clamped = true;
  if (tileset?.show && viewer?.scene?.sampleHeightMostDetailed) {
    try {
      const sample = Cesium.Cartographic.fromDegrees(lng, lat);
      const [sampled] = await viewer.scene.sampleHeightMostDetailed([sample]);
      if (token !== markerTokens[kind] || !viewer || viewer.isDestroyed?.()) return;
      if (sampled && Number.isFinite(sampled.height)) {
        height = sampled.height + 1.5;
        clamped = false;
      }
    } catch {
      /* The globe ellipsoid is enough until the tiles are drawn. */
    }
  }
  if (!viewer || viewer.isDestroyed?.() || token !== markerTokens[kind]) return;
  entity.position = Cesium.Cartesian3.fromDegrees(lng, lat, height);
  entity.point.heightReference = clamped ? Cesium.HeightReference.CLAMP_TO_GROUND : Cesium.HeightReference.NONE;
  onHeight?.(height);
  viewer.scene.requestRender();
}

export function showStreetMarker(lat, lng, heading, { force = false } = {}) {
  if (!Number.isFinite(lat) || !Number.isFinite(lng)) return;
  const sameSpot = movedMeters(pendingStreet, lat, lng) < 2;
  pendingStreet = {
    lat,
    lng,
    heading,
    height: sameSpot ? pendingStreet.height : pendingStreet?.height || 0,
  };
  ensureDots();
  if (!markerEntities()) return;
  streetDot.show = false;
  if (streetHeading) streetHeading.show = false;
  const stale = !pendingStreet.height && Date.now() - markerTokens.streetSample > 800;
  if (!sameSpot || force || stale) {
    markerTokens.streetSample = Date.now();
    void seatOnGround("street", streetDot, lat, lng, (height) => {
      if (pendingStreet && movedMeters(pendingStreet, lat, lng) < 2) pendingStreet.height = height;
    });
  } else viewer?.scene.requestRender();
}

export function hideStreetMarker() {
  pendingStreet = null;
  markerTokens.street += 1;
  if (streetDot) streetDot.show = false;
  if (streetHeading) streetHeading.show = false;
  viewer?.scene.requestRender();
}

export function showPlaceMarker(lat, lng, { force = false } = {}) {
  if (!Number.isFinite(lat) || !Number.isFinite(lng)) return;
  const sameSpot = movedMeters(pendingPlace, lat, lng) < 2;
  pendingPlace = { lat, lng, height: sameSpot ? pendingPlace.height : pendingPlace?.height || 0 };
  ensureDots();
  if (!markerEntities()) return;
  placeDot.show = false;
  const stale = !pendingPlace.height && Date.now() - markerTokens.placeSample > 800;
  if (!sameSpot || force || stale) {
    markerTokens.placeSample = Date.now();
    void seatOnGround("place", placeDot, lat, lng, (height) => {
      if (pendingPlace && movedMeters(pendingPlace, lat, lng) < 2) pendingPlace.height = height;
    });
  } else viewer?.scene.requestRender();
}

export function hidePlaceMarker() {
  pendingPlace = null;
  markerTokens.place += 1;
  if (placeDot) placeDot.show = false;
  viewer?.scene.requestRender();
}

let dotsHooked = false;

function ensureDots() {
  if (!viewer || viewer.isDestroyed?.() || dotsHooked) {
    viewer?.scene.requestRender();
    return;
  }
  dotsHooked = true;
  const layer = document.createElement("div");
  layer.className = "wge-dots";
  const stage = document.querySelector(".map-stage") || viewer.container;
  stage.appendChild(layer);
  viewer.scene.postRender.addEventListener(() => paintDots(layer));
  viewer.scene.requestRender();
}

function paintDots(layer) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium) return;
  const canvas = viewer.scene.canvas;
  const rect = canvas.getBoundingClientRect();
  const hidden = viewer.container.hidden || rect.width < 2 || rect.height < 2;
  if (hidden || (!pendingPlace && !pendingStreet)) {
    layer.replaceChildren();
    layer.hidden = true;
    return;
  }
  const host = layer.parentElement.getBoundingClientRect();
  layer.hidden = false;
  layer.style.left = `${rect.left - host.left}px`;
  layer.style.top = `${rect.top - host.top}px`;
  layer.style.width = `${rect.width}px`;
  layer.style.height = `${rect.height}px`;
  layer.replaceChildren();
  const spots = [];
  if (pendingPlace) spots.push({ ...pendingPlace, kind: "place" });
  if (pendingStreet) spots.push({ ...pendingStreet, kind: "street" });
  for (const spot of spots) {
    const here = Cesium.Cartesian3.fromDegrees(spot.lng, spot.lat, spot.height || 0);
    const pos = Cesium.SceneTransforms.worldToWindowCoordinates(viewer.scene, here);
    if (!pos || pos.x < -20 || pos.y < -20 || pos.x > rect.width + 20 || pos.y > rect.height + 20) continue;
    const dot = document.createElement("div");
    dot.className = `wge-dot is-${spot.kind}`;
    dot.style.left = `${pos.x}px`;
    dot.style.top = `${pos.y}px`;
    layer.appendChild(dot);
    if (spot.kind !== "street" || !Number.isFinite(spot.heading)) continue;
    const tip = offsetMeters(spot.lat, spot.lng, spot.heading, 18);
    const tipCartesian = Cesium.Cartesian3.fromDegrees(tip.lng, tip.lat, spot.height || 0);
    const ahead = Cesium.Cartesian3.subtract(tipCartesian, viewer.camera.positionWC, new Cesium.Cartesian3());
    if (Cesium.Cartesian3.dot(ahead, viewer.camera.directionWC) <= 0) continue;
    const tipPos = Cesium.SceneTransforms.worldToWindowCoordinates(viewer.scene, tipCartesian);
    if (!tipPos) continue;
    const dx = tipPos.x - pos.x;
    const dy = tipPos.y - pos.y;
    if (Math.hypot(dx, dy) < 1) continue;
    const cone = document.createElement("div");
    cone.className = "wge-aim";
    cone.style.left = `${pos.x - 7}px`;
    cone.style.top = `${pos.y}px`;
    cone.style.transform = `rotate(${Math.atan2(dy, dx) + Math.PI / 2}rad)`;
    layer.appendChild(cone);
  }
}

let resizeTries = 0;

export function resizePhotoreal() {
  if (!viewer || viewer.isDestroyed?.()) return;
  const container = viewer.container;
  const width = container?.clientWidth || 0;
  const height = container?.clientHeight || 0;
  if (width < 2 || height < 2) {
    if (resizeTries < 12) {
      resizeTries += 1;
      window.setTimeout(() => resizePhotoreal(), 60);
    }
    return;
  }
  resizeTries = 0;
  if (!viewer.useDefaultRenderLoop) viewer.useDefaultRenderLoop = true;
  frameGlobe();
  queueExtentSync();
}

export function aimStreetLevel(lat, lng, headingDeg, { animate = false } = {}) {
  const Cesium = window.Cesium;
  if (!viewer || viewer.isDestroyed?.() || !Cesium || lat == null) return;
  aimedAt = Date.now();
  const heading = wrapDegrees(headingDeg);
  const back = offsetMeters(lat, lng, heading + 180, 18);
  const destination = Cesium.Cartesian3.fromDegrees(back.lng, back.lat, 70);
  const orientation = {
    heading: Cesium.Math.toRadians(heading),
    pitch: Cesium.Math.toRadians(-32),
    roll: 0,
  };
  const node = document.querySelector("#photoreal");
  if (node) node.dataset.aim = `${lat.toFixed(4)},${lng.toFixed(4)},16.00,${Math.round(heading)}`;
  const release = holdProgrammatic(1200);
  ignoreMoveEnd = true;
  viewer.camera.cancelFlight?.();
  const apply = () => {
    if (!viewer || viewer.isDestroyed?.()) {
      release();
      return;
    }
    viewer.camera.setView({ destination, orientation });
    viewer.scene.requestRender();
    window.setTimeout(() => {
      ignoreMoveEnd = false;
      release();
    }, 400);
  };
  if (!animate || prefersReducedMotion()) {
    apply();
    return;
  }
  const token = ++flightToken;
  viewer.camera.flyTo({
    destination,
    orientation,
    duration: 0.55,
    complete: () => {
      if (token === flightToken) apply();
      else release();
    },
    cancel: () => {
      ignoreMoveEnd = false;
      release();
    },
  });
}

function wrapDegrees(value) {
  return ((Number(value) || 0) % 360 + 360) % 360;
}

function offsetMeters(lat, lng, bearingDeg, meters) {
  const radius = 6378137;
  const distance = meters / radius;
  const bearing = (bearingDeg * Math.PI) / 180;
  const lat1 = (lat * Math.PI) / 180;
  const lng1 = (lng * Math.PI) / 180;
  const lat2 = Math.asin(Math.sin(lat1) * Math.cos(distance) + Math.cos(lat1) * Math.sin(distance) * Math.cos(bearing));
  const lng2 = lng1 + Math.atan2(
    Math.sin(bearing) * Math.sin(distance) * Math.cos(lat1),
    Math.cos(distance) - Math.sin(lat1) * Math.sin(lat2),
  );
  return { lat: (lat2 * 180) / Math.PI, lng: (lng2 * 180) / Math.PI };
}

export async function retryPhotoreal(container) {
  failedKind = "";
  tilesPainted = false;
  loading = null;
  if (tileset && viewer) {
    viewer.scene.primitives.remove(tileset);
    tileset = null;
  }
  await showEarth(container);
  if (tilesWanted) ensureTiles();
}
