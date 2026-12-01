import { haversine } from "./format.js";
import { t } from "./i18n.js";
import { chooseStreetZoom, ensureStreetSession, findStreetPano, panoramaGrid, recordStreetTile, streetMetadata, streetTileUrl } from "./streetview.js";

let generation = 0;
let activeMeta = null;
let poseListener = null;
let poseFrame = 0;
let detachKeys = null;

export function closeStreetView(container) {
  generation += 1;
  detachKeys?.();
  detachKeys = null;
  if (container) {
    container.replaceChildren();
    delete container.dataset.sv;
    delete container.dataset.viewer;
    delete container.dataset.pano;
  }
}

export function watchStreetPose(listener) {
  poseListener = listener;
}

export function streetCovers(lat, lng) {
  if (!activeMeta || lat == null) return false;
  return haversine(lat, lng, activeMeta.lat, activeMeta.lng) < 0.03;
}

function emitPose(pose, reason) {
  cancelAnimationFrame(poseFrame);
  poseFrame = requestAnimationFrame(() => poseListener?.(pose, reason));
}

export async function openStreetView(container, point, locale) {
  const gen = ++generation;
  container.dataset.sv = point.key;
  container.dataset.viewer = "loading";
  container.replaceChildren();
  const status = document.createElement("p");
  status.className = "street-empty";
  status.textContent = t("streetGoogleLoading");
  container.append(status);
  const session = await ensureStreetSession(locale);
  if (gen !== generation) return false;
  const first = await findStreetPano(session, point.lat, point.lng);
  if (gen !== generation) return false;
  if (!first) return false;
  await mount(container, session, first, gen);
  return gen === generation;
}

async function mount(container, session, meta, gen) {
  const stage = document.createElement("div");
  stage.className = "sv-stage";
  stage.tabIndex = 0;
  const canvas = document.createElement("canvas");
  const links = document.createElement("div");
  links.className = "sv-links";
  const bar = document.createElement("div");
  bar.className = "sv-bar";
  stage.append(canvas, links, bar);
  const stitched = await stitch(session, meta);
  if (gen !== generation) return;
  container.replaceChildren(stage);
  container.dataset.viewer = "google";
  container.dataset.pano = meta.panoId;
  activeMeta = meta;
  const view = { yaw: Number(meta.heading) || 0, pitch: 0, fov: 80, meta, stitched };
  const pose = () => ({ lat: view.meta.lat, lng: view.meta.lng, yaw: wrap(view.yaw) });
  const draw = () => paint(canvas, view, links, gen);
  const cursor = document.createElement("div");
  cursor.className = "sv-go";
  cursor.hidden = true;
  stage.append(cursor);
  let walking = false;
  const go = (heading) => {
    if (walking || gen !== generation || !Number.isFinite(heading)) return;
    walking = true;
    const link = nearestLink(view.meta, heading, 62);
    const job = link
      ? walk(container, session, link.panoId, gen, view, draw, bar, link.heading)
      : probeAhead(container, session, heading, gen, view, draw, bar);
    void job.catch(() => false).finally(() => {
      walking = false;
    });
  };
  const resize = () => {
    const rect = stage.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(2, Math.round(rect.width * dpr));
    canvas.height = Math.max(2, Math.round(rect.height * dpr));
    draw();
  };
  const observer = new ResizeObserver(resize);
  observer.observe(stage);
  let gesture = null;
  const placeCursor = (event) => {
    const hit = groundPoint(stage, view, event.clientX, event.clientY);
    if (!hit || !(event.target instanceof Element) || event.target.closest("button, a, .sv-bar")) {
      cursor.hidden = true;
      stage.classList.remove("is-ground");
      return null;
    }
    cursor.hidden = false;
    stage.classList.add("is-ground");
    cursor.style.left = `${hit.x}px`;
    cursor.style.top = `${hit.y}px`;
    cursor.style.width = `${hit.width}px`;
    cursor.style.height = `${hit.height}px`;
    return hit;
  };
  stage.addEventListener("pointerdown", (event) => {
    if (event.button != null && event.button !== 0) return;
    if (event.target.closest("button, a, .sv-bar")) return;
    gesture = { id: event.pointerId, x: event.clientX, y: event.clientY, yaw: view.yaw, pitch: view.pitch, moved: false };
    stage.focus({ preventScroll: true });
  });
  stage.addEventListener("pointermove", (event) => {
    if (!gesture || event.pointerId !== gesture.id) {
      if (!gesture) placeCursor(event);
      return;
    }
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    if (!gesture.moved && dx * dx + dy * dy < 64) return;
    if (!gesture.moved) stage.setPointerCapture?.(event.pointerId);
    gesture.moved = true;
    cursor.hidden = true;
    stage.classList.remove("is-ground");
    stage.classList.add("is-dragging");
    view.yaw = gesture.yaw - dx * 0.18;
    view.pitch = clamp(gesture.pitch + dy * 0.12, -55, 55);
    draw();
    emitPose(pose(), "heading");
  });
  const endDrag = (event) => {
    if (!gesture || (event && event.pointerId !== gesture.id)) return;
    const moved = gesture.moved;
    const x = event?.clientX ?? gesture.x;
    const y = event?.clientY ?? gesture.y;
    gesture = null;
    stage.classList.remove("is-dragging");
    if (moved) {
      emitPose(pose(), "heading");
      return;
    }
    const hit = groundPoint(stage, view, x, y);
    if (hit && !event?.target?.closest?.("button, a, .sv-bar")) go(hit.yaw);
    else placeCursor(event);
  };
  stage.addEventListener("pointerup", endDrag);
  stage.addEventListener("pointercancel", () => {
    gesture = null;
    stage.classList.remove("is-dragging");
  });
  stage.addEventListener("pointerleave", () => {
    if (gesture) return;
    cursor.hidden = true;
    stage.classList.remove("is-ground");
  });
  stage.addEventListener("wheel", (event) => {
    event.preventDefault();
    view.fov = clamp(view.fov + Math.sign(event.deltaY) * 4, 40, 110);
    draw();
  }, { passive: false });
  detachKeys?.();
  const onKey = (event) => {
    if (gen !== generation || event.metaKey || event.ctrlKey || event.altKey || event.isComposing) return;
    if (event.target?.closest?.("input, textarea, select, [contenteditable='true']")) return;
    if (!stage.isConnected || container.hidden) return;
    if (event.key === "ArrowLeft" || event.key === "a" || event.key === "A") view.yaw -= 12;
    else if (event.key === "ArrowRight" || event.key === "d" || event.key === "D") view.yaw += 12;
    else if (event.key === "ArrowUp" || event.key === "w" || event.key === "W") {
      event.preventDefault();
      go(view.yaw);
      return;
    } else if (event.key === "ArrowDown" || event.key === "s" || event.key === "S") {
      event.preventDefault();
      go(view.yaw + 180);
      return;
    } else return;
    event.preventDefault();
    draw();
    emitPose(pose(), "heading");
  };
  document.addEventListener("keydown", onKey);
  detachKeys = () => document.removeEventListener("keydown", onKey);
  links.addEventListener("click", (event) => {
    const button = event.target.closest("[data-pano]");
    if (!button || gen !== generation || walking) return;
    event.preventDefault();
    event.stopPropagation();
    const face = Number(button.dataset.heading);
    walking = true;
    void walk(container, session, button.dataset.pano, gen, view, draw, bar, Number.isFinite(face) ? face : view.yaw).catch(() => false).finally(() => {
      walking = false;
    });
  });
  paintBar(bar, view.meta);
  resize();
  emitPose(pose(), "move");
}

async function walk(container, session, panoId, gen, view, draw, bar, face) {
  const next = await streetMetadata(session, { panoId }).catch(() => null);
  if (!next || gen !== generation) return false;
  const stitched = await stitch(session, next);
  if (gen !== generation) return false;
  view.meta = next;
  view.stitched = stitched;
  activeMeta = next;
  container.dataset.pano = next.panoId;
  view.yaw = Number.isFinite(face) ? face : (Number(next.heading) || view.yaw);
  paintBar(bar, next);
  draw();
  emitPose({ lat: next.lat, lng: next.lng, yaw: wrap(view.yaw) }, "move");
  return true;
}

async function probeAhead(container, session, heading, gen, view, draw, bar) {
  for (const meters of [16, 32]) {
    const step = offsetMeters(view.meta.lat, view.meta.lng, heading, meters);
    const next = await streetMetadata(session, { lat: step.lat, lng: step.lng, radius: 40 }).catch(() => null);
    if (gen !== generation) return false;
    if (next?.panoId && next.panoId !== view.meta.panoId) return walk(container, session, next.panoId, gen, view, draw, bar, heading);
  }
  return false;
}

function paintBar(bar, meta) {
  bar.replaceChildren();
  const copy = document.createElement("span");
  const place = (meta.addressComponents || []).find((item) => item.types?.includes("route"))?.shortName || "";
  copy.textContent = [meta.copyright || "© Google", meta.date, place].filter(Boolean).join(" · ");
  bar.append(copy);
  if (meta.reportProblemLink) {
    const report = document.createElement("a");
    report.href = meta.reportProblemLink;
    report.target = "_blank";
    report.rel = "noopener noreferrer";
    report.textContent = t("streetReport");
    bar.append(report);
  }
}

async function stitch(session, meta) {
  const zoom = chooseStreetZoom(meta);
  const grid = panoramaGrid(meta, zoom);
  const canvas = document.createElement("canvas");
  canvas.width = Math.max(2, Math.ceil(grid.width));
  canvas.height = Math.max(2, Math.ceil(grid.height));
  const ctx = canvas.getContext("2d");
  let loaded = 0;
  const jobs = [];
  for (let y = 0; y < grid.tilesY; y += 1) {
    for (let x = 0; x < grid.tilesX; x += 1) {
      jobs.push(loadTile(streetTileUrl(session, meta.panoId, zoom, x, y)).then((image) => {
        if (!image) return;
        loaded += 1;
        ctx.drawImage(image, x * grid.tileWidth, y * grid.tileHeight);
      }));
    }
  }
  await Promise.all(jobs);
  if (!loaded) throw new Error("generic");
  return { canvas, width: grid.width, height: grid.height };
}

function loadTile(url) {
  return new Promise((resolve) => {
    const image = new Image();
    image.referrerPolicy = "strict-origin-when-cross-origin";
    image.onload = () => {
      recordStreetTile();
      resolve(image);
    };
    image.onerror = () => resolve(null);
    image.src = url;
  });
}

function paint(canvas, view, links, gen) {
  const ctx = canvas.getContext("2d");
  const { width, height } = view.stitched;
  const destW = canvas.width;
  const destH = canvas.height;
  ctx.fillStyle = "#102028";
  ctx.fillRect(0, 0, destW, destH);
  const vFov = view.fov * (destH / Math.max(destW, 1));
  const srcW = (view.fov / 360) * width;
  const srcH = Math.min(height, (vFov / 180) * height);
  const horizon = height * (1 - (Number(view.meta.tilt) || 90) / 180);
  // The panorama image is centered on metadata.heading (clockwise degrees from true north).
  // view.yaw is the compass direction at the middle of the screen, not a raw image coordinate.
  let sx = compassToImageX(view.yaw, view.meta.heading, width) - srcW / 2;
  const street = document.querySelector("#street");
  if (street) street.dataset.yaw = String(Math.round(wrap(view.yaw)));
  let sy = horizon - (view.pitch / 180) * height - srcH / 2;
  sy = clamp(sy, 0, Math.max(0, height - srcH));
  const source = view.stitched.canvas;
  const start = ((sx % width) + width) % width;
  if (start + srcW <= width) {
    ctx.drawImage(source, start, sy, srcW, srcH, 0, 0, destW, destH);
  } else {
    const first = width - start;
    const left = destW * (first / srcW);
    ctx.drawImage(source, start, sy, first, srcH, 0, 0, left, destH);
    ctx.drawImage(source, 0, sy, srcW - first, srcH, left, 0, destW - left, destH);
  }
  paintLinks(links, view, gen);
}

function paintLinks(links, view, gen) {
  links.replaceChildren();
  const stage = links.parentElement;
  const rect = stage?.getBoundingClientRect();
  const horizon = rect && rect.width > 2 ? horizonFraction(view, rect.height / rect.width) : 0.58;
  for (const link of linkList(view.meta)) {
    if (gen !== generation) return;
    const delta = shortest(link.heading, view.yaw);
    if (Math.abs(delta) > view.fov / 2 + 16) continue;
    const button = document.createElement("button");
    button.type = "button";
    button.dataset.pano = link.panoId;
    button.dataset.heading = String(link.heading);
    button.setAttribute("aria-label", link.text || t("streetMove"));
    button.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 15.5 12 7l7 8.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
    const x = 50 + (delta / (view.fov / 2)) * 40;
    const y = Math.min(78, Math.max(22, horizon * 100 + 18));
    button.style.left = `${x}%`;
    button.style.top = `${y}%`;
    button.style.transform = `translate(-50%, -50%) rotate(${Math.atan2(delta, 52) * (180 / Math.PI)}deg)`;
    links.append(button);
  }
}

function linkList(meta) {
  const raw = meta?.links || [];
  return raw
    .map((link) => ({
      panoId: link?.panoId || link?.pano || "",
      heading: Number(link?.heading),
      text: link?.text || "",
    }))
    .filter((link) => link.panoId && Number.isFinite(link.heading));
}

function nearestLink(meta, heading, limit) {
  let best = null;
  let bestGap = limit;
  for (const link of linkList(meta)) {
    const gap = Math.abs(shortest(link.heading, heading));
    if (gap < bestGap) {
      best = link;
      bestGap = gap;
    }
  }
  return best;
}

function groundPoint(stage, view, clientX, clientY) {
  const rect = stage.getBoundingClientRect();
  if (rect.width < 2 || rect.height < 2) return null;
  const x = clientX - rect.left;
  const y = clientY - rect.top;
  if (x < 0 || y < 0 || x > rect.width || y > rect.height) return null;
  const fy = y / rect.height;
  const horizon = horizonFraction(view, rect.height / rect.width);
  if (fy < horizon + 0.04 || fy > 0.9) return null;
  const depth = clamp((fy - horizon) / Math.max(0.18, 1 - horizon), 0, 1);
  return {
    x,
    y,
    yaw: view.yaw + (x / rect.width - 0.5) * view.fov,
    width: 26 + depth * 42,
    height: 12 + depth * 16,
  };
}

function horizonFraction(view, aspect) {
  const height = view.stitched?.height || 1;
  const vFov = view.fov * aspect;
  const srcH = Math.min(height, (vFov / 180) * height);
  const horizon = height * (1 - (Number(view.meta?.tilt) || 90) / 180);
  let sy = horizon - (view.pitch / 180) * height - srcH / 2;
  sy = clamp(sy, 0, Math.max(0, height - srcH));
  if (srcH <= 0) return 0.55;
  return (horizon - sy) / srcH;
}

function offsetMeters(lat, lng, bearingDeg, meters) {
  const radius = 6378137;
  const distance = meters / radius;
  const bearing = (bearingDeg * Math.PI) / 180;
  const lat1 = (lat * Math.PI) / 180;
  const lng1 = (lng * Math.PI) / 180;
  const lat2 = Math.asin(Math.sin(lat1) * Math.cos(distance) + Math.cos(lat1) * Math.sin(distance) * Math.cos(bearing));
  const lng2 = lng1 + Math.atan2(
    Math.sin(bearing) * Math.sin(distance) * Math.cos(lat1),
    Math.cos(distance) - Math.sin(lat1) * Math.sin(lat2),
  );
  return { lat: (lat2 * 180) / Math.PI, lng: (lng2 * 180) / Math.PI };
}

function compassToImageX(yaw, panoHeading, width) {
  let delta = wrap(yaw) - wrap(Number(panoHeading) || 0);
  if (delta > 180) delta -= 360;
  if (delta < -180) delta += 360;
  return (0.5 + delta / 360) * width;
}

function shortest(heading, yaw) {
  let delta = wrap(heading) - wrap(yaw);
  if (delta > 180) delta -= 360;
  if (delta < -180) delta += 360;
  return delta;
}

function wrap(value) {
  return ((value % 360) + 360) % 360;
}

function clamp(value, min, max) {
  return Math.min(max, Math.max(min, value));
}
