import { haversine } from "./format.js";
import { t } from "./i18n.js";
import { chooseStreetZoom, ensureStreetSession, findStreetPano, panoramaGrid, recordStreetTile, streetMetadata, streetTileUrl } from "./streetview.js";

let generation = 0;
let activeMeta = null;
let poseListener = null;
let poseFrame = 0;

export function closeStreetView(container) {
  generation += 1;
  if (container) {
    container.replaceChildren();
    delete container.dataset.sv;
    delete container.dataset.viewer;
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
  activeMeta = meta;
  const view = { yaw: Number(meta.heading) || 0, pitch: 0, fov: 80, meta, stitched };
  const pose = () => ({ lat: view.meta.lat, lng: view.meta.lng, yaw: wrap(view.yaw) });
  const draw = () => paint(canvas, view, links, gen);
  const resize = () => {
    const rect = stage.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(2, Math.round(rect.width * dpr));
    canvas.height = Math.max(2, Math.round(rect.height * dpr));
    draw();
  };
  const observer = new ResizeObserver(resize);
  observer.observe(stage);
  let drag = null;
  stage.addEventListener("pointerdown", (event) => {
    if (event.target.closest("button, a")) return;
    drag = { x: event.clientX, y: event.clientY, yaw: view.yaw, pitch: view.pitch };
    stage.setPointerCapture?.(event.pointerId);
    stage.classList.add("is-dragging");
  });
  stage.addEventListener("pointermove", (event) => {
    if (!drag) return;
    view.yaw = drag.yaw - (event.clientX - drag.x) * 0.18;
    view.pitch = clamp(drag.pitch + (event.clientY - drag.y) * 0.12, -55, 55);
    draw();
    emitPose(pose(), "heading");
  });
  const endDrag = () => {
    if (!drag) return;
    drag = null;
    stage.classList.remove("is-dragging");
    emitPose(pose(), "heading");
  };
  stage.addEventListener("pointerup", endDrag);
  stage.addEventListener("pointercancel", endDrag);
  stage.addEventListener("wheel", (event) => {
    event.preventDefault();
    view.fov = clamp(view.fov + Math.sign(event.deltaY) * 4, 40, 110);
    draw();
  }, { passive: false });
  stage.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") view.yaw -= 12;
    else if (event.key === "ArrowRight") view.yaw += 12;
    else if (event.key === "ArrowUp") view.pitch = clamp(view.pitch + 6, -55, 55);
    else if (event.key === "ArrowDown") view.pitch = clamp(view.pitch - 6, -55, 55);
    else return;
    event.preventDefault();
    draw();
    emitPose(pose(), "heading");
  });
  links.addEventListener("click", (event) => {
    const button = event.target.closest("[data-pano]");
    if (!button || gen !== generation) return;
    void walk(container, session, button.dataset.pano, gen, view, draw, bar);
  });
  paintBar(bar, view.meta);
  resize();
  emitPose(pose(), "move");
  stage.focus({ preventScroll: true });
}

async function walk(container, session, panoId, gen, view, draw, bar) {
  const next = await streetMetadata(session, { panoId }).catch(() => null);
  if (!next || gen !== generation) return;
  const stitched = await stitch(session, next);
  if (gen !== generation) return;
  view.meta = next;
  view.stitched = stitched;
  activeMeta = next;
  view.yaw = Number(next.heading) || view.yaw;
  paintBar(bar, next);
  draw();
  emitPose({ lat: next.lat, lng: next.lng, yaw: wrap(view.yaw) }, "move");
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
  const items = view.meta.links || [];
  items.forEach((link) => {
    if (!link.panoId || gen !== generation) return;
    const delta = shortest(link.heading, view.yaw);
    if (Math.abs(delta) > view.fov / 2 + 18) return;
    const button = document.createElement("button");
    button.type = "button";
    button.dataset.pano = link.panoId;
    button.textContent = link.text || t("streetMove");
    button.style.left = `${50 + (delta / (view.fov / 2)) * 42}%`;
    links.append(button);
  });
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
