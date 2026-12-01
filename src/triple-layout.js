import { resizeCountryMap } from "./mapview.js";
import { resizePhotoreal } from "./photoreal.js";

const KEY = "wge-triple";
const PANES = ["map", "street", "photo"];
const state = load();
let frame = 0;

function load() {
  const fresh = { order: [...PANES], widths: { map: 1, street: 1, photo: 1 } };
  try {
    const parsed = JSON.parse(localStorage.getItem(KEY) || "null");
    if (!parsed || !Array.isArray(parsed.order)) return fresh;
    const order = parsed.order.filter((id) => PANES.includes(id));
    PANES.forEach((id) => {
      if (!order.includes(id)) order.push(id);
    });
    const widths = { ...fresh.widths };
    PANES.forEach((id) => {
      const value = Number(parsed.widths?.[id]);
      if (Number.isFinite(value)) widths[id] = clamp(value, 0.35, 4);
    });
    return { order, widths };
  } catch {
    return fresh;
  }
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

export function bindTripleLayout() {
  document.querySelectorAll("[data-pane-drag]").forEach((handle) => {
    handle.addEventListener("pointerdown", (event) => startReorder(event, handle.dataset.paneDrag));
  });
  document.querySelectorAll("[data-pane-shift]").forEach((button) => {
    button.addEventListener("click", () => shift(button.dataset.paneShift));
  });
  document.querySelectorAll(".triple-handle").forEach((handle) => {
    handle.addEventListener("pointerdown", (event) => startResize(event, Number(handle.dataset.split)));
    handle.addEventListener("dblclick", () => {
      PANES.forEach((id) => {
        state.widths[id] = 1;
      });
      save();
      applyTripleLayout();
      scheduleResize();
    });
  });
  applyTripleLayout();
}

export function applyTripleLayout() {
  const stage = document.querySelector(".map-stage");
  if (!stage) return;
  const triple = stage.classList.contains("is-triple");
  document.querySelectorAll(".view-pane").forEach((pane) => {
    pane.style.order = "";
    pane.style.flex = "";
  });
  document.querySelectorAll(".triple-handle").forEach((handle) => {
    handle.style.order = "";
  });
  if (!triple) return;
  state.order.forEach((id, index) => {
    const pane = document.querySelector(`.view-pane[data-pane="${id}"]`);
    if (!pane) return;
    pane.style.order = String(index * 2);
    pane.style.flex = `${state.widths[id] || 1} 1 0`;
  });
  const handles = [...document.querySelectorAll(".triple-handle")];
  handles.forEach((handle, index) => {
    handle.style.order = String(index * 2 + 1);
    handle.setAttribute("aria-orientation", narrow() ? "horizontal" : "vertical");
  });
}

function shift(id) {
  const index = state.order.indexOf(id);
  if (index < 0) return;
  const next = (index + 1) % state.order.length;
  const swap = state.order[next];
  state.order[next] = id;
  state.order[index] = swap;
  save();
  applyTripleLayout();
  scheduleResize();
}

function startReorder(event, id) {
  if (!document.querySelector(".map-stage")?.classList.contains("is-triple")) return;
  event.preventDefault();
  const handle = event.currentTarget;
  handle.setPointerCapture?.(event.pointerId);
  const move = (pointer) => {
    const target = document.elementFromPoint(pointer.clientX, pointer.clientY)?.closest(".view-pane");
    const next = target?.dataset.pane;
    if (!next || next === id) return;
    const from = state.order.indexOf(id);
    const to = state.order.indexOf(next);
    if (from < 0 || to < 0) return;
    state.order.splice(from, 1);
    state.order.splice(to, 0, id);
    applyTripleLayout();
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

function startResize(event, index) {
  if (!document.querySelector(".map-stage")?.classList.contains("is-triple")) return;
  event.preventDefault();
  const handle = event.currentTarget;
  handle.setPointerCapture?.(event.pointerId);
  const vertical = narrow();
  const stage = document.querySelector(".map-stage").getBoundingClientRect();
  const size = vertical ? stage.height : stage.width;
  const [left, right] = [state.order[index], state.order[index + 1]];
  const start = vertical ? event.clientY : event.clientX;
  const w0 = state.widths[left];
  const w1 = state.widths[right];
  const sum = w0 + w1;
  const move = (pointer) => {
    const delta = ((vertical ? pointer.clientY : pointer.clientX) - start) / Math.max(size, 1);
    state.widths[left] = clamp(w0 + delta * sum * 2, 0.4, sum - 0.4);
    state.widths[right] = sum - state.widths[left];
    applyTripleLayout();
    scheduleResize();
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

function scheduleResize() {
  cancelAnimationFrame(frame);
  frame = requestAnimationFrame(() => {
    resizeCountryMap();
    resizePhotoreal();
  });
}
