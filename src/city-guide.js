import { asset, escapeHtml, safeHttps } from "./format.js";
import { bindPanelSplit } from "./panel-split.js";
import { getLocale, t as i18nT } from "./i18n.js";

import {
  closeCityGuidePopup,
  createCityGuideMap,
  destroyCityGuideMap,
  fitCityGuidePins,
  flyCityGuidePin,
  paintCityGuidePins,
  resizeCityGuideMap,
  setCityGuidePick,
  setCityGuidePopupClose,
  showCityGuidePopup,
} from "./city-guide-map.js";

const cache = Object.create(null);
let exploreHandler = null;
let unbindPanelSplit = null;

const state = {
  guideId: "sydney",
  selectedPinId: "",
  mounted: false,
};

export function setCityGuideExplore(handler) {
  exploreHandler = handler;
}

function zh() {
  return getLocale() === "zh-TW";
}

function t(en, zht) {
  return zh() ? zht : en;
}

async function loadGuide(id) {
  if (cache[id]) return cache[id];
  const response = await fetch(asset(`data/cities/${id}.json`));
  if (!response.ok) throw new Error("guide");
  const data = await response.json();
  cache[id] = data;
  return data;
}

function renderSegments(segments, localeKey) {
  const parts = segments?.[localeKey] || segments?.en || [];
  return parts
    .map((part) => {
      if (part.t === "link") {
        const href = safeHttps(part.url);
        if (!href) return escapeHtml(part.v);
        const label = escapeHtml(part.v);
        const title = part.checked ? `${part.v} (${part.checked})` : part.v;
        const date = part.checked
          ? `<time class="city-guide-link-date" datetime="${escapeHtml(part.checked)}">${escapeHtml(part.checked)}</time>`
          : "";
        return `<sup class="city-guide-cite"><a class="city-guide-inline-link" href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer" title="${escapeHtml(title)}">${label}</a>${date}</sup>`;
      }
      return escapeHtml(part.v || "");
    })
    .join("");
}

function renderSources(sources) {
  if (!sources?.length) return "";
  const items = sources
    .map((src) => {
      const href = safeHttps(src.url);
      if (!href) return "";
      const title = zh() ? src.titleZh || src.titleEn : src.titleEn || src.titleZh;
      return `<li><a href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(title)}</a> <time datetime="${escapeHtml(src.checked)}">${escapeHtml(src.checked)}</time></li>`;
    })
    .filter(Boolean);
  return `
    <footer class="city-guide-sources">
      <h4>${escapeHtml(t("Sources checked", "參考來源（查核日）"))}</h4>
      <ul>${items.join("")}</ul>
    </footer>`;
}

function renderMapLink(pinId) {
  if (!pinId) return "";
  return `<p class="city-guide-map-link"><button type="button" class="text-link" data-show-pin="${escapeHtml(pinId)}">${escapeHtml(t("View on map", "在地圖上看"))}</button></p>`;
}

function renderImage(block) {
  const src = asset(block.src);
  const cap = zh() ? block.captionZh : block.captionEn;
  const sourceHref = safeHttps(block.sourceUrl);
  const sourceTitle = zh() ? block.sourceTitleZh || block.sourceTitleEn : block.sourceTitleEn;
  const pinAttr = block.pinId ? ` id="guide-pin-${escapeHtml(block.pinId)}" data-guide-pin="${escapeHtml(block.pinId)}"` : "";
  return `
    <figure class="city-guide-figure"${pinAttr}>
      <button type="button" class="city-guide-img-btn" data-zoom="${escapeHtml(src)}">
        <img src="${escapeHtml(src)}" alt="${escapeHtml(cap || "")}" loading="lazy" />
      </button>
      <figcaption>
        <p>${escapeHtml(cap || "")}</p>
        ${sourceHref ? `<p class="city-guide-img-credit"><a href="${escapeHtml(sourceHref)}" target="_blank" rel="noopener noreferrer">${escapeHtml(sourceTitle || sourceHref)}</a> · ${escapeHtml(block.captured || "")}</p>` : ""}
        ${renderMapLink(block.pinId)}
      </figcaption>
    </figure>`;
}

function renderCardPhotos(photos) {
  if (!photos?.length) return "";
  const figs = photos
    .map((ph) => {
      const src = asset(ph.src);
      const cap = zh() ? ph.captionZh || ph.captionEn : ph.captionEn || ph.captionZh;
      const href = safeHttps(ph.sourceUrl);
      const sourceTitle = zh() ? ph.sourceTitleZh || ph.sourceTitleEn : ph.sourceTitleEn || ph.sourceTitleZh;
      return `
        <figure class="city-guide-card-photo">
          <button type="button" class="city-guide-img-btn" data-zoom="${escapeHtml(src)}">
            <img src="${escapeHtml(src)}" alt="${escapeHtml(cap || "")}" loading="lazy" />
          </button>
          <figcaption>
            <p>${escapeHtml(cap || "")}</p>
            ${href ? `<p class="city-guide-img-credit"><a href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(sourceTitle || href)}</a></p>` : ""}
          </figcaption>
        </figure>`;
    })
    .join("");
  return `<div class="city-guide-card-photos${photos.length > 1 ? " is-pair" : ""}">${figs}</div>`;
}

function renderSection(section, guide) {
  const title = zh() ? section.titleZh : section.titleEn;
  const rendered = [];
  let cardRun = [];
  const flushCards = () => {
    if (!cardRun.length) return;
    rendered.push(`<div class="city-guide-card-grid">${cardRun.join("")}</div>`);
    cardRun = [];
  };
  for (const block of section.blocks || []) {
    if (block.type === "card") {
      const cardTitle = zh() ? block.titleZh || block.titleEn : block.titleEn || block.titleZh;
      const pinAttr = block.pinId
        ? ` id="guide-pin-${escapeHtml(block.pinId)}" data-guide-pin="${escapeHtml(block.pinId)}"`
        : "";
      cardRun.push(`
    <article class="city-guide-card"${pinAttr}>
      ${renderCardPhotos(block.photos)}
      <h4 class="city-guide-card-title">${escapeHtml(cardTitle || "")}</h4>
      <p class="city-guide-card-body">${renderSegments(block.segments, zh() ? "zh" : "en")}</p>
      ${renderMapLink(block.pinId)}
    </article>`);
      continue;
    }
    flushCards();
    if (block.type === "p") {
      rendered.push(`<p class="city-guide-p">${renderSegments(block.segments, zh() ? "zh" : "en")}</p>`);
    } else if (block.type === "image") {
      rendered.push(renderImage(block));
    }
  }
  flushCards();
  const blocks = rendered.join("");
  return `
    <section class="city-guide-section" id="guide-${escapeHtml(section.id)}">
      <h3>${escapeHtml(title)}</h3>
      ${blocks}
      ${renderSources(section.sources)}
    </section>`;
}

function renderPinCard(pin, guide) {
  if (!pin) {
    return `<p class="muted city-guide-pin-hint">${escapeHtml(t("Tap a map pin for a sight or food stop.", "點選地圖標記查看景點或美食站點。"))}</p>`;
  }
  const name = zh() ? pin.nameZh : pin.nameEn;
  const summary = zh() ? pin.summaryZh : pin.summaryEn;
  const transit = zh() ? pin.transitZh : pin.transitEn;
  const thumb = pin.imageSrc ? asset(pin.imageSrc) : "";
  const official = safeHttps(pin.officialUrl);
  return `
    <article class="city-guide-pin-card">
      <button type="button" class="city-guide-pin-close" data-pin-close aria-label="${escapeHtml(t("Close", "關閉"))}">✕</button>
      ${thumb ? `<img class="city-guide-pin-thumb" src="${escapeHtml(thumb)}" alt="" loading="lazy" />` : ""}
      <h4>${escapeHtml(name)}</h4>
      <p class="city-guide-pin-summary">${escapeHtml(summary || "")}</p>
      <p class="city-guide-pin-transit"><strong>${escapeHtml(t("Getting there", "交通方式"))}</strong> ${escapeHtml(transit || "")}</p>
      ${official ? `<p class="city-guide-pin-official"><a href="${escapeHtml(official)}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("Official website", "官方網站"))}</a></p>` : ""}
      <p><button type="button" class="text-link" data-pin-detail>${escapeHtml(t("See full guide entry", "看詳細介紹"))}</button></p>
      <button type="button" class="text-link" data-explore-pin>${escapeHtml(t("Open on globe", "在地圖上開啟"))}</button>
    </article>`;
}

function pinById(guide, id) {
  return (guide.pins || []).find((p) => p.id === id) || null;
}

function clearPinHighlight(root) {
  root.querySelectorAll(".is-map-highlight").forEach((node) => node.classList.remove("is-map-highlight"));
}

function highlightPinGuide(root, pinId) {
  clearPinHighlight(root);
  const target = root.querySelector(`#guide-pin-${pinId}`) || root.querySelector(`[data-guide-pin="${pinId}"]`);
  if (!target) return;
  target.classList.add("is-map-highlight");
  window.setTimeout(() => target.classList.remove("is-map-highlight"), 2400);
}

function scrollToPinGuide(root, pin) {
  if (!pin) return;
  const mobile = window.matchMedia("(max-width: 768px)").matches;
  const view = document.querySelector("#city-guide-view");
  const chips = root.querySelector(".city-guide-chips");
  const offset = (chips?.getBoundingClientRect().height || 0) + 6;
  const target = root.querySelector(`#guide-pin-${pin.id}`) || root.querySelector(`#guide-${pin.sectionId}`);
  if (!target) return;
  if (mobile && view) {
    const top = target.getBoundingClientRect().top - view.getBoundingClientRect().top + view.scrollTop - offset;
    view.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
  } else {
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  highlightPinGuide(root, pin.id);
}

function bindPinDetailElement(container, pin, guide, root) {
  if (!container || !pin) return;
  container.querySelectorAll("[data-pin-close]").forEach((button) => {
    button.addEventListener("click", () => {
      state.selectedPinId = "";
      closeCityGuidePopup();
      void render({ pinOnly: true });
    });
  });
  container.querySelector("[data-pin-detail]")?.addEventListener("click", () => scrollToPinGuide(root, pin));
  container.querySelector("[data-explore-pin]")?.addEventListener("click", () => {
    if (exploreHandler) exploreHandler({ lat: pin.lat, lng: pin.lng, countryId: guide.countryId });
  });
}

function openSelectedPin(root, guide) {
  const pin = pinById(guide, state.selectedPinId);
  paintCityGuidePins(guide.pins, state.selectedPinId, getLocale());
  if (!pin) {
    closeCityGuidePopup();
    syncPinChrome(root, null);
    const panel = root.querySelector("[data-pin-panel]");
    if (panel) panel.innerHTML = renderPinCard(null, guide);
    return;
  }
  flyCityGuidePin(pin);
  const mobile = window.matchMedia("(max-width: 768px)").matches;
  if (mobile) {
    closeCityGuidePopup();
    const panel = root.querySelector("[data-pin-panel]");
    if (panel) {
      panel.innerHTML = renderPinCard(pin, guide);
      bindPinDetailElement(panel, pin, guide, root);
    }
    syncPinChrome(root, pin);
    return;
  }
  syncPinChrome(root, null);
  const wrap = document.createElement("div");
  wrap.innerHTML = renderPinCard(pin, guide);
  const card = wrap.firstElementChild;
  bindPinDetailElement(card, pin, guide, root);
  if (card) showCityGuidePopup(card, [pin.lng, pin.lat]);
}

function scrollGuideSection(root, sectionId) {
  const target = root.querySelector(`#guide-${sectionId}`);
  if (!target) return;
  const mobile = window.matchMedia("(max-width: 768px)").matches;
  if (mobile) {
    const view = document.querySelector("#city-guide-view");
    const chips = root.querySelector(".city-guide-chips");
    const offset = (chips?.getBoundingClientRect().height || 0) + 6;
    if (view) {
      const top = target.getBoundingClientRect().top - view.getBoundingClientRect().top + view.scrollTop - offset;
      view.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
      return;
    }
  }
  target.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderVideo(guide) {
  const v = guide.video;
  if (!v || !v.src) return "";
  const title = zh() ? v.titleZh || v.titleEn : v.titleEn || v.titleZh;
  const credits = zh() ? v.creditsZh || v.creditsEn : v.creditsEn || v.creditsZh;
  const poster = v.poster ? ` poster="${escapeHtml(asset(v.poster))}"` : "";
  return `
    <figure class="city-guide-video" id="guide-video">
      <figcaption class="city-guide-video-title">${escapeHtml(title || "")}</figcaption>
      <video controls playsinline preload="none"${poster} aria-label="${escapeHtml(title || "")}">
        <source src="${escapeHtml(asset(v.src))}" type="video/mp4" />
      </video>
      ${credits ? `<p class="city-guide-video-credits">${escapeHtml(credits)}</p>` : ""}
    </figure>`;
}

function renderGuide(guide) {
  const name = zh() ? guide.nameZh : guide.name;
  const sections = (guide.sections || []).map((s) => renderSection(s, guide)).join("");
  const chips = (guide.sections || [])
    .map((s) => {
      const label = zh() ? s.titleZh : s.titleEn;
      return `<button type="button" data-scroll="${escapeHtml(s.id)}">${escapeHtml(label)}</button>`;
    })
    .join("");
  const pin = (guide.pins || []).find((p) => p.id === state.selectedPinId);
  const pinOpen = Boolean(pin);
  return `
    <div class="city-guide-layout">
      <aside class="city-guide-panel">
        <header class="city-guide-head">
          <p class="city-guide-kicker${zh() ? " is-locale-zh" : ""}">${escapeHtml(t("City guide", "城市導覽"))}</p>
          <h2>${escapeHtml(name)}</h2>
        </header>
        <nav class="city-guide-chips" aria-label="${escapeHtml(t("Sections", "章節"))}">${chips}</nav>
        <div class="city-guide-scroll">${renderVideo(guide)}${sections}</div>
        <img class="city-guide-zoom" hidden data-zoom-overlay alt="" />
      </aside>
      <div class="panel-split" data-panel-split-handle role="separator" aria-orientation="vertical" tabindex="0"></div>
      <div class="city-guide-map-col${pinOpen ? " is-pin-open" : ""}">
        <button type="button" class="city-guide-pin-backdrop" data-pin-close${pinOpen ? "" : " hidden"} aria-label="${escapeHtml(t("Close", "關閉"))}"></button>
        <div class="city-guide-pin-panel" data-pin-panel>${renderPinCard(pin, guide)}</div>
        <div class="city-guide-map-legend" aria-label="${escapeHtml(t("Map legend", "地圖圖例"))}">
          <span><i class="city-guide-legend-dot sight" aria-hidden="true"></i>${escapeHtml(t("Sights", "景點"))}</span>
          <span><i class="city-guide-legend-dot food" aria-hidden="true"></i>${escapeHtml(t("Food", "美食"))}</span>
          <span><i class="city-guide-legend-dot hub" aria-hidden="true"></i>${escapeHtml(t("Transport hubs", "交通樞紐"))}</span>
        </div>
        <div id="city-guide-map" class="city-guide-map"></div>
      </div>
    </div>`;
}

function syncPinChrome(root, pin) {
  const col = root.querySelector(".city-guide-map-col");
  const backdrop = root.querySelector(".city-guide-pin-backdrop");
  if (col) col.classList.toggle("is-pin-open", Boolean(pin));
  if (backdrop) backdrop.hidden = !pin;
}

function bindUi(root, guide) {
  root.querySelectorAll("[data-scroll]").forEach((button) => {
    button.addEventListener("click", () => {
      scrollGuideSection(root, button.dataset.scroll);
    });
  });
  root.querySelectorAll("[data-zoom]").forEach((button) => {
    button.addEventListener("click", () => {
      const overlay = root.querySelector("[data-zoom-overlay]");
      if (!overlay) return;
      overlay.src = button.dataset.zoom;
      overlay.hidden = false;
    });
  });
  root.querySelector("[data-zoom-overlay]")?.addEventListener("click", (e) => {
    if (e.target?.hasAttribute?.("data-zoom-overlay")) {
      e.target.hidden = true;
      e.target.removeAttribute("src");
    }
  });
  root.querySelectorAll("[data-show-pin]").forEach((button) => {
    button.addEventListener("click", () => {
      state.selectedPinId = button.dataset.showPin || "";
      openSelectedPin(root, guide);
    });
  });
  const pin = pinById(guide, state.selectedPinId);
  if (pin) bindPinDetailElement(root.querySelector("[data-pin-panel]"), pin, guide, root);
  unbindPanelSplit?.();
  unbindPanelSplit = bindPanelSplit({
    shell: root.querySelector(".city-guide-layout"),
    handle: root.querySelector("[data-panel-split-handle]"),
    storageKey: "wge-city-guide-split-ratio",
    defaultRatio: 0.52,
    onResize: () => resizeCityGuideMap(),
    label: i18nT("resizePanel"),
  });
  root.querySelector(".city-guide-pin-backdrop")?.addEventListener("click", () => {
    state.selectedPinId = "";
    void render({ pinOnly: true });
  });
}

async function render(options = {}) {
  const root = document.querySelector("#city-guide-view");
  if (!root || root.hidden) return;
  try {
    const guide = await loadGuide(state.guideId);
    const layout = root.querySelector(".city-guide-layout");
    if (layout && options.pinOnly) {
      openSelectedPin(root, guide);
      requestAnimationFrame(() => resizeCityGuideMap());
      return;
    }
    if (layout) destroyCityGuideMap();
    root.innerHTML = renderGuide(guide);
    bindUi(root, guide);
    createCityGuideMap(document.querySelector("#city-guide-map"), Number.isFinite(guide.lng) && Number.isFinite(guide.lat) ? [guide.lng, guide.lat] : null);
    paintCityGuidePins(guide.pins, state.selectedPinId, getLocale());
    if (!state.selectedPinId) fitCityGuidePins(guide.pins);
    else openSelectedPin(root, guide);
    requestAnimationFrame(() => resizeCityGuideMap());
  } catch {
    root.innerHTML = `<p class="muted">${escapeHtml(t("Could not load this city guide.", "無法載入這份城市指南。"))}</p>`;
  }
}

export async function mountCityGuide(options = {}) {
  const root = document.querySelector("#city-guide-view");
  if (!root) return;
  setCityGuidePick((id) => {
    state.selectedPinId = id;
    void render({ pinOnly: true });
  });
  setCityGuidePopupClose(() => {
    state.selectedPinId = "";
    const root = document.querySelector("#city-guide-view");
    if (!root) return;
    void loadGuide(state.guideId).then((guide) => {
      paintCityGuidePins(guide.pins, "", getLocale());
    });
  });
  if (options.guideId) state.guideId = options.guideId;
  if (options.pinId !== undefined) state.selectedPinId = options.pinId || "";
  state.mounted = true;
  root.innerHTML = `<p class="muted">${escapeHtml(t("Loading…", "載入中…"))}</p>`;
  try {
    const guide = await loadGuide(state.guideId);
    root.innerHTML = renderGuide(guide);
    bindUi(root, guide);
    destroyCityGuideMap();
    createCityGuideMap(document.querySelector("#city-guide-map"), Number.isFinite(guide.lng) && Number.isFinite(guide.lat) ? [guide.lng, guide.lat] : null);
    paintCityGuidePins(guide.pins, state.selectedPinId, getLocale());
    if (!state.selectedPinId) fitCityGuidePins(guide.pins);
    else openSelectedPin(root, guide);
    requestAnimationFrame(() => resizeCityGuideMap());
  } catch {
    root.innerHTML = `<p class="muted">${escapeHtml(t("Could not load this city guide.", "無法載入這份城市指南。"))}</p>`;
  }
}

export function showCityGuide(guideId, pinId) {
  const root = document.querySelector("#city-guide-view");
  if (root) root.hidden = false;
  if (guideId) state.guideId = guideId;
  if (pinId !== undefined) state.selectedPinId = pinId || "";
  void mountCityGuide({ guideId: state.guideId, pinId: state.selectedPinId });
}

export function hideCityGuide() {
  const root = document.querySelector("#city-guide-view");
  if (root) {
    root.hidden = true;
    root.innerHTML = "";
  }
  destroyCityGuideMap();
  state.mounted = false;
}

export function refreshCityGuide() {
  if (!document.querySelector("#city-guide-view") || document.querySelector("#city-guide-view").hidden) return;
  void render();
  resizeCityGuideMap();
}

export const CITY_GUIDES = [
  {
    id: "sydney",
    countryId: "AU",
    cityName: "Sydney",
    nameEn: "Sydney",
    nameZh: "雪梨",
    openEn: "Sydney city guide →",
    openZh: "雪梨城市指南 →",
    bannerEn: "Taiwanese traveller guide to Sydney (flights, airport, sights, Opal, food).",
    bannerZh: "台灣旅客雪梨攻略（航班、機場、景點、Opal、必吃美食）。",
  },
  {
    id: "melbourne",
    countryId: "AU",
    cityName: "Melbourne",
    nameEn: "Melbourne",
    nameZh: "墨爾本",
    openEn: "Melbourne city guide →",
    openZh: "墨爾本城市指南 →",
    bannerEn: "Taiwanese traveller guide to Melbourne (flights, SkyBus, AO 2027, myki, food).",
    bannerZh: "台灣旅客墨爾本攻略（航班、SkyBus、2027 澳網、myki、必吃美食）。",
  },
  {
    id: "adelaide",
    countryId: "AU",
    cityName: "Adelaide",
    nameEn: "Adelaide",
    nameZh: "阿德萊德",
    openEn: "Adelaide city guide →",
    openZh: "阿德萊德城市指南 →",
    bannerEn: "Taiwanese traveller guide to Adelaide (flights, airport, sights, Adelaide Metro, food).",
    bannerZh: "台灣旅客阿德萊德攻略（轉機航班、機場、景點、大眾運輸、必吃美食）。",
  },
];

export const CITY_GUIDE_IDS = new Set(CITY_GUIDES.map((g) => g.id));

export function getCityGuideMeta(id) {
  return CITY_GUIDES.find((g) => g.id === id) || null;
}

export function cityGuideForCityName(name) {
  return CITY_GUIDES.find((g) => g.cityName === name) || null;
}

export function cityGuidesForCountry(countryId) {
  return CITY_GUIDES.filter((g) => g.countryId === countryId);
}

export function isCityGuideId(id) {
  return CITY_GUIDE_IDS.has(id);
}