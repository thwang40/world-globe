import { getLocale } from "./i18n.js";

const RATES = [0.85, 1, 1.25];

let queue = [];
let index = 0;
let rate = 1;
let active = false;
let paused = false;
let section = "";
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
    .replace(/US\$/g, zh ? "美元 " : "US dollars ")
    .replace(/\$/g, zh ? "美元 " : " dollars ")
    .replace(/\s+/g, " ")
    .trim();
}

function paintSpeechChrome() {
  document.querySelectorAll("[data-listen-section]").forEach((node) => {
    node.classList.toggle("is-reading", active && node.dataset.listenSection === section);
  });
  const bar = document.querySelector("#learn-listen-bar");
  if (bar) bar.hidden = !active;
  const pause = document.querySelector("[data-listen-pause]");
  if (pause) pause.textContent = paused ? pause.dataset.resumeLabel : pause.dataset.pauseLabel;
}

function speakNext() {
  const engine = synth();
  if (!engine || index >= queue.length) {
    stopLearnSpeech();
    return;
  }
  const item = queue[index];
  section = item.section;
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

export function startLearnSpeech(items) {
  const engine = synth();
  if (!engine) return false;
  ensureVoices();
  stopLearnSpeech();
  queue = (items || []).filter((item) => item?.text);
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
  return { active, paused, rate, section, available: speechAvailable() };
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
