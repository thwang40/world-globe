/** Draggable vertical split between a side panel and a map (desktop). */

const ARROW_STEP = 0.02;

export function bindPanelSplit(options) {
  const {
    shell,
    handle,
    storageKey,
    defaultRatio,
    onResize,
    minRatio = 0.25,
    maxRatio = 0.75,
    cssVar = "--panel-split-ratio",
    disabledMaxWidth = 768,
    label = "Drag to resize panels. Double-click to reset. Arrow keys adjust width.",
    migratePixelKey,
  } = options;
  if (!shell || !handle) return () => {};

  handle.setAttribute("aria-label", label);
  handle.title = label;

  let ratio = readStoredRatio();

  function clamp(r) {
    return Math.max(minRatio, Math.min(maxRatio, r));
  }

  function readStoredRatio() {
    try {
      if (migratePixelKey) {
        const px = Number(localStorage.getItem(migratePixelKey));
        const w = shell.getBoundingClientRect().width;
        if (Number.isFinite(px) && px > 0 && w > 0 && !localStorage.getItem(storageKey)) {
          const migrated = clamp(px / w);
          localStorage.setItem(storageKey, String(migrated));
          return migrated;
        }
      }
      const raw = Number(localStorage.getItem(storageKey));
      if (Number.isFinite(raw)) return clamp(raw);
    } catch {
      /* private mode */
    }
    return clamp(defaultRatio);
  }

  function apply(nextRatio, persist = false) {
    ratio = clamp(nextRatio);
    shell.style.setProperty(cssVar, `${(ratio * 100).toFixed(2)}%`);
    if (persist) {
      try {
        localStorage.setItem(storageKey, String(ratio));
      } catch {
        /* private mode */
      }
    }
    onResize?.();
  }

  function disabled() {
    return window.innerWidth <= disabledMaxWidth;
  }

  apply(ratio);

  let dragging = false;

  const onMove = (event) => {
    if (!dragging || disabled()) return;
    const rect = shell.getBoundingClientRect();
    if (rect.width <= 0) return;
    apply((event.clientX - rect.left) / rect.width);
    onResize?.();
  };

  const stopDrag = () => {
    if (!dragging) return;
    dragging = false;
    handle.classList.remove("is-dragging");
    shell.classList.remove("is-resizing");
    apply(ratio, true);
    window.removeEventListener("pointermove", onMove);
    window.removeEventListener("pointerup", stopDrag);
    window.removeEventListener("pointercancel", stopDrag);
  };

  handle.addEventListener("pointerdown", (event) => {
    if (disabled()) return;
    event.preventDefault();
    dragging = true;
    handle.classList.add("is-dragging");
    shell.classList.add("is-resizing");
    handle.setPointerCapture?.(event.pointerId);
    window.addEventListener("pointermove", onMove);
    window.addEventListener("pointerup", stopDrag);
    window.addEventListener("pointercancel", stopDrag);
  });

  handle.addEventListener("dblclick", () => {
    if (disabled()) return;
    apply(defaultRatio, true);
  });

  handle.addEventListener("keydown", (event) => {
    if (disabled()) return;
    if (event.key === "ArrowLeft") {
      event.preventDefault();
      apply(ratio - ARROW_STEP, true);
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      apply(ratio + ARROW_STEP, true);
    } else if (event.key === "Home") {
      event.preventDefault();
      apply(minRatio, true);
    } else if (event.key === "End") {
      event.preventDefault();
      apply(maxRatio, true);
    }
  });

  const onWindowResize = () => apply(ratio);
  window.addEventListener("resize", onWindowResize);

  return () => {
    window.removeEventListener("resize", onWindowResize);
    stopDrag();
  };
}