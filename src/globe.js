import Globe from "globe.gl";
import { asset, escapeHtml, prefersReducedMotion, primaryName, secondaryName } from "./format.js";
import { getLocale } from "./i18n.js";

let globe = null;
let hoveredId = null;
let selectedId = null;
let reduced = false;

const FILL = "rgba(79, 168, 154, 0.42)";
const HOVER = "rgba(226, 165, 58, 0.62)";
const SELECTED = "rgba(226, 165, 58, 0.78)";
const STROKE = "rgba(255, 248, 235, 0.9)";

function featureId(feature) {
  return feature?.properties?.id || null;
}

function paint() {
  if (!globe) return;
  globe
    .polygonAltitude((feature) => {
      const id = featureId(feature);
      if (id === hoveredId) return 0.02;
      if (id === selectedId) return 0.012;
      return 0.006;
    })
    .polygonCapColor((feature) => {
      const id = featureId(feature);
      if (id === hoveredId || id === selectedId) return id === hoveredId ? HOVER : SELECTED;
      return FILL;
    });
}

export function mountGlobe(container, { features, points, onSelect }) {
  reduced = prefersReducedMotion();
  globe = new Globe(container, {
    rendererConfig: { antialias: true, alpha: false, powerPreference: "high-performance" },
  });
  globe
    .backgroundColor("#07141c")
    .backgroundImageUrl(asset("textures/night-sky.png"))
    .globeImageUrl(asset("textures/earth-day.jpg"))
    .bumpImageUrl(asset("textures/earth-topology.png"))
    .showAtmosphere(true)
    .atmosphereColor("#8fb4c9")
    .atmosphereAltitude(0.18)
    .polygonsData(features)
    .polygonStrokeColor(() => STROKE)
    .polygonSideColor(() => "rgba(18, 58, 62, 0.55)")
    .polygonsTransitionDuration(reduced ? 0 : 180)
    .polygonLabel((feature) => labelHtml(feature.properties))
    .onPolygonHover((feature) => {
      hoveredId = featureId(feature);
      paint();
    })
    .onPolygonClick((feature) => {
      if (feature?.properties?.id) onSelect(feature.properties.id);
    })
    .pointsData(points)
    .pointLat("lat")
    .pointLng("lng")
    .pointColor(() => "#e2a53a")
    .pointAltitude(0.012)
    .pointRadius(0.42)
    .pointsTransitionDuration(0)
    .pointLabel((point) => labelHtml(point))
    .onPointClick((point) => {
      if (point?.id) onSelect(point.id);
    })
    .pointOfView({ lat: 16, lng: 18, altitude: 2.45 });

  const ratio = Math.min(window.devicePixelRatio || 1, window.innerWidth < 800 ? 1.5 : 2);
  globe.renderer().setPixelRatio(ratio);
  const controls = globe.controls();
  controls.autoRotate = !reduced;
  controls.autoRotateSpeed = 0.28;
  controls.enablePan = false;
  container.addEventListener("pointerdown", () => {
    controls.autoRotate = false;
  }, { once: true });

  paint();
  resizeGlobe(container);
  return globe;
}

function labelHtml(entity) {
  const locale = getLocale();
  const primary = escapeHtml(primaryName(entity, locale));
  const secondary = escapeHtml(secondaryName(entity, locale));
  return `<div class="globe-tip"><strong>${primary}</strong>${secondary ? `<span>${secondary}</span>` : ""}</div>`;
}

export function resizeGlobe(container) {
  if (!globe || !container) return;
  const { width, height } = container.getBoundingClientRect();
  if (width < 2 || height < 2) return;
  globe.width(width);
  globe.height(height);
}

export function setGlobeActive(active) {
  if (!globe) return;
  if (active) globe.resumeAnimation();
  else globe.pauseAnimation();
}

export function focusGlobe(lat, lng, altitude = 1.1) {
  if (!globe || lat == null || lng == null) return;
  globe.pointOfView({ lat, lng, altitude }, reduced || prefersReducedMotion() ? 0 : 900);
}

export function setSelectedCountry(id) {
  selectedId = id;
  paint();
}

export function refreshGlobeLabels() {
  if (!globe) return;
  globe.polygonLabel((feature) => labelHtml(feature.properties)).pointLabel((point) => labelHtml(point));
}

export function altitudeFor(area) {
  if (!area || area < 8000) return 0.52;
  if (area < 120000) return 0.78;
  if (area < 900000) return 1.12;
  return 1.45;
}
