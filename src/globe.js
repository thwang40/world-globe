import { asset, prefersReducedMotion, primaryName, secondaryName } from "./format.js";
import { getLocale } from "./i18n.js";
import { loadCesium, plainViewerOptions } from "./cesium-runtime.js";

let viewer = null;
let countrySource = null;
let hoveredId = null;
let selectedId = null;
let spinning = false;
let userMoved = false;
let reduced = false;
let tip = null;
let onSelect = () => {};

const FILL = [79 / 255, 168 / 255, 154 / 255, 0.45];
const HOVER = [226 / 255, 165 / 255, 58 / 255, 0.72];
const SELECTED = [226 / 255, 165 / 255, 58 / 255, 0.88];

function entityId(entity) {
  const bag = entity?.properties;
  if (!bag || !window.Cesium) return null;
  const property = bag.id;
  if (!property) return null;
  const value = typeof property.getValue === "function" ? property.getValue(window.Cesium.JulianDate.now()) : property;
  return value || null;
}

function paintEntity(entity, state) {
  if (!entity?.polygon) return;
  const color = state === "hover" ? HOVER : state === "selected" ? SELECTED : FILL;
  entity.polygon.material = new window.Cesium.ColorMaterialProperty(new window.Cesium.Color(...color));
  entity.polygon.outline = true;
  entity.polygon.outlineColor = window.Cesium.Color.fromCssColorString("#fff8eb");
}

function paintAll() {
  if (!countrySource) return;
  for (const entity of countrySource.entities.values) {
    const id = entityId(entity);
    paintEntity(entity, id === hoveredId ? "hover" : id === selectedId ? "selected" : "idle");
  }
  viewer?.scene.requestRender();
}

function showTip(entity, position) {
  if (!tip) return;
  if (!entity) {
    tip.hidden = true;
    return;
  }
  const locale = getLocale();
  const props = {
    name: readProp(entity, "name"),
    nameZh: readProp(entity, "nameZh"),
  };
  const primary = primaryName(props, locale);
  const secondary = secondaryName(props, locale);
  tip.innerHTML = `<strong></strong>${secondary ? "<span></span>" : ""}`;
  tip.querySelector("strong").textContent = primary;
  if (secondary) tip.querySelector("span").textContent = secondary;
  tip.hidden = false;
  tip.style.left = `${position.x + 14}px`;
  tip.style.top = `${position.y + 14}px`;
}

function readProp(entity, key) {
  const property = entity.properties?.[key];
  if (!property) return "";
  return typeof property.getValue === "function" ? property.getValue() || "" : property || "";
}

export async function mountGlobe(container, options) {
  onSelect = options.onSelect;
  reduced = prefersReducedMotion();
  const Cesium = await loadCesium();
  const imagery = await Cesium.SingleTileImageryProvider.fromUrl(asset("textures/earth-day.jpg"), {
    credit: "NASA Visible Earth",
  });
  viewer = new Cesium.Viewer(container, plainViewerOptions(Cesium, new Cesium.ImageryLayer(imagery)));
  viewer.resolutionScale = window.innerWidth < 800 ? 0.75 : 1;
  viewer.scene.globe.enableLighting = false;
  viewer.scene.backgroundColor = Cesium.Color.fromCssColorString("#07141c");
  viewer.camera.setView({
    destination: Cesium.Cartesian3.fromDegrees(18, 12, 2.45 * 6_371_000),
  });

  const collection = { type: "FeatureCollection", features: options.features };
  countrySource = await Cesium.GeoJsonDataSource.load(collection, {
    stroke: Cesium.Color.fromCssColorString("#fff8eb"),
    fill: new Cesium.Color(...FILL),
    strokeWidth: 1.4,
    clampToGround: false,
  });
  await viewer.dataSources.add(countrySource);
  for (const entity of countrySource.entities.values) {
    if (!entity.polygon) continue;
    entity.polygon.height = 0;
    entity.polygon.extrudedHeight = 25000;
  }

  for (const point of options.points) {
    viewer.entities.add({
      position: Cesium.Cartesian3.fromDegrees(point.lng, point.lat),
      point: {
        pixelSize: 9,
        color: Cesium.Color.fromCssColorString("#e2a53a"),
        outlineColor: Cesium.Color.WHITE,
        outlineWidth: 2,
        disableDepthTestDistance: Number.POSITIVE_INFINITY,
      },
      properties: { id: point.id, name: point.name, nameZh: point.nameZh },
    });
  }

  tip = document.createElement("div");
  tip.className = "globe-tip";
  tip.hidden = true;
  container.append(tip);

  const handler = new Cesium.ScreenSpaceEventHandler(viewer.scene.canvas);
  handler.setInputAction((movement) => {
    const picked = viewer.scene.pick(movement.endPosition);
    const entity = picked?.id;
    const id = entityId(entity);
    if (id !== hoveredId) {
      hoveredId = id;
      paintAll();
    }
    showTip(id ? entity : null, movement.endPosition);
  }, Cesium.ScreenSpaceEventType.MOUSE_MOVE);
  handler.setInputAction((movement) => {
    const picked = viewer.scene.pick(movement.position);
    const id = entityId(picked?.id);
    if (id) onSelect(id);
  }, Cesium.ScreenSpaceEventType.LEFT_CLICK);

  viewer.scene.canvas.addEventListener("pointerdown", () => {
    userMoved = true;
    spinning = false;
  });
  spinning = !reduced;
  viewer.clock.onTick.addEventListener(() => {
    if (!spinning || !viewer.useDefaultRenderLoop) return;
    viewer.scene.camera.rotate(Cesium.Cartesian3.UNIT_Z, Cesium.Math.toRadians(0.06));
    viewer.scene.requestRender();
  });
  paintAll();
  return viewer;
}

export function resizeGlobe() {
  viewer?.resize();
  viewer?.scene.requestRender();
}

export function setGlobeActive(active) {
  if (!viewer) return;
  viewer.useDefaultRenderLoop = active;
  spinning = active && !userMoved && !reduced;
  if (active) {
    viewer.resize();
    viewer.scene.requestRender();
  } else if (tip) {
    tip.hidden = true;
  }
}

export function focusGlobe(lat, lng, altitude = 1.1) {
  if (!viewer || lat == null || lng == null) return;
  spinning = false;
  userMoved = true;
  viewer.camera.flyTo({
    destination: window.Cesium.Cartesian3.fromDegrees(lng, lat, altitude * 6_371_000),
    duration: reduced || prefersReducedMotion() ? 0 : 0.9,
  });
}

export function setSelectedCountry(id) {
  selectedId = id;
  paintAll();
}

export function refreshGlobeLabels() {
  if (tip) tip.hidden = true;
}

export function altitudeFor(area) {
  if (!area || area < 8000) return 0.42;
  if (area < 120000) return 0.75;
  if (area < 900000) return 1.15;
  return 1.55;
}
