import { t } from "./i18n.js";
import { resizeCountryMap } from "./mapview.js";
import { resizePhotoreal } from "./photoreal.js";

const KEY = "wge-layout";
const state = load();
let frame = 0;

function load() {
  try {
    const parsed = JSON.parse(localStorage.getItem(KEY) || "null");
    if (parsed && typeof parsed === "object") {
      return {
        panelHidden: parsed.panelSet ? Boolean(parsed.panelHidden) : true,
        panelSet: Boolean(parsed.panelSet),
        split: clamp(Number(parsed.split) || 0.5, 0.22, 0.78),
        panel: clamp(Number(parsed.panel) || 360, 260, 560),
      };
    }
  } catch {
    /* ignore */
  }
  return { panelHidden: true, panelSet: false, split: 0.5, panel: 360 };
}

function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch {
    /* ignore */
  }
}

function clamp(value, min, max) {
  return Math.min(max, Math.max(min, value));
}

function narrow() {
  return window.matchMedia("(max-width: 700px)").matches;
}

function phoneSheet() {
  return window.matchMedia("(max-width: 979px)").matches;
}

export function bindLayout() {
  apply();
  const split = document.querySelector("#split-handle");
  const panel = document.querySelector("#panel-handle");
  const toggle = document.querySelector("#panel-toggle");
  split?.addEventListener("pointerdown", (event) => drag(event, "split"));
  panel?.addEventListener("pointerdown", (event) => drag(event, "panel"));
  split?.addEventListener("dblclick", () => reset("split"));
  panel?.addEventListener("dblclick", () => reset("panel"));
  toggle?.addEventListener("click", () => {
    state.panelHidden = !state.panelHidden;
    state.panelSet = true;
    save();
    apply();
    scheduleResize();
  });
  window.addEventListener("resize", apply);
}

export function layoutPanelHidden() {
  return state.panelHidden;
}

function apply() {
  const layout = document.querySelector("#country-layout");
  const stage = document.querySelector(".map-stage");
  if (!layout || !stage) return;
  layout.classList.toggle("is-panel-hidden", state.panelHidden);
  layout.style.setProperty("--panel-width", `${state.panel}px`);
  const percent = `${Math.round(state.split * 1000) / 10}%`;
  stage.style.setProperty("--split-pct", percent);
  stage.style.setProperty("--split-left", `${state.split}fr`);
  stage.style.setProperty("--split-right", `${1 - state.split}fr`);
  stage.style.setProperty("--split-top", `${state.split}fr`);
  stage.style.setProperty("--split-bottom", `${1 - state.split}fr`);
  const toggle = document.querySelector("#panel-toggle");
  if (toggle) {
    toggle.dataset.hidden = state.panelHidden ? "true" : "false";
    toggle.setAttribute("aria-expanded", state.panelHidden ? "false" : "true");
    toggle.textContent = state.panelHidden ? t("panelShow") : t("panelHide");
  }
  const splitHandle = document.querySelector("#split-handle");
  if (splitHandle) splitHandle.setAttribute("aria-orientation", narrow() ? "horizontal" : "vertical");
}

function reset(which) {
  if (which === "split") state.split = 0.5;
  if (which === "panel") state.panel = 360;
  save();
  apply();
  scheduleResize();
}

function drag(event, which) {
  if (which === "panel" && phoneSheet()) return;
  if (which === "split" && !document.querySelector(".map-stage")?.classList.contains("is-split")) return;
  event.preventDefault();
  const handle = event.currentTarget;
  handle.setPointerCapture?.(event.pointerId);
  const move = (pointer) => {
    if (which === "split") resizeSplit(pointer);
    else resizePanel(pointer);
  };
  const up = () => {
    handle.removeEventListener("pointermove", move);
    handle.removeEventListener("pointerup", up);
    save();
    scheduleResize();
  };
  handle.addEventListener("pointermove", move);
  handle.addEventListener("pointerup", up);
}

function resizeSplit(event) {
  const stage = document.querySelector(".map-stage");
  const rect = stage.getBoundingClientRect();
  const ratio = narrow()
    ? (event.clientY - rect.top) / rect.height
    : (event.clientX - rect.left) / rect.width;
  const min = narrow() ? 120 / rect.height : 160 / rect.width;
  state.split = clamp(ratio, min, 1 - min);
  apply();
  scheduleResize();
}

function resizePanel(event) {
  const layout = document.querySelector("#country-layout");
  const rect = layout.getBoundingClientRect();
  const width = rect.right - event.clientX;
  state.panel = clamp(width, 260, Math.min(560, rect.width * 0.5));
  apply();
  scheduleResize();
}

function scheduleResize() {
  cancelAnimationFrame(frame);
  frame = requestAnimationFrame(() => {
    resizeCountryMap();
    resizePhotoreal();
  });
}
