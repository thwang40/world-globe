import { getLocale, regionLabel, subregionLabel, t } from "./i18n.js";
import {
  escapeHtml,
  flagSrc,
  formatArea,
  formatCoord,
  formatDate,
  formatList,
  formatNumber,
  prefersReducedMotion,
  primaryName,
  safeHttps,
  secondaryName,
} from "./format.js";
import { borderNames } from "./data.js";
import { mapillaryUrl, streetViewUrl } from "./api.js";

function fact(label, value) {
  return `<div class="fact"><span>${escapeHtml(label)}</span><strong>${value}</strong></div>`;
}

function populationLine(country) {
  if (!country.population) return "—";
  const source = country.populationSource === "worldbank" ? t("sourceWorldBank") : t("sourceNaturalEarth");
  const note = country.populationYear ? t("popNote", { source, year: country.populationYear }) : source;
  return `${escapeHtml(formatNumber(country.population, getLocale()))}<small>${escapeHtml(note)}</small>`;
}

function currencyLine(country) {
  const items = (country.currencies || []).map((currency) => {
    const symbol = currency.symbol ? ` ${currency.symbol}` : "";
    return `${currency.name} (${currency.code}${symbol})`;
  });
  return escapeHtml(formatList(items, getLocale()));
}

function flagHtml(country, width) {
  const src = flagSrc(country, width);
  const emoji = country.flag ? `<b class="flag-emoji" aria-hidden="true">${escapeHtml(country.flag)}</b>` : "";
  if (!src) return emoji || "";
  return `<img class="flag" src="${escapeHtml(src)}" width="${width === 160 ? 64 : 28}" alt="" data-fallback="${escapeHtml(country.flag || "")}" />`;
}

function prose(text, missingKey) {
  if (text) return `<p>${escapeHtml(text)}</p>`;
  return `<p class="muted">${escapeHtml(t(missingKey))}</p>`;
}

function wikiLink(url, title) {
  const href = safeHttps(url);
  if (!href) return "";
  return `<p><a class="text-link" href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(title)}</a></p>`;
}

function credit() {
  return `<p class="credit">${escapeHtml(t("wikiCredit"))}</p>`;
}

export function renderWelcome(root, model) {
  root.classList.remove("is-place");
  root.innerHTML = `
    <button class="sheet-toggle" type="button" data-action="sheet">${escapeHtml(model.sheetCollapsed ? t("sheetExpand") : t("sheetCollapse"))}</button>
    <div class="dossier-scroll">
      <p class="kicker">${escapeHtml(t("homeKicker"))}</p>
      <h1>${escapeHtml(t("homeTitle"))}</h1>
      <p>${escapeHtml(t("homeLead"))}</p>
      <p class="callout">${escapeHtml(t("homeClick"))}</p>
    </div>`;
  root.querySelector("[data-action='sheet']")?.addEventListener("click", model.onToggleSheet);
}

export function renderDossier(root, model) {
  const focusId = document.activeElement?.id;
  const cursor = focusId === "city-filter" ? document.activeElement.selectionStart : null;
  root.classList.toggle("is-place", Boolean(model.place));
  root.innerHTML = model.place ? placeHtml(model) : countryHtml(model);
  root.querySelectorAll("img.flag").forEach((img) => {
    img.addEventListener("error", () => {
      const fallback = document.createElement("b");
      fallback.className = "flag-emoji";
      fallback.textContent = img.dataset.fallback || "";
      img.replaceWith(fallback);
    });
  });
  root.querySelector("[data-action='sheet']")?.addEventListener("click", model.onToggleSheet);
  root.querySelector("[data-action='back-country']")?.addEventListener("click", model.onClearPlace);
  root.querySelector("[data-action='retry']")?.addEventListener("click", model.onRetry);
  root.querySelectorAll("[data-city]").forEach((button) => {
    button.addEventListener("click", () => model.onSelectCity(button.dataset.city));
  });
  root.querySelectorAll("[data-section]").forEach((button) => {
    button.addEventListener("click", () => {
      root.querySelector(`#${button.dataset.section}`)?.scrollIntoView({
        behavior: prefersReducedMotion() ? "auto" : "smooth",
        block: "start",
      });
    });
  });
  const filter = root.querySelector("#city-filter");
  filter?.addEventListener("input", () => model.onCityFilter(filter.value));
  if (focusId === "city-filter" && filter) {
    filter.focus();
    if (cursor != null) filter.setSelectionRange(cursor, cursor);
  }
}

function countryHtml(model) {
  const { country, story, loadingStory } = model;
  const locale = getLocale();
  const name = primaryName(country, locale);
  const secondary = secondaryName(country, locale);
  const official = locale === "zh-TW" && country.officialZh ? country.officialZh : country.official;
  const borders = borderNames(country, locale);
  const borderText =
    borders == null ? t("bordersUnknown") : borders.length ? formatList(borders, locale) : t("noBorders");
  const cities = filterCities(model.cities, model.cityFilter);
  const lead = story?.lead ? `<p>${escapeHtml(story.lead)}</p>` : loadingStory ? `<p class="muted">${escapeHtml(t("wikiSearching"))}</p>` : `<p class="muted">${escapeHtml(t("wikiFail"))}</p>`;
  const thumb = safeHttps(story?.thumbnail || "");
  return `
    <button class="sheet-toggle" type="button" data-action="sheet">${escapeHtml(model.sheetCollapsed ? t("sheetExpand") : t("sheetCollapse"))}</button>
    <div class="dossier-scroll">
      <header class="country-head">
        ${flagHtml(country, 160)}
        <div>
          <p class="kicker">${escapeHtml(regionLabel(country.region))}${country.subregion ? ` · ${escapeHtml(subregionLabel(country.subregion))}` : ""}</p>
          <h1>${escapeHtml(name)}</h1>
          ${secondary ? `<p class="alias">${escapeHtml(secondary)}</p>` : ""}
          <p class="local-clock" data-clock data-lat="${country.capitalLat ?? country.lat}" data-lng="${country.capitalLng ?? country.lng}">${escapeHtml(t("clockLoading"))}</p>
          ${official && official !== name ? `<p class="official"><span>${escapeHtml(t("official"))}</span> ${escapeHtml(official)}</p>` : ""}
        </div>
      </header>
      <nav class="chips" aria-label="${escapeHtml(t("facts"))}">
        ${chip("overview")}${chip("geography")}${chip("history")}${chip("cities")}
      </nav>
      ${model.mode === "3d" || model.mode === "split" || model.mode === "triple" ? `<p class="callout">${escapeHtml(t("zoom3d"))}</p>` : ""}
      <section id="sec-overview">
        <h2>${escapeHtml(t("overview"))}</h2>
        <div class="facts">
          ${fact(t("capital"), capitalButton(country, model.cities))}
          ${fact(t("population"), populationLine(country))}
          ${fact(t("area"), escapeHtml(formatArea(country.area, locale)))}
          ${fact(t("languages"), escapeHtml(formatList(country.languages, locale)))}
          ${fact(t("currency"), currencyLine(country))}
          ${fact(t("region"), escapeHtml(regionLabel(country.region)))}
        </div>
        ${thumb ? `<img class="wiki-photo" src="${escapeHtml(thumb)}" alt="" />` : ""}
        ${lead}
        ${story ? credit() : ""}
        ${wikiLink(story?.url, t("readMore"))}
      </section>
      <section id="sec-geography">
        <h2>${escapeHtml(t("geography"))}</h2>
        <div class="facts">
          ${fact(t("area"), escapeHtml(formatArea(country.area, locale)))}
          ${fact(t("subregion"), escapeHtml(subregionLabel(country.subregion)))}
          ${fact(t("borders"), escapeHtml(borderText))}
          ${fact(t("coordinates"), escapeHtml(formatCoord(country.lat, country.lng)))}
        </div>
        <h3>${escapeHtml(t("climate"))}</h3>
        ${prose(story?.geography, "geographyMissing")}
        ${story ? credit() : ""}
      </section>
      <section id="sec-history">
        <h2>${escapeHtml(t("history"))}</h2>
        ${prose(story?.history, "historyMissing")}
        ${story ? wikiLink(story.url, t("readMore")) : ""}
        ${story ? credit() : ""}
      </section>
      <section id="sec-cities">
        <h2>${escapeHtml(t("majorCities"))}</h2>
        <p class="muted">${escapeHtml(t("clickHint"))}</p>
        <label class="filter"><span class="sr-only">${escapeHtml(t("filterCities"))}</span>
          <input id="city-filter" type="search" value="${escapeHtml(model.cityFilter)}" placeholder="${escapeHtml(t("filterCities"))}" />
        </label>
        <div class="city-list">${cities.length ? cities.map((city) => cityRow(city, locale, "")).join("") : `<p class="muted">${escapeHtml(t("emptyCities"))}</p>`}</div>
      </section>
      <p class="footnote">${escapeHtml(t("dataNote"))}</p>
    </div>`;
}

function placeHtml(model) {
  const locale = getLocale();
  const place = model.place;
  const city = place.city;
  const name = city ? primaryName(city, locale) : model.address?.title || t("unnamed");
  const secondary = city ? secondaryName(city, locale) : "";
  const story = model.cityStory;
  const lead = story?.lead
    ? `<p>${escapeHtml(story.lead)}</p>`
    : model.loadingPlace
      ? `<p class="muted">${escapeHtml(t("wikiSearching"))}</p>`
      : `<p class="muted">${escapeHtml(t("wikiFail"))}</p>`;
  const addressText = model.address?.formatted
    || [model.address?.street, model.address?.locality].filter(Boolean).join(" · ");
  const address = addressText
    ? `<p>${escapeHtml(addressText)}</p>${model.address?.note ? `<p class="muted">${escapeHtml(model.address.note)}</p>` : ""}`
    : model.loadingPlace
      ? `<p class="muted">${escapeHtml(t("loading"))}</p>`
      : `<p class="muted">${escapeHtml(model.address?.note || t("addressFail"))}</p>`;
  const nearest = model.nearest
    ? `<button class="text-link" type="button" data-city="${escapeHtml(model.nearest.city.id)}">${escapeHtml(
        t("nearPlace", {
          km: model.nearest.km < 10 ? model.nearest.km.toFixed(1) : String(Math.round(model.nearest.km)),
          name: primaryName(model.nearest.city, locale),
        }),
      )}</button>`
    : "";
  const thumb = safeHttps(story?.thumbnail || "");
  return `
    <button class="sheet-toggle" type="button" data-action="sheet">${escapeHtml(model.sheetCollapsed ? t("sheetExpand") : t("sheetCollapse"))}</button>
    <div class="dossier-scroll">
      <button class="text-link back-link" type="button" data-action="back-country">${escapeHtml(t("backCountry"))}</button>
      <header class="country-head">
        <div>
          <p class="kicker">${escapeHtml(primaryName(model.country, locale))}${city?.capital ? ` · ${escapeHtml(t("capitalBadge"))}` : ""}</p>
          <h1>${escapeHtml(name)}</h1>
          ${secondary ? `<p class="alias">${escapeHtml(secondary)}</p>` : ""}
          <p class="local-clock" data-clock data-lat="${place.lat}" data-lng="${place.lng}">${escapeHtml(t("clockLoading"))}</p>
        </div>
      </header>
      <section>
        <h2>${escapeHtml(t("placeFacts"))}</h2>
        <div class="facts">
          ${fact(t("coordinates"), escapeHtml(formatCoord(place.lat, place.lng)))}
          ${city ? fact(t("population"), city.pop ? escapeHtml(formatNumber(city.pop, locale)) + `<small>${escapeHtml(t("sourceNaturalEarth"))}</small>` : "—") : ""}
        </div>
        ${city?.approximate ? `<p class="muted">${escapeHtml(t("approxCity"))}</p>` : ""}
        <h3>${escapeHtml(t("address"))}</h3>
        ${address}
        ${nearest}
      </section>
      <section>
        <h2>${escapeHtml(t("cityHistory"))}</h2>
        ${thumb ? `<img class="wiki-photo" src="${escapeHtml(thumb)}" alt="" />` : ""}
        ${lead}
        ${story?.history ? `<p>${escapeHtml(story.history)}</p>` : ""}
        ${story ? wikiLink(story.url, t("readMore")) : `<button class="text-link" type="button" data-action="retry">${escapeHtml(t("retry"))}</button>`}
        ${story ? credit() : ""}
      </section>
    </div>`;
}

function chip(key) {
  return `<button type="button" data-section="sec-${key}">${escapeHtml(t(key))}</button>`;
}

function capitalButton(country, cities) {
  const city = cities.find((item) => item.id === country.capitalId);
  const label = city ? primaryName(city, getLocale()) : (country.capital || []).join(", ");
  if (!label) return "—";
  if (!country.capitalId) return escapeHtml(label);
  return `<button type="button" class="inline-link" data-city="${escapeHtml(country.capitalId)}">${escapeHtml(label)}</button>`;
}

function filterCities(cities, query) {
  const raw = query.trim().toLowerCase();
  if (!raw) return cities;
  return cities.filter((city) => city.name.toLowerCase().includes(raw) || (city.nameZh || "").toLowerCase().includes(raw));
}

function cityRow(city, locale, activeId) {
  const name = primaryName(city, locale);
  const secondary = secondaryName(city, locale);
  const meta = [
    city.capital ? t("capitalBadge") : "",
    city.pop ? formatNumber(city.pop, locale) : "",
  ].filter(Boolean).join(" · ");
  return `<button type="button" class="city-row${city.id === activeId ? " is-active" : ""}" data-city="${escapeHtml(city.id)}">
    <span><strong>${escapeHtml(name)}</strong>${secondary ? `<small>${escapeHtml(secondary)}</small>` : ""}</span>
    <em>${escapeHtml(meta)}</em>
  </button>`;
}

export function renderStreet(root, model) {
  if (model.mode === "triple" || document.querySelector(".map-stage")?.classList.contains("is-street-open")) {
    root.hidden = false;
    return;
  }
  root.hidden = model.mode !== "street";
  if (model.mode !== "street") return;
  if ((model.viewer === "google" || model.viewer === "loading") && model.key) {
    if (root.dataset.sv === model.key) return;
    root.dataset.sv = model.key;
    root.dataset.viewer = model.viewer;
    root.innerHTML = `<p class="street-empty">${escapeHtml(t("streetGoogleLoading"))}</p>`;
    return;
  }
  delete root.dataset.sv;
  delete root.dataset.viewer;
  const photo = model.photos?.[model.index];
  const count = model.photos?.length || 0;
  const google = streetViewUrl(model.lat, model.lng);
  const mapillary = mapillaryUrl(model.lat, model.lng);
  const links = `
    <div class="street-actions">
      <a class="btn primary" href="${escapeHtml(google)}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("openStreet"))}</a>
      ${photo ? `<a class="btn" href="${escapeHtml(safeHttps(photo.picture))}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("openPhoto"))}</a>` : ""}
      <a class="btn" href="${escapeHtml(mapillary)}" target="_blank" rel="noopener noreferrer">${escapeHtml(t("openMapillary"))}</a>
    </div>`;
  const notice = model.streetMessage ? `<p class="street-note">${escapeHtml(model.streetMessage)}</p>` : "";
  const note = `<p class="street-note">${escapeHtml(t("streetNote"))}</p>`;
  let visual = "";
  if (model.loading) {
    visual = `<p class="street-empty">${escapeHtml(t("streetLoading"))}</p><div class="street-card">${links}${note}</div>`;
  } else if (!photo) {
    visual = `<p class="street-empty">${escapeHtml(t("streetEmpty"))}</p><div class="street-card">${notice}${links}${note}</div>`;
  } else {
    const bits = [
      photo.author
        ? t("photoCredit", { author: photo.author, license: photo.license || "CC BY-SA" })
        : t("photoCredit", { author: t("photoUnknown"), license: photo.license || "CC BY-SA" }),
      photo.datetime ? t("taken", { date: formatDate(photo.datetime, getLocale()) }) : "",
      Number.isFinite(photo.heading) ? t("facing", { deg: Math.round(photo.heading) }) : "",
      photo.panorama ? t("panoramaNote") : "",
    ].filter(Boolean);
    visual = `
      <img class="street-photo" src="${escapeHtml(safeHttps(photo.picture))}" alt="${escapeHtml(t("modeStreet"))}" referrerpolicy="no-referrer" />
      <div class="street-card">
        ${count > 1 ? `<div class="photo-nav"><button type="button" data-photo="prev">${escapeHtml(t("prevPhoto"))}</button><span>${escapeHtml(t("photoCount", { n: model.index + 1, total: count }))}</span><button type="button" data-photo="next">${escapeHtml(t("nextPhoto"))}</button></div>` : ""}
        <p>${escapeHtml(bits.join(" · "))}</p>
        ${notice}
        ${links}
        ${note}
      </div>`;
  }
  root.innerHTML = visual;
  root.querySelector("[data-photo='prev']")?.addEventListener("click", model.onPrev);
  root.querySelector("[data-photo='next']")?.addEventListener("click", model.onNext);
  root.querySelector(".street-photo")?.addEventListener("error", () => {
    model.onPhotoError?.();
  });
}

export function renderAbout(dialog) {
  dialog.innerHTML = `
    <article class="about">
      <header>
        <h2>${escapeHtml(t("aboutTitle"))}</h2>
        <button type="button" class="text-btn" data-close>${escapeHtml(t("close"))}</button>
      </header>
      <p>${escapeHtml(t("aboutLead"))}</p>
      <p>${escapeHtml(t("aboutUse"))}</p>
      <p>${escapeHtml(t("aboutQuota"))}</p>
      <p>${escapeHtml(t("madeFor"))}</p>
      <h3>${escapeHtml(t("sourcesTitle"))}</h3>
      <ul>
        <li><a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> — countries and cities (public domain)</li>
        <li><a href="https://github.com/mledoze/countries" target="_blank" rel="noopener noreferrer">mledoze/countries</a> — REST Countries open dataset (ODbL)</li>
        <li><a href="https://data.worldbank.org/indicator/SP.POP.TOTL" target="_blank" rel="noopener noreferrer">World Bank</a> — population</li>
        <li><a href="https://www.wikipedia.org/" target="_blank" rel="noopener noreferrer">Wikipedia</a> — summaries (CC BY-SA)</li>
        <li><a href="https://openfreemap.org/" target="_blank" rel="noopener noreferrer">OpenFreeMap</a> and <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">OpenStreetMap</a> — default flat map</li>
        <li><a href="https://developers.google.com/maps/documentation/tile/2d-tiles-overview" target="_blank" rel="noopener noreferrer">Google Map Tiles</a> — optional 2D basemap</li>
        <li><a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> via OpenFreeMap — globe imagery</li>
        <li><a href="https://cesium.com/platform/cesiumjs/" target="_blank" rel="noopener noreferrer">CesiumJS</a> — globe and 3D view</li>
        <li><a href="https://developers.google.com/maps/documentation/tile/3d-tiles" target="_blank" rel="noopener noreferrer">Google Photorealistic 3D Tiles</a> — 3D and Split</li>
        <li><a href="https://panoramax.fr/" target="_blank" rel="noopener noreferrer">Panoramax</a> — street-level photos</li>
        <li><a href="https://photon.komoot.io/" target="_blank" rel="noopener noreferrer">Photon</a> — addresses</li>
        <li><a href="https://flagcdn.com" target="_blank" rel="noopener noreferrer">flagcdn</a> — flags</li>
      </ul>
      <p class="footnote">${escapeHtml(t("dataNote"))}</p>
      <p class="footnote">${escapeHtml(t("streetNote"))}</p>
    </article>`;
  dialog.querySelector("[data-close]")?.addEventListener("click", () => dialog.close());
}
