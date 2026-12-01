import { getLocale, onLocale, t } from "./i18n.js";
import { bindClocks } from "./timezone.js";
import { clearPlaceMarker, focusPlace, readMapBounds } from "./mapview.js";
import QRCode from "qrcode";
import {
  autocompletePlaces,
  fetchPlaceDetails,
  fetchPlaceExtra,
  placePhotoUrl,
  recordAbandonedAutocomplete,
  recordPlacePhoto,
  recordPlacesSession,
} from "./places.js";

const SAVED_KEY = "wge-saved-places";

let token = "";
let requests = 0;
let settled = true;
let timer = 0;
let flight = null;
let activeQuery = "";

function newSession() {
  abandon();
  token = crypto.randomUUID();
  requests = 0;
  settled = false;
}

function abandon() {
  if (token && requests > 0 && !settled) recordAbandonedAutocomplete(requests);
  token = "";
  requests = 0;
  settled = true;
}

let currentPlace = null;
let directionsHandler = null;

export function bindPlaceSearch(root, { onDirections } = {}) {
  directionsHandler = onDirections;
  const input = root.querySelector("#place-input");
  const list = root.querySelector("#place-suggest");
  const card = root.querySelector("#place-card");
  document.body.append(list);
  let items = [];
  let cursor = -1;

  const anchorList = () => {
    const box = input.closest(".gsearch")?.getBoundingClientRect();
    if (!box || list.hidden) return;
    const width = Math.max(160, Math.min(box.width, window.innerWidth - 16));
    const left = Math.max(8, Math.min(box.left, window.innerWidth - width - 8));
    list.style.left = `${left}px`;
    list.style.top = `${Math.round(box.bottom + 6)}px`;
    list.style.width = `${width}px`;
    list.style.maxHeight = `${Math.max(140, Math.min(320, window.innerHeight - box.bottom - 12))}px`;
  };

  const closeList = () => {
    list.hidden = true;
    list.innerHTML = "";
    items = [];
    cursor = -1;
    input.setAttribute("aria-expanded", "false");
  };

  const renderList = (next, message) => {
    items = next;
    cursor = next.length ? 0 : -1;
    if (!next.length && !message) {
      closeList();
      return;
    }
    list.hidden = false;
    input.setAttribute("aria-expanded", "true");
    anchorList();
    if (message) {
      list.innerHTML = `<li class="place-message">${escapeHtml(message)}</li>`;
      return;
    }
    list.innerHTML = next
      .map(
        (item, index) => `<li role="option" id="place-opt-${index}" aria-selected="${index === cursor ? "true" : "false"}">
          <button type="button" data-index="${index}">
            <strong></strong>
            <small></small>
          </button>
        </li>`,
      )
      .join("");
    list.querySelectorAll("button").forEach((button) => {
      const item = next[Number(button.dataset.index)];
      button.querySelector("strong").textContent = item.name;
      button.querySelector("small").textContent = item.detail;
      button.addEventListener("click", () => choose(item));
    });
  };

  const search = () => {
    const query = input.value.trim();
    activeQuery = query;
    if (!query) {
      closeList();
      abandon();
      return;
    }
    if (!token) newSession();
    flight?.abort();
    const controller = new AbortController();
    flight = controller;
    const session = token;
    void autocompletePlaces(query, session, {
      language: getLocale(),
      bounds: readMapBounds(),
      signal: controller.signal,
    })
      .then((suggestions) => {
        if (session !== token || query !== activeQuery) return;
        requests += 1;
        renderList(suggestions, suggestions.length ? "" : t("placeNone"));
      })
      .catch((error) => {
        if (error?.name === "AbortError" || session !== token) return;
        renderList([], errorMessage(error));
      });
  };

  const choose = (item) => {
    if (!item || !token) return;
    const session = token;
    const made = requests;
    closeList();
    input.value = item.name;
    card.hidden = false;
    card.innerHTML = `<p class="place-loading">${escapeHtml(t("placeLoading"))}</p>`;
    void fetchPlaceDetails(item.placeId, session, getLocale())
      .then((place) => {
        settled = true;
        recordPlacesSession();
        token = "";
        requests = 0;
        renderCard(card, place);
        if (place.lat != null && place.lng != null) focusPlace(place.lng, place.lat, place.name);
      })
      .catch((error) => {
        recordAbandonedAutocomplete(made);
        token = "";
        requests = 0;
        settled = true;
        card.innerHTML = `<p class="place-message">${escapeHtml(errorMessage(error))}</p>`;
      });
  };
  window.addEventListener("pagehide", abandon);

  input.addEventListener("input", () => {
    clearTimeout(timer);
    timer = window.setTimeout(search, 280);
  });
  input.addEventListener("keydown", (event) => {
    if (event.isComposing) return;
    if (event.key === "ArrowDown" && items.length) {
      event.preventDefault();
      cursor = Math.min(items.length - 1, cursor + 1);
      paintCursor();
    } else if (event.key === "ArrowUp" && items.length) {
      event.preventDefault();
      cursor = Math.max(0, cursor - 1);
      paintCursor();
    } else if (event.key === "Enter") {
      event.preventDefault();
      if (items[cursor]) choose(items[cursor]);
    } else if (event.key === "Escape") {
      closeList();
    }
  });
  input.addEventListener("blur", () => {
    window.setTimeout(() => {
      if (!list.contains(document.activeElement)) closeList();
    }, 150);
  });
  list.addEventListener("mousedown", (event) => event.preventDefault());
  window.addEventListener("resize", anchorList);
  root.addEventListener("scroll", anchorList, true);
  const searchBox = input.closest(".gsearch");
  if (searchBox) new ResizeObserver(anchorList).observe(searchBox);
  root.querySelector("#place-form").addEventListener("submit", (event) => event.preventDefault());
  root.querySelector("#place-clear")?.addEventListener("click", () => clearSearch());
  root.querySelector("#gpanel-tab")?.addEventListener("click", () => {
    const panel = root.querySelector("#gpanel");
    const collapsed = !panel.classList.contains("is-collapsed");
    panel.classList.toggle("is-collapsed", collapsed);
    root.querySelector(".map-stage")?.classList.toggle("is-gpanel-collapsed", collapsed);
    const icon = root.querySelector("#gpanel-tab .material-symbols-outlined");
    if (icon) icon.textContent = collapsed ? "chevron_right" : "chevron_left";
    root.querySelector("#gpanel-tab")?.setAttribute("aria-expanded", collapsed ? "false" : "true");
    try {
      localStorage.setItem("wge-gpanel", JSON.stringify({ collapsed }));
    } catch {
      /* ignore */
    }
  });
  restorePanel(root);
  input.addEventListener("input", () => {
    root.querySelector("#place-clear").hidden = !input.value;
  });
  card.addEventListener("click", (event) => {
    const tab = event.target.closest("[data-tab]");
    if (tab && currentPlace) openTab(card, currentPlace, tab.dataset.tab);
    if (event.target.closest("[data-open-reviews]") && currentPlace) openTab(card, currentPlace, "reviews");
    if (event.target.closest("[data-hours-toggle]")) {
      const list = card.querySelector(".place-week");
      const button = card.querySelector("[data-hours-toggle]");
      if (list) list.hidden = !list.hidden;
      button?.setAttribute("aria-expanded", list?.hidden ? "false" : "true");
    }
    if (event.target.closest("[data-place-save]") && currentPlace) {
      toggleSaved(currentPlace);
      renderCard(card, currentPlace);
    }
    if (event.target.closest("[data-place-nearby]")) {
      card.hidden = true;
      input.focus();
      input.select();
    }
    if (event.target.closest("[data-place-share]") && currentPlace) void copyLink(card, currentPlace);
    if (event.target.closest("[data-place-send]") && currentPlace) void showQr(card, currentPlace);
    if (event.target.closest("[data-send-close]")) card.querySelector(".send-sheet").hidden = true;
    if (event.target.closest("[data-place-directions]") && currentPlace) directionsHandler?.(currentPlace);
  });
  onLocale(() => {
    if (currentPlace && !card.hidden) renderCard(card, currentPlace);
  });

  function clearSearch() {
    input.value = "";
    root.querySelector("#place-clear").hidden = true;
    closeList();
    card.hidden = true;
    card.innerHTML = "";
    clearPlaceMarker();
    currentPlace = null;
    abandon();
  }

  function paintCursor() {
    list.querySelectorAll("[role='option']").forEach((option, index) => {
      option.setAttribute("aria-selected", index === cursor ? "true" : "false");
    });
    if (cursor >= 0) input.setAttribute("aria-activedescendant", `place-opt-${cursor}`);
  }
}

function renderCard(card, place) {
  currentPlace = place;
  const saved = isSaved(place.id);
  const open = place.openNow == null ? "" : place.openNow ? t("placeOpen") : t("placeClosed");
  const rating = Number.isFinite(place.rating) ? place.rating.toFixed(1) : "";
  const reviews = Number.isFinite(place.reviews) ? place.reviews.toLocaleString() : "";
  card.hidden = false;
  card.innerHTML = `
    <div class="place-hero" hidden></div>
    <div class="place-body">
      <h2></h2>
      <p class="place-rating" hidden></p>
      <p class="place-type"></p>
      <div class="place-actions">
        ${action("directions", "placeDirections", "data-place-directions", true)}
        ${action(saved ? "bookmark" : "bookmark_border", saved ? "placeSaved" : "placeSave", "data-place-save", false)}
        ${action("near_me", "placeNearby", "data-place-nearby", false)}
        ${action("phone_iphone", "placeSend", "data-place-send", false)}
        ${action("share", "placeShare", "data-place-share", false)}
      </div>
      <div class="place-tabs" role="tablist">
        <button type="button" role="tab" data-tab="overview" aria-selected="true">${escapeHtml(t("placeOverview"))}</button>
        <button type="button" role="tab" data-tab="reviews" aria-selected="false">${escapeHtml(t("placeReviews"))}</button>
        <button type="button" role="tab" data-tab="about" aria-selected="false">${escapeHtml(t("placeAbout"))}</button>
      </div>
      <div data-panel="overview">
        ${infoRow("place", "place-address")}
        ${infoRow("schedule", "place-hours-row")}
        ${infoRow("public", "place-website")}
        ${infoRow("call", "place-phone")}
        ${infoRow("add_box", "place-plus")}
        ${infoRow("schedule", "place-clock-row")}
      </div>
      <div data-panel="reviews" hidden></div>
      <div data-panel="about" hidden></div>
      <section class="place-photo-section">
        <h3>${escapeHtml(t("placePhotos"))}</h3>
        <div class="place-photos"></div>
        <p class="place-authors"></p>
      </section>
      <div class="send-sheet" hidden>
        <p>${escapeHtml(t("placeScan"))}</p>
        <canvas></canvas>
        <button type="button" data-send-close>${escapeHtml(t("close"))}</button>
      </div>
      <p class="place-toast" hidden></p>
    </div>`;
  card.querySelector("h2").textContent = place.name;
  const ratingNode = card.querySelector(".place-rating");
  if (rating) {
    ratingNode.hidden = false;
    ratingNode.innerHTML = `<span class="place-score"></span>${stars(place.rating)}<button type="button" data-open-reviews></button>`;
    ratingNode.querySelector(".place-score").textContent = rating;
    ratingNode.querySelector("[data-open-reviews]").textContent = reviews ? `(${reviews})` : "";
  }
  const typeNode = card.querySelector(".place-type");
  typeNode.textContent = place.type;
  typeNode.hidden = !place.type;
  fillRow(card, ".place-address", place.address);
  const hoursRow = card.querySelector(".place-hours-row");
  const hoursText = [open, place.hours].filter(Boolean).join(" · ");
  if (hoursText) {
    hoursRow.innerHTML = `<button type="button" data-hours-toggle aria-expanded="false"><span></span><span class="material-symbols-outlined">expand_more</span></button><ul class="place-week" hidden></ul>`;
    hoursRow.querySelector("[data-hours-toggle] span").textContent = hoursText;
    hoursRow.querySelector("[data-hours-toggle]").classList.toggle("is-open", place.openNow === true);
    hoursRow.querySelector("[data-hours-toggle]").classList.toggle("is-closed", place.openNow === false);
    const week = hoursRow.querySelector(".place-week");
    (place.weekday || []).forEach((line) => {
      const item = document.createElement("li");
      item.textContent = line;
      week.append(item);
    });
    if (!place.weekday?.length) week.remove();
  } else hoursRow.closest(".place-row")?.remove();
  const siteRow = card.querySelector(".place-website");
  if (place.website) {
    const link = document.createElement("a");
    link.href = place.website;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = place.website.replace(/^https?:\/\//, "").replace(/\/$/, "");
    siteRow.append(link);
  } else siteRow.closest(".place-row")?.remove();
  const phoneRow = card.querySelector(".place-phone");
  if (place.phone) {
    const link = document.createElement("a");
    link.href = `tel:${place.phone.replace(/\s/g, "")}`;
    link.textContent = place.phone;
    phoneRow.append(link);
  } else phoneRow.closest(".place-row")?.remove();
  fillRow(card, ".place-plus", place.plusCode);
  const clockRow = card.querySelector(".place-clock-row");
  if (Number.isFinite(place.lat) && Number.isFinite(place.lng)) {
    clockRow.dataset.clock = "";
    clockRow.dataset.lat = String(place.lat);
    clockRow.dataset.lng = String(place.lng);
    clockRow.textContent = t("clockLoading");
    bindClocks(card);
  } else clockRow.closest(".place-row")?.remove();
  const hero = card.querySelector(".place-hero");
  const authors = [];
  if (place.photos[0]) {
    hero.hidden = false;
    hero.append(photoImage(place.photos[0], place.name, 900, 1400));
    place.photos[0].authors.forEach((author) => author.name && authors.push(author));
  }
  const strip = card.querySelector(".place-photos");
  place.photos.slice(1).forEach((photo) => {
    strip.append(photoImage(photo, place.name, 180, 240));
    photo.authors.forEach((author) => author.name && authors.push(author));
  });
  if (place.photos.length < 2) strip.closest(".place-photo-section").querySelector("h3").hidden = place.photos.length === 0;
  const authorNode = card.querySelector(".place-authors");
  const seen = new Set();
  authors.forEach((author) => {
    if (seen.has(author.name)) return;
    seen.add(author.name);
    const link = document.createElement("a");
    link.textContent = author.name;
    if (author.uri) {
      link.href = author.uri;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    authorNode.append(link);
  });
  if (place.reviewList) paintReviews(card, place);
  if (place.aboutInfo) paintAbout(card, place);
  document.querySelector("#place-clear").hidden = false;
}

function action(icon, label, attr, filled) {
  return `<button type="button" ${attr}>
    <span class="place-action-icon${filled ? " is-fill" : ""}"><span class="material-symbols-outlined">${icon}</span></span>
    <small>${escapeHtml(t(label))}</small>
  </button>`;
}

function infoRow(icon, slot) {
  return `<div class="place-row"><span class="material-symbols-outlined">${icon}</span><div class="${slot}"></div></div>`;
}

function fillRow(card, selector, text) {
  const node = card.querySelector(selector);
  if (!text) {
    node.closest(".place-row")?.remove();
    return;
  }
  node.textContent = text;
}

function stars(score) {
  const value = Math.max(0, Math.min(5, Number(score) || 0));
  return `<span class="stars" style="--score:${value.toFixed(2)}"><i>★★★★★</i></span>`;
}

function photoImage(photo, name, height, width) {
  const image = document.createElement("img");
  image.alt = name;
  image.referrerPolicy = "strict-origin-when-cross-origin";
  image.addEventListener("load", () => recordPlacePhoto(), { once: true });
  image.src = placePhotoUrl(photo.name, { height, width });
  return image;
}

function openTab(card, place, name) {
  card.querySelectorAll("[data-tab]").forEach((button) => {
    button.setAttribute("aria-selected", button.dataset.tab === name ? "true" : "false");
  });
  card.querySelectorAll("[data-panel]").forEach((panel) => {
    panel.hidden = panel.dataset.panel !== name;
  });
  if (name === "reviews" && !place.reviewList) void loadExtra(card, place, "reviews");
  if (name === "about" && !place.aboutInfo) void loadExtra(card, place, "about");
}

async function loadExtra(card, place, kind) {
  const panel = card.querySelector(`[data-panel="${kind}"]`);
  panel.textContent = t("placeLoading");
  try {
    const extra = await fetchPlaceExtra(place.id, kind, getLocale());
    if (currentPlace?.id !== place.id) return;
    if (kind === "reviews") place.reviewList = extra;
    else place.aboutInfo = extra;
    if (kind === "reviews") paintReviews(card, place);
    else paintAbout(card, place);
  } catch (error) {
    panel.textContent = errorMessage(error);
  }
}

function paintReviews(card, place) {
  const panel = card.querySelector('[data-panel="reviews"]');
  panel.replaceChildren();
  if (!place.reviewList.length) {
    panel.textContent = t("placeNoReviews");
    return;
  }
  place.reviewList.forEach((review) => {
    const article = document.createElement("article");
    article.className = "place-review";
    const head = document.createElement("p");
    if (review.authorUri) {
      const link = document.createElement("a");
      link.href = review.authorUri;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.textContent = review.author;
      head.append(link);
    } else head.textContent = review.author;
    const meta = document.createElement("p");
    meta.className = "place-review-meta";
    meta.innerHTML = stars(review.rating);
    const when = document.createElement("span");
    when.textContent = review.when;
    meta.append(when);
    const body = document.createElement("p");
    body.textContent = review.text;
    article.append(head, meta, body);
    panel.append(article);
  });
}

function paintAbout(card, place) {
  const panel = card.querySelector('[data-panel="about"]');
  panel.replaceChildren();
  const info = place.aboutInfo;
  if (!info.summary && !info.attributes.length) {
    panel.textContent = t("placeNoAbout");
    return;
  }
  if (info.summary) {
    const paragraph = document.createElement("p");
    paragraph.textContent = info.summary;
    panel.append(paragraph);
  }
  if (info.attributes.length) {
    const list = document.createElement("ul");
    list.className = "place-attrs";
    info.attributes.forEach((key) => {
      const item = document.createElement("li");
      item.textContent = t(key);
      list.append(item);
    });
    panel.append(list);
  }
}

async function copyLink(card, place) {
  const url = placeLink(place);
  try {
    await navigator.clipboard.writeText(url);
    toast(card, t("placeCopied"));
  } catch {
    toast(card, url);
  }
}

async function showQr(card, place) {
  const sheet = card.querySelector(".send-sheet");
  sheet.hidden = false;
  await QRCode.toCanvas(sheet.querySelector("canvas"), placeLink(place), { width: 180, margin: 1 });
}

function placeLink(place) {
  if (place.maps) return place.maps;
  return `https://www.google.com/maps/search/?api=1&query=${place.lat},${place.lng}&query_place_id=${encodeURIComponent(place.id)}`;
}

function toast(card, text) {
  const node = card.querySelector(".place-toast");
  node.hidden = false;
  node.textContent = text;
  window.setTimeout(() => {
    node.hidden = true;
  }, 2200);
}

function isSaved(id) {
  return readSaved().some((place) => place.id === id);
}

function toggleSaved(place) {
  const next = readSaved().filter((item) => item.id !== place.id);
  if (!isSaved(place.id)) {
    next.unshift({ id: place.id, name: place.name, address: place.address, lat: place.lat, lng: place.lng });
  }
  try {
    localStorage.setItem(SAVED_KEY, JSON.stringify(next.slice(0, 30)));
  } catch {
    /* ignore */
  }
}

function readSaved() {
  try {
    const parsed = JSON.parse(localStorage.getItem(SAVED_KEY) || "[]");
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function restorePanel(root) {
  let collapsed = false;
  try {
    collapsed = JSON.parse(localStorage.getItem("wge-gpanel") || "{}").collapsed === true;
  } catch {
    collapsed = false;
  }
  root.querySelector("#gpanel")?.classList.toggle("is-collapsed", collapsed);
  root.querySelector(".map-stage")?.classList.toggle("is-gpanel-collapsed", collapsed);
  const icon = root.querySelector("#gpanel-tab .material-symbols-outlined");
  if (icon) icon.textContent = collapsed ? "chevron_right" : "chevron_left";
}

function errorMessage(error) {
  const kind = String(error?.message || error || "");
  if (kind === "disabled") return t("placeDisabled");
  if (kind === "referrer") return t("placeReferrer");
  return t("placeFail");
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]);
}
