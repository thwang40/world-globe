import { getLocale } from "./i18n.js";

const RATES = [0.85, 1, 1.25];

let queue = [];
let index = 0;
let rate = 1;
let active = false;
let paused = false;
let section = "";
let activeId = "";
let voicesReady = false;

function synth() {
  return window.speechSynthesis || null;
}

export function speechAvailable() {
  return Boolean(synth() && window.SpeechSynthesisUtterance);
}

function ensureVoices() {
  const engine = synth();
  if (!engine || voicesReady) return;
  voicesReady = true;
  engine.getVoices();
  engine.addEventListener?.("voiceschanged", () => {
    engine.getVoices();
  });
}

function pickVoice() {
  const voices = synth()?.getVoices?.() || [];
  const zh = getLocale() === "zh-TW";
  if (zh) {
    return (
      voices.find((voice) => /^zh[-_]?TW$/i.test(voice.lang)) ||
      voices.find((voice) => /^zh([-_]|$)/i.test(voice.lang)) ||
      null
    );
  }
  return voices.find((voice) => /^en[-_]?US$/i.test(voice.lang)) || voices.find((voice) => /^en([-_]|$)/i.test(voice.lang)) || null;
}

export function normalizeSpeech(text) {
  const zh = getLocale() === "zh-TW";
  return String(text || "")
    .replace(/(\d+(?:\.\d+)?)\s*×\s*smaller than Taiwan/gi, zh ? "比台灣小 $1 倍" : "$1 times smaller than Taiwan")
    .replace(/(\d+(?:\.\d+)?)\s*×\s*Taiwan/gi, zh ? "台灣的 $1 倍" : "$1 times Taiwan")
    .replace(/約為台灣的\s*(\d+(?:\.\d+)?)\s*倍小/g, "比台灣小 $1 倍")
    .replace(/約為台灣的\s*(\d+(?:\.\d+)?)\s*倍/g, "台灣的 $1 倍")
    .replace(/km²/g, zh ? "平方公里" : "square kilometers")
    .replace(/\$(\d+(?:\.\d+)?)\s+trillion/gi, "$1 trillion dollars")
    .replace(/\$(\d+(?:\.\d+)?)\s+billion/gi, "$1 billion dollars")
    .replace(/\$(\d+(?:\.\d+)?)\s+million/gi, "$1 million dollars")
    .replace(/US\$/g, zh ? "美元 " : "US dollars ")
    .replace(/\$/g, zh ? "美元 " : " dollars ")
    .replace(/\s+/g, " ")
    .trim();
}

export function splitSentences(text) {
  const held = [];
  let raw = String(text || "").replace(/\s+/g, " ").trim();
  if (!raw) return [];
  raw = raw.replace(/\d+\.\d+/g, (match) => {
    held.push(match);
    return `§${held.length - 1}§`;
  });
  raw = raw.replace(/\b(?:Mr|Mrs|Ms|Dr|St|Jr|Sr|vs|etc|e\.g|i\.e)\./gi, (match) => {
    held.push(match);
    return `§${held.length - 1}§`;
  });
  const parts = raw.split(/(?<=[。！？；!?]|[.!?](?=\s|$))/);
  return parts
    .map((part) => part.replace(/§(\d+)§/g, (_, id) => held[Number(id)] || "").trim())
    .filter(Boolean);
}

export function paintSpeechChrome() {
  document.querySelectorAll(".learn-sentence.is-speaking").forEach((node) => node.classList.remove("is-speaking"));
  document.querySelectorAll("[data-listen-section]").forEach((node) => {
    node.classList.toggle("is-reading", active && node.dataset.listenSection === section);
  });
  if (active && activeId) {
    const node = document.querySelector(`[data-sentence="${CSS.escape(activeId)}"]`);
    if (node) {
      node.classList.add("is-speaking");
      node.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
  }
  document.querySelectorAll("[data-listen-bar]").forEach((bar) => {
    bar.hidden = !active;
  });
  document.querySelectorAll("[data-listen-pause]").forEach((pause) => {
    pause.textContent = paused ? pause.dataset.resumeLabel : pause.dataset.pauseLabel;
  });
}

function speakNext() {
  const engine = synth();
  if (!engine || index >= queue.length) {
    stopLearnSpeech();
    return;
  }
  const item = queue[index];
  section = item.section || "";
  activeId = item.id || "";
  paintSpeechChrome();
  const utterance = new SpeechSynthesisUtterance(normalizeSpeech(item.text));
  utterance.lang = getLocale() === "zh-TW" ? "zh-TW" : "en-US";
  utterance.rate = rate;
  const voice = pickVoice();
  if (voice) utterance.voice = voice;
  utterance.onend = () => {
    if (!active) return;
    index += 1;
    speakNext();
  };
  utterance.onerror = () => {
    if (!active) return;
    index += 1;
    speakNext();
  };
  engine.speak(utterance);
}

function expandQueue(items) {
  const sentences = [];
  for (const item of items || []) {
    if (item?.id && item?.text && !item.sentences) {
      sentences.push({ id: item.id, section: item.section || "", text: item.text });
      continue;
    }
    const parts = item?.sentences?.length ? item.sentences : splitSentences(item?.text);
    parts.forEach((part, i) => {
      const text = typeof part === "string" ? part : part.text;
      if (!text) return;
      sentences.push({
        id: (typeof part === "object" && part.id) || item.ids?.[i] || `${item.section || "s"}-${sentences.length}`,
        section: item.section || "",
        text,
      });
    });
  }
  return sentences;
}

export function startLearnSpeech(items) {
  const engine = synth();
  if (!engine) return false;
  ensureVoices();
  stopLearnSpeech();
  queue = expandQueue(items);
  if (!queue.length) return false;
  index = 0;
  active = true;
  paused = false;
  speakNext();
  return true;
}

export function pauseLearnSpeech() {
  const engine = synth();
  if (!engine || !active) return;
  if (paused) {
    engine.resume();
    paused = false;
  } else {
    engine.pause();
    paused = true;
  }
  paintSpeechChrome();
}

export function stopLearnSpeech() {
  const engine = synth();
  active = false;
  paused = false;
  queue = [];
  index = 0;
  section = "";
  activeId = "";
  try {
    engine?.cancel();
  } catch {
    /* ignore */
  }
  paintSpeechChrome();
}

export function setLearnSpeechRate(next) {
  const value = Number(next);
  rate = RATES.includes(value) ? value : 1;
  if (active) {
    const remaining = queue.slice(index);
    startLearnSpeech(remaining);
  }
}

export function learnSpeechState() {
  return { active, paused, rate, section, activeId, available: speechAvailable() };
}

export function bindLearnSpeech(root) {
  if (!root || root.dataset.speechBound) return;
  root.dataset.speechBound = "1";
  root.addEventListener("click", (event) => {
    const pause = event.target.closest("[data-listen-pause]");
    if (pause) {
      pauseLearnSpeech();
      return;
    }
    const stop = event.target.closest("[data-listen-stop]");
    if (stop) stopLearnSpeech();
  });
  root.addEventListener("change", (event) => {
    const select = event.target.closest("[data-listen-speed]");
    if (select) setLearnSpeechRate(select.value);
  });
}

ensureVoices();
