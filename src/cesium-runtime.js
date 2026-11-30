let pending = null;

/**
 * Load the Cesium build on demand. The globe and the photorealistic view share
 * this promise, so the library is downloaded once.
 */
export function loadCesium() {
  if (window.Cesium) return Promise.resolve(window.Cesium);
  if (pending) return pending;
  const base = `${import.meta.env.BASE_URL}cesium/`;
  window.CESIUM_BASE_URL = base;
  pending = new Promise((resolve, reject) => {
    if (!document.getElementById("cesium-widgets-css")) {
      const link = document.createElement("link");
      link.id = "cesium-widgets-css";
      link.rel = "stylesheet";
      link.href = `${base}Widgets/widgets.css`;
      document.head.appendChild(link);
    }
    const script = document.createElement("script");
    script.src = `${base}Cesium.js`;
    script.async = true;
    script.onload = () => {
      if (!window.Cesium) {
        pending = null;
        reject(new Error("Cesium did not start"));
        return;
      }
      // Keep an empty token so Cesium does not fall back to a Cesium ion asset.
      window.Cesium.Ion.defaultAccessToken = "";
      resolve(window.Cesium);
    };
    script.onerror = () => {
      pending = null;
      reject(new Error("Cesium failed to load"));
    };
    document.head.appendChild(script);
  });
  return pending;
}

export function plainViewerOptions(Cesium, baseLayer) {
  return {
    baseLayer,
    terrain: new Cesium.Terrain(Promise.resolve(new Cesium.EllipsoidTerrainProvider())),
    baseLayerPicker: false,
    geocoder: false,
    homeButton: false,
    sceneModePicker: false,
    navigationHelpButton: false,
    animation: false,
    timeline: false,
    fullscreenButton: false,
    vrButton: false,
    infoBox: false,
    selectionIndicator: false,
    requestRenderMode: true,
    maximumRenderTimeChange: Infinity,
    useBrowserRecommendedResolution: true,
  };
}
