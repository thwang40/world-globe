import { GOOGLE_MAPS_API_KEY } from "./config.js";

/**
 * Places API (New) billing, checked 2026-11-30.
 * https://developers.google.com/maps/documentation/places/web-service/session-pricing
 * https://developers.google.com/maps/documentation/places/web-service/data-fields
 * https://developers.google.com/maps/billing-and-pricing/pricing
 *
 * A session token groups Autocomplete (New) with the following Place Details call.
 * Because that details call asks for rating, hours, phone, and website, Google bills
 * the terminating request as Place Details Enterprise + Atmosphere (1,000 free/month),
 * and the autocomplete keystrokes in that session are free Session Usage.
 * Abandoned sessions are billed per Autocomplete Request (10,000 free/month).
 * Each Place Photo media request is its own SKU (1,000 free/month).
 */
export const PLACES_AUTOCOMPLETE_FREE = 10_000;
export const PLACES_DETAILS_FREE = 1_000;
export const PLACES_PHOTOS_FREE = 1_000;

const QUOTA_KEY = "wge-google-places-quota";
const listeners = new Set();

const DETAILS_MASK = [
  "id",
  "displayName",
  "formattedAddress",
  "location",
  "primaryType",
  "primaryTypeDisplayName",
  "googleMapsUri",
  "nationalPhoneNumber",
  "internationalPhoneNumber",
  "websiteUri",
  "rating",
  "userRatingCount",
  "currentOpeningHours",
  "regularOpeningHours",
  "photos",
  "plusCode",
].join(",");

function monthId(date = new Date()) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}`;
}

function emptyQuota() {
  return { month: monthId(), sessions: 0, details: 0, photos: 0, autocomplete: 0 };
}

function readQuota() {
  const month = monthId();
  try {
    const parsed = JSON.parse(localStorage.getItem(QUOTA_KEY) || "null");
    if (parsed && parsed.month === month) return { ...emptyQuota(), ...parsed, month };
  } catch {
    /* ignore a broken value */
  }
  return emptyQuota();
}

function writeQuota(usage) {
  try {
    localStorage.setItem(QUOTA_KEY, JSON.stringify(usage));
  } catch {
    /* private mode or a full disk */
  }
}

export function getPlacesQuota() {
  const usage = readQuota();
  return {
    ...usage,
    autocompleteCap: PLACES_AUTOCOMPLETE_FREE,
    detailsCap: PLACES_DETAILS_FREE,
    photosCap: PLACES_PHOTOS_FREE,
    autocompleteWarn: usage.autocomplete >= PLACES_AUTOCOMPLETE_FREE * 0.8,
    detailsWarn: usage.details >= PLACES_DETAILS_FREE * 0.8,
    photosWarn: usage.photos >= PLACES_PHOTOS_FREE * 0.8,
  };
}

export function onPlacesQuota(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

function bump(patch) {
  const usage = readQuota();
  for (const [key, amount] of Object.entries(patch)) usage[key] = (usage[key] || 0) + amount;
  writeQuota(usage);
  const next = getPlacesQuota();
  listeners.forEach((listener) => listener(next));
  return next;
}

export function recordPlacesSession() {
  return bump({ sessions: 1, details: 1 });
}

export function recordAbandonedAutocomplete(count) {
  if (!count) return getPlacesQuota();
  return bump({ autocomplete: count });
}

export function recordPlacePhoto() {
  return bump({ photos: 1 });
}

export function recordPlaceDetails() {
  return bump({ details: 1 });
}

async function readError(response) {
  try {
    const data = await response.json();
    const message = data?.error?.message || "";
    const status = data?.error?.status || "";
    const reason = (data?.error?.details || []).map((item) => item.reason || "").join(" ");
    const blob = `${status} ${message} ${reason}`;
    if (/referer|referrer|API_KEY_HTTP_REFERRER/i.test(blob)) return "referrer";
    if (/has not been used|is disabled|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED|ACCESS_DENIED|Permission denied on the service/i.test(blob)) return "disabled";
    return "generic";
  } catch {
    if (response.status === 403) return "disabled";
    return "generic";
  }
}

export async function autocompletePlaces(input, sessionToken, { language, bounds, signal }) {
  const body = {
    input,
    sessionToken,
    languageCode: language === "zh-TW" ? "zh-TW" : "en",
  };
  if (bounds) {
    body.locationBias = {
      rectangle: {
        low: { latitude: bounds.south, longitude: bounds.west },
        high: { latitude: bounds.north, longitude: bounds.east },
      },
    };
  }
  const response = await fetch("https://places.googleapis.com/v1/places:autocomplete", {
    method: "POST",
    signal,
    headers: {
      "Content-Type": "application/json",
      "X-Goog-Api-Key": GOOGLE_MAPS_API_KEY,
      "X-Goog-FieldMask": "suggestions.placePrediction.placeId,suggestions.placePrediction.text,suggestions.placePrediction.structuredFormat,suggestions.placePrediction.types",
    },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await readError(response));
  const data = await response.json();
  return (data.suggestions || [])
    .map((item) => item.placePrediction)
    .filter((item) => item?.placeId)
    .map((item) => ({
      placeId: item.placeId,
      name: item.structuredFormat?.mainText?.text || item.text?.text || "",
      detail: item.structuredFormat?.secondaryText?.text || "",
    }));
}

export async function fetchPlaceDetails(placeId, sessionToken, language) {
  const params = new URLSearchParams({
    sessionToken,
    languageCode: language === "zh-TW" ? "zh-TW" : "en",
  });
  const response = await fetch(`https://places.googleapis.com/v1/places/${encodeURIComponent(placeId)}?${params}`, {
    headers: {
      "X-Goog-Api-Key": GOOGLE_MAPS_API_KEY,
      "X-Goog-FieldMask": DETAILS_MASK,
    },
  });
  if (!response.ok) throw new Error(await readError(response));
  const place = await response.json();
  const hours = place.regularOpeningHours || place.currentOpeningHours;
  const photos = (place.photos || []).slice(0, 6).map(shapePhoto);
  return {
    id: place.id || placeId,
    name: place.displayName?.text || "",
    address: place.formattedAddress || "",
    lat: place.location?.latitude,
    lng: place.location?.longitude,
    type: place.primaryTypeDisplayName?.text || "",
    rating: place.rating,
    reviews: place.userRatingCount,
    phone: place.nationalPhoneNumber || place.internationalPhoneNumber || "",
    website: place.websiteUri || "",
    maps: place.googleMapsUri || "",
    openNow: place.currentOpeningHours?.openNow ?? hours?.openNow,
    hours: todayHours(hours),
    weekday: hours?.weekdayDescriptions || [],
    plusCode: place.plusCode?.compoundCode || place.plusCode?.globalCode || "",
    photos,
  };
}

const EXTRA_MASK = {
  reviews: "reviews",
  about: "editorialSummary,outdoorSeating,goodForChildren,allowsDogs,restroom",
};

export async function fetchPlaceExtra(placeId, kind, language) {
  const params = new URLSearchParams({
    languageCode: language === "zh-TW" ? "zh-TW" : "en",
  });
  const response = await fetch(`https://places.googleapis.com/v1/places/${encodeURIComponent(placeId)}?${params}`, {
    headers: {
      "X-Goog-Api-Key": GOOGLE_MAPS_API_KEY,
      "X-Goog-FieldMask": EXTRA_MASK[kind] || EXTRA_MASK.about,
    },
  });
  if (!response.ok) throw new Error(await readError(response));
  recordPlaceDetails();
  const place = await response.json();
  if (kind === "reviews") {
    return (place.reviews || []).map((review) => ({
      author: review.authorAttribution?.displayName || "",
      authorUri: review.authorAttribution?.uri || "",
      rating: review.rating,
      when: review.relativePublishTimeDescription || "",
      text: review.text?.text || "",
    }));
  }
  return {
    summary: place.editorialSummary?.text || "",
    attributes: [
      ["attrOutdoor", place.outdoorSeating],
      ["attrKids", place.goodForChildren],
      ["attrDogs", place.allowsDogs],
      ["attrRestroom", place.restroom],
    ].filter(([, value]) => value === true).map(([key]) => key),
  };
}

function shapePhoto(photo) {
  return {
    name: photo.name,
    authors: (photo.authorAttributions || []).map((author) => ({
      name: author.displayName || "",
      uri: author.uri || "",
    })),
  };
}

export function placePhotoUrl(name, { height = 480, width = 800 } = {}) {
  const params = new URLSearchParams({
    maxHeightPx: String(height),
    maxWidthPx: String(width),
    key: GOOGLE_MAPS_API_KEY,
  });
  return `https://places.googleapis.com/v1/${name}/media?${params}`;
}

function todayHours(hours) {
  const lines = hours?.weekdayDescriptions || [];
  if (!lines.length) return "";
  const tokens = [
    ["sun", "週日", "星期日", "周日"],
    ["mon", "週一", "星期一", "周一"],
    ["tue", "週二", "星期二", "周二"],
    ["wed", "週三", "星期三", "周三"],
    ["thu", "週四", "星期四", "周四"],
    ["fri", "週五", "星期五", "周五"],
    ["sat", "週六", "星期六", "周六"],
  ][new Date().getDay()];
  return lines.find((line) => tokens.some((token) => line.toLowerCase().includes(token))) || "";
}
