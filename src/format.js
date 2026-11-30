export function asset(path) {
  const base = import.meta.env.BASE_URL || "/";
  return base + String(path).replace(/^\//, "");
}

export function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;",
  })[char]);
}

export function normalize(value) {
  return String(value || "")
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .toLowerCase()
    .replace(/[’']/g, "")
    .replace(/[^a-z0-9\u3400-\u9fff\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

export function localeTag(locale) {
  return locale === "zh-TW" ? "zh-Hant-TW" : "en";
}

export function formatNumber(value, locale) {
  if (value == null || Number.isNaN(Number(value))) return "—";
  return new Intl.NumberFormat(localeTag(locale)).format(value);
}

export function formatArea(area, locale) {
  if (area == null) return "—";
  return `${formatNumber(area, locale)} km²`;
}

export function formatList(items, locale) {
  const list = (items || []).filter(Boolean);
  if (!list.length) return "—";
  if (typeof Intl.ListFormat === "function") {
    return new Intl.ListFormat(localeTag(locale), { style: "short", type: "conjunction" }).format(list);
  }
  return list.join(", ");
}

export function formatCoord(lat, lng) {
  if (lat == null || lng == null) return "—";
  const ns = lat >= 0 ? "N" : "S";
  const ew = lng >= 0 ? "E" : "W";
  return `${Math.abs(lat).toFixed(4)}° ${ns}, ${Math.abs(lng).toFixed(4)}° ${ew}`;
}

export function formatDate(iso, locale) {
  if (!iso) return "";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "";
  return new Intl.DateTimeFormat(localeTag(locale), { dateStyle: "medium" }).format(date);
}

export function clip(text, max = 720) {
  const clean = String(text || "")
    .replace(/\s*\(\s*\)/g, "")
    .replace(/\s+,/g, ",")
    .replace(/\s+/g, " ")
    .trim();
  if (clean.length <= max) return clean;
  const slice = clean.slice(0, max);
  const cut = Math.max(slice.lastIndexOf(". "), slice.lastIndexOf("。"), slice.lastIndexOf("！"), slice.lastIndexOf("？"));
  const end = cut > max * 0.55 ? cut + 1 : slice.length;
  return `${slice.slice(0, end).trim()}…`;
}

export function primaryName(entity, locale) {
  if (!entity) return "";
  if (locale === "zh-TW" && entity.nameZh) return entity.nameZh;
  return entity.name || "";
}

export function secondaryName(entity, locale) {
  if (!entity) return "";
  if (locale === "zh-TW") return entity.name && entity.name !== entity.nameZh ? entity.name : "";
  return entity.nameZh && entity.nameZh !== entity.name ? entity.nameZh : "";
}

export function haversine(lat1, lng1, lat2, lng2) {
  const r = 6371;
  const dLat = ((lat2 - lat1) * Math.PI) / 180;
  const dLng = ((lng2 - lng1) * Math.PI) / 180;
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos((lat1 * Math.PI) / 180) * Math.cos((lat2 * Math.PI) / 180) * Math.sin(dLng / 2) ** 2;
  return 2 * r * Math.asin(Math.sqrt(a));
}

export function safeHttps(url) {
  try {
    const parsed = new URL(url);
    return parsed.protocol === "https:" ? parsed.href : "";
  } catch {
    return "";
  }
}

export function prefersReducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

export function flagSrc(country, width = 80) {
  const code = country?.iso2?.toLowerCase();
  if (!code || code.length !== 2) return "";
  return `https://flagcdn.com/w${width}/${code}.png`;
}

export function htmlToText(html) {
  const doc = new DOMParser().parseFromString(String(html || ""), "text/html");
  doc.querySelectorAll("sup, style, script, table, .toc, #toc, .mw-editsection, .mw-heading, .reflist, .noprint, .navbox").forEach((node) => node.remove());
  return (doc.body.textContent || "").replace(/\[\d+\]/g, " ").replace(/[ \t]+\n/g, "\n").replace(/\n{2,}/g, "\n").trim();
}
