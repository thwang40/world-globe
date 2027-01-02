import "./styles.css";
import { loadArticle, nearestPhotos, reverseGeocode } from "./api.js";
import { googleReverse, getGeoQuota, onGeoQuota } from "./geocode.js";
import { closeStreetView, openStreetView, streetCovers, watchStreetPose } from "./street-view.js";
import { getStreetQuota, onStreetQuota } from "./streetview.js";
import { bindClocks, getTzQuota, onTzQuota } from "./timezone.js";
import { countryAtPoint, loadData, searchPlaces, store } from "./data.js";
import { getLocale, initLocale, onLocale, setLocale, t } from "./i18n.js";
import { bindLayout, layoutPanelHidden } from "./layout.js";
import { applyTripleLayout, bindTripleLayout } from "./triple-layout.js";
import { get2dQuota, on2dQuota } from "./google-2d.js";
import { bindPlaceSearch } from "./place-search.js";
import { getPlacesQuota, onPlacesQuota } from "./places.js";
import { bindRoutePanel, openRoutePanel } from "./route-panel.js";
import { getRoutesQuota, onRoutesQuota } from "./routes.js";
import { easeMapCamera, getBasemap, hideStreetCoverage, hideViewCone, mapPointAt, onBasemap, onGoogleCopyright, onViewConeDrop, readMapCamera, refreshBasemapLanguage, resizeCountryMap, setBasemap, showAddressPopup, showStreetCoverage, showViewCone, updateCountryMap, watchMapCamera } from "./mapview.js";
import { osmLabelsEnabled, refreshOsmLabelLanguage, setOsmLabelHold, setOsmLabelsEnabled } from "./osm-labels.js";
import { CITY_TILE_ZOOM, aimPhotoreal, aimStreetLevel, bindExtentSync, cityTilesWanted, getTileState, hideStreetMarker, pausePhotoreal, readPhotorealCamera, resizePhotoreal, retryPhotoreal, setCityTiles, showEarth, showStreetMarker, watchPhotorealCamera } from "./photoreal.js";
import { getQuotaUsage } from "./quota.js";
import { renderAbout, renderDossier, renderStreet, renderWelcome } from "./panel.js";
import { asset, haversine, prefersReducedMotion, primaryName } from "./format.js";
import { buildHash, parseHash, rememberMode, savedMode } from "./router.js";
import { hideLearn, loadLearnData, mountLearn, refreshLearn, showLearn } from "./learn.js";
import { hideCityGuide, mountCityGuide, refreshCityGuide, setCityGuideExplore, showCityGuide } from "./city-guide.js";
import { hideSports, mountSports, refreshSports, resolveSportId, showSports } from "./sports.js";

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
  streetViewer: "",
  streetKey: "",
  streetMessage: "",
  loadingStory: false,
  loadingPlace: false,
  loadingPhotos: false,
  mapProblem: false,
  booting: true,
  bootError: false,
};

let routed = false;
let countryToken = 0;
let placeToken = 0;
let photoToken = 0;
let clickToken = 0;
let preserveOnce = false;
let tilesLatched = false;

const app = document.querySelector("#app");

function shell() {
  const opening = parseHash().mode || "triple";
  const stageClass = opening === "split" ? "is-split" : opening === "triple" ? "is-triple" : "";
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
      <div id="views" class="views" role="tablist">
        <button type="button" data-view="learn"></button>
        <button type="button" data-view="sports"></button>
        <button type="button" data-view="explorer"></button>
      </div>
      <div id="modes" class="modes" role="radiogroup"></div>
      <div class="lang" role="group" id="lang"></div>
      <button id="about-btn" class="text-btn" type="button" data-i18n="about"></button>
    </header>
    <div id="stage">
      <section id="learn-view" hidden></section>
      <section id="sports-view" hidden></section>
      <section id="city-guide-view" hidden></section>
      <section id="country-view">
        <div id="country-layout" class="country-layout is-panel-hidden">
          <div class="map-stage ${stageClass}" data-mode="${opening}">
            <section class="view-pane" data-pane="map">
              <header class="pane-bar">
                <button type="button" class="pane-drag" data-pane-drag="map"><span class="material-symbols-outlined">drag_indicator</span><span data-i18n="paneMap"></span></button>
                <button type="button" class="pane-shift" data-pane-shift="map" data-i18n="paneMove"></button>
              </header>
              <div class="pane-body">
            <div id="map"></div>
            <button type="button" id="pegman-control" class="pegman-control" draggable="false"></button>
            <div id="gpanel" class="gpanel">
              <form id="place-form" class="gsearch" role="search">
                <span class="material-symbols-outlined" aria-hidden="true">search</span>
                <label class="sr-only" for="place-input" data-i18n="placeLabel"></label>
                <input id="place-input" type="search" autocomplete="off" spellcheck="false" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="place-suggest" />
                <button id="place-clear" class="gsearch-clear" type="button" hidden><span class="material-symbols-outlined">close</span></button>
              </form>
              <ul id="place-suggest" role="listbox" hidden></ul>
              <article id="place-card" class="place-card" hidden></article>
              <section id="route-panel" class="route-panel" hidden>
                <form id="route-form">
                  <div class="route-modes" role="tablist">
                    <button type="button" data-route-mode="best" aria-pressed="false"><span class="material-symbols-outlined">star</span><span data-mode-time="best"></span><small data-mode-label="routeBest"></small></button>
                    <button type="button" data-route-mode="drive" aria-pressed="true"><span class="material-symbols-outlined">directions_car</span><span data-mode-time="drive"></span><small data-mode-label="routeDrive"></small></button>
                    <button type="button" data-route-mode="two"><span class="material-symbols-outlined">two_wheeler</span><span data-mode-time="two"></span><small data-mode-label="routeTwo"></small></button>
                    <button type="button" data-route-mode="transit"><span class="material-symbols-outlined">directions_transit</span><span data-mode-time="transit"></span><small data-mode-label="routeTransit"></small></button>
                    <button type="button" data-route-mode="walk"><span class="material-symbols-outlined">directions_walk</span><span data-mode-time="walk"></span><small data-mode-label="routeWalk"></small></button>
                    <button type="button" data-route-mode="bicycle"><span class="material-symbols-outlined">directions_bike</span><span data-mode-time="bicycle"></span><small data-mode-label="routeBike"></small></button>
                    <button type="button" class="route-close" data-route-close aria-label="Close"><span class="material-symbols-outlined">close</span></button>
                  </div>
                  <div class="route-ends">
                    <div class="route-fields">
                      <div class="route-end">
                        <span class="route-mark is-origin"></span>
                        <div>
                          <input id="route-origin" type="search" autocomplete="off" />
                          <button type="button" class="route-locate" data-route-locate><span class="material-symbols-outlined">my_location</span></button>
                          <ul id="route-origin-list" hidden></ul>
                        </div>
                      </div>
                      <div class="route-end" id="route-stop-row" hidden>
                        <span class="route-mark is-stop"></span>
                        <div>
                          <input id="route-stop" type="search" autocomplete="off" />
                          <button type="button" class="route-locate" data-route-stop-clear><span class="material-symbols-outlined">close</span></button>
                          <ul id="route-stop-list" hidden></ul>
                        </div>
                      </div>
                      <div class="route-end">
                        <span class="route-mark is-dest"><span class="material-symbols-outlined">location_on</span></span>
                        <div>
                          <input id="route-destination" type="search" autocomplete="off" />
                          <ul id="route-destination-list" hidden></ul>
                        </div>
                      </div>
                    </div>
                    <button type="button" class="route-swap" data-route-swap><span class="material-symbols-outlined">swap_vert</span></button>
                  </div>
                  <button type="button" class="route-add" data-route-add><span class="material-symbols-outlined">add</span><span data-i18n="routeAddStop"></span></button>
                  <div class="route-when">
                    <button type="button" data-route-when><span class="material-symbols-outlined">schedule</span><span data-i18n="routeLeaveNow"></span><span class="material-symbols-outlined">expand_more</span></button>
                    <div id="route-when-menu" hidden>
                      <button type="button" data-when="now" data-i18n="routeLeaveNow"></button>
                      <button type="button" data-when="depart" data-i18n="routeDepartAt"></button>
                      <button type="button" data-when="arrive" data-i18n="routeArriveBy"></button>
                      <input id="route-when-time" type="datetime-local" hidden />
                    </div>
                  </div>
                  <p id="route-status"></p>
                  <div id="route-list"></div>
                  <div class="route-fly">
                    <button type="button" data-route-fly><span class="material-symbols-outlined">flight</span><span data-i18n="routeFly"></span></button>
                    <select id="route-speed" aria-label="Speed">
                      <option value="1">1×</option>
                      <option value="4">4×</option>
                      <option value="16">16×</option>
                    </select>
                  </div>
                </form>
              </section>
              <button id="gpanel-tab" class="gpanel-tab" type="button" aria-expanded="true"><span class="material-symbols-outlined">chevron_left</span></button>
            </div>
            <div id="basemap-switch" class="basemap-switch" role="radiogroup">
              <button type="button" data-basemap="osm" data-i18n="basemapOsm"></button>
              <button type="button" data-basemap="roadmap" data-i18n="basemapGoogle"></button>
              <button type="button" data-basemap="hybrid" data-i18n="basemapSatellite"></button>
            </div>
            <p id="basemap-error" class="basemap-error" hidden></p>
            <div id="google-attrib" class="google-attrib" hidden>
              <img id="google-logo" alt="Google Maps" width="86" height="18" />
              <span id="google-copy"></span>
            </div>
            <p id="map-problem" class="map-problem" hidden></p>
              </div>
            </section>
            <div id="split-handle" class="pane-handle" role="separator" aria-orientation="vertical" tabindex="0"></div>
            <section class="view-pane" data-pane="street">
              <header class="pane-bar">
                <button type="button" class="pane-drag" data-pane-drag="street"><span class="material-symbols-outlined">drag_indicator</span><span data-i18n="paneStreet"></span></button>
                <button type="button" class="pane-shift" data-pane-shift="street" data-i18n="paneMove"></button>
                <button type="button" id="street-close" class="pane-shift" hidden data-i18n="streetClose"></button>
              </header>
              <div class="pane-body">
                <div id="street" hidden></div>
                <p id="sv-hint" class="sv-hint" hidden></p>
              </div>
            </section>
            <div class="triple-handle" data-split="0" role="separator" aria-orientation="vertical" tabindex="0"></div>
            <section class="view-pane" data-pane="photo">
              <header class="pane-bar">
                <button type="button" class="pane-drag" data-pane-drag="photo"><span class="material-symbols-outlined">drag_indicator</span><span data-i18n="pane3d"></span></button>
                <button type="button" class="pane-shift" data-pane-shift="photo" data-i18n="paneMove"></button>
              </header>
              <div class="pane-body">
            <div id="photoreal" hidden></div>
            <div id="tiles-overlay" class="tiles-overlay" hidden>
              <p id="tiles-message"></p>
              <button id="tiles-retry" class="btn primary" type="button" data-i18n="retry"></button>
            </div>
            <button id="label-toggle" class="label-toggle" type="button" hidden data-i18n="labelsToggle" aria-pressed="true"></button>
              </div>
            </section>
            <div class="triple-handle" data-split="1" role="separator" aria-orientation="vertical" tabindex="0"></div>
            <p id="quota-warn" class="quota-warn" hidden>
              <span id="quota-warn-text"></span>
              <span id="quota-2d-warn-text"></span>
              <span id="quota-places-warn-text"></span>
              <span id="quota-routes-warn-text"></span>
              <span id="quota-sv-warn-text"></span>
              <span id="quota-tz-warn-text"></span>
              <span id="quota-geo-warn-text"></span>
              <span class="quota-links">
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/metrics?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaUsageLink"></a>
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/quotas?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaLimitLink"></a>
              </span>
            </p>
            <p id="quota-note" class="quota-note" hidden>
              <span id="quota-note-text"></span>
              <span id="quota-2d-text"></span>
              <span id="quota-places-text"></span>
              <span id="quota-routes-text"></span>
              <span id="quota-sv-text"></span>
              <span id="quota-tz-text"></span>
              <span id="quota-geo-text"></span>
              <span class="quota-links">
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/metrics?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaUsageLink"></a>
                <a href="https://console.cloud.google.com/apis/api/tile.googleapis.com/quotas?project=bjcadweb" target="_blank" rel="noopener noreferrer" data-i18n="quotaLimitLink"></a>
              </span>
            </p>
          </div>
          <div id="panel-handle" class="pane-handle panel-handle" role="separator" aria-orientation="vertical" tabindex="0"></div>
          <aside id="dossier" class="dossier"></aside>
          <button id="panel-toggle" class="panel-toggle" type="button"></button>
        </div>
      </section>
      <p id="boot" class="boot"></p>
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
    ["triple", "modeTriple"],
  ]) {
    const button = document.createElement("button");
    button.type = "button";
    button.role = "radio";
    button.dataset.mode = mode;
    button.dataset.i18n = key;
    button.addEventListener("click", () => {
      rememberMode(mode);
      const view = state.route.view === "country" ? "country" : "globe";
      commit({ ...state.route, view, mode });
    });
    modes.append(button);
  }
  modes.setAttribute("aria-label", t("modeGroup"));
  document.querySelector("#views").addEventListener("click", (event) => {
    const button = event.target.closest("button[data-view]");
    if (!button) return;
    if (button.dataset.view === "learn") commit({ view: "learn", countryId: null, cityId: null, pin: null, mode: savedMode() });
    else if (button.dataset.view === "sports") commit({ view: "sports", sportId: resolveSportId(), stadiumId: null, mode: savedMode() });
    else commit({ view: "globe", countryId: null, cityId: null, pin: null, mode: savedMode() });
  });
  const basemaps = document.querySelector("#basemap-switch");
  basemaps.setAttribute("aria-label", t("basemapGroup"));
  basemaps.querySelectorAll("button").forEach((button) => {
    button.addEventListener("click", () => {
      const kind = button.dataset.basemap;
      void setBasemap(kind).catch(() => {
        const note = document.querySelector("#basemap-error");
        if (!note) return;
        note.hidden = false;
        note.textContent = t("basemapFail");
      });
    });
  });
  document.querySelector("#google-logo").src = asset("brand/google-maps-logo.svg");
  onBasemap(() => {
    const note = document.querySelector("#basemap-error");
    if (note && getBasemap() !== "osm") note.hidden = true;
    paintBasemap();
    paintQuota();
  });
  onGoogleCopyright((text) => {
    const node = document.querySelector("#google-copy");
    if (node) node.textContent = text || "";
  });
  on2dQuota(() => paintQuota());
  onPlacesQuota(() => paintQuota());
  onRoutesQuota(() => paintQuota());
  onStreetQuota(() => paintQuota());
  onTzQuota(() => paintQuota());
  onGeoQuota(() => paintQuota());
  bindPlaceSearch(document.querySelector("#country-view"), { onDirections: openRoutePanel });
  bindRoutePanel(document.querySelector("#country-view"));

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
    if (state.route.view === "cityGuide") {
      commit({ view: "learn", countryId: "AU", cityId: null, pin: null, mode: savedMode() });
      return;
    }
    showWorld();
  });
  setCityGuideExplore(({ lat, lng, countryId }) => {
    commit({ view: "country", countryId: countryId || "AU", cityId: null, pin: { lat, lng }, mode: "triple" });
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
    const results = currentResults();
    if (results.length) chooseResult(state.activeResult >= 0 ? state.activeResult : 0);
    else if (state.query.trim()) searchOnMap(state.query.trim());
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
    if (state.route.view === "country") showWorld();
  });
  window.addEventListener("hashchange", applyRoute);
  document.querySelector("#label-toggle").addEventListener("click", () => {
    setOsmLabelsEnabled(!osmLabelsEnabled());
    paintChrome();
  });
  document.querySelector("#tiles-retry").addEventListener("click", () => {
    void retryPhotoreal(document.querySelector("#photoreal")).finally(() => {
      syncSplitFromMap();
      paintQuota();
    });
  });
  let drivenBy3d = 0;
  watchMapCamera((camera) => {
    if (!camera || programmaticEcho(camera)) return;
    if (Date.now() - drivenBy3d < 400) return;
    if (streetFollows() && coneHeading != null) {
      showViewCone(camera.lat, camera.lng, coneHeading);
      showStreetMarker(camera.lat, camera.lng, coneHeading);
      aimStreetLevel(camera.lat, camera.lng, coneHeading, { animate: false });
    } else if (earthVisible()) {
      const current = readPhotorealCamera(camera.width);
      if (!current || !nearlySameCamera(camera, current)) aimPhotoreal(camera, { animate: !prefersReducedMotion() });
      if (!streetFollows()) {
        hideViewCone();
        hideStreetMarker();
      }
    }
    updateCityTiles(camera.zoom);
    if (state.route.mode === "triple" || streetSplitOpen) scheduleStreetSync();
  });
  watchStreetPose((pose, reason) => {
    if (!streetFollows() || !pose) return;
    coneHeading = pose.yaw;
    showViewCone(pose.lat, pose.lng, pose.yaw);
    showStreetMarker(pose.lat, pose.lng, pose.yaw);
    if (reason !== "heading") {
      const camera = readMapCamera();
      const next = {
        lat: pose.lat,
        lng: pose.lng,
        zoom: Math.max(camera?.zoom || 16, 16),
        bearing: camera?.bearing || 0,
      };
      markProgrammatic(next);
      suppressStreet += 1;
      easeMapCamera(next, { animate: reason === "move" && !prefersReducedMotion() });
      window.setTimeout(() => {
        suppressStreet = Math.max(0, suppressStreet - 1);
      }, 1200);
    }
    aimStreetLevel(pose.lat, pose.lng, pose.yaw, { animate: reason === "move" && !prefersReducedMotion() });
  });
  watchPhotorealCamera((info) => {
    if (!earthVisible()) return;
    const width = document.querySelector("#map")?.clientWidth || document.querySelector("#photoreal")?.clientWidth || 640;
    const camera = readPhotorealCamera(width);
    if (!camera || programmaticEcho(camera)) return;
    drivenBy3d = Date.now();
    markProgrammatic(camera);
    const mapCamera = readMapCamera();
    if (!mapCamera || !nearlySameCamera(camera, mapCamera)) easeMapCamera(camera, { animate: false });
    if (info?.settled && allowSyncCycle()) {
      updateCityTiles(camera.zoom);
      if (state.route.mode === "triple" || streetSplitOpen) scheduleStreetSync();
    }
  });
  onViewConeDrop((lat, lng) => placeStreet(lat, lng));
  bindPegmanControl();
  document.querySelector("#street-close")?.addEventListener("click", () => closeSplitStreet());
  window.addEventListener("resize", () => {
    resizeCountryMap();
    resizePhotoreal();
  });
  bindExtentSync(() => {
    if (!earthVisible() || streetFollows()) return;
    const camera = readMapCamera();
    if (!camera || camera.width < 40 || camera.height < 40) return;
    aimPhotoreal(camera, { animate: false });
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
  const city = selectedCity();
  if (city) return { lat: city.lat, lng: city.lng, label: primaryName(city, getLocale()) };
  if (state.route.pin) return { lat: state.route.pin.lat, lng: state.route.pin.lng, label: state.address?.title || t("unnamed") };
  if (country) {
    return {
      lat: country.capitalLat ?? country.lat,
      lng: country.capitalLng ?? country.lng,
      label: (country.capital || [])[0] || primaryName(country, getLocale()),
    };
  }
  const camera = readMapCamera();
  if (camera) return { lat: camera.lat, lng: camera.lng, label: t("unnamed") };
  return null;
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

function openCountry(countryId, extra = {}, { preserveView = false } = {}) {
  const country = store.byId.get(countryId);
  if (!country) return;
  preserveOnce = preserveView;
  if (!preserveView) state.fitRequest += 1;
  state.cityFilter = "";
  state.sheetCollapsed = false;
  state.query = "";
  state.resultsOpen = false;
  commit({
    view: "country",
    countryId,
    cityId: extra.cityId || null,
    pin: null,
    mode: state.route.mode || "triple",
  });
}

function showWorld() {
  state.fitRequest += 1;
  state.sheetCollapsed = false;
  commit({ view: "globe", mode: state.route.mode || "triple" });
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
  if (next.view === "learn") {
    hideLearn();
    hideSports();
    hideCityGuide();
    document.querySelector("#country-view").hidden = true;
    pausePhotoreal();
    closeStreetView(document.querySelector("#street"));
    render();
    showLearn(next.countryId);
    document.title = getLocale() === "zh-TW" ? "認識國家 · 世界地球儀" : "Learn · World Globe Explorer";
    return;
  }
  if (next.view === "cityGuide") {
    hideLearn();
    hideSports();
    document.querySelector("#country-view").hidden = true;
    pausePhotoreal();
    closeStreetView(document.querySelector("#street"));
    render();
    showCityGuide(next.guideId, next.guidePinId);
    const cgMeta = getCityGuideMeta(route.guideId);
    document.title = getLocale() === "zh-TW"
      ? `${cgMeta?.nameZh || "城市"}城市指南 · 世界地球儀`
      : `${cgMeta?.nameEn || "City"} guide · World Globe Explorer`;
    return;
  }
  if (next.view === "sports") {
    hideLearn();
    hideCityGuide();
    document.querySelector("#country-view").hidden = true;
    pausePhotoreal();
    closeStreetView(document.querySelector("#street"));
    render();
    const sport = resolveSportId(next.sportId);
    showSports(sport, next.stadiumId);
    if (sport === "basketball") {
      document.title = getLocale() === "zh-TW" ? "籃球 · 世界地球儀" : "Basketball · World Globe Explorer";
    } else if (sport === "football") {
      document.title = getLocale() === "zh-TW" ? "足球 · 世界地球儀" : "Football · World Globe Explorer";
    } else if (sport === "f1") {
      document.title = getLocale() === "zh-TW" ? "一級方程式 · 世界地球儀" : "Formula 1 · World Globe Explorer";
    } else if (sport === "motogp") {
      document.title = getLocale() === "zh-TW" ? "MotoGP · 世界地球儀" : "MotoGP · World Globe Explorer";
    } else if (sport === "tabletennis") {
      document.title = getLocale() === "zh-TW" ? "桌球 · 世界地球儀" : "Table Tennis · World Globe Explorer";
    } else if (sport === "tennis") {
      document.title = getLocale() === "zh-TW" ? "網球 · 世界地球儀" : "Tennis · World Globe Explorer";
    } else if (sport === "nfl") {
      document.title = getLocale() === "zh-TW" ? "NFL · 世界地球儀" : "NFL · World Globe Explorer";
    } else if (sport === "nhl") {
      document.title = getLocale() === "zh-TW" ? "NHL · 世界地球儀" : "NHL · World Globe Explorer";
    } else if (sport === "volleyball") {
      document.title = getLocale() === "zh-TW" ? "排球 · 世界地球儀" : "Volleyball · World Globe Explorer";
    } else if (sport === "golf") {
      document.title = getLocale() === "zh-TW" ? "高爾夫 · 世界地球儀" : "Golf · World Globe Explorer";
    } else if (sport === "cricket") {
      document.title = getLocale() === "zh-TW" ? "板球 · 世界地球儀" : "Cricket · World Globe Explorer";
    } else if (sport === "rugby") {
      document.title = getLocale() === "zh-TW" ? "橄欖球 · 世界地球儀" : "Rugby · World Globe Explorer";
    } else if (sport === "cycling") {
      document.title = getLocale() === "zh-TW" ? "自行車 · 世界地球儀" : "Cycling · World Globe Explorer";
    } else if (sport === "marathon") {
      document.title = getLocale() === "zh-TW" ? "馬拉松 · 世界地球儀" : "Marathon · World Globe Explorer";
    } else if (sport === "winter") {
      document.title = getLocale() === "zh-TW" ? "冬季運動 · 世界地球儀" : "Winter Sport · World Globe Explorer";
    } else if (sport === "horseracing") {
      document.title = getLocale() === "zh-TW" ? "賽馬 · 世界地球儀" : "Horse racing · World Globe Explorer";
    } else if (sport === "sumo") {
      document.title = getLocale() === "zh-TW" ? "相撲 · 世界地球儀" : "Sumo · World Globe Explorer";
    } else if (sport === "badminton") {
      document.title = getLocale() === "zh-TW" ? "羽毛球 · 世界地球儀" : "Badminton · World Globe Explorer";
    } else if (sport === "hosts") {
      document.title = getLocale() === "zh-TW" ? "主辦地 · 世界地球儀" : "Hosts · World Globe Explorer";
    } else if (sport === "esports") {
      document.title = getLocale() === "zh-TW" ? "電競 · 世界地球儀" : "Esports · World Globe Explorer";
    } else {
      document.title = getLocale() === "zh-TW" ? "棒球 · 世界地球儀" : "Baseball · World Globe Explorer";
    }
    return;
  }
  hideLearn();
  hideSports();
  hideCityGuide();
  if (next.view === "globe") {
    state.story = null;
    state.cityStory = null;
    state.address = null;
    state.photos = null;
    state.photoIndex = 0;
    state.photoKey = "";
    state.streetViewer = "";
    state.streetKey = "";
    state.streetMessage = "";
  } else if (countryChanged) {
    state.story = null;
    state.cityStory = null;
    state.address = null;
    state.photos = null;
    state.photoIndex = 0;
    state.photoKey = "";
    state.streetViewer = "";
    state.streetKey = "";
    state.streetMessage = "";
    state.cityFilter = "";
    state.mapProblem = false;
  } else if (placeChanged) {
    state.cityStory = null;
    state.address = null;
    state.photos = null;
    state.photoIndex = 0;
    state.photoKey = "";
    state.streetViewer = "";
    state.streetKey = "";
    state.streetMessage = "";
    state.sheetCollapsed = false;
  }
  render();
  requestAnimationFrame(() => {
    updateCountryMap(mapViewModel());
    void syncEarth();
  });
  if (next.view === "country") {
    if (countryChanged) loadCountry();
    if (countryChanged || placeChanged) loadPlace();
  }
  if (next.mode === "street" && (countryChanged || placeChanged || modeChanged)) loadPhotos();
  if (next.mode === "triple") scheduleStreetSync();
  const country = store.byId.get(next.countryId);
  const label = country ? primaryName(country, getLocale()) : t("appName");
  document.title = next.view === "country" ? `${label} · ${t("appName")}` : t("appName");
  document.querySelector("#live").textContent = label;
}

function mapViewModel() {
  const country = store.byId.get(state.route.countryId) || null;
  const city = selectedCity();
  const focus = city ? { lat: city.lat, lng: city.lng } : state.route.pin;
  const preserveView = preserveOnce;
  preserveOnce = false;
  return {
    container: document.querySelector("#map"),
    country,
    feature: country ? store.featuresById.get(country.id) || null : null,
    cities: country ? store.citiesByCountry.get(country.id) || [] : [],
    focus: focus || null,
    pin: city ? null : state.route.pin,
    activeCityId: city?.id || "",
    mode: state.route.mode,
    fitRequest: state.fitRequest,
    preserveView,
    locale: getLocale(),
    onCity: (cityId) => {
      state.sheetCollapsed = false;
      commit({ ...state.route, cityId, pin: null });
    },
    onPick: (lat, lng) => {
      if (streetFollows() || streetSplitOpen) {
        void showClickAddress(lat, lng);
        return;
      }
      void showClickAddress(lat, lng);
      if (!state.route.countryId) {
        const found = countryAtPoint(lat, lng);
        if (!found) return;
        const zoom = readMapCamera()?.zoom || 0;
        openCountry(found.id, {}, { preserveView: zoom >= CITY_TILE_ZOOM });
        return;
      }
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
  state.address = await lookupAddress(place.lat, place.lng);
  if (token !== placeToken) return;
  const address = state.address;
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
  if (state.streetViewer === "google" && state.streetKey === key) {
    render({ panel: false, street: true });
    return;
  }
  const token = ++photoToken;
  const street = document.querySelector("#street");
  state.streetViewer = "loading";
  state.streetKey = key;
  state.streetMessage = "";
  state.loadingPhotos = true;
  state.photos = null;
  state.photoIndex = 0;
  state.photoKey = key;
  render({ panel: false, street: true });
  try {
    const opened = await openStreetView(street, { ...point, key }, getLocale());
    if (token !== photoToken) return;
    if (opened) {
      state.streetViewer = "google";
      state.loadingPhotos = false;
      street.dataset.viewer = "google";
      paintQuota();
      return;
    }
    state.streetMessage = t("streetGoogleNone");
  } catch (error) {
    if (token !== photoToken) return;
    state.streetMessage = streetMessage(error);
    closeStreetView(street);
  }
  state.streetViewer = "panoramax";
  const photos = await nearestPhotos(point.lat, point.lng).catch(() => []);
  if (token !== photoToken) return;
  state.photos = photos;
  state.loadingPhotos = false;
  render({ panel: false, street: true });
}

async function lookupAddress(lat, lng) {
  try {
    const found = await googleReverse(lat, lng, getLocale());
    if (found) return found;
    const photon = await reverseGeocode(lat, lng, getLocale()).catch(() => null);
    return photon || { note: t("geoNone") };
  } catch (error) {
    const photon = await reverseGeocode(lat, lng, getLocale()).catch(() => null);
    const note = geoMessage(error);
    return photon ? { ...photon, note } : { note };
  }
}

async function showClickAddress(lat, lng) {
  const token = ++clickToken;
  showAddressPopup(lat, lng, t("geoLooking"));
  const found = await lookupAddress(lat, lng);
  if (token !== clickToken) return;
  const line = found?.formatted || [found?.street, found?.locality].filter(Boolean).join(", ");
  const text = [line, found?.note].filter(Boolean).join("\n");
  showAddressPopup(lat, lng, text || t("geoFail"));
}

function streetMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "disabled") return t("streetGoogleDisabled");
  if (kind === "referrer") return t("streetGoogleReferrer");
  return t("streetGoogleFail");
}

function geoMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "disabled") return t("geoDisabled");
  if (kind === "webrestriction") return t("geoWebKey");
  if (kind === "referrer") return t("geoReferrer");
  return t("geoFail");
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
  const placeInput = document.querySelector("#place-input");
  if (placeInput) placeInput.placeholder = t("placePlaceholder");
  search.setAttribute("aria-label", t("searchLabel"));
  if (search.value !== state.query) search.value = state.query;
  const learning = state.route.view === "learn";
  const sporting = state.route.view === "sports";
  const guiding = state.route.view === "cityGuide";
  const quiet = learning || sporting || guiding;
  document.querySelector("#views")?.querySelectorAll("button").forEach((button) => {
    const current = sporting ? "sports" : learning ? "learn" : guiding ? "explorer" : "explorer";
    button.setAttribute("aria-selected", button.dataset.view === current ? "true" : "false");
    if (button.dataset.view === "learn") button.textContent = getLocale() === "zh-TW" ? "認識國家" : "Learn";
    else if (button.dataset.view === "sports") button.textContent = getLocale() === "zh-TW" ? "運動" : "Sports";
    else button.textContent = getLocale() === "zh-TW" ? "地圖探索" : "Explorer";
  });
  document.querySelector("#modes").hidden = quiet;
  document.querySelector("#search-form").hidden = quiet;
  document.querySelector("#modes").setAttribute("aria-label", t("modeGroup"));
  document.querySelectorAll("#modes button").forEach((button) => {
    const on = button.dataset.mode === state.route.mode;
    button.setAttribute("aria-checked", on ? "true" : "false");
    if (button.dataset.mode === "split") button.setAttribute("aria-label", t("modeSplitHint"));
    if (button.dataset.mode === "triple") button.setAttribute("aria-label", t("modeTripleHint"));
  });
  const backBtn = document.querySelector("#back");
  backBtn.hidden = state.route.view !== "country" && state.route.view !== "cityGuide";
  if (!backBtn.hidden && guiding) backBtn.textContent = t("backGuide");
  else if (!backBtn.hidden && state.route.view === "country") backBtn.textContent = t("back");
  const labelToggle = document.querySelector("#label-toggle");
  labelToggle.hidden = !cityTilesWanted();
  labelToggle.setAttribute("aria-pressed", osmLabelsEnabled() ? "true" : "false");
  document.querySelectorAll("#lang button").forEach((button) => {
    const on = button.dataset.lang === getLocale();
    button.setAttribute("aria-pressed", on ? "true" : "false");
    button.setAttribute("aria-label", t(button.dataset.labelKey));
  });
  document.querySelector("#country-view").hidden = quiet;
  document.querySelector("#learn-view").hidden = !learning;
  const sportsView = document.querySelector("#sports-view");
  if (sportsView) sportsView.hidden = !sporting;
  const guideView = document.querySelector("#city-guide-view");
  if (guideView) guideView.hidden = !guiding;
  document.querySelector("#country-layout").classList.toggle("is-collapsed", state.sheetCollapsed);
  paintBasemap();
  const pegman = document.querySelector("#pegman-control");
  if (pegman) pegman.title = t("pegmanDrag");
  const panelToggle = document.querySelector("#panel-toggle");
  if (panelToggle) panelToggle.textContent = layoutPanelHidden() ? t("panelShow") : t("panelHide");
  const boot = document.querySelector("#boot");
  boot.hidden = !state.booting && !state.bootError;
  boot.textContent = state.bootError ? t("bootFail") : t("boot");
  paintMapProblem();
  paintQuota();
}

function earthVisible() {
  return state.route.mode === "split" || state.route.mode === "3d" || state.route.mode === "triple";
}

const STREET_ZOOM = 15;
let streetTimer = 0;
let suppressStreet = 0;
let coneHeading = null;
let streetSplitOpen = false;
let programmaticCamera = null;
let programmaticUntil = 0;
let syncCycleTimes = [];
let streetLookupTimes = [];
let streetFrozenUntil = 0;

function markProgrammatic(camera) {
  programmaticCamera = {
    lat: camera.lat,
    lng: camera.lng,
    zoom: camera.zoom,
    bearing: camera.bearing || 0,
  };
  programmaticUntil = Date.now() + 1400;
}

function programmaticEcho(camera) {
  if (!camera || !programmaticCamera || Date.now() > programmaticUntil) return false;
  const meters = haversine(camera.lat, camera.lng, programmaticCamera.lat, programmaticCamera.lng) * 1000;
  const zoomGap = Math.abs((camera.zoom || 0) - (programmaticCamera.zoom || 0));
  const turn = bearingGap(camera.bearing, programmaticCamera.bearing);
  return meters < 2 && zoomGap < 0.2 && turn < 1;
}

function bearingGap(a, b) {
  const raw = Math.abs((a || 0) - (b || 0)) % 360;
  return raw > 180 ? 360 - raw : raw;
}

function allowSyncCycle() {
  const now = Date.now();
  syncCycleTimes = syncCycleTimes.filter((time) => now - time < 1000);
  if (syncCycleTimes.length >= 4) return false;
  syncCycleTimes.push(now);
  return true;
}

function allowStreetLookup() {
  const now = Date.now();
  if (now < streetFrozenUntil) return false;
  streetLookupTimes = streetLookupTimes.filter((time) => now - time < 8000);
  if (streetLookupTimes.length >= 3) {
    streetFrozenUntil = now + 20000;
    return false;
  }
  streetLookupTimes.push(now);
  return true;
}

function streetFollows() {
  const active = state.route.mode === "triple" || state.route.mode === "street" || streetSplitOpen;
  const zoom = readMapCamera()?.zoom ?? 0;
  return active && zoom >= STREET_ZOOM - 0.5;
}

function openSplitStreet() {
  streetSplitOpen = true;
  document.querySelector(".map-stage")?.classList.add("is-street-open");
  const street = document.querySelector("#street");
  if (street) street.hidden = false;
  const close = document.querySelector("#street-close");
  if (close) close.hidden = false;
  window.setTimeout(() => resizePhotoreal(), 80);
}

function closeSplitStreet() {
  streetSplitOpen = false;
  coneHeading = null;
  document.querySelector(".map-stage")?.classList.remove("is-street-open");
  const street = document.querySelector("#street");
  if (street && state.route.mode !== "street" && state.route.mode !== "triple") street.hidden = true;
  const close = document.querySelector("#street-close");
  if (close) close.hidden = true;
  hideViewCone();
  hideStreetMarker();
  const camera = readMapCamera();
  if (camera) aimPhotoreal(camera, { animate: !prefersReducedMotion() });
  window.setTimeout(() => resizePhotoreal(), 80);
}

function placeStreet(lat, lng) {
  if (state.route.mode === "2d" || state.route.mode === "street") commit({ ...state.route, mode: "split" });
  if (state.route.mode === "split") openSplitStreet();
  const camera = readMapCamera();
  const zoom = Math.max(camera?.zoom || 0, 16);
  suppressStreet += 1;
  easeMapCamera({ lat, lng, zoom, bearing: camera?.bearing || 0 }, { animate: !prefersReducedMotion() });
  const street = document.querySelector("#street");
  const hint = document.querySelector("#sv-hint");
  if (hint) hint.hidden = true;
  if (street) street.hidden = false;
  void openStreetView(street, { lat, lng, key: `${lat.toFixed(4)},${lng.toFixed(4)}` }, getLocale()).catch((error) => {
    if (street) street.innerHTML = `<p class="street-empty">${streetMessage(error)}</p>`;
  });
  window.setTimeout(() => {
    suppressStreet = Math.max(0, suppressStreet - 1);
  }, 1200);
}

function bindPegmanControl() {
  const button = document.querySelector("#pegman-control");
  if (!button) return;
  button.innerHTML = `<svg viewBox="0 0 32 48" aria-hidden="true"><circle cx="16" cy="9" r="6.5" fill="#fbbc04" stroke="#202124" stroke-width="1.6"/><path d="M9 20h14l-1.6 16h-3.2l-2.2-9-2.2 9H10.6z" fill="#fbbc04" stroke="#202124" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
  button.addEventListener("pointerdown", (event) => {
    if (state.route.mode === "3d") return;
    event.preventDefault();
    if (state.route.mode === "street") commit({ ...state.route, mode: "triple" });
    button.setPointerCapture?.(event.pointerId);
    const ghost = button.cloneNode(true);
    ghost.classList.add("is-dragging");
    document.body.append(ghost);
    const moveGhost = (pointer) => {
      ghost.style.left = `${pointer.clientX}px`;
      ghost.style.top = `${pointer.clientY}px`;
    };
    moveGhost(event);
    void showStreetCoverage();
    const move = (pointer) => moveGhost(pointer);
    const up = (pointer) => {
      button.removeEventListener("pointermove", move);
      button.removeEventListener("pointerup", up);
      ghost.remove();
      hideStreetCoverage();
      const map = document.querySelector("#map");
      const rect = map?.getBoundingClientRect();
      if (!rect || pointer.clientX < rect.left || pointer.clientX > rect.right || pointer.clientY < rect.top || pointer.clientY > rect.bottom) return;
      const point = mapPointAt(pointer.clientX, pointer.clientY);
      if (point) placeStreet(point.lat, point.lng);
    };
    button.addEventListener("pointermove", move);
    button.addEventListener("pointerup", up);
  });
}


function scheduleStreetSync() {
  if (state.route.mode !== "triple" && !streetSplitOpen) return;
  clearTimeout(streetTimer);
  streetTimer = window.setTimeout(() => {
    void syncStreetFromMap();
  }, 450);
}

async function syncStreetFromMap() {
  if ((state.route.mode !== "triple" && !streetSplitOpen) || suppressStreet) return;
  const camera = readMapCamera();
  const hint = document.querySelector("#sv-hint");
  const street = document.querySelector("#street");
  if (!street) return;
  if (!camera) {
    streetTimer = window.setTimeout(() => {
      void syncStreetFromMap();
    }, 300);
    return;
  }
  if (camera.zoom < STREET_ZOOM) {
    if (hint) {
      hint.hidden = false;
      hint.textContent = t("svZoomHint");
    }
    return;
  }
  if (hint) hint.hidden = true;
  if (streetCovers(camera.lat, camera.lng)) return;
  if (programmaticEcho(camera)) return;
  if (!allowStreetLookup()) return;
  street.hidden = false;
  try {
    const opened = await openStreetView(street, {
      lat: camera.lat,
      lng: camera.lng,
      key: `${camera.lat.toFixed(4)},${camera.lng.toFixed(4)}`,
    }, getLocale());
    if (!opened && state.route.mode === "triple") {
      street.innerHTML = `<p class="street-empty">${t("streetGoogleNone")}</p>`;
    }
  } catch (error) {
    if (state.route.mode !== "triple") return;
    street.innerHTML = `<p class="street-empty">${streetMessage(error)}</p>`;
  }
}

function nearlySameCamera(a, b) {
  const turn = bearingGap(a.bearing, b.bearing);
  const zoom = Math.min(a.zoom || 2, b.zoom || 2);
  const km = zoom >= 10 ? 0.03 : zoom >= 6 ? 0.4 : 40;
  const zoomGap = zoom >= 8 ? 0.08 : 0.2;
  return haversine(a.lat, a.lng, b.lat, b.lng) < km && Math.abs((a.zoom || 0) - (b.zoom || 0)) < zoomGap && turn < 4;
}

function updateCityTiles(zoom) {
  if (!earthVisible() || zoom == null) {
    tilesLatched = false;
    setCityTiles(false);
    setOsmLabelHold(true);
  } else {
    if (zoom >= CITY_TILE_ZOOM) tilesLatched = true;
    else if (zoom <= CITY_TILE_ZOOM - 0.8) tilesLatched = false;
    setCityTiles(tilesLatched);
    setOsmLabelHold(!tilesLatched);
  }
  const labelToggle = document.querySelector("#label-toggle");
  if (labelToggle) labelToggle.hidden = !cityTilesWanted();
  paintQuota();
}

function syncSplitFromMap(attempt = 0) {
  if (!earthVisible()) return;
  const camera = readMapCamera();
  if (!camera || camera.width < 40) {
    if (attempt < 5) requestAnimationFrame(() => syncSplitFromMap(attempt + 1));
    return;
  }
  aimPhotoreal(camera, { animate: !prefersReducedMotion() });
  updateCityTiles(camera.zoom);
}

async function syncEarth() {
  const mode = state.route.mode;
  const split = mode === "split";
  const triple = mode === "triple";
  const node = document.querySelector("#photoreal");
  const stage = document.querySelector(".map-stage");
  if (!node || !stage) return;
  stage.dataset.mode = mode || "triple";
  stage.classList.toggle("is-split", split);
  stage.classList.toggle("is-triple", triple);
  node.hidden = !earthVisible();
  document.querySelector("#map").hidden = mode === "3d" || mode === "street";
  if (mode !== "split") {
    streetSplitOpen = false;
    stage.classList.remove("is-street-open");
  }
  const street = document.querySelector("#street");
  if (street && mode !== "street" && mode !== "triple" && !streetSplitOpen) street.hidden = true;
  const closeStreet = document.querySelector("#street-close");
  if (closeStreet) closeStreet.hidden = !streetSplitOpen;
  applyTripleLayout();
  window.setTimeout(() => resizePhotoreal(), 120);
  if (!earthVisible()) {
    pausePhotoreal();
    updateCityTiles(null);
    resizeCountryMap();
    return;
  }
  try {
    await showEarth(node);
  } catch (error) {
    console.error(error);
    const boot = document.querySelector("#boot");
    if (boot) {
      boot.hidden = false;
      boot.textContent = t("webgl");
    }
    return;
  }
  resizeCountryMap();
  resizePhotoreal();
  requestAnimationFrame(() => {
    resizeCountryMap();
    resizePhotoreal();
    syncSplitFromMap();
    if (triple) scheduleStreetSync();
  });
}

function paintBasemap() {
  const kind = getBasemap();
  const google = kind !== "osm";
  const mapVisible = state.route.mode !== "3d" && state.route.mode !== "street";
  document.querySelector(".map-stage")?.classList.toggle("google-on", google && mapVisible);
  const attrib = document.querySelector("#google-attrib");
  if (attrib) attrib.hidden = !google || !mapVisible;
  const gpanel = document.querySelector("#gpanel");
  if (gpanel) gpanel.hidden = !mapVisible;
  document.querySelector(".map-stage")?.classList.toggle("has-gpanel", mapVisible);
  const switcher = document.querySelector("#basemap-switch");
  if (switcher) {
    switcher.hidden = !mapVisible;
    switcher.setAttribute("aria-label", t("basemapGroup"));
    switcher.querySelectorAll("button").forEach((button) => {
      button.setAttribute("aria-checked", button.dataset.basemap === kind ? "true" : "false");
    });
  }
}

function mapVisiblePlaces() {
  return state.route.mode === "2d" || state.route.mode === "split" || state.route.mode === "triple";
}

function paintQuota() {
  const usage = getQuotaUsage();
  const twoD = get2dQuota();
  const tile = getTileState();
  const active = earthVisible();
  const show2d = getBasemap() !== "osm" || twoD.count > 0;
  const note = document.querySelector("#quota-note");
  const warn = document.querySelector("#quota-warn");
  const overlay = document.querySelector("#tiles-overlay");
  const message = document.querySelector("#tiles-message");
  const retry = document.querySelector("#tiles-retry");
  if (!note || !warn || !overlay) return;
  const note3d = document.querySelector("#quota-note-text");
  const note2d = document.querySelector("#quota-2d-text");
  note3d.hidden = !active;
  note3d.textContent = `${t("quotaCount", { n: usage.count })} ${t("quotaDevice")}`;
  note2d.hidden = !show2d;
  note2d.textContent = `${t("quota2d", { n: twoD.count })}${active ? "" : ` ${t("quotaDevice")}`}`;
  const places = getPlacesQuota();
  const showPlaces = mapVisiblePlaces() || places.sessions + places.details + places.photos + places.autocomplete > 0;
  const notePlaces = document.querySelector("#quota-places-text");
  notePlaces.hidden = !showPlaces;
  notePlaces.textContent = t("quotaPlaces", {
    sessions: places.sessions,
    details: places.details,
    photos: places.photos,
  });
  const routesQuota = getRoutesQuota();
  const showRoutes = routesQuota.essentials + routesQuota.enterprise > 0 || mapVisiblePlaces();
  const noteRoutes = document.querySelector("#quota-routes-text");
  noteRoutes.hidden = !showRoutes;
  noteRoutes.textContent = t("quotaRoutes", { n: routesQuota.essentials, two: routesQuota.enterprise });
  const streetQuota = getStreetQuota();
  const tzQuota = getTzQuota();
  const geoQuota = getGeoQuota();
  const noteStreet = document.querySelector("#quota-sv-text");
  const noteTz = document.querySelector("#quota-tz-text");
  const noteGeo = document.querySelector("#quota-geo-text");
  noteStreet.hidden = streetQuota.count <= 0 && state.route.mode !== "street";
  noteStreet.textContent = t("quotaStreet", { n: streetQuota.count });
  noteTz.hidden = tzQuota.count <= 0;
  noteTz.textContent = t("quotaTz", { n: tzQuota.count });
  noteGeo.hidden = geoQuota.count <= 0;
  noteGeo.textContent = t("quotaGeo", { n: geoQuota.count });
  note.hidden = note3d.hidden && note2d.hidden && notePlaces.hidden && noteRoutes.hidden && noteStreet.hidden && noteTz.hidden && noteGeo.hidden;
  const warn3d = document.querySelector("#quota-warn-text");
  const warn2d = document.querySelector("#quota-2d-warn-text");
  warn3d.hidden = !(active && usage.warning);
  warn3d.textContent = t("quotaWarn", { n: usage.count, cap: usage.cap });
  warn2d.hidden = !(show2d && twoD.warning);
  warn2d.textContent = t("quota2dWarn", { n: twoD.count, cap: twoD.cap });
  const warnPlaces = document.querySelector("#quota-places-warn-text");
  const placeWarnings = [];
  if (places.autocompleteWarn) placeWarnings.push(t("quotaPlacesAuto", { n: places.autocomplete, cap: places.autocompleteCap }));
  if (places.detailsWarn) placeWarnings.push(t("quotaPlacesDetails", { n: places.details, cap: places.detailsCap }));
  if (places.photosWarn) placeWarnings.push(t("quotaPlacesPhotos", { n: places.photos, cap: places.photosCap }));
  warnPlaces.hidden = placeWarnings.length === 0;
  warnPlaces.textContent = placeWarnings.join(" ");
  const warnRoutes = document.querySelector("#quota-routes-warn-text");
  const routeWarnings = [];
  if (routesQuota.essentialsWarn) routeWarnings.push(t("quotaRoutesWarn", { n: routesQuota.essentials, cap: routesQuota.essentialsCap }));
  if (routesQuota.enterpriseWarn) routeWarnings.push(t("quotaRoutesTwoWarn", { n: routesQuota.enterprise, cap: routesQuota.enterpriseCap }));
  warnRoutes.hidden = routeWarnings.length === 0;
  warnRoutes.textContent = routeWarnings.join(" ");
  const warnStreet = document.querySelector("#quota-sv-warn-text");
  const warnTz = document.querySelector("#quota-tz-warn-text");
  const warnGeo = document.querySelector("#quota-geo-warn-text");
  warnStreet.hidden = !streetQuota.warning;
  warnStreet.textContent = t("quotaStreetWarn", { n: streetQuota.count, cap: streetQuota.cap });
  warnTz.hidden = !tzQuota.warning;
  warnTz.textContent = t("quotaTzWarn", { n: tzQuota.count, cap: tzQuota.cap });
  warnGeo.hidden = !geoQuota.warning;
  warnGeo.textContent = t("quotaGeoWarn", { n: geoQuota.count, cap: geoQuota.cap });
  warn.hidden = warn3d.hidden && warn2d.hidden && warnPlaces.hidden && warnRoutes.hidden && warnStreet.hidden && warnTz.hidden && warnGeo.hidden;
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

function searchOnMap(query) {
  state.resultsOpen = false;
  paintResults();
  const panel = document.querySelector("#gpanel");
  panel?.classList.remove("is-collapsed");
  document.querySelector(".map-stage")?.classList.remove("is-gpanel-collapsed");
  const input = document.querySelector("#place-input");
  if (!input) return;
  input.value = query;
  input.dispatchEvent(new Event("input", { bubbles: true }));
  input.focus();
}

function paintResults() {
  const list = document.querySelector("#results");
  const search = document.querySelector("#search");
  const results = state.resultsOpen ? currentResults() : [];
  search.setAttribute("aria-expanded", results.length ? "true" : "false");
  const query = state.query.trim();
  list.hidden = !query || !state.resultsOpen;
  if (!query || !state.resultsOpen) {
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
  if (!results.length) {
    const empty = document.createElement("li");
    empty.className = "place-message";
    empty.textContent = t("noResults");
    list.append(empty);
  }
  const place = document.createElement("li");
  const placeButton = document.createElement("button");
  placeButton.type = "button";
  placeButton.textContent = t("searchOnMap", { query });
  placeButton.addEventListener("click", () => searchOnMap(query));
  place.append(placeButton);
  list.append(place);
  if (state.activeResult >= 0) search.setAttribute("aria-activedescendant", `opt-${state.activeResult}`);
  else search.removeAttribute("aria-activedescendant");
  list.querySelectorAll("button[data-index]").forEach((button) => {
    button.addEventListener("click", () => chooseResult(Number(button.dataset.index)));
  });
}

function escape(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]);
}

function render({ panel = true, street = panel } = {}) {
  paintChrome();
  paintResults();
  const country = store.byId.get(state.route.countryId);
  if (!country) {
    if (panel) {
      renderWelcome(document.querySelector("#dossier"), {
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
      });
    }
    if (street) {
      const point = focusPoint();
      renderStreet(document.querySelector("#street"), streetModel(point, null));
    }
    bindClocks(document.querySelector("#dossier"));
    return;
  }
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
    renderStreet(document.querySelector("#street"), streetModel(point, country));
  }
  bindClocks(document.querySelector("#dossier"));
}

function streetModel(point, country) {
  return {
    mode: state.route.mode,
    loading: state.loadingPhotos,
    photos: state.photos,
    index: state.photoIndex,
    lat: point?.lat ?? country?.lat ?? 0,
    lng: point?.lng ?? country?.lng ?? 0,
    viewer: state.streetViewer,
    key: state.streetKey,
    streetMessage: state.streetMessage,
    onPrev: () => stepPhoto(-1),
    onNext: () => stepPhoto(1),
    onPhotoError: dropPhoto,
  };
}

function stepPhoto(direction) {
  const total = state.photos?.length || 0;
  if (!total) return;
  state.photoIndex = (state.photoIndex + direction + total) % total;
  render({ panel: false, street: true });
}

function dropPhoto() {
  if (!state.photos?.length) return;
  state.photos.splice(state.photoIndex, 1);
  state.photoIndex = Math.min(state.photoIndex, Math.max(0, state.photos.length - 1));
  render({ panel: false, street: true });
}

async function boot() {
  initLocale();
  shell();
  paintChrome();
  try {
    await loadData();
    await loadLearnData();
    const jumpToPlace = (country, coords) => {
        const lat = Number.isFinite(coords?.lat) ? coords.lat : country.lat;
        const lng = Number.isFinite(coords?.lng) ? coords.lng : country.lng;
        commit({ view: "country", countryId: country.id, cityId: null, pin: { lat, lng }, mode: "triple" });
        const started = Date.now();
        const land = () => {
          const camera = readMapCamera();
          if (camera?.width > 40 && camera.zoom < 15.5) {
            easeMapCamera({ lat, lng, zoom: 16, bearing: 0 }, { animate: false });
          }
          if (Date.now() - started < 6000) window.setTimeout(land, 350);
        };
        window.setTimeout(land, 600);
    };
    mountLearn({
      onExplore: (country, coords) => jumpToPlace(country, coords),
    });
    void mountSports({
      onExplore: (stadium) => jumpToPlace({ id: stadium.country, lat: stadium.lat, lng: stadium.lng }, stadium),
    });
  } catch (error) {
    console.error(error);
    state.bootError = true;
    state.booting = false;
    paintChrome();
    return;
  }
  state.booting = false;
  onLocale(() => {
    state.story = null;
    state.cityStory = null;
    state.photos = null;
    state.photoKey = "";
    state.streetViewer = "";
    state.streetKey = "";
    closeStreetView(document.querySelector("#street"));
    if (state.route.view === "country") {
      loadCountry();
      loadPlace();
    }
    if (state.route.mode === "street") loadPhotos();
    const dialog = document.querySelector("#about");
    if (dialog.open) renderAbout(dialog);
    refreshOsmLabelLanguage();
    void refreshBasemapLanguage();
    render();
    refreshLearn();
    refreshSports();
    refreshCityGuide();
    resizeCountryMap();
    resizePhotoreal();
  });
  bindLayout();
  bindTripleLayout();
  applyRoute();
}

boot();
