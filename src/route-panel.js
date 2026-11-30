import { getLocale, t } from "./i18n.js";
import { autocompletePlaces, fetchPlaceDetails, recordPlacesSession } from "./places.js";
import { clearRoutes, drawRoutes, fitRoute } from "./mapview.js";
import { clearRoute3d, flyAlongRoute, frameRoute3d, showRoute3d, stopFlyAlong } from "./photoreal.js";
import { computeRoutes } from "./routes.js";

const MODES = ["drive", "transit", "walk", "bicycle", "two"];

let destination = null;
let origin = null;
let routes = [];
let selected = 0;
let mode = "drive";
let token = "";
let timer = 0;

export function bindRoutePanel(root) {
  const panel = root.querySelector("#route-panel");
  panel.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    if (button.dataset.routeClose != null) closeRoutePanel();
    if (button.dataset.routeMode) {
      mode = button.dataset.routeMode;
      void loadRoutes();
    }
    if (button.dataset.routeIndex != null) selectRoute(Number(button.dataset.routeIndex));
    if (button.dataset.routeSwap != null) swapEnds();
    if (button.dataset.routeLocate != null) useLocation();
    if (button.dataset.routeFly != null) flyAlongRoute(routes[selected]?.path || [], Number(root.querySelector("#route-speed")?.value || 1));
  });
  root.querySelector("#route-origin").addEventListener("input", () => suggestOrigin());
  root.querySelector("#route-form").addEventListener("submit", (event) => event.preventDefault());
}

export function openRoutePanel(place) {
  destination = { label: place.name, lat: place.lat, lng: place.lng, placeId: place.id };
  origin = null;
  routes = [];
  selected = 0;
  mode = "drive";
  const panel = document.querySelector("#route-panel");
  panel.hidden = false;
  paint();
  useLocation();
}

function closeRoutePanel() {
  document.querySelector("#route-panel").hidden = true;
  clearRoutes();
  clearRoute3d();
  stopFlyAlong();
}

function paint() {
  const panel = document.querySelector("#route-panel");
  const originInput = panel.querySelector("#route-origin");
  if (document.activeElement !== originInput) originInput.value = origin?.label || "";
  panel.querySelector("#route-destination").value = destination?.label || "";
  panel.querySelectorAll("[data-route-mode]").forEach((button) => {
    button.setAttribute("aria-pressed", button.dataset.routeMode === mode ? "true" : "false");
  });
  const list = panel.querySelector("#route-list");
  list.innerHTML = routes
    .map(
      (route, index) => `<button type="button" data-route-index="${index}" class="${index === selected ? "is-selected" : ""}">
        <strong></strong><span></span><small></small>
      </button>`,
    )
    .join("");
  list.querySelectorAll("button").forEach((button) => {
    const route = routes[Number(button.dataset.routeIndex)];
    button.querySelector("strong").textContent = route.duration;
    button.querySelector("span").textContent = route.distance;
    button.querySelector("small").textContent = route.transit || route.description;
  });
}

function selectRoute(index) {
  if (!routes[index]) return;
  selected = index;
  drawRoutes(routes, selected, selectRoute);
  showRoute3d(routes[selected].path);
  fitRoute(routes[selected].path, () => frameRoute3d(routes[selected].path));
  paint();
}

async function loadRoutes() {
  const status = document.querySelector("#route-status");
  if (!origin?.lat || !destination?.lat) {
    status.textContent = t("routeNeedOrigin");
    return;
  }
  status.textContent = t("routeLoading");
  routes = [];
  paint();
  try {
    routes = await computeRoutes(origin, destination, mode, getLocale());
    selected = 0;
    status.textContent = "";
    selectRoute(0);
  } catch (error) {
    routes = [];
    clearRoutes();
    clearRoute3d();
    status.textContent = routeMessage(error);
    paint();
  }
}

function useLocation() {
  const status = document.querySelector("#route-status");
  if (!navigator.geolocation) {
    status.textContent = t("routeGeoDenied");
    return;
  }
  status.textContent = t("routeLocating");
  navigator.geolocation.getCurrentPosition(
    (position) => {
      origin = { label: t("routeYourLocation"), lat: position.coords.latitude, lng: position.coords.longitude };
      paint();
      void loadRoutes();
    },
    () => {
      status.textContent = t("routeGeoDenied");
    },
    { enableHighAccuracy: false, timeout: 8000 },
  );
}

function suggestOrigin() {
  const input = document.querySelector("#route-origin");
  const list = document.querySelector("#route-origin-list");
  const query = input.value.trim();
  clearTimeout(timer);
  if (!query) {
    list.hidden = true;
    return;
  }
  if (!token) token = crypto.randomUUID();
  timer = window.setTimeout(() => {
    void autocompletePlaces(query, token, { language: getLocale(), bounds: null }).then((items) => {
      list.hidden = !items.length;
      list.innerHTML = items
        .slice(0, 5)
        .map((item, index) => `<li><button type="button" data-origin="${index}"></button></li>`)
        .join("");
      list.querySelectorAll("button").forEach((button) => {
        const item = items[Number(button.dataset.origin)];
        button.textContent = `${item.name}${item.detail ? ` · ${item.detail}` : ""}`;
        button.addEventListener("click", () => pickOrigin(item));
      });
    }).catch((error) => {
      list.hidden = false;
      list.innerHTML = `<li class="place-message">${escapeHtml(routeMessage(error))}</li>`;
    });
  }, 280);
}

async function pickOrigin(item) {
  const list = document.querySelector("#route-origin-list");
  list.hidden = true;
  const place = await fetchPlaceDetails(item.placeId, token, getLocale());
  recordPlacesSession();
  token = "";
  origin = { label: place.name, lat: place.lat, lng: place.lng, placeId: place.id };
  paint();
  void loadRoutes();
}

function swapEnds() {
  if (!origin || !destination) return;
  const next = origin;
  origin = destination;
  destination = next;
  paint();
  void loadRoutes();
}

function routeMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "none") return t("routeNone");
  if (kind === "disabled") return t("routeDisabled");
  if (kind === "referrer") return t("routeReferrer");
  return t("routeFail");
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]);
}
