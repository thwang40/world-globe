import { getLocale, onLocale, t } from "./i18n.js";
import { autocompletePlaces, fetchPlaceDetails, recordPlacesSession } from "./places.js";
import { clearRoutes, drawRoutes, fitRoute, readMapBounds } from "./mapview.js";
import { clearRoute3d, flyAlongRoute, frameRoute3d, showRoute3d, stopFlyAlong } from "./photoreal.js";
import { computeRoutes } from "./routes.js";

const CORE_MODES = ["drive", "transit", "walk", "bicycle"];
const MODE_ICON = {
  best: "star",
  drive: "directions_car",
  two: "two_wheeler",
  transit: "directions_transit",
  walk: "directions_walk",
  bicycle: "directions_bike",
};

let destination = null;
let origin = null;
let stop = null;
let bundles = {};
let selected = 0;
let mode = "drive";
let schedule = { kind: "now", time: "" };
let generation = 0;
let expanded = new Set();
let framedKey = "";

export function bindRoutePanel(root) {
  const panel = root.querySelector("#route-panel");
  panel.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button || !panel.contains(button)) return;
    if (button.dataset.routeClose != null) closeRoutePanel();
    if (button.dataset.routeMode) chooseMode(button.dataset.routeMode);
    if (button.dataset.routeIndex != null) selectRoute(Number(button.dataset.routeIndex), true);
    if (button.dataset.routeDetails != null) {
      const index = Number(button.dataset.routeDetails);
      if (expanded.has(index)) expanded.delete(index);
      else expanded.add(index);
      paint();
    }
    if (button.dataset.routeSwap != null) swapEnds();
    if (button.dataset.routeLocate != null) useLocation();
    if (button.dataset.routeAdd != null) addStop();
    if (button.dataset.routeStopClear != null) clearStop();
    if (button.dataset.routeWhen != null) panel.querySelector("#route-when-menu").hidden = !panel.querySelector("#route-when-menu").hidden;
    if (button.dataset.when) setSchedule(button.dataset.when);
    if (button.dataset.routeFly != null) flyAlongRoute(activeRoutes()[selected]?.path || [], Number(root.querySelector("#route-speed")?.value || 1));
  });
  wireField(root.querySelector("#route-origin"), root.querySelector("#route-origin-list"), (place) => {
    origin = place;
    reload();
  });
  wireField(root.querySelector("#route-destination"), root.querySelector("#route-destination-list"), (place) => {
    destination = place;
    reload();
  });
  wireField(root.querySelector("#route-stop"), root.querySelector("#route-stop-list"), (place) => {
    stop = place;
    reload();
  });
  root.querySelector("#route-when-time")?.addEventListener("change", (event) => {
    schedule = { ...schedule, time: toRfc3339(event.target.value) };
    if (schedule.kind !== "now") reload();
  });
  root.querySelector("#route-form").addEventListener("submit", (event) => event.preventDefault());
  onLocale(() => {
    if (!panel.hidden) {
      bundles = {};
      void loadRoutes();
    }
  });
}

export function openRoutePanel(place) {
  destination = { label: place.name, lat: place.lat, lng: place.lng, placeId: place.id };
  origin = null;
  stop = null;
  bundles = {};
  selected = 0;
  mode = "drive";
  schedule = { kind: "now", time: "" };
  expanded = new Set();
  const panel = document.querySelector("#route-panel");
  panel.hidden = false;
  document.querySelector("#gpanel")?.classList.add("is-routing");
  document.querySelector("#place-card").hidden = true;
  const stopRow = document.querySelector("#route-stop-row");
  if (stopRow) stopRow.hidden = true;
  const addButton = document.querySelector("[data-route-add]");
  if (addButton) addButton.hidden = false;
  paint();
  useLocation();
}

function closeRoutePanel() {
  document.querySelector("#route-panel").hidden = true;
  document.querySelector("#gpanel")?.classList.remove("is-routing");
  const card = document.querySelector("#place-card");
  if (card?.innerHTML.trim()) card.hidden = false;
  clearRoutes();
  clearRoute3d();
  stopFlyAlong();
}

function chooseMode(next) {
  mode = next;
  selected = 0;
  expanded = new Set();
  if (next === "two" && !bundles.two) {
    paint();
    void loadRoutes();
    return;
  }
  if (next !== "two" && !CORE_MODES.some((item) => bundles[item])) {
    paint();
    void loadRoutes();
    return;
  }
  paint();
  showOnMap(true);
}

function addStop() {
  document.querySelector("#route-stop-row").hidden = false;
  document.querySelector("[data-route-add]").hidden = true;
  document.querySelector("#route-stop")?.focus();
}

function clearStop() {
  stop = null;
  const row = document.querySelector("#route-stop-row");
  row.hidden = true;
  row.querySelector("input").value = "";
  document.querySelector("[data-route-add]").hidden = false;
  reload();
}

function setSchedule(kind) {
  const menu = document.querySelector("#route-when-menu");
  const time = document.querySelector("#route-when-time");
  schedule = { kind, time: kind === "now" ? "" : schedule.time || toRfc3339(time.value) };
  menu.hidden = kind === "now";
  time.hidden = kind === "now";
  if (kind !== "now") time.focus();
  reload();
}

function reload() {
  bundles = {};
  selected = 0;
  expanded = new Set();
  framedKey = "";
  void loadRoutes();
}

function shownMode() {
  if (mode === "best") return bestMode();
  return mode;
}

function bestMode() {
  let winner = "drive";
  let best = Number.POSITIVE_INFINITY;
  for (const item of CORE_MODES) {
    const seconds = bundles[item]?.[0]?.durationSeconds;
    if (Number.isFinite(seconds) && seconds < best) {
      best = seconds;
      winner = item;
    }
  }
  return winner;
}

function activeRoutes() {
  return bundles[shownMode()] || [];
}

function paint() {
  const panel = document.querySelector("#route-panel");
  const originInput = panel.querySelector("#route-origin");
  const destinationInput = panel.querySelector("#route-destination");
  const stopInput = panel.querySelector("#route-stop");
  if (document.activeElement !== originInput) originInput.value = origin?.label || "";
  if (document.activeElement !== destinationInput) destinationInput.value = destination?.label || "";
  if (stopInput && document.activeElement !== stopInput) stopInput.value = stop?.label || "";
  originInput.placeholder = t("routeChooseOrigin");
  destinationInput.placeholder = t("routeChooseDestination");
  if (stopInput) stopInput.placeholder = t("routeAddStop");
  panel.querySelectorAll("[data-route-mode]").forEach((button) => {
    button.setAttribute("aria-pressed", button.dataset.routeMode === mode ? "true" : "false");
    const time = button.querySelector("[data-mode-time]");
    if (!time) return;
    time.textContent = modeTime(button.dataset.routeMode);
  });
  panel.querySelectorAll("[data-mode-label]").forEach((node) => {
    node.textContent = t(node.dataset.modeLabel);
  });
  const when = panel.querySelector("[data-route-when] [data-i18n]");
  if (when) when.textContent = schedule.kind === "arrive" ? t("routeArriveBy") : schedule.kind === "depart" ? t("routeDepartAt") : t("routeLeaveNow");
  const stopRow = panel.querySelector("#route-stop-row");
  if (stopRow) stopRow.hidden = !stop && stopRow.hidden;
  const addButton = panel.querySelector("[data-route-add]");
  if (addButton) addButton.hidden = !stopRow?.hidden;
  const timeInput = panel.querySelector("#route-when-time");
  if (timeInput) timeInput.hidden = schedule.kind === "now";
  const list = panel.querySelector("#route-list");
  const routes = activeRoutes();
  list.innerHTML = routes
    .map((route, index) => {
      const title = route.description ? t("routeVia", { road: route.description }) : t("routeFastest");
      const subtitle = route.transit || (route.fastest ? t("routeFastest") : "");
      return `<article class="route-option${index === selected ? " is-selected" : ""}">
        <button type="button" data-route-index="${index}">
          <span class="material-symbols-outlined">${MODE_ICON[shownMode()] || "directions_car"}</span>
          <span class="route-option-copy"><strong></strong><small></small></span>
          <span class="route-option-time"><b></b><small></small></span>
        </button>
        <button type="button" class="route-details" data-route-details="${index}"></button>
        <ol class="route-steps" ${expanded.has(index) ? "" : "hidden"}></ol>
      </article>`;
    })
    .join("");
  list.querySelectorAll(".route-option").forEach((article) => {
    const index = Number(article.querySelector("[data-route-index]").dataset.routeIndex);
    const route = routes[index];
    const title = route.description ? t("routeVia", { road: route.description }) : t("routeFastest");
    const subtitle = route.transit || (route.fastest && route.description ? t("routeFastest") : "");
    article.querySelector("strong").textContent = title;
    article.querySelector(".route-option-copy small").textContent = subtitle;
    article.querySelector(".route-option-copy small").hidden = !subtitle;
    article.querySelector("b").textContent = route.duration;
    article.querySelector(".route-option-time small").textContent = route.distance;
    const details = article.querySelector("[data-route-details]");
    details.textContent = expanded.has(index) ? t("routeHideDetails") : t("routeDetails");
    const steps = article.querySelector(".route-steps");
    steps.replaceChildren();
    route.steps.forEach((step) => {
      const item = document.createElement("li");
      const strong = document.createElement("strong");
      strong.textContent = step.text;
      item.append(strong);
      const meta = [step.distance, step.duration].filter(Boolean).join(" · ");
      if (meta) {
        const small = document.createElement("small");
        small.textContent = meta;
        item.append(small);
      }
      steps.append(item);
    });
  });
  const status = panel.querySelector("#route-status");
  if (!origin?.lat || !destination?.lat) status.textContent = status.textContent || "";
}

function modeTime(name) {
  if (name === "best") {
    const winner = bundles[bestMode()]?.[0];
    return winner?.duration || (CORE_MODES.some((item) => item in bundles) ? "—" : "…");
  }
  if (!(name in bundles)) return name === "two" && mode !== "two" ? "" : "…";
  return bundles[name][0]?.duration || "—";
}

function selectRoute(index, fit) {
  const routes = activeRoutes();
  if (!routes[index]) return;
  selected = index;
  showOnMap(fit);
  paint();
}

function showOnMap(fit) {
  const routes = activeRoutes();
  if (!routes[selected]) return;
  drawRoutes(routes, selected, (index) => selectRoute(index, true));
  showRoute3d(routes[selected].path);
  const key = `${shownMode()}:${selected}:${routes[selected].duration}`;
  if (fit || framedKey !== key) {
    framedKey = key;
    fitRoute(routes[selected].path, () => frameRoute3d(routes[selected].path));
  }
}

async function loadRoutes() {
  const status = document.querySelector("#route-status");
  if (!origin?.lat || !destination?.lat) {
    status.textContent = t("routeNeedOrigin");
    clearRoutes();
    clearRoute3d();
    paint();
    return;
  }
  const ticket = ++generation;
  status.textContent = t("routeLoading");
  const wanted = mode === "two" ? ["two"] : CORE_MODES;
  paint();
  await Promise.all(wanted.map(async (item) => {
    try {
      bundles[item] = await computeRoutes(origin, destination, item, getLocale(), {
        intermediates: stop?.lat != null ? [stop] : [],
        schedule,
      });
    } catch (error) {
      bundles[item] = [];
      if (item === shownMode()) status.textContent = routeMessage(error);
    }
    if (ticket !== generation) return;
    if (bundles[shownMode()]?.length && status.textContent === t("routeLoading")) status.textContent = "";
    paint();
    if (item === shownMode() && bundles[item]?.length) showOnMap(framedKey === "");
  }));
  if (ticket !== generation) return;
  if (!activeRoutes().length && !status.textContent) status.textContent = t("routeNone");
  paint();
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

function wireField(input, list, onPick) {
  if (!input || !list) return;
  let fieldToken = "";
  let fieldTimer = 0;
  input.addEventListener("input", () => {
    const query = input.value.trim();
    clearTimeout(fieldTimer);
    if (!query) {
      list.hidden = true;
      return;
    }
    if (!fieldToken) fieldToken = crypto.randomUUID();
    fieldTimer = window.setTimeout(() => {
      void autocompletePlaces(query, fieldToken, { language: getLocale(), bounds: readMapBounds() }).then((items) => {
        list.hidden = !items.length;
        list.innerHTML = "";
        items.slice(0, 5).forEach((item) => {
          const row = document.createElement("li");
          const button = document.createElement("button");
          button.type = "button";
          button.textContent = `${item.name}${item.detail ? ` · ${item.detail}` : ""}`;
          button.addEventListener("click", () => {
            list.hidden = true;
            const session = fieldToken;
            fieldToken = "";
            void pick(item, session).then((next) => {
              if (next) onPick(next);
            }).catch((error) => {
              list.hidden = false;
              list.textContent = routeMessage(error);
            });
          });
          row.append(button);
          list.append(row);
        });
      }).catch((error) => {
        list.hidden = false;
        list.innerHTML = "";
        const row = document.createElement("li");
        row.className = "place-message";
        row.textContent = routeMessage(error);
        list.append(row);
      });
    }, 280);
  });
}

async function pick(item, session) {
  const place = await fetchPlaceDetails(item.placeId, session, getLocale());
  recordPlacesSession();
  return { label: place.name, lat: place.lat, lng: place.lng, placeId: place.id };
}

function swapEnds() {
  if (!origin || !destination) return;
  const next = origin;
  origin = destination;
  destination = next;
  reload();
}

function toRfc3339(value) {
  if (!value) return "";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "" : date.toISOString();
}

function routeMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "none") return t("routeNone");
  if (kind === "disabled") return t("routeDisabled");
  if (kind === "referrer") return t("routeReferrer");
  return t("routeFail");
}
