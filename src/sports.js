import { asset, escapeHtml } from "./format.js";
import { getLocale } from "./i18n.js";
import { bindLearnSpeech, paintSpeechChrome, speechAvailable, splitSentences, startLearnSpeech, stopLearnSpeech } from "./learn-speech.js";
import { createSportsMap, fitSportsStadiums, flySportsStadium, paintSportsMarkers, resizeSportsMap, setSportsPick } from "./sports-map.js";

const LEAGUES = ["MLB", "NPB", "KBO", "CPBL"];
const TEXT = {
  en: {
    sports: "Sports",
    baseball: "Baseball",
    later: "More sports can be added here later.",
    allLeagues: "All leagues",
    stadiums: "Home stadiums",
    teams: "teams",
    parks: "stadiums",
    opened: "Opened",
    capacity: "Capacity",
    surface: "Surface",
    roof: "Roof",
    city: "City",
    league: "League",
    team: "Team",
    grass: "Grass",
    artificial: "Artificial turf",
    mixed: "Grass and clay",
    open: "Open air",
    dome: "Fixed roof",
    retractable: "Retractable roof",
    unknown: "Not listed",
    secondary: "Secondary or shared home",
    listen: "Listen",
    pause: "Pause",
    resume: "Resume",
    stop: "Stop",
    explore: "Open 3D and Street View",
    photoCredit: "Photo: Wikipedia / Wikimedia",
    source: "Source",
    pick: "Choose a stadium from the list or the map.",
    loading: "Loading baseball stadiums…",
    fail: "Baseball stadium data could not be loaded.",
  },
  "zh-TW": {
    sports: "運動",
    baseball: "棒球",
    later: "之後可以在這裡加入其他運動。",
    allLeagues: "全部聯盟",
    stadiums: "主場球場",
    teams: "隊",
    parks: "座球場",
    opened: "啟用",
    capacity: "容量",
    surface: "場地",
    roof: "屋頂",
    city: "城市",
    league: "聯盟",
    team: "球隊",
    grass: "天然草皮",
    artificial: "人工草皮",
    mixed: "草皮與紅土",
    open: "露天",
    dome: "固定屋頂",
    retractable: "可開闔屋頂",
    unknown: "資料未列",
    secondary: "第二主場或共用主場",
    listen: "朗讀",
    pause: "暫停",
    resume: "繼續",
    stop: "停止",
    explore: "看 3D 與街景",
    photoCredit: "照片：維基百科／維基共享資源",
    source: "資料來源",
    pick: "從清單或地圖選一座球場。",
    loading: "正在載入棒球場資料…",
    fail: "無法載入棒球場資料。",
  },
};

let data = null;
let mounted = false;
let leagueFilter = "";
let selectedId = "";
let onExplore = null;
const photoCache = new Map();

function zh() {
  return getLocale() === "zh-TW";
}

function tx(key) {
  const locale = zh() ? "zh-TW" : "en";
  return TEXT[locale][key] ?? TEXT.en[key] ?? key;
}

function stadiumName(stadium) {
  return zh() ? stadium.nameZh || stadium.name : stadium.name;
}

function teamName(team) {
  return zh() ? team.nameZh || team.name : team.name;
}

function label(kind, value) {
  if (!value) return tx("unknown");
  return tx(value) || value;
}

async function loadData() {
  if (data) return data;
  const response = await fetch(asset("data/baseball.json"));
  if (!response.ok) throw new Error("baseball");
  data = await response.json();
  return data;
}

function visibleStadiums() {
  return (data?.stadiums || []).filter((stadium) => !leagueFilter || stadium.league === leagueFilter);
}

function teamsFor(stadium) {
  return (data?.teams || []).filter((team) => stadium.teamIds.includes(team.id));
}

function sentenceHtml(text) {
  return splitSentences(text)
    .map((sentence, index) => `<span class="learn-sentence" data-sentence="stadium-${index}">${escapeHtml(sentence)}</span>`)
    .join(" ");
}

async function loadPhoto(stadium) {
  if (photoCache.has(stadium.id)) return photoCache.get(stadium.id);
  let src = "";
  try {
    const params = new URLSearchParams({
      action: "query",
      format: "json",
      origin: "*",
      redirects: "1",
      titles: stadium.wiki,
      prop: "pageimages",
      pithumbsize: "640",
    });
    const response = await fetch(`https://${stadium.wikiHost || "en.wikipedia.org"}/w/api.php?${params}`);
    const payload = await response.json();
    const page = Object.values(payload?.query?.pages || {})[0];
    src = page?.thumbnail?.source || "";
  } catch {
    src = "";
  }
  photoCache.set(stadium.id, src);
  return src;
}

function listHtml() {
  const teams = data.teams.filter((team) => !leagueFilter || team.league === leagueFilter);
  return LEAGUES.filter((league) => !leagueFilter || league === leagueFilter)
    .map((league) => {
      const leagueTeams = teams.filter((team) => team.league === league);
      return `
        <section class="sports-league">
          <h3>${escapeHtml(league)} <span>${leagueTeams.length} ${escapeHtml(tx("teams"))}</span></h3>
          ${leagueTeams
            .map((team) => {
              const primary = data.stadiums.find((stadium) => stadium.id === team.stadiumId);
              const extras = (team.secondaryIds || [])
                .map((id) => data.stadiums.find((stadium) => stadium.id === id))
                .filter(Boolean);
              return `
                <div class="sports-team">
                  <button type="button" data-stadium="${escapeHtml(team.stadiumId)}">${escapeHtml(teamName(team))}</button>
                  <button type="button" class="sports-park" data-stadium="${escapeHtml(team.stadiumId)}">${escapeHtml(primary ? stadiumName(primary) : "")}</button>
                  ${extras
                    .map((stadium) => `<button type="button" class="sports-park is-secondary" data-stadium="${escapeHtml(stadium.id)}">${escapeHtml(stadiumName(stadium))}</button>`)
                    .join("")}
                </div>
              `;
            })
            .join("")}
        </section>
      `;
    })
    .join("");
}

function detailHtml(stadium) {
  if (!stadium) return `<p class="sports-empty">${escapeHtml(tx("pick"))}</p>`;
  const teams = teamsFor(stadium).map(teamName).join(zh() ? "、" : ", ");
  const intro = zh() ? stadium.introZh : stadium.introEn;
  const note = zh() ? stadium.noteZh : stadium.noteEn;
  return `
    <article class="sports-card" data-listen-section="stadium">
      <p class="sports-kicker">${escapeHtml(stadium.league)} · ${escapeHtml(stadium.secondary ? tx("secondary") : tx("stadiums"))}</p>
      <h2>${escapeHtml(stadiumName(stadium))}</h2>
      <p class="sports-teams">${escapeHtml(teams)}</p>
      <div class="sports-photo" data-stadium-photo="${escapeHtml(stadium.id)}" hidden></div>
      <dl class="sports-facts">
        <div><dt>${escapeHtml(tx("city"))}</dt><dd>${escapeHtml(zh() ? stadium.cityZh : stadium.city)}</dd></div>
        <div><dt>${escapeHtml(tx("opened"))}</dt><dd>${escapeHtml(stadium.opened || tx("unknown"))}</dd></div>
        <div><dt>${escapeHtml(tx("capacity"))}</dt><dd>${escapeHtml(stadium.capacity ? stadium.capacity.toLocaleString(zh() ? "zh-Hant-TW" : "en") : tx("unknown"))}</dd></div>
        <div><dt>${escapeHtml(tx("surface"))}</dt><dd>${escapeHtml(label("surface", stadium.surface))}</dd></div>
        <div><dt>${escapeHtml(tx("roof"))}</dt><dd>${escapeHtml(label("roof", stadium.roof))}</dd></div>
      </dl>
      ${note ? `<p class="sports-note">${escapeHtml(note)}</p>` : ""}
      <p>${sentenceHtml(intro)}</p>
      <div class="learn-listen-bar" data-listen-bar hidden>
        <button type="button" data-listen-pause data-pause-label="${escapeHtml(tx("pause"))}" data-resume-label="${escapeHtml(tx("resume"))}">${escapeHtml(tx("pause"))}</button>
        <button type="button" data-listen-stop>${escapeHtml(tx("stop"))}</button>
      </div>
      <div class="sports-actions">
        <button type="button" data-stadium-listen ${speechAvailable() ? "" : "hidden"}>🔊 ${escapeHtml(tx("listen"))}</button>
        <button type="button" data-stadium-explore>${escapeHtml(tx("explore"))}</button>
      </div>
      <a class="sports-source" href="${escapeHtml(stadium.sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("source"))}: ${escapeHtml(stadium.wiki)}</a>
    </article>
  `;
}

function render() {
  const root = document.querySelector("#sports-view");
  if (!root || !data) return;
  root.querySelector("[data-sports-title]").textContent = tx("baseball");
  root.querySelector("[data-sports-later]").textContent = tx("later");
  root.querySelector("[data-sports-filters]").innerHTML = [`<button type="button" data-league="" class="${leagueFilter ? "" : "is-on"}">${escapeHtml(tx("allLeagues"))}</button>`]
    .concat(LEAGUES.map((league) => `<button type="button" data-league="${league}" class="${leagueFilter === league ? "is-on" : ""}">${league}</button>`))
    .join("");
  root.querySelector("[data-sports-list]").innerHTML = listHtml();
  const stadium = data.stadiums.find((item) => item.id === selectedId) || null;
  root.querySelector("[data-sports-detail]").innerHTML = detailHtml(stadium);
  paintSportsMarkers(visibleStadiums(), selectedId);
  bind(root);
  paintSpeechChrome();
  if (stadium) void paintPhoto(stadium);
  else fitSportsStadiums(visibleStadiums());
}

async function paintPhoto(stadium) {
  const host = document.querySelector(`[data-stadium-photo="${stadium.id}"]`);
  if (!host) return;
  const src = await loadPhoto(stadium);
  if (!src || !document.querySelector(`[data-stadium-photo="${stadium.id}"]`)) return;
  host.hidden = false;
  host.innerHTML = `<img src="${escapeHtml(src)}" alt="" /><span>${escapeHtml(tx("photoCredit"))}</span>`;
}

function openStadium(id, fly = true) {
  const stadium = data?.stadiums.find((item) => item.id === id);
  if (!stadium) return;
  selectedId = id;
  if (leagueFilter && stadium.league !== leagueFilter) leagueFilter = stadium.league;
  const hash = `#/sports/baseball/${encodeURIComponent(id)}`;
  if (window.location.hash !== hash) history.replaceState(null, "", hash);
  render();
  if (fly) flySportsStadium(stadium);
  document.querySelector("[data-sports-detail]")?.scrollIntoView({ block: "nearest" });
}

function bind(root) {
  root.querySelectorAll("[data-league]").forEach((button) => {
    button.addEventListener("click", () => {
      leagueFilter = button.dataset.league || "";
      render();
    });
  });
  root.querySelectorAll("[data-stadium]").forEach((button) => {
    button.addEventListener("click", () => openStadium(button.dataset.stadium));
  });
  root.querySelector("[data-stadium-listen]")?.addEventListener("click", () => {
    const stadium = data.stadiums.find((item) => item.id === selectedId);
    if (!stadium) return;
    const intro = zh() ? stadium.introZh : stadium.introEn;
    startLearnSpeech(splitSentences(intro).map((text, index) => ({ id: `stadium-${index}`, section: "stadium", text })));
  });
  root.querySelector("[data-stadium-explore]")?.addEventListener("click", () => {
    const stadium = data.stadiums.find((item) => item.id === selectedId);
    if (!stadium) return;
    stopLearnSpeech();
    onExplore?.(stadium);
  });
}

export async function mountSports(options = {}) {
  onExplore = options.onExplore || onExplore;
  const root = document.querySelector("#sports-view");
  if (!root) return;
  if (!mounted) {
    mounted = true;
    root.innerHTML = `
      <div class="sports-shell">
        <aside class="sports-side">
          <div class="sports-head">
            <p class="sports-kicker">${escapeHtml(tx("sports"))}</p>
            <h2 data-sports-title></h2>
            <p data-sports-later></p>
          </div>
          <div class="sports-filters" data-sports-filters></div>
          <div class="sports-detail" data-sports-detail></div>
          <div class="sports-list" data-sports-list></div>
        </aside>
        <div class="sports-map-wrap"><div id="sports-map"></div></div>
      </div>
    `;
    bindLearnSpeech(root);
    setSportsPick((id) => openStadium(id));
  }
  if (!data) {
    root.querySelector("[data-sports-list]").innerHTML = `<p>${escapeHtml(tx("loading"))}</p>`;
    try {
      await loadData();
    } catch {
      root.querySelector("[data-sports-list]").innerHTML = `<p>${escapeHtml(tx("fail"))}</p>`;
      return;
    }
  }
  createSportsMap(document.querySelector("#sports-map"));
  render();
  requestAnimationFrame(() => resizeSportsMap());
}

export function showSports(stadiumId) {
  const root = document.querySelector("#sports-view");
  if (root) root.hidden = false;
  void mountSports().then(() => {
    if (stadiumId) openStadium(stadiumId, true);
    else {
      selectedId = "";
      render();
    }
  });
}

export function hideSports() {
  stopLearnSpeech();
  const root = document.querySelector("#sports-view");
  if (root) root.hidden = true;
}

export function refreshSports() {
  if (!document.querySelector("#sports-view") || document.querySelector("#sports-view").hidden) return;
  render();
  resizeSportsMap();
}
