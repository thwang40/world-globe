import { GOOGLE_MAPS_API_KEY } from "./config.js";
import { prefersReducedMotion } from "./format.js";
import { recordRootLoad } from "./quota.js";
import { loadCesium, plainViewerOptions } from "./cesium-runtime.js";
import { bindOsmLabels, focusOsmLabels, refreshOsmLabels } from "./osm-labels.js";

let viewer = null;
let tileset = null;
let loading = null;
let lastFly = "";
let failedKind = "";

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

export async function showPhotoreal(container, target) {
  container.hidden = false;
  const Cesium = await loadCesium();
  if (!viewer || viewer.isDestroyed?.()) {
    viewer = new Cesium.Viewer(container, plainViewerOptions(Cesium, false));
    viewer.resolutionScale = window.innerWidth < 800 ? 0.7 : 0.9;
    viewer.scene.globe.show = false;
    viewer.scene.backgroundColor = Cesium.Color.fromCssColorString("#102028");
    viewer.scene.skyAtmosphere.show = true;
    bindOsmLabels(viewer);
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
  fly(Cesium, target);
  if (target) focusOsmLabels(target.lat, target.lng);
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

export function pausePhotoreal() {
  if (viewer && !viewer.isDestroyed?.()) viewer.useDefaultRenderLoop = false;
}

export function resizePhotoreal() {
  if (!viewer || viewer.isDestroyed?.()) return;
  viewer.resize();
  viewer.scene.requestRender();
}

export async function retryPhotoreal(container, target) {
  failedKind = "";
  loading = null;
  if (tileset && viewer) {
    viewer.scene.primitives.remove(tileset);
    tileset = null;
  }
  lastFly = "";
  await showPhotoreal(container, target);
}
