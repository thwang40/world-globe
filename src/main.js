import "./styles.css";
import { loadArticle, nearestPhotos, reverseGeocode } from "./api.js";
import { loadData, searchPlaces, store } from "./data.js";
import { altitudeFor, focusGlobe, mountGlobe, refreshGlobeLabels, resizeGlobe, setGlobeActive, setSelectedCountry } from "./globe.js";
import { getLocale, initLocale, onLocale, setLocale, t } from "./i18n.js";
import { destroyCountryMap, easeMapCamera, readMapCamera, resizeCountryMap, updateCountryMap, watchMapCamera } from "./mapview.js";
import { osmLabelsEnabled, refreshOsmLabelLanguage, setOsmLabelsEnabled } from "./osm-labels.js";
import { aimPhotoreal, getTileState, pausePhotoreal, readPhotorealCamera, resizePhotoreal, retryPhotoreal, showPhotoreal, watchPhotorealCamera } from "./photoreal.js";
import { getQuotaUsage } from "./quota.js";
import { renderAbout, renderDossier, renderStreet } from "./panel.js";
import { haversine, prefersReducedMotion, primaryName } from "./format.js";
import { buildHash, parseHash } from "./router.js";

const state = {
  route: parseHash(),
  query: "",
  activeResult: -1,
  resultsOpen: false,
  fitRequest: 1,
  cityFilter: "",
  sheetCollapsed: false,
  story: null,
  cityStory: null,
  address: null,
  photos: null,
  photoIndex: 0,
  photoKey: "",
  loadingStory: false,
  loadingPlace: false,
  loadingPhotos: false,
  mapProblem: false,
  booting: true,
  bootError: false,
};

let flightTimer = 0;
let routed = false;
let countryToken = 0;
let placeToken = 0;
let photoToken = 0;
let globeNode = null;

const app = document.querySelector("#app");

function shell() {
  app.innerHTML = `
    <header class="topbar">
      <a class="brand" href="#/">
        <svg class="mark" viewBox="0 0 32 32" aria-hidden="true">
          <circle cx="16" cy="16" r="12" fill="none" stroke="currentColor" stroke-width="1.4"></circle>
          <ellipse cx="16" cy="16" rx="5.5" ry="12" fill="none" stroke="currentColor" stroke-width="1.2"></ellipse>
          <path d="M4 16h24M6 11h20M6 21h20" fill="none" stroke="currentColor" stroke-width="1.2"></path>
        </svg>
        <span>
          <strong data-i18n="appName"></strong>
          <small data-i18n="tagline"></small>
        </span>
      </a>
      <button id="back" class="text-btn" type="button" data-i18n="back"></button>
      <form id="search-form" role="search">
        <label class="sr-only" for="search" data-i18n="searchLabel"></label>
        <input id="search" type="search" role="combobox" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-autocomplete="list" aria-expanded="false" aria-controls="results" />
        <ul id="results" role="listbox" hidden></ul>
      </form>
      <div id="modes" class="modes" role="radiogroup"></div>
      <div class="lang" role="group" id="lang"></div>
      <button id="about-btn" class="text-btn" type="button" data-i18n="about"></button>
    </header>
    <div id="stage">
      <section id="globe-view">
        <div id="globe"></div>
        <p id="hint" class="hint"></p>
        <p id="boot" class="boot"></p>
      </section>
      <section id="country-view" hidden>
        <div id="country-layout" class="country-layout">
          <div class="map-stage">
            <div id="map"></div>
            <div id="photoreal" hidden></div>
            <div id="tiles-overlay" class="tiles-overlay" hidden>
              <p id="tiles-message"></p>
              <button id="tiles-retry" class="btn primary" type="button" data-i18n="retry"></button>
            </div>
            <button id="label-toggle" class="label-toggle" type="button" hidden data-i18n="labelsToggle" aria-pressed="true"></button>
            <p id="quota-warn" class="quota-warn" hidden>
              <span id="quota-warn-text"></span>
              <span class="quota-links">
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/metrics?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaUsageLink"></a>
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/quotas?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaLimitLink"></a>
              </span>
            </p>
            <p id="quota-note" class="quota-note" hidden>
              <span id="quota-note-text"></span>
              <span class="quota-links">
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/metrics?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaUsageLink"></a>
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/quotas?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaLimitLink"></a>
              </span>
            </p>
            <div id="street" hidden></div>
            <p id="map-problem" class="map-problem" hidden></p>
          </div>
          <aside id="dossier" class="dossier"></aside>
        </div>
      </section>
    </div>
    <dialog id="about"></dialog>
    <p id="live" class="sr-only" aria-live="polite"></p>
  `;

  const modes = document.querySelector("#modes");
  for (const [mode, key] of [
    ["2d", "mode2d"],
    ["street", "modeStreet"],
    ["3d", "mode3d"],
    ["split", "modeSplit"],
  ]) {
    const button = document.createElement("button");
    button.type = "button";
    button.role = "radio";
    button.dataset.mode = mode;
    button.dataset.i18n = key;
    button.addEventListener("click", () => {
      if (state.route.view !== "country") return;
      commit({ ...state.route, mode });
    });
    modes.append(button);
  }
  modes.setAttribute("aria-label", t("modeGroup"));

  const lang = document.querySelector("#lang");
  for (const [code, label, key] of [
    ["en", "EN", "langEn"],
    ["zh-TW", "繁中", "langZh"],
  ]) {
    const button = document.createElement("button");
    button.type = "button";
    button.dataset.lang = code;
    button.textContent = label;
    button.addEventListener("click", () => setLocale(code));
    button.dataset.labelKey = key;
    lang.append(button);
  }

  document.querySelector("#back").addEventListener("click", () => {
    commit({ view: "globe" });
  });
  document.querySelector("#about-btn").addEventListener("click", () => {
    const dialog = document.querySelector("#about");
    renderAbout(dialog);
    dialog.showModal();
  });
  document.querySelector("#about").addEventListener("click", (event) => {
    if (event.target.id === "about") event.target.close();
  });
  document.querySelector("#search-form").addEventListener("submit", (event) => {
    event.preventDefault();
    chooseResult(state.activeResult >= 0 ? state.activeResult : 0);
  });
  const search = document.querySelector("#search");
  search.addEventListener("input", () => {
    state.query = search.value;
    state.activeResult = 0;
    state.resultsOpen = Boolean(state.query.trim());
    render({ panel: false });
  });
  search.addEventListener("focus", () => {
    state.resultsOpen = Boolean(state.query.trim());
    render({ panel: false });
  });
  search.addEventListener("keydown", (event) => {
    if (event.isComposing) return;
    const results = currentResults();
    if (event.key === "ArrowDown") {
      event.preventDefault();
      state.activeResult = Math.min(results.length - 1, state.activeResult + 1);
      state.resultsOpen = true;
      render({ panel: false });
    } else if (event.key === "ArrowUp") {
      event.preventDefault();
      state.activeResult = Math.max(0, state.activeResult - 1);
      render({ panel: false });
    } else if (event.key === "Escape") {
      state.resultsOpen = false;
      render({ panel: false });
    }
  });
  document.addEventListener("pointerdown", (event) => {
    if (!event.target.closest("#search-form") && state.resultsOpen) {
      state.resultsOpen = false;
      render({ panel: false });
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || event.isComposing) return;
    const dialog = document.querySelector("#about");
    if (dialog.open) {
      dialog.close();
      return;
    }
    if (state.resultsOpen) {
      state.resultsOpen = false;
      render({ panel: false });
      return;
    }
    if (state.route.view === "country" && (state.route.cityId || state.route.pin)) {
      clearPlace();
      return;
    }
    if (state.route.view === "country") commit({ view: "globe" });
  });
  window.addEventListener("hashchange", applyRoute);
  document.querySelector("#label-toggle").addEventListener("click", () => {
    setOsmLabelsEnabled(!osmLabelsEnabled());
    paintChrome();
  });
  document.querySelector("#tiles-retry").addEventListener("click", () => {
    const target = photorealTarget();
    if (!target) return;
    void retryPhotoreal(document.querySelector("#photoreal"), target, { skipFly: state.route.mode === "split" }).finally(() => {
      paintQuota();
      if (state.route.mode === "split") syncSplitFromMap();
    });
  });
  watchMapCamera((camera) => {
    if (!splitActive() || !camera) return;
    const current = readPhotorealCamera(camera.width);
    if (current && nearlySameCamera(camera, current)) return;
    aimPhotoreal(camera, { animate: !prefersReducedMotion() });
  });
  watchPhotorealCamera(() => {
    if (!splitActive()) return;
    const width = document.querySelector("#map")?.clientWidth || 640;
    const camera = readPhotorealCamera(width);
    const mapCamera = readMapCamera();
    if (!camera || (mapCamera && nearlySameCamera(camera, mapCamera))) return;
    easeMapCamera(camera, { animate: !prefersReducedMotion() });
  });
  window.addEventListener("resize", () => {
    resizeGlobe(globeNode);
    resizeCountryMap();
    resizePhotoreal();
  });
}

function currentResults() {
  return searchPlaces(state.query);
}

function commit(route) {
  const hash = buildHash(route);
  const current = window.location.hash || "#/";
  if (current === hash) applyRoute();
  else window.location.hash = hash;
}

function pinKey(pin) {
  return pin ? `${pin.lat.toFixed(4)},${pin.lng.toFixed(4)}` : "";
}

function selectedCity() {
  const { countryId, cityId } = state.route;
  if (!cityId) return null;
  return (store.citiesByCountry.get(countryId) || []).find((city) => city.id === cityId) || null;
}

function focusPoint() {
  const country = store.byId.get(state.route.countryId);
  if (!country) return null;
  const city = selectedCity();
  if (city) return { lat: city.lat, lng: city.lng, label: primaryName(city, getLocale()) };
  if (state.route.pin) return { lat: state.route.pin.lat, lng: state.route.pin.lng, label: state.address?.title || t("unnamed") };
  return {
    lat: country.capitalLat ?? country.lat,
    lng: country.capitalLng ?? country.lng,
    label: (country.capital || [])[0] || primaryName(country, getLocale()),
  };
}

function placeModel() {
  const city = selectedCity();
  if (city) return { kind: "city", city, lat: city.lat, lng: city.lng };
  if (state.route.pin) return { kind: "pin", lat: state.route.pin.lat, lng: state.route.pin.lng };
  return null;
}

function nearestForPin() {
  const place = placeModel();
  if (!place || place.kind !== "pin") return null;
  let best = null;
  let distance = 40;
  for (const city of store.citiesByCountry.get(state.route.countryId) || []) {
    const km = haversine(place.lat, place.lng, city.lat, city.lng);
    if (km < distance) {
      best = city;
      distance = km;
    }
  }
  return best ? { city: best, km: distance } : null;
}

function openCountry(countryId, extra = {}, { fly = false } = {}) {
  const country = store.byId.get(countryId);
  if (!country) return;
  setSelectedCountry(countryId);
  const city = extra.cityId ? (store.citiesByCountry.get(countryId) || []).find((item) => item.id === extra.cityId) : null;
  if (city) focusGlobe(city.lat, city.lng, 0.62);
  else if (country.lat != null) focusGlobe(country.lat, country.lng, altitudeFor(country.area));
  const go = () => {
    state.fitRequest += 1;
    state.cityFilter = "";
    state.sheetCollapsed = false;
    state.query = "";
    state.resultsOpen = false;
    commit({
      view: "country",
      countryId,
      cityId: extra.cityId || null,
      pin: null,
      mode: "2d",
    });
  };
  clearTimeout(flightTimer);
  if (fly && state.route.view === "globe" && !prefersReducedMotion()) flightTimer = window.setTimeout(go, 700);
  else go();
}

function clearPlace() {
  state.fitRequest += 1;
  state.sheetCollapsed = false;
  commit({ ...state.route, cityId: null, pin: null });
}

function applyRoute() {
  const next = parseHash();
  const prev = state.route;
  const countryChanged = !routed || next.countryId !== prev.countryId || next.view !== prev.view;
  const placeChanged = !routed || next.cityId !== prev.cityId || pinKey(next.pin) !== pinKey(prev.pin);
  const modeChanged = !routed || next.mode !== prev.mode;
  routed = true;
  if (next.view === "country" && !store.byId.has(next.countryId)) {
    if ((window.location.hash || "#/") !== "#/") window.location.hash = "#/";
    return;
  }
  state.route = next;
  state.resultsOpen = false;
  if (next.view === "globe") {
    state.story = null;
    state.cityStory = null;
    setGlobeActive(true);
    setSelectedCountry(null);
    destroyCountryMap();
  } else {
    setGlobeActive(false);
    setSelectedCountry(next.countryId);
    if (countryChanged) {
      state.story = null;
      state.cityStory = null;
      state.address = null;
      state.photos = null;
      state.photoIndex = 0;
      state.photoKey = "";
      state.cityFilter = "";
      state.mapProblem = false;
      state.fitRequest += 1;
    } else if (placeChanged) {
      state.cityStory = null;
      state.address = null;
      state.photos = null;
      state.photoIndex = 0;
      state.photoKey = "";
      state.sheetCollapsed = false;
    }
  }
  render();
  requestAnimationFrame(() => {
    if (next.view === "country") updateCountryMap(mapViewModel());
    void syncPhotoreal();
  });
  if (next.view === "country") {
    if (countryChanged) loadCountry();
    if (countryChanged || placeChanged) loadPlace();
    if (next.mode === "street" && (countryChanged || placeChanged || modeChanged)) loadPhotos();
  }
  const country = store.byId.get(next.countryId);
  const label = country ? primaryName(country, getLocale()) : t("appName");
  document.title = next.view === "country" ? `${label} · ${t("appName")}` : t("appName");
  document.querySelector("#live").textContent = label;
}

function mapViewModel() {
  const country = store.byId.get(state.route.countryId);
  const city = selectedCity();
  const focus = city ? { lat: city.lat, lng: city.lng } : state.route.pin;
  return {
    container: document.querySelector("#map"),
    country,
    feature: store.featuresById.get(country.id) || null,
    cities: store.citiesByCountry.get(country.id) || [],
    focus: focus || null,
    pin: city ? null : state.route.pin,
    activeCityId: city?.id || "",
    mode: state.route.mode,
    fitRequest: state.fitRequest,
    locale: getLocale(),
    onCity: (cityId) => {
      state.sheetCollapsed = false;
      commit({ ...state.route, cityId, pin: null });
    },
    onPick: (lat, lng) => {
      state.sheetCollapsed = false;
      commit({ ...state.route, cityId: null, pin: { lat, lng } });
    },
    onProblem: () => {
      state.mapProblem = true;
      paintMapProblem();
    },
  };
}

function articleTitle(country) {
  return getLocale() === "zh-TW" && country.nameZh ? country.nameZh : country.name;
}

async function loadCountry() {
  const token = ++countryToken;
  const country = store.byId.get(state.route.countryId);
  if (!country) return;
  state.loadingStory = true;
  render();
  const story = await loadArticle(getLocale(), articleTitle(country)).catch(() => null);
  if (token !== countryToken || state.route.countryId !== country.id) return;
  state.story = story;
  state.loadingStory = false;
  render();
}

async function loadPlace() {
  const token = ++placeToken;
  const place = placeModel();
  const country = store.byId.get(state.route.countryId);
  if (!place || !country) return;
  state.loadingPlace = true;
  render();
  const address = await reverseGeocode(place.lat, place.lng, getLocale()).catch(() => null);
  if (token !== placeToken) return;
  state.address = address;
  const title = place.city
    ? getLocale() === "zh-TW" && place.city.nameZh
      ? place.city.nameZh
      : place.city.name
    : address?.wikiTitle || "";
  let story = title ? await loadArticle(getLocale(), title, { geography: false }).catch(() => null) : null;
  if (!story && title) {
    story = await loadArticle(getLocale(), `${title} ${articleTitle(country)}`, { geography: false }).catch(() => null);
  }
  if (token !== placeToken) return;
  state.cityStory = story;
  state.loadingPlace = false;
  render();
}

async function loadPhotos() {
  const point = focusPoint();
  if (!point) return;
  const key = `${point.lat.toFixed(3)},${point.lng.toFixed(3)}`;
  if (state.photoKey === key && state.photos) {
    render({ panel: false, street: true });
    return;
  }
  const token = ++photoToken;
  state.loadingPhotos = true;
  state.photos = null;
  state.photoIndex = 0;
  state.photoKey = key;
  render({ panel: false, street: true });
  const photos = await nearestPhotos(point.lat, point.lng).catch(() => []);
  if (token !== photoToken) return;
  state.photos = photos;
  state.loadingPhotos = false;
  render({ panel: false, street: true });
}

function chooseResult(index) {
  const result = currentResults()[index];
  if (!result) return;
  if (result.type === "country") openCountry(result.country.id, {}, { fly: true });
  else openCountry(result.city.country, { cityId: result.city.id }, { fly: true });
}

function paintChrome() {
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    node.textContent = t(node.dataset.i18n);
  });
  const search = document.querySelector("#search");
  search.placeholder = t("searchPlaceholder");
  search.setAttribute("aria-label", t("searchLabel"));
  if (search.value !== state.query) search.value = state.query;
  document.querySelector("#modes").hidden = state.route.view !== "country";
  document.querySelector("#modes").setAttribute("aria-label", t("modeGroup"));
  document.querySelectorAll("#modes button").forEach((button) => {
    const on = state.route.view === "country" && button.dataset.mode === state.route.mode;
    button.setAttribute("aria-checked", on ? "true" : "false");
    if (button.dataset.mode === "split") button.setAttribute("aria-label", t("modeSplitHint"));
  });
  document.querySelector("#back").hidden = state.route.view !== "country";
  const labelToggle = document.querySelector("#label-toggle");
  const showLabels = tilesActive();
  labelToggle.hidden = !showLabels;
  labelToggle.setAttribute("aria-pressed", osmLabelsEnabled() ? "true" : "false");
  document.querySelectorAll("#lang button").forEach((button) => {
    const on = button.dataset.lang === getLocale();
    button.setAttribute("aria-pressed", on ? "true" : "false");
    button.setAttribute("aria-label", t(button.dataset.labelKey));
  });
  document.querySelector("#globe-view").hidden = state.route.view !== "globe";
  document.querySelector("#country-view").hidden = state.route.view !== "country";
  document.querySelector("#country-layout").classList.toggle("is-collapsed", state.sheetCollapsed);
  const hint = document.querySelector("#hint");
  hint.textContent = `${t("hint")} ${t("microHint")}`;
  const boot = document.querySelector("#boot");
  boot.hidden = !state.booting && !state.bootError;
  boot.textContent = state.bootError ? t("bootFail") : t("boot");
  paintMapProblem();
  paintQuota();
}

function tilesActive() {
  return state.route.view === "country" && (state.route.mode === "3d" || state.route.mode === "split");
}

function splitActive() {
  return state.route.view === "country" && state.route.mode === "split";
}

function nearlySameCamera(a, b) {
  const raw = Math.abs((a.bearing || 0) - (b.bearing || 0)) % 360;
  const turn = raw > 180 ? 360 - raw : raw;
  return haversine(a.lat, a.lng, b.lat, b.lng) < 0.02 && Math.abs((a.zoom || 0) - (b.zoom || 0)) < 0.06 && turn < 3;
}

function syncSplitFromMap(attempt = 0) {
  const camera = readMapCamera();
  if (!splitActive()) return;
  if (!camera || camera.width < 40) {
    if (attempt < 5) requestAnimationFrame(() => syncSplitFromMap(attempt + 1));
    return;
  }
  aimPhotoreal(camera, { animate: !prefersReducedMotion() });
}

function photorealTarget() {
  const country = store.byId.get(state.route.countryId);
  if (!country) return null;
  const city = selectedCity();
  if (city) return { lat: city.lat, lng: city.lng, close: true };
  if (state.route.pin) return { lat: state.route.pin.lat, lng: state.route.pin.lng, close: true };
  return {
    lat: country.capitalLat ?? country.lat,
    lng: country.capitalLng ?? country.lng,
    close: false,
  };
}

async function syncPhotoreal() {
  const active = tilesActive();
  const split = splitActive();
  const node = document.querySelector("#photoreal");
  const stage = document.querySelector(".map-stage");
  if (!node || !stage) return;
  stage.classList.toggle("is-split", split);
  node.hidden = !active;
  document.querySelector("#map").hidden = state.route.mode === "3d";
  if (!active) {
    pausePhotoreal();
    paintQuota();
    if (state.route.view === "country") resizeCountryMap();
    return;
  }
  const target = photorealTarget();
  paintQuota();
  if (!target) return;
  await showPhotoreal(node, target, { skipFly: split });
  resizeCountryMap();
  resizePhotoreal();
  if (split) {
    requestAnimationFrame(() => {
      resizeCountryMap();
      resizePhotoreal();
      syncSplitFromMap();
    });
  }
  paintQuota();
}

function paintQuota() {
  const usage = getQuotaUsage();
  const tile = getTileState();
  const active = tilesActive();
  const note = document.querySelector("#quota-note");
  const warn = document.querySelector("#quota-warn");
  const overlay = document.querySelector("#tiles-overlay");
  const message = document.querySelector("#tiles-message");
  const retry = document.querySelector("#tiles-retry");
  if (!note || !warn || !overlay) return;
  note.hidden = !active;
  document.querySelector("#quota-note-text").textContent = `${t("quotaCount", { n: usage.count })} ${t("quotaDevice")}`;
  warn.hidden = !(active && usage.warning);
  document.querySelector("#quota-warn-text").textContent = t("quotaWarn", { n: usage.count, cap: usage.cap });
  const showOverlay = active && (tile.phase === "loading" || tile.phase === "error");
  overlay.hidden = !showOverlay;
  if (tile.phase === "loading") message.textContent = t("tilesLoading");
  if (tile.phase === "error") {
    message.textContent = tile.errorKind === "restricted" ? t("tilesFail") : t("tilesFailGeneric");
  }
  if (retry) retry.hidden = tile.phase !== "error";
}

function paintMapProblem() {
  const node = document.querySelector("#map-problem");
  if (!node) return;
  node.hidden = !state.mapProblem;
  node.textContent = t("mapFail");
}

function paintResults() {
  const list = document.querySelector("#results");
  const search = document.querySelector("#search");
  const results = state.resultsOpen ? currentResults() : [];
  search.setAttribute("aria-expanded", results.length ? "true" : "false");
  list.hidden = results.length === 0;
  if (!results.length) {
    list.innerHTML = "";
    return;
  }
  const locale = getLocale();
  list.innerHTML = results
    .map((result, index) => {
      const country = result.country;
      const city = result.city;
      const title = result.type === "country" ? primaryName(country, locale) : primaryName(city, locale);
      const meta =
        result.type === "country"
          ? `${t("resultsCountry")} · ${country.region || ""}`
          : `${t("resultsCity")} · ${primaryName(country, locale)}`;
      return `<li role="option" id="opt-${index}" aria-selected="${index === state.activeResult ? "true" : "false"}">
        <button type="button" data-index="${index}" class="${index === state.activeResult ? "is-active" : ""}">
          <strong>${escape(title)}</strong>
          <small>${escape(meta)}</small>
        </button>
      </li>`;
    })
    .join("");
  if (state.activeResult >= 0) search.setAttribute("aria-activedescendant", `opt-${state.activeResult}`);
  else search.removeAttribute("aria-activedescendant");
  list.querySelectorAll("button").forEach((button) => {
    button.addEventListener("click", () => chooseResult(Number(button.dataset.index)));
  });
}

function escape(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]);
}

function render({ panel = true, street = panel } = {}) {
  paintChrome();
  paintResults();
  if (state.route.view !== "country") return;
  const country = store.byId.get(state.route.countryId);
  if (!country) return;
  if (panel) {
    const place = placeModel();
    renderDossier(document.querySelector("#dossier"), {
      country,
      place,
      story: state.story,
      cityStory: state.cityStory,
      address: state.address,
      loadingStory: state.loadingStory,
      loadingPlace: state.loadingPlace,
      cities: store.citiesByCountry.get(country.id) || [],
      cityFilter: state.cityFilter,
      mode: state.route.mode,
      nearest: nearestForPin(),
      sheetCollapsed: state.sheetCollapsed,
      onToggleSheet: () => {
        state.sheetCollapsed = !state.sheetCollapsed;
        document.querySelector("#country-layout").classList.toggle("is-collapsed", state.sheetCollapsed);
        const button = document.querySelector(".sheet-toggle");
        if (button) button.textContent = state.sheetCollapsed ? t("sheetExpand") : t("sheetCollapse");
        requestAnimationFrame(() => {
          resizeCountryMap();
          resizePhotoreal();
        });
      },
      onClearPlace: clearPlace,
      onSelectCity: (cityId) => {
        state.sheetCollapsed = false;
        commit({ ...state.route, cityId, pin: null });
      },
      onCityFilter: (value) => {
        state.cityFilter = value;
        render();
      },
      onRetry: () => {
        loadCountry();
        loadPlace();
      },
    });
  }
  if (street) {
    const point = focusPoint();
    renderStreet(document.querySelector("#street"), {
      mode: state.route.mode,
      loading: state.loadingPhotos,
      photos: state.photos,
      index: state.photoIndex,
      lat: point?.lat ?? country.lat,
      lng: point?.lng ?? country.lng,
      onPrev: () => {
        const total = state.photos?.length || 0;
        if (!total) return;
        state.photoIndex = (state.photoIndex - 1 + total) % total;
        render({ panel: false, street: true });
      },
      onNext: () => {
        const total = state.photos?.length || 0;
        if (!total) return;
        state.photoIndex = (state.photoIndex + 1) % total;
        render({ panel: false, street: true });
      },
      onPhotoError: () => {
        if (!state.photos?.length) return;
        state.photos.splice(state.photoIndex, 1);
        state.photoIndex = Math.min(state.photoIndex, Math.max(0, state.photos.length - 1));
        render({ panel: false, street: true });
      },
    });
  }
}

async function boot() {
  initLocale();
  shell();
  paintChrome();
  try {
    await loadData();
  } catch (error) {
    console.error(error);
    state.bootError = true;
    state.booting = false;
    paintChrome();
    return;
  }
  globeNode = document.querySelector("#globe");
  const features = [...store.featuresById.values()];
  const points = store.countries
    .filter((country) => !country.hasShape && country.lat != null)
    .map((country) => ({ id: country.id, name: country.name, nameZh: country.nameZh, lat: country.lat, lng: country.lng }));
  try {
    await mountGlobe(globeNode, {
      features,
      points,
      onSelect: (id) => openCountry(id, {}, { fly: true }),
    });
  } catch (error) {
    console.error(error);
    document.querySelector("#boot").hidden = false;
    document.querySelector("#boot").textContent = t("webgl");
  }
  state.booting = false;
  onLocale(() => {
    refreshGlobeLabels();
    state.story = null;
    state.cityStory = null;
    state.photos = null;
    state.photoKey = "";
    if (state.route.view === "country") {
      loadCountry();
      loadPlace();
      if (state.route.mode === "street") loadPhotos();
    }
    const dialog = document.querySelector("#about");
    if (dialog.open) renderAbout(dialog);
    refreshOsmLabelLanguage();
    render();
    resizeGlobe(globeNode);
  });
  applyRoute();
  requestAnimationFrame(() => resizeGlobe(globeNode));
}

boot();
