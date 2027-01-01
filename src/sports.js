import { asset, escapeHtml } from "./format.js";
import { getLocale, t } from "./i18n.js";
import { bindPanelSplit } from "./panel-split.js";
import { bindLearnSpeech, paintSpeechChrome, speechAvailable, splitSentences, startLearnSpeech, stopLearnSpeech } from "./learn-speech.js";
import { countryLabel, getSportConfig, sportText } from "./sports-config.js";
import {
  createSportsMap,
  fitSportsStadiums,
  flySportsStadium,
  paintSportsMarkers,
  resizeSportsMap,
  setSportsMarkerColors,
  setSportsPick,
} from "./sports-map.js";

const caches = Object.create(null);
let unbindSportsSplit = null;
const state = {
  sportId: "baseball",
  leagueFilter: "",
  tennisTour: "ATP",
  golfTour: "PGA",
  yearFilter: "",
  selectedId: "",
  mounted: false,
  onExplore: null,
};

function cfg() {
  return getSportConfig(state.sportId);
}

function data() {
  return caches[state.sportId];
}

function zh() {
  return getLocale() === "zh-TW";
}

function tx(key) {
  return sportText(state.sportId, key, getLocale());
}

function isRacingSport() {
  return state.sportId === "f1" || state.sportId === "motogp";
}

function venueWord() {
  if (isRacingSport()) return tx("circuits");
  if (state.sportId === "golf") return tx("courses");
  if (state.sportId === "horseracing") return tx("racecourses");
  if (state.sportId === "cycling") return tx("cyclingPoint");
  if (state.sportId === "badminton") return tx("venues");
  if (state.sportId === "marathon") return tx("coursePoints");
  if (state.sportId === "sumo") return tx("sumoVenues");
  if (state.sportId === "hosts") return tx("hostCities");
  if (state.sportId === "winter") return tx("winterVenues");
  return ["basketball", "nhl", "volleyball", "combat", "esports"].includes(state.sportId) ? tx("arenas") : tx("stadiums");
}

function venueCountWord() {
  if (state.sportId === "horseracing") return tx("venues");
  return ["basketball", "nhl", "volleyball"].includes(state.sportId) ? tx("venues") : tx("parks");
}

function pickMessage() {
  if (state.sportId === "f1") return tx("pickCircuit");
  if (state.sportId === "motogp") return tx("pickMotogp");
  if (state.sportId === "tennis" || state.sportId === "tabletennis") return tx(state.sportId === "tabletennis" ? "pickTabletennis" : "pickVenue");
  if (state.sportId === "nfl") return tx("pickNfl");
  if (state.sportId === "nhl") return tx("pickNhl");
  if (state.sportId === "volleyball") return tx("pickVolleyball");
  if (state.sportId === "golf") return tx("pickGolf");
  if (state.sportId === "cricket") return tx("pickCricket");
  if (state.sportId === "rugby") return tx("pickRugby");
  if (state.sportId === "combat") return tx("pickCombat");
  if (state.sportId === "cycling") return tx("pickCycling");
  if (state.sportId === "marathon") return tx("pickMarathon");
  if (state.sportId === "badminton") return tx("pickBadminton");
  if (state.sportId === "sumo") return tx("pickSumo");
  if (state.sportId === "hosts") return tx("pickHosts");
  if (state.sportId === "esports") return tx("pickEsports");
  if (state.sportId === "horseracing") return tx("pickHorseracing");
  if (state.sportId === "winter") return tx("pickWinter");
  return state.sportId === "basketball" ? tx("pickArena") : tx("pickStadium");
}

function loadingMessage() {
  if (state.sportId === "basketball") return tx("loadingBasketball");
  if (state.sportId === "football") return tx("loadingFootball");
  if (state.sportId === "f1") return tx("loadingF1");
  if (state.sportId === "motogp") return tx("loadingMotogp");
  if (state.sportId === "tennis") return tx("loadingTennis");
  if (state.sportId === "tabletennis") return tx("loadingTabletennis");
  if (state.sportId === "nfl") return tx("loadingNfl");
  if (state.sportId === "nhl") return tx("loadingNhl");
  if (state.sportId === "volleyball") return tx("loadingVolleyball");
  if (state.sportId === "golf") return tx("loadingGolf");
  if (state.sportId === "cricket") return tx("loadingCricket");
  if (state.sportId === "rugby") return tx("loadingRugby");
  if (state.sportId === "combat") return tx("loadingCombat");
  if (state.sportId === "cycling") return tx("loadingCycling");
  if (state.sportId === "marathon") return tx("loadingMarathon");
  if (state.sportId === "badminton") return tx("loadingBadminton");
  if (state.sportId === "sumo") return tx("loadingSumo");
  if (state.sportId === "hosts") return tx("loadingHosts");
  if (state.sportId === "esports") return tx("loadingEsports");
  if (state.sportId === "horseracing") return tx("loadingHorseracing");
  if (state.sportId === "winter") return tx("loadingWinter");
  return tx("loadingBaseball");
}

function failMessage() {
  if (state.sportId === "basketball") return tx("failBasketball");
  if (state.sportId === "football") return tx("failFootball");
  if (state.sportId === "f1") return tx("failF1");
  if (state.sportId === "motogp") return tx("failMotogp");
  if (state.sportId === "tennis") return tx("failTennis");
  if (state.sportId === "tabletennis") return tx("failTabletennis");
  if (state.sportId === "nfl") return tx("failNfl");
  if (state.sportId === "nhl") return tx("failNhl");
  if (state.sportId === "volleyball") return tx("failVolleyball");
  if (state.sportId === "golf") return tx("failGolf");
  if (state.sportId === "cricket") return tx("failCricket");
  if (state.sportId === "rugby") return tx("failRugby");
  if (state.sportId === "combat") return tx("failCombat");
  if (state.sportId === "cycling") return tx("failCycling");
  if (state.sportId === "marathon") return tx("failMarathon");
  if (state.sportId === "badminton") return tx("failBadminton");
  if (state.sportId === "sumo") return tx("failSumo");
  if (state.sportId === "hosts") return tx("failHosts");
  if (state.sportId === "esports") return tx("failEsports");
  if (state.sportId === "horseracing") return tx("failHorseracing");
  if (state.sportId === "winter") return tx("failWinter");
  return tx("failBaseball");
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

async function loadData(sportId) {
  if (caches[sportId]) return caches[sportId];
  const config = getSportConfig(sportId);
  const response = await fetch(asset(config.dataPath));
  if (!response.ok) throw new Error(sportId);
  caches[sportId] = await response.json();
  return caches[sportId];
}

const NHL_FILTER_LABELS = {
  en: {
    Atlantic: "Atlantic Division",
    Metropolitan: "Metropolitan Division",
    Central: "Central Division",
    Pacific: "Pacific Division",
  },
  "zh-TW": {
    Atlantic: "大西洋區",
    Metropolitan: "大都會區",
    Central: "中央區",
    Pacific: "太平洋區",
  },
};

function filterLabel(id) {
  if (!id) return tx("allLeagues");
  if (state.sportId === "nhl" && NHL_FILTER_LABELS.en[id]) {
    const lang = zh() ? "zh-TW" : "en";
    return NHL_FILTER_LABELS[lang][id] || NHL_FILTER_LABELS.en[id];
  }
  return tx(id) || id;
}

function tennisTour() {
  return state.tennisTour === "WTA" ? "WTA" : "ATP";
}

function tennisTeamInTour(team, tour = tennisTour()) {
  const tags = team.filterTags || [];
  if (team.league === "GrandSlam") return true;
  if (team.league === "Finals") {
    return tour === "ATP" ? team.id.includes("atp") : team.id.includes("wta");
  }
  if (team.league === "Tour1000") {
    return tour === "ATP" ? tags.includes("AtpMasters1000") : tags.includes("Wta1000");
  }
  return false;
}

function golfTour() {
  const t = state.golfTour;
  if (t === "LPGA" || t === "DPWorld") return t;
  return "PGA";
}

function golfTeamInTour(team, tour = golfTour()) {
  return (team.filterTags || []).includes(tour);
}

function teamEventDates(team) {
  if (state.sportId === "tennis" && team.datesByTour?.[tennisTour()]) {
    const d = team.datesByTour[tennisTour()];
    return { eventStart: d.eventStart, eventEnd: d.eventEnd };
  }
  if (state.sportId === "golf" && team.datesByTour?.[golfTour()]) {
    const d = team.datesByTour[golfTour()];
    return { eventStart: d.eventStart, eventEnd: d.eventEnd };
  }
  return { eventStart: team.eventStart, eventEnd: team.eventEnd };
}

function teamMatches(team, filter = state.leagueFilter) {
  if (state.sportId === "tennis" && !tennisTeamInTour(team)) return false;
  if (state.sportId === "golf" && !golfTeamInTour(team)) return false;
  if (state.sportId === "hosts" && state.yearFilter) {
    const year = String(team.year || "");
    const tags = team.filterTags || [];
    if (year !== state.yearFilter && !tags.includes(state.yearFilter)) return false;
  }
  if (!filter) return true;
  const tags = team.filterTags || [];
  return team.league === filter || team.conference === filter || tags.includes(filter);
}

function teamsFor(stadium) {
  const payload = data();
  return (payload?.teams || []).filter((team) => stadium.teamIds.includes(team.id));
}

function stadiumGroup(stadium) {
  const conferences = [...new Set(teamsFor(stadium).map((team) => team.conference).filter(Boolean))];
  if (conferences.length === 1) return conferences[0];
  return stadium.league;
}

function visibleStadiums() {
  const payload = data();
  return (payload?.stadiums || [])
    .filter((stadium) => teamsFor(stadium).some((team) => teamMatches(team)))
    .map((stadium) => ({ ...stadium, group: stadiumGroup(stadium) }));
}

function teamLeagueLabel(team) {
  if (
    state.sportId === "golf" ||
    state.sportId === "hosts" ||
    state.sportId === "cricket" ||
    state.sportId === "rugby" ||
    state.sportId === "combat" ||
    state.sportId === "cycling" ||
    state.sportId === "marathon" ||
    state.sportId === "esports" ||
    state.sportId === "badminton" || state.sportId === "sumo" || state.sportId === "horseracing" || state.sportId === "winter"
  ) {
    if (state.sportId === "sumo" && team.bashoLeague) return filterLabel(team.bashoLeague);
    return filterLabel(team.league);
  }
  // Volleyball league ids are not display names, and division labels already name the league.
  if (state.sportId === "volleyball") return filterLabel(team.conference || team.league);
  return team.conference ? `${team.league} · ${filterLabel(team.conference)}` : team.league;
}

function stadiumLeagueLabel(stadium) {
  const teams = teamsFor(stadium);
  const labels = [...new Set(teams.map(teamLeagueLabel))];
  return labels.join(zh() ? "、" : " · ") || stadium.league;
}

const VENUE_DETAIL_SECTIONS = [
  ["venueHistory", "history"],
  ["venueArchitecture", "architecture"],
  ["venueMoments", "moments"],
  ["venueTeamStory", "team"],
  ["venueVisitTips", "visit"],
];

function sentenceHtml(text, idPrefix = "stadium") {
  return splitSentences(text)
    .map(
      (sentence, index) =>
        `<span class="learn-sentence" data-sentence="${escapeHtml(idPrefix)}-${index}">${escapeHtml(sentence)}</span>`,
    )
    .join(" ");
}

function speechPartsForStadium(stadium, includeStory) {
  const intro = zh() ? stadium.introZh : stadium.introEn;
  const parts = splitSentences(intro).map((text, index) => ({
    id: `stadium-${index}`,
    section: "stadium",
    text,
  }));
  const detail = stadium?.detail;
  if (!includeStory || !detail) return parts;
  for (const [, field] of VENUE_DETAIL_SECTIONS) {
    const body = zh() ? detail[`${field}Zh`] : detail[`${field}En`];
    if (!body?.trim()) continue;
    splitSentences(body).forEach((text, index) => {
      parts.push({ id: `story-${field}-${index}`, section: "stadium", text });
    });
  }
  return parts;
}

function photoCreditLine(photo) {
  const author = photo?.author || tx("unknown");
  const license = photo?.license || tx("unknown");
  return zh()
    ? `照片：${author} / ${license}，維基共享資源`
    : `Photo: ${author} / ${license}, Wikimedia Commons`;
}

function venuePhotoHtml(stadium) {
  if (!stadium?.wiki) return "";
  const photo = stadium.photo;
  if (!photo?.thumbUrl) {
    return `<div class="sports-photo is-placeholder" data-stadium-photo="${escapeHtml(stadium.id)}"><span>${escapeHtml(tx("photoMissing"))}</span></div>`;
  }
  return `
    <figure class="sports-photo" data-stadium-photo="${escapeHtml(stadium.id)}">
      <button type="button" class="sports-photo-open" data-photo-enlarge="${escapeHtml(photo.thumbUrl)}" aria-label="${escapeHtml(tx("photoEnlarge"))}">
        <img src="${escapeHtml(photo.thumbUrl)}" alt="${escapeHtml(stadiumName(stadium))}" loading="lazy" decoding="async" />
      </button>
      <figcaption>
        <a href="${escapeHtml(photo.filePage)}" target="_blank" rel="noopener noreferrer">${escapeHtml(photoCreditLine(photo))}</a>
      </figcaption>
    </figure>
  `;
}

function closePhotoLightbox() {
  document.querySelector("[data-photo-lightbox]")?.remove();
}

function openPhotoLightbox(src, alt) {
  closePhotoLightbox();
  const overlay = document.createElement("div");
  overlay.className = "sports-photo-lightbox";
  overlay.dataset.photoLightbox = "1";
  overlay.innerHTML = `
    <button type="button" class="sports-photo-lightbox-close" data-photo-close>${escapeHtml(tx("photoClose"))}</button>
    <img src="${escapeHtml(src)}" alt="${escapeHtml(alt || "")}" />
  `;
  overlay.addEventListener("click", (event) => {
    if (event.target === overlay || event.target.closest("[data-photo-close]")) closePhotoLightbox();
  });
  document.body.appendChild(overlay);
}

function teamLabel(team) {
  if (isRacingSport() && team.league === "Calendar" && team.round) {
    const gp = teamName(team);
    return zh() ? `第 ${team.round} 站 · ${gp}` : `R${team.round} · ${gp}`;
  }
  return teamName(team);
}

function listShowsEventDates() {
  return (
    state.sportId === "tennis" ||
    state.sportId === "tabletennis" ||
    state.sportId === "golf" ||
    state.sportId === "cycling" ||
    state.sportId === "marathon" ||
    state.sportId === "badminton" ||
    state.sportId === "horseracing" ||
    state.sportId === "hosts" ||
    state.sportId === "cricket" ||
    state.sportId === "rugby" ||
    state.sportId === "sumo" ||
    state.sportId === "winter" ||
    state.sportId === "esports"
  );
}

function teamCardMetaHtml(team, primary) {
  const bits = [];
  if (listShowsEventDates() && (teamEventDates(team).eventStart || team.datesUnannounced)) {
    bits.push(`<span class="sports-team-meta">${escapeHtml(formatEventRange(teamEventDates(team).eventStart, teamEventDates(team).eventEnd, team))}</span>`);
  }
  if (
    (state.sportId === "golf" || state.sportId === "badminton" || state.sportId === "tabletennis" || state.sportId === "esports") &&
    (primary?.venueUnannounced || team.venueUnannounced)
  ) {
    bits.push(`<span class="sports-team-meta">${escapeHtml(tx("venueUnannounced"))}</span>`);
  }
  if (state.sportId === "cycling" && primary && (primary.routeStatus === "partial" || primary.routeStatus === "unannounced")) {
    bits.push(
      `<span class="sports-team-meta">${escapeHtml(zh() ? primary.noteZh || tx("routeUnannounced") : primary.noteEn || tx("routeUnannounced"))}</span>`,
    );
  }
  return bits.join("");
}

function venueSubtitleHtml(stadium, title) {
  if (!stadium) return "";
  const venue = stadiumName(stadium);
  if (!venue || venue === title) return "";
  return `<span class="sports-team-venue">📍 ${escapeHtml(venue)}</span>`;
}

function teamBlock(team) {
  const payload = data();
  const config = cfg();
  const primary = payload.stadiums.find((stadium) => stadium.id === team.stadiumId);
  const extras = (team.secondaryIds || [])
    .map((id) => payload.stadiums.find((stadium) => stadium.id === id))
    .filter(Boolean);
  const shared = config.sharedVenueLeagues.includes(team.league) && !team.stadiumId;
  const selectedIds = new Set([team.stadiumId, ...(team.secondaryIds || [])].filter(Boolean));
  const selected = selectedIds.has(state.selectedId);
  const title = teamLabel(team);
  return `
    <div class="sports-team">
      ${
        shared
          ? `<div class="sports-team-card is-static">
               <span class="sports-team-name">${escapeHtml(teamName(team))}</span>
               <span class="sports-team-meta">${escapeHtml(tx("pbaNoHome"))}</span>
             </div>`
          : `<div class="sports-team-card${selected ? " is-on" : ""}">
               <button type="button" class="sports-team-main" data-stadium="${escapeHtml(team.stadiumId)}">
                 <span class="sports-team-name">${escapeHtml(title)}</span>
                 ${venueSubtitleHtml(primary, title)}
                 ${teamCardMetaHtml(team, primary)}
               </button>
               ${extras
                 .map(
                   (stadium) =>
                     `<button type="button" class="sports-team-extra${stadium.id === state.selectedId ? " is-on" : ""}" data-stadium="${escapeHtml(stadium.id)}">📍 ${escapeHtml(stadiumName(stadium))}</button>`,
                 )
                 .join("")}
             </div>`
      }
    </div>
  `;
}

function golfListHtml() {
  const payload = data();
  const tour = golfTour();
  const teams = payload.teams.filter((team) => golfTeamInTour(team, tour));
  const sectionsByTour = {
    PGA: ["MensMajor", "Players", "Signature", "CoSanction", "Playoffs", "RyderCup"],
    LPGA: ["WomensMajor", "LpgaTour"],
    DPWorld: ["MensMajor", "DpWorldTour", "RyderCup"],
  };
  const order = sectionsByTour[tour] || sectionsByTour.PGA;
  return order
    .map((league) => [league, teams.filter((team) => team.league === league)])
    .filter(([, group]) => group.length)
    .map(([league, group]) => leagueSection(league, group))
    .join("");
}

function tennisListHtml() {
  const payload = data();
  const tour = tennisTour();
  const teams = payload.teams.filter((team) => tennisTeamInTour(team, tour));
  const mastersKey = tour === "ATP" ? "AtpMasters1000" : "Wta1000";
  const sections = [
    ["GrandSlam", teams.filter((team) => team.league === "GrandSlam")],
    [mastersKey, teams.filter((team) => (team.filterTags || []).includes(mastersKey))],
    ["Finals", teams.filter((team) => team.league === "Finals")],
  ];
  return sections
    .filter(([, group]) => group.length)
    .map(([league, group]) => leagueSection(league, group))
    .join("");
}

function listHtml() {
  const payload = data();
  const config = cfg();
  if (state.sportId === "tennis") return tennisListHtml();
  if (state.sportId === "golf") return golfListHtml();
  const teams = payload.teams.filter((team) => teamMatches(team));
  const leagues = config.leagues.filter((league) => teams.some((team) => team.league === league));
  if (config.sharedVenueLeagues.includes("PBA") && leagues.includes("PBA")) {
    const pbaVenues = payload.stadiums.filter((s) => s.league === "PBA" && teamsFor(s).length);
    const other = leagues.filter((l) => l !== "PBA");
    const head = other
      .map((league) => leagueSection(league, teams.filter((t) => t.league === league)))
      .join("");
    const pbaBody = pbaVenues
      .map((stadium) => {
        const names = teamsFor(stadium)
          .map((t) => teamName(t))
          .join(zh() ? "、" : ", ");
        return `
          <div class="sports-team">
            <div class="sports-team-card${stadium.id === state.selectedId ? " is-on" : ""}">
              <button type="button" class="sports-team-main" data-stadium="${escapeHtml(stadium.id)}">
                <span class="sports-team-name">${escapeHtml(stadiumName(stadium))}</span>
                <span class="sports-team-venue">${escapeHtml(names)}</span>
              </button>
            </div>
          </div>
        `;
      })
      .join("");
    return `${head}
      <section class="sports-league">
        <h3>PBA <span>${teams.filter((t) => t.league === "PBA").length} ${escapeHtml(tx("teams"))}</span></h3>
        <p class="sports-note">${escapeHtml(tx("pbaNoHome"))}</p>
        ${pbaBody}
      </section>`;
  }
  return leagues.map((league) => leagueSection(league, teams.filter((team) => team.league === league))).join("");
}

function leagueSection(league, leagueTeams) {
  const config = cfg();
  const teamsWord = state.sportId === "volleyball" ? tx("volleyballTeams") : tx("teams");
  let ordered = leagueTeams;
  if (isRacingSport() && league === "Calendar") {
    ordered = [...leagueTeams].sort((a, b) => (a.round || 0) - (b.round || 0));
  } else if (
    (state.sportId === "f1" && league === "Constructors") ||
    (state.sportId === "motogp" && league === "Teams")
  ) {
    ordered = [...leagueTeams].sort((a, b) => a.name.localeCompare(b.name));
  } else if (state.sportId === "tennis" || state.sportId === "tabletennis" || state.sportId === "golf") {
    ordered = [...leagueTeams].sort(
      (a, b) =>
        (teamEventDates(a).eventEnd || "").localeCompare(teamEventDates(b).eventEnd || "") ||
        (teamEventDates(a).eventStart || "").localeCompare(teamEventDates(b).eventStart || ""),
    );
  } else if (state.sportId === "cricket" || state.sportId === "rugby" || state.sportId === "combat" || state.sportId === "esports") {
    ordered = [...leagueTeams].sort((a, b) => teamName(a).localeCompare(teamName(b)));
  } else if (state.sportId === "cycling") {
    ordered = [...leagueTeams].sort((a, b) => (a.eventStart || "").localeCompare(b.eventStart || "") || (a.round || 0) - (b.round || 0));
  } else if (state.sportId === "marathon" || state.sportId === "sumo" || state.sportId === "badminton" || state.sportId === "horseracing" || state.sportId === "winter") {
    ordered = [...leagueTeams].sort((a, b) => (a.eventStart || "").localeCompare(b.eventStart || ""));
  } else if (state.sportId === "hosts") {
    ordered = [...leagueTeams].sort((a, b) => (a.year || 0) - (b.year || 0));
  } else if ((state.sportId === "nfl" && league === "NFL") || (state.sportId === "nhl" && league === "NHL")) {
    ordered = [...leagueTeams].sort((a, b) => teamName(a).localeCompare(teamName(b)));
  }
  const conferences = config.conferences[league] || [];
  const body = conferences.length
    ? conferences
        .filter((conference) => ordered.some((team) => team.conference === conference))
        .map((conference) => {
          const groupTeams = ordered.filter((team) => team.conference === conference);
          return `
            <section class="sports-conference">
              <h4>${escapeHtml(filterLabel(conference))} <span>${groupTeams.length} ${escapeHtml(teamsWord)}</span></h4>
              ${groupTeams.map(teamBlock).join("")}
            </section>
          `;
        })
        .join("")
    : ordered.map(teamBlock).join("");
  let countLabel = teamsWord;
  if (isRacingSport() && league === "Calendar") {
    countLabel = zh() ? "場大獎賽" : "Grands Prix";
  } else if (state.sportId === "f1" && league === "Constructors") {
    countLabel = tx("constructorsCount");
  } else if (state.sportId === "motogp" && league === "Teams") {
    countLabel = tx("constructorsCount");
  } else if (state.sportId === "tennis" || state.sportId === "tabletennis") {
    countLabel = tx("events");
  } else if (state.sportId === "golf") {
    countLabel = ordered.length === 1 && !zh() ? "event" : tx("events");
  } else if (state.sportId === "cycling") {
    countLabel = tx("cyclingPoints");
  } else if (state.sportId === "marathon") {
    countLabel = tx("coursePoints");
  } else if (state.sportId === "badminton" || state.sportId === "sumo" || state.sportId === "horseracing" || state.sportId === "winter") {
    countLabel = tx("events");
  } else if (state.sportId === "hosts") {
    countLabel = ordered.length === 1 && !zh() ? "event" : tx("hostEvents");
  }
  return `
    <section class="sports-league">
      <h3>${escapeHtml(filterLabel(league))} <span>${ordered.length} ${escapeHtml(countLabel)}</span></h3>
      ${body}
    </section>
  `;
}

function formatRaceDate(iso) {
  if (!iso) return tx("unknown");
  try {
    return new Date(`${iso}T12:00:00Z`).toLocaleDateString(zh() ? "zh-TW" : "en", {
      year: "numeric",
      month: "short",
      day: "numeric",
      timeZone: "UTC",
    });
  } catch {
    return iso;
  }
}

function formatEventRange(start, end, team = null) {
  if (team?.datesUnannounced && !start && !end) return tx("datesUnannounced");
  if (!start && !end) return team?.datesUnannounced ? tx("datesUnannounced") : "";
  if (start && end && start !== end) {
    return `${formatRaceDate(start)} – ${formatRaceDate(end)}`;
  }
  return formatRaceDate(end || start);
}

function tennisFactsHtml(stadium, teams) {
  const t = teams[0];
  const surface = t?.surface || stadium.surface;
  const venueYear = stadium.venueOpened ?? stadium.opened;
  const eventSince = stadium.eventHereSince ?? venueYear;
  const showEventSince = eventSince != null && eventSince !== venueYear;
  return `
    <div><dt>${escapeHtml(tx("country"))}</dt><dd>${escapeHtml(countryLabel(stadium.country, getLocale()))}</dd></div>
    <div><dt>${escapeHtml(tx("surface"))}</dt><dd>${escapeHtml(label("surface", surface))}</dd></div>
    <div><dt>${escapeHtml(tx("mainCourt"))}</dt><dd>${escapeHtml(zh() ? stadium.mainCourtZh || stadium.mainCourt : stadium.mainCourt)}</dd></div>
    <div><dt>${escapeHtml(tx("capacity"))}</dt><dd>${escapeHtml(stadium.capacity ? stadium.capacity.toLocaleString(zh() ? "zh-Hant-TW" : "en") : tx("unknown"))}</dd></div>
    <div><dt>${escapeHtml(tx("venueOpened"))}</dt><dd>${escapeHtml(String(venueYear))}</dd></div>
    ${
      showEventSince
        ? `<div><dt>${escapeHtml(tx("eventHereSince"))}</dt><dd>${escapeHtml(String(eventSince))}</dd></div>`
        : ""
    }
    ${
      t?.eventStart
        ? `<div><dt>${escapeHtml(tx("eventDates"))}</dt><dd>${escapeHtml(formatEventRange(t.eventStart, t.eventEnd))}</dd></div>`
        : ""
    }
  `;
}

function marathonFactsHtml(stadium, teams) {
  const event = teams[0];
  const men = zh()
    ? `${stadium.courseRecordMen}（${stadium.courseRecordMenAthleteZh}，${stadium.courseRecordMenYear}）`
    : `${stadium.courseRecordMen} (${stadium.courseRecordMenAthlete}, ${stadium.courseRecordMenYear})`;
  const women = zh()
    ? `${stadium.courseRecordWomen}（${stadium.courseRecordWomenAthleteZh}，${stadium.courseRecordWomenYear}）`
    : `${stadium.courseRecordWomen} (${stadium.courseRecordWomenAthlete}, ${stadium.courseRecordWomenYear})`;
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["firstHeld", stadium.opened],
    ["marathonRaceDate", formatEventRange(event?.eventStart, event?.eventEnd)],
    ["distance", `${stadium.distanceKm} ${tx("km")}`],
    ["startPoint", zh() ? stadium.startNameZh : stadium.startName],
    ["finishPoint", zh() ? stadium.finishNameZh : stadium.finishName],
  ];
  const sourceLink = (url) =>
    url
      ? ` <a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("source"))}</a>`
      : "";
  return (
    rows
      .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value))}</dd></div>`)
      .join("") +
    `<div><dt>${escapeHtml(tx("courseRecordMen"))}</dt><dd>${escapeHtml(men)}${sourceLink(stadium.courseRecordMenSource)}</dd></div>` +
    `<div><dt>${escapeHtml(tx("courseRecordWomen"))}</dt><dd>${escapeHtml(women)}${sourceLink(stadium.courseRecordWomenSource)}</dd></div>`
  );
}

function sumoFactsHtml(stadium, teams) {
  const filtered = teams.filter((team) => teamMatches(team));
  const ordered = [...filtered].sort((a, b) => (a.eventStart || "").localeCompare(b.eventStart || ""));
  const dateLines = ordered
    .map((team) => {
      const label = filterLabel(team.bashoLeague || team.league);
      return `${label}: ${formatEventRange(team.eventStart, team.eventEnd)}`;
    })
    .join(zh() ? "；" : "; ");
  const cap = stadium.capacity ? stadium.capacity.toLocaleString(zh() ? "zh-Hant-TW" : "en") : tx("unknown");
  const capNote = zh() ? stadium.capacityNoteZh : stadium.capacityNoteEn;
  const capacityText = capNote && stadium.capacity ? `${cap} (${capNote})` : cap;
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["mainCourt", zh() ? stadium.mainCourtZh || stadium.mainCourt : stadium.mainCourt],
    ["capacity", capacityText],
    ["venueOpened", stadium.opened],
    ["eventHereSince", stadium.eventHereSince],
    ["bashoDates", dateLines],
  ];
  return rows
    .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value))}</dd></div>`)
    .join("");
}

function cyclingFactsHtml(stadium, teams) {
  const event = teams[0];
  const statusKey =
    stadium.routeStatus === "unannounced"
      ? "routeUnannounced"
      : stadium.routeStatus === "partial"
        ? "routePartial"
        : "routeAnnounced";
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["stageDate", formatEventRange(event?.eventStart, event?.eventEnd)],
    ["routeStatus", tx(statusKey)],
  ];
  if (stadium.elevationM) {
    rows.splice(2, 0, ["elevation", `${stadium.elevationM} ${zh() ? "公尺" : "m"}`]);
  }
  return rows
    .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value))}</dd></div>`)
    .join("");
}

function winterFactsHtml(stadium, teams) {
  const event = teams[0];
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["skiRun", zh() ? stadium.runNameZh || stadium.runName : stadium.runName],
    ["stageDate", formatEventRange(event?.eventStart, event?.eventEnd)],
  ];
  if (stadium.verticalDropM) {
    rows.splice(2, 0, ["verticalDrop", `${stadium.verticalDropM} ${zh() ? "公尺" : "m"}`]);
  }
  if (stadium.hillSize) {
    rows.splice(stadium.verticalDropM ? 3 : 2, 0, ["hillSize", stadium.hillSize]);
  }
  return rows
    .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value || tx("unknown")))}</dd></div>`)
    .join("");
}

function hostsFactsHtml(stadium, teams) {
  const years = [...new Set(teams.map((team) => team.year).filter(Boolean))].sort((a, b) => a - b);
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["hostYear", years.join(zh() ? "、" : ", ")],
    ["firstHeld", stadium.eventHereSince || stadium.opened],
  ];
  return rows
    .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value || tx("unknown")))}</dd></div>`)
    .join("");
}

function golfFactsHtml(stadium, teams) {
  const event = teams[0];
  const number = (value) => value.toLocaleString(zh() ? "zh-Hant-TW" : "en");
  const length = zh()
    ? `${number(stadium.lengthYards)} 碼（${number(stadium.lengthM)} 公尺；${stadium.lengthNoteZh}）`
    : `${number(stadium.lengthYards)} yd / ${number(stadium.lengthM)} m (${stadium.lengthNoteEn})`;
  const openedLabel = zh() ? stadium.openedLabelZh : stadium.openedLabelEn;
  const rows = [
    ["country", countryLabel(stadium.country, getLocale())],
    ["par", stadium.par],
    ["courseLength", length],
    ["designer", zh() ? stadium.designerZh : stadium.designer],
    ["courseOpened", stadium.openedUnknown ? openedLabel : stadium.opened],
    ["firstHeldHere", stadium.eventHereSince],
    ["tournamentDates", formatEventRange(event?.eventStart, event?.eventEnd)],
  ];
  return rows
    .map(([key, value]) => `<div><dt>${escapeHtml(tx(key))}</dt><dd>${escapeHtml(String(value))}</dd></div>`)
    .join("");
}

function f1FactsHtml(stadium, teams) {
  const cal = teams.find((team) => team.league === "Calendar");
  const rows = [];
  rows.push(
    `<div><dt>${escapeHtml(tx("country"))}</dt><dd>${escapeHtml(countryLabel(stadium.country, getLocale()))}</dd></div>`,
  );
  if (cal) {
    rows.push(
      `<div><dt>${escapeHtml(tx("round"))}</dt><dd>${escapeHtml(String(cal.round))}</dd></div>`,
      `<div><dt>${escapeHtml(tx("raceDate"))}</dt><dd>${escapeHtml(formatRaceDate(cal.raceEnd))}</dd></div>`,
    );
    if (cal.sprint) {
      rows.push(`<div><dt>${escapeHtml(tx("sprint"))}</dt><dd>${escapeHtml(zh() ? "是" : "Yes")}</dd></div>`);
    }
  }
  if (stadium.league === "Calendar") {
    const lapLabel = zh() ? stadium.lapRecordZh || stadium.lapRecord : stadium.lapRecord;
    const lapSrc = stadium.lapRecordSource
      ? ` <a href="${escapeHtml(stadium.lapRecordSource)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("source"))}</a>`
      : "";
    rows.push(
      `<div><dt>${escapeHtml(tx("length"))}</dt><dd>${escapeHtml(`${stadium.lengthKm} ${tx("km")}`)}</dd></div>`,
      `<div><dt>${escapeHtml(tx("corners"))}</dt><dd>${escapeHtml(String(stadium.corners))}</dd></div>`,
      `<div><dt>${escapeHtml(tx("lapRecord"))}</dt><dd>${escapeHtml(lapLabel)}${lapSrc}</dd></div>`,
      `<div><dt>${escapeHtml(tx("firstGp"))}</dt><dd>${escapeHtml(String(stadium.firstGp || stadium.opened))}</dd></div>`,
    );
  } else {
    rows.push(
      `<div><dt>${escapeHtml(tx("opened"))}</dt><dd>${escapeHtml(stadium.opened || tx("unknown"))}</dd></div>`,
    );
  }
  return rows.join("");
}

function youtubeSearchQuery(stadium) {
  const name = stadium?.name || "";
  const lower = name.toLowerCase();
  if (state.sportId === "f1" || state.sportId === "motogp") {
    return /circuit|autodromo|ring|park|monaco/.test(lower) ? `${name} tour` : `${name} circuit tour`;
  }
  if (state.sportId === "golf") return `${name} golf course tour`;
  if (state.sportId === "horseracing") return `${name} tour`;
  if (state.sportId === "cycling" || state.sportId === "marathon") return `${name} course tour`;
  if (/stadium|arena|park|ground|dome|field|centre|center|garden|coliseum|ballpark/.test(lower)) {
    return `${name} tour`;
  }
  return `${name} stadium tour`;
}

function venueVideoHtml(stadium) {
  const query = youtubeSearchQuery(stadium);
  const searchUrl = `https://www.youtube.com/results?search_query=${encodeURIComponent(query)}`;
  const video = stadium?.video;
  const embed = video?.videoId
    ? `
      <div class="sports-video-embed" data-video-embed="${escapeHtml(video.videoId)}">
        <button type="button" class="sports-video-play" data-video-play="${escapeHtml(video.videoId)}" aria-label="${escapeHtml(tx("videoPlay"))}">
          <img src="https://i.ytimg.com/vi/${escapeHtml(video.videoId)}/hqdefault.jpg" alt="" loading="lazy" decoding="async" />
          <span>${escapeHtml(tx("videoPlay"))}</span>
        </button>
      </div>
      <p class="sports-video-meta">${escapeHtml(video.title)} · ${escapeHtml(video.channel)}</p>
      <a class="sports-video-search" href="https://www.youtube.com/watch?v=${escapeHtml(video.videoId)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("videoWatch"))}</a>`
    : "";
  return `
    <section class="sports-video">
      <h3>${escapeHtml(tx("videos"))}</h3>
      ${embed}
      <a class="sports-video-search" href="${escapeHtml(searchUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("videoSearch"))}</a>
    </section>
  `;
}

function venueFullStoryHtml(stadium) {
  const detail = stadium?.detail;
  if (!detail) return "";
  const blocks = VENUE_DETAIL_SECTIONS.map(([labelKey, field]) => {
    const text = zh() ? detail[`${field}Zh`] : detail[`${field}En`];
    if (!text?.trim()) return "";
    const headingKey =
      state.sportId === "golf" && field === "team"
        ? "venueEventStory"
        : state.sportId === "marathon" && field === "team"
          ? "venueRaceStory"
          : state.sportId === "sumo" && field === "team"
            ? "venueBashoStory"
            : state.sportId === "hosts" && field === "team"
            ? "venueHostStory"
            : state.sportId === "combat" && field === "team"
              ? "venueCombatStory"
              : labelKey;
    return `<section class="sports-venue-story-section"><h3>${escapeHtml(tx(headingKey))}</h3><p>${sentenceHtml(text, `story-${field}`)}</p></section>`;
  }).filter(Boolean);
  if (!blocks.length) return "";
  const sources = (detail.sources || []).filter(Boolean);
  const sourceList = sources.length
    ? `<p class="sports-venue-story-sources"><strong>${escapeHtml(tx("venueStorySources"))}</strong> ${sources
        .map((url) => `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(url.replace(/^https?:\/\//, ""))}</a>`)
        .join(zh() ? "、" : ", ")}</p>`
    : "";
  return `
    <details class="sports-venue-story">
      <summary><span lang="zh-Hant">詳細介紹</span> / Full story</summary>
      <div class="sports-venue-story-body">
        ${blocks.join("")}
        ${sourceList}
      </div>
    </details>
  `;
}

function detailHtml(stadium) {
  if (!stadium) return `<p class="sports-empty">${escapeHtml(pickMessage())}</p>`;
  let homeTeams = teamsFor(stadium);
  if (state.sportId === "tennis") homeTeams = homeTeams.filter((team) => tennisTeamInTour(team));
  if (state.sportId === "golf") homeTeams = homeTeams.filter((team) => golfTeamInTour(team));
  const teams = homeTeams
    .map((team) => {
      if (isRacingSport()) {
        return team.league === "Calendar" ? teamLabel(team) : teamName(team);
      }
      if (
        state.sportId === "tennis" ||
        state.sportId === "tabletennis" ||
        state.sportId === "golf" ||
        state.sportId === "hosts" ||
        state.sportId === "cycling" ||
        state.sportId === "marathon" ||
        state.sportId === "badminton" || state.sportId === "sumo" || state.sportId === "horseracing" || state.sportId === "winter" ||
        (state.sportId === "cricket" && team.league === "Test") ||
        (state.sportId === "rugby" && team.league === "RWC2027") ||
        (state.sportId === "esports" && team.league === "TI") ||
        state.sportId === "combat"
      ) {
        return teamName(team);
      }
      const country =
        cfg().showCountryForLeagues.includes(team.league) && team.country
          ? ` · ${countryLabel(team.country, getLocale())}`
          : "";
      return `${teamName(team)} (${teamLeagueLabel(team)}${country})`;
    })
    .join(zh() ? "、" : ", ");
  const intro = zh() ? stadium.introZh : stadium.introEn;
  const note = zh() ? stadium.noteZh : stadium.noteEn;
  const kickerKind =
    isRacingSport()
      ? stadium.league === "Calendar"
        ? tx("circuits")
        : tx("factories")
      : state.sportId === "tennis" || state.sportId === "sumo" || state.sportId === "tabletennis" || state.sportId === "marathon" || state.sportId === "horseracing"
        ? filterLabel(stadium.league)
        : stadium.sharedVenue
        ? tx("sharedVenue")
        : stadium.secondary
          ? tx("secondary")
          : venueWord();
  const countryFact =
    stadium.country && cfg().showCountryForLeagues.some((l) => homeTeams.some((t) => t.league === l || (t.filterTags || []).includes(l))) && !isRacingSport() && state.sportId !== "tennis" && state.sportId !== "combat" && state.sportId !== "sumo" && state.sportId !== "tabletennis" && state.sportId !== "golf" && state.sportId !== "hosts" && state.sportId !== "cycling" && state.sportId !== "marathon" && state.sportId !== "horseracing" && state.sportId !== "winter"
      ? `<div><dt>${escapeHtml(tx("country"))}</dt><dd>${escapeHtml(countryLabel(stadium.country, getLocale()))}</dd></div>`
      : "";
  const factsBlock =
    isRacingSport()
      ? f1FactsHtml(stadium, homeTeams)
      : state.sportId === "tennis" || state.sportId === "tabletennis" || state.sportId === "horseracing"
        ? tennisFactsHtml(stadium, homeTeams)
        : state.sportId === "golf"
          ? golfFactsHtml(stadium, homeTeams)
          : state.sportId === "hosts"
            ? hostsFactsHtml(stadium, homeTeams)
          : state.sportId === "cycling"
            ? cyclingFactsHtml(stadium, homeTeams)
            : state.sportId === "marathon"
              ? marathonFactsHtml(stadium, homeTeams)
            : state.sportId === "winter"
              ? winterFactsHtml(stadium, homeTeams)
            : state.sportId === "sumo"
              ? sumoFactsHtml(stadium, homeTeams)
          : `
        <div><dt>${escapeHtml(tx("city"))}</dt><dd>${escapeHtml(zh() ? stadium.cityZh || stadium.city : stadium.city)}</dd></div>
        ${countryFact}
        <div><dt>${escapeHtml(tx("opened"))}</dt><dd>${escapeHtml(stadium.openedUnknown ? tx("unavailable") : stadium.opened || tx("unknown"))}</dd></div>
        <div><dt>${escapeHtml(tx("capacity"))}</dt><dd>${escapeHtml(stadium.capacityUnknown ? tx("unavailable") : stadium.capacity ? stadium.capacity.toLocaleString(zh() ? "zh-Hant-TW" : "en") : tx("unknown"))}</dd></div>
        ${
          stadium.surface
            ? `<div><dt>${escapeHtml(tx("surface"))}</dt><dd>${escapeHtml(label("surface", stadium.surface))}</dd></div>`
            : ""
        }
        ${stadium.roof ? `<div><dt>${escapeHtml(tx("roof"))}</dt><dd>${escapeHtml(label("roof", stadium.roof))}</dd></div>` : ""}
      `;
  return `
    <article class="sports-card" data-listen-section="stadium">
      ${venuePhotoHtml(stadium)}
      <p class="sports-kicker">${escapeHtml(stadiumLeagueLabel(stadium))} · ${escapeHtml(kickerKind)}</p>
      <h2>${escapeHtml(stadiumName(stadium))}</h2>
      <p class="sports-teams">${escapeHtml(teams)}</p>
      <dl class="sports-facts">
        ${["f1", "motogp", "tennis", "tabletennis", "golf", "hosts", "cycling", "marathon", "sumo", "horseracing", "winter", "esports"].includes(state.sportId) ? `<div><dt>${escapeHtml(tx("city"))}</dt><dd>${escapeHtml(zh() ? stadium.cityZh || stadium.city : stadium.city)}</dd></div>` : ""}
        ${factsBlock}
      </dl>
      ${note ? `<p class="sports-note">${escapeHtml(note)}</p>` : ""}
      <p class="sports-intro">${sentenceHtml(intro)}</p>
      ${venueVideoHtml(stadium)}
      ${venueFullStoryHtml(stadium)}
      <div class="learn-listen-bar" data-listen-bar hidden>
        <button type="button" data-listen-pause data-pause-label="${escapeHtml(tx("pause"))}" data-resume-label="${escapeHtml(tx("resume"))}">${escapeHtml(tx("pause"))}</button>
        <button type="button" data-listen-stop>${escapeHtml(tx("stop"))}</button>
      </div>
      <div class="sports-actions">
        <button type="button" data-stadium-listen ${speechAvailable() ? "" : "hidden"}>🔊 ${escapeHtml(tx("listen"))}</button>
        <button type="button" data-stadium-explore>${escapeHtml(tx("explore"))}</button>
      </div>
      <a class="sports-source" href="${escapeHtml(stadium.sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("source"))}: ${escapeHtml(stadium.wiki || new URL(stadium.sourceUrl).hostname)}</a>
    </article>
  `;
}

function syncMarkerColors() {
  setSportsMarkerColors(cfg().markerColors);
}

function render() {
  const root = document.querySelector("#sports-view");
  const payload = data();
  if (!root || !payload) return;
  root.querySelector("[data-sports-title]").textContent = tx(state.sportId);
  root.querySelector("[data-sports-later]").hidden = true;
  root.querySelectorAll("[data-sport]").forEach((button) => {
    button.classList.toggle("is-on", button.dataset.sport === state.sportId);
    button.textContent = tx(button.dataset.sport);
  });
  const config = cfg();
  const allLabel = state.sportId === "hosts" ? tx("allHosts") : tx("allLeagues");
  const typeFilters =
    state.sportId === "tennis"
      ? (config.tourFilters || ["ATP", "WTA"])
          .map((tour) => {
            const chip = tour === "ATP" ? "#1e3a5f" : "#be185d";
            return `<button type="button" data-tennis-tour="${tour}" class="${tennisTour() === tour ? "is-on" : ""}" style="--chip-on:${chip}">${escapeHtml(tx(tour))}</button>`;
          })
          .join("")
      : state.sportId === "golf"
        ? (config.tourFilters || ["PGA", "LPGA", "DPWorld"])
            .map((tour) => {
              const chip = tour === "PGA" ? "#1b5e20" : tour === "LPGA" ? "#ad1457" : "#1565c0";
              return `<button type="button" data-golf-tour="${tour}" class="${golfTour() === tour ? "is-on" : ""}" style="--chip-on:${chip}">${escapeHtml(tx(tour))}</button>`;
            })
            .join("")
        : [`<button type="button" data-league="" class="${state.leagueFilter ? "" : "is-on"}">${escapeHtml(allLabel)}</button>`]
          .concat(
            config.filters.map((filter) => {
              const chip = config.filterChipColors[filter];
              const style = chip ? ` style="--chip-on:${chip}"` : "";
              return `<button type="button" data-league="${filter}" class="${state.leagueFilter === filter ? "is-on" : ""}"${style}>${escapeHtml(filterLabel(filter))}</button>`;
            }),
          )
          .join("");
  const yearFilters =
    state.sportId === "hosts"
      ? `<div class="sports-filters sports-year-filters" data-sports-years>
          <button type="button" data-year="" class="${state.yearFilter ? "" : "is-on"}">${escapeHtml(tx("allYears"))}</button>
          ${(config.yearFilters || [])
            .map(
              (year) =>
                `<button type="button" data-year="${year}" class="${state.yearFilter === year ? "is-on" : ""}">${escapeHtml(year)}</button>`,
            )
            .join("")}
        </div>`
      : "";
  root.querySelector("[data-sports-filters]").innerHTML = typeFilters;
  const yearHost = root.querySelector("[data-sports-years]");
  if (yearHost) yearHost.remove();
  if (yearFilters) root.querySelector("[data-sports-filters]").insertAdjacentHTML("afterend", yearFilters);
  root.querySelector("[data-sports-list]").innerHTML = listHtml();
  const stadium = payload.stadiums.find((item) => item.id === state.selectedId) || null;
  root.querySelector("[data-sports-detail]").innerHTML = detailHtml(stadium);
  syncMarkerColors();
  paintSportsMarkers(visibleStadiums(), state.selectedId);
  bind(root);
  paintSpeechChrome();
  if (!stadium) fitSportsStadiums(visibleStadiums());
}

function sportsHash(stadiumId = state.selectedId) {
  return stadiumId ? `#/sports/${state.sportId}/${encodeURIComponent(stadiumId)}` : `#/sports/${state.sportId}`;
}

function openStadium(id, fly = true) {
  const payload = data();
  const stadium = payload?.stadiums.find((item) => item.id === id);
  if (!stadium) return;
  state.selectedId = id;
  if (state.sportId === "tennis") {
    const venueTeams = teamsFor(stadium);
    if (!venueTeams.some((team) => tennisTeamInTour(team))) {
      state.tennisTour = venueTeams.some((team) => tennisTeamInTour(team, "ATP")) ? "ATP" : "WTA";
    }
  } else if (state.sportId === "golf") {
    const venueTeams = teamsFor(stadium);
    if (!venueTeams.some((team) => golfTeamInTour(team))) {
      if (venueTeams.some((team) => golfTeamInTour(team, "PGA"))) state.golfTour = "PGA";
      else if (venueTeams.some((team) => golfTeamInTour(team, "LPGA"))) state.golfTour = "LPGA";
      else state.golfTour = "DPWorld";
    }
  } else if (state.leagueFilter && !teamsFor(stadium).some((team) => teamMatches(team))) {
    const conferences = [...new Set(teamsFor(stadium).map((team) => team.conference).filter(Boolean))];
    state.leagueFilter = conferences.length === 1 ? conferences[0] : stadium.league;
  }
  const hash = sportsHash(id);
  if (window.location.hash !== hash) history.replaceState(null, "", hash);
  render();
  if (fly) flySportsStadium(stadium);
  document.querySelector("[data-sports-detail]")?.scrollIntoView({ block: "nearest" });
}

function switchSport(nextSport) {
  if (!getSportConfig(nextSport)) return;
  stopLearnSpeech();
  state.sportId = nextSport;
  state.leagueFilter = "";
  state.tennisTour = "ATP";
  state.golfTour = "PGA";
  state.yearFilter = "";
  state.selectedId = "";
  try {
    localStorage.setItem("wge-sport", nextSport);
  } catch {
    /* ignore */
  }
  const hash = sportsHash("");
  if (window.location.hash !== hash) history.replaceState(null, "", hash);
  void ensureData().then(() => render());
}

async function ensureData() {
  const root = document.querySelector("#sports-view");
  if (!caches[state.sportId]) {
    root.querySelector("[data-sports-list]").innerHTML = `<p>${escapeHtml(loadingMessage())}</p>`;
    try {
      await loadData(state.sportId);
    } catch {
      root.querySelector("[data-sports-list]").innerHTML = `<p>${escapeHtml(failMessage())}</p>`;
      return false;
    }
  }
  return true;
}

function bind(root) {
  root.querySelectorAll("[data-sport]").forEach((button) => {
    button.addEventListener("click", () => {
      if (button.dataset.sport !== state.sportId) switchSport(button.dataset.sport);
    });
  });
  root.querySelectorAll("[data-league]").forEach((button) => {
    button.addEventListener("click", () => {
      state.leagueFilter = button.dataset.league || "";
      const visible = visibleStadiums();
      if (state.selectedId && !visible.some((stadium) => stadium.id === state.selectedId)) state.selectedId = "";
      render();
      fitSportsStadiums(visibleStadiums());
    });
  });
  root.querySelectorAll("[data-tennis-tour]").forEach((button) => {
    button.addEventListener("click", () => {
      state.tennisTour = button.dataset.tennisTour === "WTA" ? "WTA" : "ATP";
      const visible = visibleStadiums();
      if (state.selectedId && !visible.some((stadium) => stadium.id === state.selectedId)) state.selectedId = "";
      render();
      fitSportsStadiums(visibleStadiums());
    });
  });
  root.querySelectorAll("[data-golf-tour]").forEach((button) => {
    button.addEventListener("click", () => {
      const next = button.dataset.golfTour;
      state.golfTour = next === "LPGA" || next === "DPWorld" ? next : "PGA";
      const visible = visibleStadiums();
      if (state.selectedId && !visible.some((stadium) => stadium.id === state.selectedId)) state.selectedId = "";
      render();
      fitSportsStadiums(visibleStadiums());
    });
  });
  root.querySelectorAll("[data-year]").forEach((button) => {
    button.addEventListener("click", () => {
      state.yearFilter = button.dataset.year || "";
      const visible = visibleStadiums();
      if (state.selectedId && !visible.some((stadium) => stadium.id === state.selectedId)) state.selectedId = "";
      render();
      fitSportsStadiums(visibleStadiums());
    });
  });
  root.querySelectorAll("[data-stadium]").forEach((button) => {
    button.addEventListener("click", () => openStadium(button.dataset.stadium));
  });
  root.querySelector("[data-stadium-listen]")?.addEventListener("click", () => {
    const payload = data();
    const stadium = payload.stadiums.find((item) => item.id === state.selectedId);
    if (!stadium) return;
    const includeStory = Boolean(root.querySelector(".sports-venue-story[open]"));
    startLearnSpeech(speechPartsForStadium(stadium, includeStory));
  });
  root.querySelector("[data-stadium-explore]")?.addEventListener("click", () => {
    const payload = data();
    const stadium = payload.stadiums.find((item) => item.id === state.selectedId);
    if (!stadium) return;
    stopLearnSpeech();
    state.onExplore?.(stadium);
  });
  root.querySelector("[data-photo-enlarge]")?.addEventListener("click", (event) => {
    const button = event.currentTarget;
    const img = button.querySelector("img");
    openPhotoLightbox(button.dataset.photoEnlarge, img?.alt || "");
  });
  root.querySelector("[data-video-play]")?.addEventListener("click", (event) => {
    const button = event.currentTarget;
    const videoId = button.dataset.videoPlay;
    const host = button.closest("[data-video-embed]");
    if (!videoId || !host) return;
    host.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${escapeHtml(videoId)}?autoplay=1" title="${escapeHtml(tx("videos"))}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe>`;
  });
}

export async function mountSports(options = {}) {
  state.onExplore = options.onExplore || state.onExplore;
  const root = document.querySelector("#sports-view");
  if (!root) return;
  if (!state.mounted) {
    state.mounted = true;
    root.innerHTML = `
      <div class="sports-shell">
        <aside class="sports-side">
          <div class="sports-head">
            <p class="sports-kicker">${escapeHtml(sportText("baseball", "sports", getLocale()))}</p>
            <div class="sports-switcher" data-sports-switcher>
              <button type="button" data-sport="baseball"></button>
              <button type="button" data-sport="basketball"></button>
              <button type="button" data-sport="football"></button>
              <button type="button" data-sport="f1"></button>
              <button type="button" data-sport="motogp"></button>
              <button type="button" data-sport="tabletennis"></button>
              <button type="button" data-sport="tennis"></button>
              <button type="button" data-sport="nfl"></button>
              <button type="button" data-sport="nhl"></button>
              <button type="button" data-sport="volleyball"></button>
              <button type="button" data-sport="golf"></button>
              <button type="button" data-sport="cricket"></button>
              <button type="button" data-sport="rugby"></button>
              <button type="button" data-sport="combat"></button>
              <button type="button" data-sport="cycling"></button>
              <button type="button" data-sport="marathon"></button>
              <button type="button" data-sport="esports"></button>
              <button type="button" data-sport="winter"></button>
              <button type="button" data-sport="horseracing"></button>
              <button type="button" data-sport="sumo"></button>
              <button type="button" data-sport="badminton"></button>
              <button type="button" data-sport="hosts"></button>
            </div>
            <h2 data-sports-title></h2>
            <p data-sports-later hidden></p>
          </div>
          <div class="sports-filters" data-sports-filters></div>
          <div class="sports-detail" data-sports-detail></div>
          <div class="sports-list" data-sports-list></div>
        </aside>
        <div class="panel-split" data-panel-split-handle role="separator" aria-orientation="vertical" tabindex="0"></div>
        <div class="sports-map-wrap"><div id="sports-map"></div></div>
      </div>
    `;
    bindLearnSpeech(root);
    setSportsPick((id) => openStadium(id));
    unbindSportsSplit = bindPanelSplit({
      shell: root.querySelector(".sports-shell"),
      handle: root.querySelector("[data-panel-split-handle]"),
      storageKey: "wge-sports-split-ratio",
      defaultRatio: 0.38,
      onResize: () => resizeSportsMap(),
      label: t("resizePanel"),
    });
  }
  if (options.sport && getSportConfig(options.sport)) state.sportId = options.sport;
  const ok = await ensureData();
  if (!ok) return;
  createSportsMap(document.querySelector("#sports-map"));
  syncMarkerColors();
  render();
  requestAnimationFrame(() => resizeSportsMap());
}

export function showSports(sportId, stadiumId) {
  const root = document.querySelector("#sports-view");
  if (root) root.hidden = false;
  if (sportId && getSportConfig(sportId)) state.sportId = sportId;
  void mountSports({ sport: state.sportId }).then(() => {
    if (stadiumId) openStadium(stadiumId, true);
    else {
      state.selectedId = "";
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

export function resolveSportId(routeSport) {
  if (routeSport && getSportConfig(routeSport)) return routeSport;
  try {
    const saved = localStorage.getItem("wge-sport");
    if (saved && getSportConfig(saved)) return saved;
  } catch {
    /* ignore */
  }
  return "baseball";
}