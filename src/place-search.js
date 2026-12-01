import { getLocale, t } from "./i18n.js";
import { bindClocks } from "./timezone.js";
import { clearPlaceMarker, focusPlace, readMapBounds } from "./mapview.js";
import {
  autocompletePlaces,
  fetchPlaceDetails,
  placePhotoUrl,
  recordAbandonedAutocomplete,
  recordPlacePhoto,
  recordPlacesSession,
} from "./places.js";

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
  let items = [];
  let cursor = -1;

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
  root.querySelector("#place-form").addEventListener("submit", (event) => event.preventDefault());
  card.addEventListener("click", (event) => {
    if (event.target.closest("[data-place-close]")) {
      card.hidden = true;
      card.innerHTML = "";
      clearPlaceMarker();
      input.value = "";
      currentPlace = null;
    }
    if (event.target.closest("[data-place-directions]") && currentPlace) directionsHandler?.(currentPlace);
  });

  function paintCursor() {
    list.querySelectorAll("[role='option']").forEach((option, index) => {
      option.setAttribute("aria-selected", index === cursor ? "true" : "false");
    });
    if (cursor >= 0) input.setAttribute("aria-activedescendant", `place-opt-${cursor}`);
  }
}

function renderCard(card, place) {
  currentPlace = place;
  const rating = Number.isFinite(place.rating) ? place.rating.toFixed(1) : "";
  const reviews = Number.isFinite(place.reviews) ? place.reviews.toLocaleString() : "";
  const open = place.openNow == null ? "" : place.openNow ? t("placeOpen") : t("placeClosed");
  const directions = `https://www.google.com/maps/dir/?api=1&destination=${place.lat ?? ""},${place.lng ?? ""}&destination_place_id=${encodeURIComponent(place.id)}`;
  card.hidden = false;
  card.innerHTML = `
    <button class="place-close" type="button" data-place-close aria-label="${escapeHtml(t("close"))}">×</button>
    <div class="place-photos" hidden></div>
    <h2></h2>
    <p class="place-rating"></p>
    <p class="place-type"></p>
    <p class="place-address"></p>
    <p class="place-clock" data-clock data-lat="${place.lat ?? ""}" data-lng="${place.lng ?? ""}" hidden></p>
    <p class="place-hours"></p>
    <p class="place-contact"></p>
    <div class="place-actions">
      <button class="btn primary" type="button" data-place-directions>${escapeHtml(t("placeDirections"))}</button>
      <a class="btn" target="_blank" rel="noopener noreferrer" href="${escapeHtml(directions)}">${escapeHtml(t("routeNav"))}</a>
      ${place.maps ? `<a class="btn" target="_blank" rel="noopener noreferrer" href="${escapeHtml(place.maps)}">${escapeHtml(t("placeOpenMaps"))}</a>` : ""}
    </div>
    <footer class="place-credit">
      <img alt="Google Maps" src="${escapeHtml(document.querySelector("#google-logo")?.src || "")}" />
      <span class="place-authors"></span>
    </footer>`;
  card.querySelector("h2").textContent = place.name;
  const ratingNode = card.querySelector(".place-rating");
  ratingNode.textContent = rating ? `${rating} · ${reviews}` : "";
  ratingNode.hidden = !rating;
  const typeNode = card.querySelector(".place-type");
  typeNode.textContent = place.type;
  typeNode.hidden = !place.type;
  card.querySelector(".place-address").textContent = place.address;
  const clock = card.querySelector(".place-clock");
  if (clock && Number.isFinite(place.lat) && Number.isFinite(place.lng)) {
    clock.hidden = false;
    clock.dataset.lat = String(place.lat);
    clock.dataset.lng = String(place.lng);
    bindClocks(card);
  }
  const hours = card.querySelector(".place-hours");
  hours.textContent = [open, place.hours].filter(Boolean).join(" · ");
  hours.classList.toggle("is-open", place.openNow === true);
  hours.classList.toggle("is-closed", place.openNow === false);
  hours.hidden = !hours.textContent;
  const contact = card.querySelector(".place-contact");
  contact.replaceChildren();
  if (place.phone) {
    const phone = document.createElement("a");
    phone.href = `tel:${place.phone.replace(/\s/g, "")}`;
    phone.textContent = place.phone;
    contact.append(phone);
  }
  if (place.website) {
    const site = document.createElement("a");
    site.href = place.website;
    site.target = "_blank";
    site.rel = "noopener noreferrer";
    site.textContent = t("placeWebsite");
    contact.append(site);
  }
  contact.hidden = !place.phone && !place.website;
  const authors = [];
  const photos = card.querySelector(".place-photos");
  place.photos.forEach((photo) => {
    const image = document.createElement("img");
    image.alt = place.name;
    image.referrerPolicy = "strict-origin-when-cross-origin";
    image.addEventListener("load", () => recordPlacePhoto(), { once: true });
    image.src = placePhotoUrl(photo.name);
    photos.append(image);
    photo.authors.forEach((author) => {
      if (author.name) authors.push(author);
    });
  });
  photos.hidden = place.photos.length === 0;
  const authorNode = card.querySelector(".place-authors");
  authorNode.replaceChildren();
  authors.slice(0, 3).forEach((author) => {
    const link = document.createElement("a");
    link.textContent = author.name;
    if (author.uri) {
      link.href = author.uri;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    authorNode.append(link);
  });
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
