import { asset } from "./format.js";

let diplomatic = null;

export async function loadLearnDiplomatic() {
  if (diplomatic) return diplomatic;
  try {
    const response = await fetch(asset("data/learn-diplomatic.json"));
    diplomatic = response.ok ? await response.json() : {};
  } catch {
    diplomatic = {};
  }
  return diplomatic;
}

export function diplomaticOf(countryId) {
  return diplomatic?.[countryId] || null;
}

export function diplomaticReady() {
  return Boolean(diplomatic && Object.keys(diplomatic).length);
}

export function alliesOf(countryId, allIds) {
  const info = diplomaticOf(countryId);
  if (!info) return [];
  if (Array.isArray(info.allies)) return info.allies.filter((id) => id !== countryId);
  const missing = new Set(info.nonAllies || []);
  return allIds.filter((id) => id !== countryId && !missing.has(id));
}

export function nonAlliesOf(countryId, allIds) {
  const info = diplomaticOf(countryId);
  if (!info) return [];
  if (Array.isArray(info.nonAllies)) return info.nonAllies.filter((id) => id !== countryId);
  const allies = new Set(info.allies || []);
  return allIds.filter((id) => id !== countryId && !allies.has(id));
}
