import * as maplibregl from "maplibre-gl";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?url";
import "maplibre-gl/dist/maplibre-gl.css";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

const STYLE = "https://tiles.openfreemap.org/styles/positron";
const EMPTY = { type: "FeatureCollection", features: [] };

let map = null;
let ready = false;
let onPick = null;
let pendingStadiums = [];
let pendingSelected = "";
let pendingFly = null;
let markerColors = {
  AL: "#c23b3b",
  NL: "#d06a1f",
  Central: "#245394",
  Pacific: "#5b3d9a",
  MLB: "#c23b3b",
  NPB: "#245394",
  KBO: "#1e7a4c",
  CPBL: "#c47b12",
  ABL: "#0d6e8a",
};

export function setSportsMarkerColors(colors) {
  markerColors = { ...markerColors, ...colors };
  if (!ready || !map?.getLayer("sports-stadium-dot")) return;
  const match = ["match", ["get", "group"]];
  for (const [key, color] of Object.entries(markerColors)) match.push(key, color);
  match.push("#5c6b76");
  map.setPaintProperty("sports-stadium-dot", "circle-color", match);
}

export function destroySportsMap() {
  map?.remove();
  map = null;
  ready = false;
}

export function resizeSportsMap() {
  map?.resize();
}

export function setSportsPick(handler) {
  onPick = handler;
}

export function paintSportsMarkers(stadiums, selectedId) {
  pendingStadiums = stadiums || [];
  pendingSelected = selectedId || "";
  if (!ready || !map?.getSource("sports-stadiums")) return;
  map.getSource("sports-stadiums").setData({
    type: "FeatureCollection",
    features: stadiums.map((stadium) => ({
      type: "Feature",
      properties: {
        id: stadium.id,
        league: stadium.league,
        group: stadium.group || stadium.conference || stadium.league,
        name: stadium.name,
        selected: stadium.id === selectedId ? 1 : 0,
      },
      geometry: { type: "Point", coordinates: [stadium.lng, stadium.lat] },
    })),
  });
}

export function fitSportsStadiums(stadiums) {
  pendingFly = null;
  if (!ready || !map || !stadiums?.length) return;
  const bounds = new maplibregl.LngLatBounds();
  for (const stadium of stadiums) bounds.extend([stadium.lng, stadium.lat]);
  map.fitBounds(bounds, { padding: 48, duration: 600, maxZoom: 4.2, essential: true });
}

export function flySportsStadium(stadium) {
  pendingFly = stadium || null;
  if (!ready || !map || !stadium) return;
  map.easeTo({ center: [stadium.lng, stadium.lat], zoom: 11.2, duration: 700, essential: true });
}

export function createSportsMap(container) {
  if (map) {
    map.resize();
    return;
  }
  map = new maplibregl.Map({
    container,
    style: STYLE,
    center: [140, 32],
    zoom: 2.2,
    minZoom: 1,
    maxZoom: 14,
    attributionControl: true,
    renderWorldCopies: false,
  });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
  map.on("load", () => {
    ready = true;
    map.addSource("sports-stadiums", { type: "geojson", data: EMPTY });
    map.addLayer({
      id: "sports-stadium-dot",
      type: "circle",
      source: "sports-stadiums",
      paint: {
        "circle-radius": ["case", ["==", ["get", "selected"], 1], 9, 6.5],
        "circle-color": [
          "match",
          ["get", "group"],
          ...Object.entries(markerColors).flatMap(([key, color]) => [key, color]),
          "#5c6b76",
        ],
        "circle-stroke-width": ["case", ["==", ["get", "selected"], 1], 3, 1.5],
        "circle-stroke-color": "#fffdf8",
      },
    });
    map.on("click", "sports-stadium-dot", (event) => {
      const id = event.features?.[0]?.properties?.id;
      if (id) onPick?.(id);
    });
    map.on("mouseenter", "sports-stadium-dot", () => {
      map.getCanvas().style.cursor = "pointer";
    });
    map.on("mouseleave", "sports-stadium-dot", () => {
      map.getCanvas().style.cursor = "";
    });
    paintSportsMarkers(pendingStadiums, pendingSelected);
    if (pendingFly) flySportsStadium(pendingFly);
    else fitSportsStadiums(pendingStadiums);
  });
}
