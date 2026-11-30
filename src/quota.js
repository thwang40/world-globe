/**
 * Map Tiles API: Photorealistic 3D Tiles, SKU C6E1-98B2-DBD0, Enterprise category.
 * Free usage cap: 1,000 root tileset requests per month. After that, USD 6.00 per 1,000.
 * A root tileset request starts a session of at least three hours of tile streaming.
 * Renderer tile requests inside that session are not billed.
 *
 * Sources, checked 2026-11-30:
 * https://developers.google.com/maps/billing-and-pricing/pricing
 * https://developers.google.com/maps/billing-and-pricing/pricing-categories
 * https://developers.google.com/maps/documentation/tile/usage-and-billing
 */
export const QUOTA_FREE_ROOT_REQUESTS = 1000;
export const QUOTA_WARN_AT = 800;

const STORAGE_KEY = "wge-google-3d-quota";

function monthId(date = new Date()) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}`;
}

function read() {
  const month = monthId();
  try {
    const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
    if (parsed && parsed.month === month && Number.isFinite(parsed.count)) {
      return { month, count: Math.max(0, Math.floor(parsed.count)) };
    }
  } catch {
    /* ignore a broken value */
  }
  return { month, count: 0 };
}

function write(usage) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(usage));
  } catch {
    /* private mode or a full disk */
  }
}

export function getQuotaUsage() {
  const usage = read();
  return {
    ...usage,
    cap: QUOTA_FREE_ROOT_REQUESTS,
    warnAt: QUOTA_WARN_AT,
    warning: usage.count >= QUOTA_WARN_AT,
  };
}

/** Count one successful root tileset request. Failed attempts are not counted. */
export function recordRootLoad() {
  const usage = read();
  usage.count += 1;
  write(usage);
  return getQuotaUsage();
}
