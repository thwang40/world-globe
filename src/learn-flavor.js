import { asset } from "./format.js";
import { loadWikiCity, searchWikiCities } from "./learn-wiki.js";

const photoCache = new Map();
let flavors = null;

const MOTIFS = {
  waves: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M0 58c18-14 32-14 50 0s32 14 50 0 32-14 60 0v32H0z" fill="currentColor" opacity=".28"/><path d="M0 70c18-12 32-12 50 0s32 12 50 0 32-12 60 0v20H0z" fill="currentColor" opacity=".4"/></svg>`,
  peaks: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M8 78 46 28l22 26 18-22 66 46z" fill="currentColor" opacity=".34"/><path d="M0 78h160v12H0z" fill="currentColor" opacity=".22"/></svg>`,
  dunes: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M0 62c28-22 48-8 74-18 22-8 40 6 86-8v54H0z" fill="currentColor" opacity=".32"/><circle cx="126" cy="24" r="10" fill="currentColor" opacity=".35"/></svg>`,
  leaves: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M28 70c8-28 28-42 52-46-6 22-4 40 8 54-22 4-42 2-60-8z" fill="currentColor" opacity=".3"/><path d="M86 74c10-24 30-36 54-38-8 18-8 34 2 46-20 4-38 2-56-8z" fill="currentColor" opacity=".38"/></svg>`,
  aurora: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M10 58c20-28 34-10 52-30 16-18 30 2 48-16 14-12 28 2 40-8" fill="none" stroke="currentColor" stroke-width="6" opacity=".35"/><path d="M18 70c22-18 36-6 54-20 16-12 30 4 50-10" fill="none" stroke="currentColor" stroke-width="4" opacity=".28"/></svg>`,
  arches: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M18 78V46a22 22 0 0 1 44 0v32" fill="none" stroke="currentColor" stroke-width="7" opacity=".34"/><path d="M78 78V40a26 26 0 0 1 52 0v38" fill="none" stroke="currentColor" stroke-width="7" opacity=".28"/></svg>`,
  lattice: `<svg viewBox="0 0 160 90" aria-hidden="true"><path d="M16 18h128M16 38h128M16 58h128M16 78h128M36 10v72M76 10v72M116 10v72" stroke="currentColor" stroke-width="3" opacity=".3"/><path d="M0 70c20-10 34-10 54 0s34 10 54 0 34-10 52 0" fill="none" stroke="currentColor" stroke-width="4" opacity=".28"/></svg>`,
  savanna: `<svg viewBox="0 0 160 90" aria-hidden="true"><circle cx="124" cy="26" r="12" fill="currentColor" opacity=".32"/><path d="M18 78c10-22 18-22 28 0M52 78c12-28 22-28 34 0M96 78c10-20 18-20 28 0" fill="currentColor" opacity=".3"/><path d="M0 78h160v12H0z" fill="currentColor" opacity=".22"/></svg>`,
};

export async function loadLearnFlavor() {
  if (flavors) return flavors;
  try {
    const response = await fetch(asset("data/learn-flavor.json"));
    flavors = response.ok ? await response.json() : {};
  } catch {
    flavors = {};
  }
  return flavors;
}

export function flavorOf(country) {
  return flavors?.[country?.id] || null;
}

export function motifSvg(name) {
  return MOTIFS[name] || MOTIFS.waves;
}

export function applyCountryTheme(country) {
  const root = document.querySelector("#learn-view");
  const flavor = flavorOf(country);
  if (!root) return flavor;
  if (!flavor) {
    root.style.removeProperty("--country-accent");
    root.style.removeProperty("--country-accent-2");
    root.style.removeProperty("--country-accent-soft");
    root.style.removeProperty("--country-accent-ink");
    return null;
  }
  root.style.setProperty("--country-accent", flavor.accent);
  root.style.setProperty("--country-accent-2", flavor.accent2);
  root.style.setProperty("--country-accent-soft", flavor.accentSoft);
  root.style.setProperty("--country-accent-ink", flavor.accentInk);
  return flavor;
}

function usablePhoto(src) {
  return Boolean(src) && !/Flag_of|flag_of|\.svg/i.test(src);
}

export async function loadCountryPhoto(country, locale) {
  if (!country) return "";
  const key = `${locale}:${country.id}`;
  if (photoCache.has(key)) return photoCache.get(key);
  const titles = [
    country.landmark,
    country.landmark ? `${country.landmark} (statue)` : "",
    country.landmarkZh,
    country.name,
    country.nameZh,
  ].filter(Boolean);
  for (const title of titles) {
    try {
      const page = await loadWikiCity(title, /[A-Za-z]/.test(title) ? "en" : locale);
      const src = page?.thumbnail || "";
      if (usablePhoto(src)) {
        photoCache.set(key, src);
        return src;
      }
    } catch {
      /* try the next title */
    }
  }
  try {
    const hits = await searchWikiCities(country.landmark || country.name, country.name, "en");
    for (const hit of hits.slice(0, 3)) {
      const page = await loadWikiCity(hit.title, "en");
      const src = page?.thumbnail || "";
      if (usablePhoto(src)) {
        photoCache.set(key, src);
        return src;
      }
    }
  } catch {
    /* keep the gradient fallback */
  }
  photoCache.set(key, "");
  return "";
}

export function speakGreeting(flavor) {
  const engine = window.speechSynthesis;
  const greeting = flavor?.greeting;
  if (!engine || !greeting?.speak || !window.SpeechSynthesisUtterance) return false;
  engine.cancel();
  const utterance = new SpeechSynthesisUtterance(greeting.speak);
  utterance.lang = greeting.lang || "en-US";
  const voices = engine.getVoices?.() || [];
  const prefix = String(greeting.lang || "").slice(0, 2).toLowerCase();
  const voice = voices.find((item) => item.lang?.toLowerCase() === greeting.lang.toLowerCase())
    || voices.find((item) => item.lang?.toLowerCase().startsWith(prefix));
  if (voice) utterance.voice = voice;
  engine.speak(utterance);
  return true;
}
