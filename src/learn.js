import tzlookup from "tz-lookup";
import { asset, escapeHtml, formatCoord, formatNumber, haversine } from "./format.js";
import { getLocale } from "./i18n.js";
import { createLearnMap, destroyLearnMap, fitLearnWorld, focusLearnPlace, highlightLearnPlace, paintLearnMap, resizeLearnMap, selectLearnCountry, setLearnAccent, setLearnAutoFit, setLearnHover, setLearnPick, setLearnPinPick } from "./learn-map.js";
import { bindLearnSpeech, learnSpeechState, paintSpeechChrome, speechAvailable, splitSentences, startLearnSpeech, stopLearnSpeech } from "./learn-speech.js";
import { applyCountryTheme, flavorOf, loadCountryPhoto, loadLearnFlavor, motifSvg, speakGreeting } from "./learn-flavor.js";
import { loadLearnPassports, loadPassportCover, passportOf, passportWikiUrl } from "./learn-passports.js";
import { alliesOf, diplomaticOf, diplomaticReady, loadLearnDiplomatic, nonAlliesOf } from "./learn-diplomatic.js";
import { enrichWikiPlace, loadWikiCity, searchWikiCities } from "./learn-wiki.js";

const PROGRESS_KEY = "wge-learn-progress";
const QUIZ_KEY = "wge-learn-quiz";
const SHOW_TW_KEY = "wge-learn-show-taiwan";
const SIDE_WIDTH_KEY = "wge-learn-side-width";
const SIDE_WIDTH_DEFAULT = 380;
const SIDE_WIDTH_MIN = 300;
const TAIPEI = { lat: 25.033, lng: 121.5654, zone: "Asia/Taipei" };
const CONTINENTS = ["Asia", "Europe", "Africa", "North America", "South America", "Oceania"];
const THEMES = ["progress", "population", "area", "gdpCapita", "gdp", "continent", "language", "religion", "passportColor", "diplomaticCount"];
const DIPLO_SELECTED = "#e2a53a";
const DIPLO_ALLY = "#1e7a4c";
const DIPLO_NONE = "#e4b4ae";
const DIPLO_CHIP_LIMIT = 24;
const PASSPORT_FAMILIES = ["red", "blue", "green", "black"];
const PASSPORT_FAMILY_COLOR = {
  red: "#a62639",
  blue: "#245394",
  green: "#1e7a4c",
  black: "#272b33",
};
const PASSPORT_FAMILY_MUTED = "#d5ddd8";
let diplomaticHighlight = false;
let diplomaticTab = "allies";
let diplomaticQuery = "";
let diplomaticContinent = "";
let diplomaticExpanded = false;
let diplomaticToken = 0;

const TEXT = {
  en: {
    learn: "Learn",
    explorer: "Explorer",
    progress: "Learning progress",
    learnedOf: "{n} / {total} countries",
    daily: "Daily country",
    random: "Another country",
    search: "Find a country",
    theme: "Map colors",
    progressTheme: "Learning progress",
    population: "Population",
    area: "Area",
    gdpCapita: "GDP per capita",
    gdp: "Total GDP",
    continentTheme: "Continent",
    language: "Main language group",
    religion: "Main religion",
    passportColorTheme: "Passport cover color",
    diplomaticCountTheme: "Diplomatic ties count",
    passportRed: "Red",
    passportBlue: "Blue",
    passportGreen: "Green",
    passportBlack: "Black",
    card: "Country",
    quiz: "Quiz",
    rankings: "Rankings & compare",
    list: "Checklist",
    capital: "Capital",
    localTime: "Local time",
    populationLabel: "Population",
    areaLabel: "Area",
    gdpLabel: "GDP",
    gdpCapitaLabel: "GDP per capita",
    languages: "Languages",
    religionLabel: "Main religion",
    currency: "Currency",
    showTaiwan: "Show Taiwan",
    compareTw: "Compare with Taiwan",
    areaRatio: "Area vs Taiwan",
    popRatio: "Population vs Taiwan",
    incomeRatio: "GDP per capita vs Taiwan",
    distance: "Distance from Taipei",
    timeDiff: "Time vs Taipei",
    highlights: "Key highlights",
    sayHello: "Say hello",
    hearGreeting: "Hear the greeting",
    foodDrink: "Signature food & drink",
    cultureArts: "Culture, arts & festivals",
    famousFor: "Famous for",
    funFact: "Surprising fact",
    flavorTitle: "Country flavor",
    flagStory: "Flag story",
    flagOrigin: "Origin & adoption",
    flagSymbols: "Colors & symbols",
    resizePanel: "Drag to resize the panel. Double-click to reset.",
    passportStory: "Passport cover & design story",
    passportColor: "Color & regional group",
    passportEmblem: "Emblem & cover design",
    passportCredit: "Cover photo: Wikipedia / Wikimedia",
    passportFallback: "Stylized cover in the national passport colour",
    diplomaticTitle: "Diplomatic relations",
    diplomaticAllies: "Diplomatic allies",
    diplomaticNone: "No formal ties",
    diplomaticAlliesCount: "{n} diplomatic allies",
    diplomaticNoneCount: "No formal ties: {n}",
    diplomaticHighlight: "Highlight on map",
    diplomaticHighlightOff: "Clear map highlight",
    diplomaticSearch: "Search countries",
    diplomaticShowAll: "Show all {n}",
    diplomaticShowLess: "Show fewer",
    diplomaticSource: "Source: Wikipedia",
    diplomaticLoading: "Loading diplomatic relations…",
    diplomaticAtlas: "out of {n} other countries in this atlas",
    diplomaticSelected: "Selected country",
    diplomaticAllyLegend: "Formal diplomatic allies",
    diplomaticNoneLegend: "No formal diplomatic ties",
    diplomaticClose: "Close highlight",
    diplomaticHoverAlly: "Formal diplomatic ally",
    diplomaticHoverNone: "No formal diplomatic ties",
    diplomaticHoverSelf: "Selected country",
    capitalSpotlight: "Capital spotlight",
    capitalPop: "City / metro population",
    setting: "Setting",
    landmarks: "Iconic places",
    alsoCapitals: "Also capitals",
    aboutPeople: "About {n}",
    exploreCapital: "Explore Capital in 3D & Street View",
    stepCountry: "Step 1 · Meet the country",
    stepCapital: "Step 2 · Meet the capital",
    stepCities: "Step 3 · Other major cities",
    otherCities: "Other major cities",
    cityCount: "{n} cities",
    cityStateNote: "This is a city-state, so these are notable districts or areas.",
    loadingCities: "Loading cities…",
    wikiSearch: "Search more cities (Wikipedia)",
    wikiPlaceholder: "City name, e.g. Kagoshima",
    wikiGo: "Search",
    wikiSearching: "Searching Wikipedia…",
    wikiNone: "No Wikipedia city matched that name.",
    wikiFail: "Wikipedia search is unavailable right now.",
    wikiBadge: "Wikipedia",
    wikiMore: "More from Wikipedia",
    wikiRead: "Read full article on Wikipedia",
    wikiPhoto: "Wikipedia photo",
    wikiNoCoord: "Wikipedia did not list coordinates for this place.",
    listenAll: "Listen",
    listenSection: "Listen",
    pause: "Pause",
    resume: "Resume",
    stop: "Stop",
    speed: "Speed",
    speechUnavailable: "Voice reading is not available in this browser.",
    exploreCity: "3D & Street View",
    viewDetails: "View details →",
    cityGuideOpen: "Sydney city guide →",
    cityGuideBanner: "Taiwanese traveller guide to Sydney (flights, airport, sights, Opal, food).",
    capitalBadge: "Capital",
    overviewHistory: "Overview & history",
    economy: "Economy & key industries",
    cultureFood: "Culture, food & local vibe",
    landmarksDistricts: "Notable landmarks & districts",
    geographyClimate: "Geography & climate",
    prevCity: "Previous",
    nextCity: "Next",
    closeDetail: "Close",
    exploreHere: "Explore in 3D & Street View",
    backToCountry: "← Back to {name}",
    showMap: "Show map",
    hideMap: "Show details",
    markLearned: "Mark as learned",
    marked: "Learned",
    compareOther: "Compare with another country",
    explore: "Explore in 3D & Street View",
    exportProgress: "Export progress",
    importProgress: "Import progress",
    all: "All",
    learned: "Learned",
    unlearned: "Unlearned",
    quizMap: "Find on map",
    quizFlag: "Flag quiz",
    quizCapital: "Capital quiz",
    quizFact: "Highlights quiz",
    poolAll: "All countries",
    poolUnlearned: "Unlearned only",
    poolMissed: "Review mistakes",
    score: "Score",
    streak: "Streak",
    hint: "Hint",
    next: "Next question",
    markCorrect: "Mark correct answers as learned",
    findPrompt: "Click {name} on the map",
    flagPrompt: "Which country uses this flag?",
    capitalPrompt: "What is the capital of {name}?",
    factPrompt: "Which country does this describe?",
    correct: "Correct",
    wrong: "Not quite. The answer is {name}.",
    dailyTour: "Today’s guided tour",
    takeMe: "Take me to Street View & 3D",
    check: "Quick check",
    close: "Close",
    sortPop: "Population",
    sortArea: "Area",
    sortGdp: "GDP",
    sortCapita: "GDP per capita",
    compare: "Compare",
    left: "First country",
    right: "Second country",
    noGdp: "No recent figure",
    sameTime: "Same time as Taipei",
    ahead: "{h} h ahead of Taipei",
    behind: "{h} h behind Taipei",
    times: "{n}× Taiwan",
    smaller: "{n}× smaller than Taiwan",
    km: "{n} km",
    continentHint: "It is in {name}.",
    emptyPool: "No countries match this filter.",
    imported: "Progress imported.",
    importFail: "That file is not a progress backup.",
    legendLearned: "Learned",
    legendOpen: "Not yet learned",
    pickCountry: "Click a country to open its card.",
  },
  "zh-TW": {
    learn: "認識國家",
    explorer: "地圖探索",
    progress: "學習進度",
    learnedOf: "{n} / {total} 國",
    daily: "每日一國",
    random: "換一國",
    search: "搜尋國家",
    theme: "地圖著色",
    progressTheme: "學習進度",
    population: "人口",
    area: "面積",
    gdpCapita: "人均 GDP",
    gdp: "總 GDP",
    continentTheme: "洲別",
    language: "主要語言",
    religion: "主要宗教",
    passportColorTheme: "護照顏色",
    diplomaticCountTheme: "邦交國數量",
    passportRed: "紅色系",
    passportBlue: "藍色系",
    passportGreen: "綠色系",
    passportBlack: "黑色系",
    card: "國家",
    quiz: "小測驗",
    rankings: "排行與對比",
    list: "清單",
    capital: "首都",
    localTime: "當地時間",
    populationLabel: "人口",
    areaLabel: "面積",
    gdpLabel: "國內生產毛額",
    gdpCapitaLabel: "人均 GDP",
    languages: "語言",
    religionLabel: "主要宗教",
    currency: "貨幣",
    showTaiwan: "顯示台灣數據",
    compareTw: "跟台灣比一比",
    areaRatio: "面積相對台灣",
    popRatio: "人口相對台灣",
    incomeRatio: "人均 GDP 相對台灣",
    distance: "與臺北的直線距離",
    timeDiff: "與臺北的時差",
    highlights: "必知特色",
    sayHello: "當地打招呼",
    hearGreeting: "聽當地招呼",
    foodDrink: "代表美食",
    cultureArts: "文化與節慶",
    famousFor: "招牌名產與強項",
    funFact: "趣味冷知識",
    flavorTitle: "國家特色",
    flagStory: "國旗由來",
    flagOrigin: "歷史由來",
    flagSymbols: "顏色與圖案象徵",
    resizePanel: "拖曳可調整面板寬度，雙擊恢復預設。",
    passportStory: "護照封面與設計來由",
    passportColor: "封面顏色由來",
    passportEmblem: "國徽與封面設計特色",
    passportCredit: "封面照片：維基百科／維基共享資源",
    passportFallback: "以該國護照代表色繪製的封面",
    diplomaticTitle: "邦交國",
    diplomaticAllies: "邦交國",
    diplomaticNone: "無正式邦交",
    diplomaticAlliesCount: "{n} 個邦交國",
    diplomaticNoneCount: "無正式邦交：{n} 國",
    diplomaticHighlight: "在地圖上標示邦交國",
    diplomaticHighlightOff: "清除地圖標示",
    diplomaticSearch: "搜尋國家",
    diplomaticShowAll: "顯示全部 {n} 國",
    diplomaticShowLess: "收合清單",
    diplomaticSource: "資料來源：維基百科",
    diplomaticLoading: "正在載入邦交資料…",
    diplomaticAtlas: "本圖集其餘 {n} 國",
    diplomaticSelected: "目前國家",
    diplomaticAllyLegend: "正式邦交國",
    diplomaticNoneLegend: "無正式邦交",
    diplomaticClose: "關閉標示",
    diplomaticHoverAlly: "正式邦交國",
    diplomaticHoverNone: "無正式邦交",
    diplomaticHoverSelf: "目前國家",
    capitalSpotlight: "首都介紹",
    capitalPop: "城市／都會人口",
    setting: "地理位置",
    landmarks: "代表景點",
    alsoCapitals: "其他首都",
    aboutPeople: "約 {n} 人",
    exploreCapital: "飛去首都看 3D 與街景",
    stepCountry: "第一步：認識國家",
    stepCapital: "第二步：認識首都",
    stepCities: "第三步：其他重要城市",
    otherCities: "其他重要城市",
    cityCount: "{n} 座城市",
    cityStateNote: "這裡是城邦或小島國家，以下介紹重要城區或地區。",
    loadingCities: "正在載入城市…",
    wikiSearch: "查更多城市（維基百科）",
    wikiPlaceholder: "輸入城市名，例如：鹿兒島",
    wikiGo: "搜尋",
    wikiSearching: "正在查維基百科…",
    wikiNone: "維基百科沒有符合的城市。",
    wikiFail: "目前無法查詢維基百科。",
    wikiBadge: "維基百科",
    wikiMore: "維基百科補充介紹",
    wikiRead: "在維基百科閱讀完整條目",
    wikiPhoto: "維基百科照片",
    wikiNoCoord: "維基百科沒有提供這個地點的座標。",
    listenAll: "語音導覽",
    listenSection: "朗讀",
    pause: "暫停",
    resume: "繼續",
    stop: "停止",
    speed: "速度",
    speechUnavailable: "這個瀏覽器無法使用語音朗讀。",
    exploreCity: "看 3D 與街景",
    viewDetails: "詳細介紹 →",
    cityGuideOpen: "雪梨城市指南 →",
    cityGuideBanner: "給台灣旅客的雪梨指南：航班、機場、景點、Opal 與美食。",
    capitalBadge: "首都",
    overviewHistory: "城市概覽與歷史脈絡",
    economy: "經濟與代表產業",
    cultureFood: "文化、美食與生活氛圍",
    landmarksDistricts: "必訪地標與代表區域",
    geographyClimate: "地理氣候與位置關係",
    prevCity: "上一座",
    nextCity: "下一座",
    closeDetail: "關閉",
    exploreHere: "飛去這座城市看 3D 與街景",
    backToCountry: "← 返回{name}",
    showMap: "看地圖",
    hideMap: "看介紹",
    markLearned: "標記為已認識",
    marked: "已認識",
    compareOther: "雙國對比",
    explore: "飛去街景與 3D 看看",
    exportProgress: "匯出進度",
    importProgress: "匯入進度",
    all: "全部",
    learned: "已認識",
    unlearned: "尚未認識",
    quizMap: "找位置",
    quizFlag: "猜國旗",
    quizCapital: "猜首都",
    quizFact: "特色配對",
    poolAll: "全部國家",
    poolUnlearned: "只出尚未認識",
    poolMissed: "複習錯題",
    score: "得分",
    streak: "連續答對",
    hint: "提示",
    next: "下一題",
    markCorrect: "把答對的國家標成已認識",
    findPrompt: "請在地圖上點出「{name}」",
    flagPrompt: "這是哪一國的國旗？",
    capitalPrompt: "「{name}」的首都是哪裡？",
    factPrompt: "這段描述說的是哪一國？",
    correct: "答對了",
    wrong: "還差一點，正確答案是「{name}」。",
    dailyTour: "今日導覽",
    takeMe: "帶我看精選街景與 3D",
    check: "快速一題",
    close: "關閉",
    sortPop: "人口",
    sortArea: "面積",
    sortGdp: "GDP",
    sortCapita: "人均 GDP",
    compare: "對比",
    left: "第一國",
    right: "第二國",
    noGdp: "沒有近年數字",
    sameTime: "與臺北同時",
    ahead: "比臺北快 {h} 小時",
    behind: "比臺北慢 {h} 小時",
    times: "約為台灣的 {n} 倍",
    smaller: "約為台灣的 {n} 倍小",
    km: "{n} 公里",
    continentHint: "它位在{name}。",
    emptyPool: "這個篩選沒有符合的國家。",
    imported: "進度已匯入。",
    importFail: "這個檔案不是進度備份。",
    legendLearned: "已認識",
    legendOpen: "尚未認識",
    pickCountry: "點一個國家，就會打開精華卡片。",
  },
};

const CONTINENT_ZH = {
  Asia: "亞洲",
  Europe: "歐洲",
  Africa: "非洲",
  "North America": "北美洲",
  "South America": "南美洲",
  Oceania: "大洋洲",
};

const GROUP_ZH = {
  "Indo-European": "印歐語系",
  "Sino-Tibetan": "漢藏語系",
  "Afro-Asiatic": "亞非語系",
  "Niger-Congo": "尼日－剛果語系",
  Austronesian: "南島語系",
  Japonic: "日本－琉球語系",
  Koreanic: "朝鮮語系",
  Turkic: "突厥語系",
  Uralic: "烏拉爾語系",
  Kartvelian: "卡特維爾語系",
  Mongolic: "蒙古語系",
  "Tai-Kadai": "侗台語系",
  Austroasiatic: "南亞語系",
  "Nilo-Saharan": "尼羅－撒哈拉語系",
  Christianity: "基督宗教",
  Islam: "伊斯蘭教",
  Hinduism: "印度教",
  Buddhism: "佛教",
  Judaism: "猶太教",
  Folk: "民間信仰",
  Unaffiliated: "無特定宗教",
};

const CONTINENT_COLOR = {
  Asia: "#d97757",
  Europe: "#4f7cac",
  Africa: "#d4a017",
  "North America": "#5b8f71",
  "South America": "#7a6bb5",
  Oceania: "#3d9aad",
};

let countries = [];
let byId = new Map();
let geo = null;
let learned = new Set();
let showTaiwan = true;
let quizState = { score: 0, streak: 0, best: 0, missed: [], correctIds: [] };
let theme = "progress";
let passportFamilyFilter = "";
let panel = "card";
let selectedId = "";
let continentFilter = "";
let listFilter = "all";
let quiz = null;
let dailyId = "";
let dailyOverride = "";
let clockTimer = 0;
let onExplore = null;
let mounted = false;
let detailIndex = null;
const continentLoads = new Map();
let cityToken = 0;
let wikiPlace = null;
let wikiHits = [];
let wikiQuery = "";
let wikiStatus = "";
let wikiToken = 0;
let enrichToken = 0;
let enrichPage = null;
let flagStories = {};
let passportStories = {};
let sideWidth = SIDE_WIDTH_DEFAULT;

const CONTINENT_FILE = {
  Asia: "asia",
  Europe: "europe",
  Africa: "africa",
  "North America": "north-america",
  "South America": "south-america",
  Oceania: "oceania",
};

function tx(key, vars) {
  const locale = getLocale() === "zh-TW" ? "zh-TW" : "en";
  const template = TEXT[locale][key] ?? TEXT.en[key] ?? key;
  if (!vars) return template;
  return template.replace(/\{(\w+)\}/g, (_, name) => (vars[name] == null ? "" : String(vars[name])));
}

function zh() {
  return getLocale() === "zh-TW";
}

function countryName(country) {
  return zh() ? country.nameZh || country.name : country.name;
}

function capitalName(country) {
  return zh() ? country.capitalZh || country.capital : country.capital;
}

function capitalPin(country) {
  const info = country?.capitalInfo;
  if (!info || !Number.isFinite(info.lat) || !Number.isFinite(info.lng)) return null;
  return {
    lat: info.lat,
    lng: info.lng,
    name: zh() ? info.nameZh || info.name : info.name,
  };
}

function cityPins(country) {
  return (country?.otherCities?.cities || []).map((city) => ({
    lat: city.lat,
    lng: city.lng,
    name: zh() ? city.nameZh || city.name : city.name,
  }));
}

function wikiPin() {
  if (detailIndex !== "wiki" || !wikiPlace || !Number.isFinite(wikiPlace.lat) || !Number.isFinite(wikiPlace.lng)) return null;
  return { lat: wikiPlace.lat, lng: wikiPlace.lng, name: wikiPlace.title };
}

function selectCountryOnMap(id) {
  const country = byId.get(id);
  const flavor = flavorOf(country);
  applyCountryTheme(country);
  setLearnAccent(flavor?.accent);
  selectLearnCountry(id, capitalPin(country), cityPins(country), wikiPin());
}

function flavorText(flavor, key) {
  if (!flavor) return "";
  return zh() ? flavor[`${key}Zh`] || flavor[key] : flavor[key];
}

function flavorList(flavor, key) {
  if (!flavor) return [];
  return zh() ? flavor[`${key}Zh`] || flavor[key] || [] : flavor[key] || [];
}

function heroHtml(country) {
  const flavor = flavorOf(country);
  const hook = flavorText(flavor, "hook") || (zh() ? country.highlightZh : country.highlight);
  return `
    <div class="learn-hero" data-hero="${escapeHtml(country.id)}">
      <div class="learn-hero-motif">${motifSvg(flavor?.motif)}</div>
      <img class="learn-hero-photo" data-hero-photo alt="" hidden />
      <div class="learn-hero-copy">
        <p class="learn-hero-flag">${escapeHtml(country.flag)}</p>
        <h2>${escapeHtml(countryName(country))}</h2>
        <p class="learn-hero-hook">${sentenceHtml("country-hook", hook)}</p>
      </div>
    </div>
  `;
}

function flagStoryHtml(country) {
  const flag = flagStories[country?.id];
  if (!flag) return "";
  const origin = zh() ? flag.originZh : flag.origin;
  const symbols = zh() ? flag.symbolsZh : flag.symbols;
  return `
    <section class="learn-flag-story" data-listen-section="flag">
      <div class="learn-section-head">
        <h3>${escapeHtml(tx("flagStory"))}</h3>
        ${sectionListenBtn("flag")}
      </div>
      <div class="learn-flag-story-top">
        <img src="https://flagcdn.com/w160/${country.iso2.toLowerCase()}.png" alt="" width="92" height="62" />
        <p>${escapeHtml(country.flag)} ${escapeHtml(countryName(country))}</p>
      </div>
      <h4>${escapeHtml(tx("flagOrigin"))}</h4>
      <p>${sentenceHtml("flag-origin", origin)}</p>
      <h4>${escapeHtml(tx("flagSymbols"))}</h4>
      <p>${sentenceHtml("flag-symbols", symbols)}</p>
    </section>
  `;
}

function passportCoverFallback(country, info) {
  const color = info?.coverColorHex || "#16294a";
  return `
    <div class="learn-passport-fallback" style="--passport-cover:${escapeHtml(color)}">
      <span class="learn-passport-chip" aria-hidden="true"></span>
      <img src="https://flagcdn.com/w80/${country.iso2.toLowerCase()}.png" alt="" width="36" height="24" />
      <strong>${escapeHtml(countryName(country))}</strong>
      <em>PASSPORT</em>
    </div>
  `;
}

function passportStoryHtml(country) {
  const info = passportStories[country?.id] || passportOf(country);
  if (!info) return "";
  const colorName = zh() ? info.coverColorNameZh : info.coverColorName;
  const colorStory = zh() ? info.colorStoryZh : info.colorStory;
  const emblem = zh() ? info.emblemStoryZh : info.emblemStory;
  const wiki = passportWikiUrl(country);
  return `
    <section class="learn-passport" data-listen-section="passport" data-passport="${escapeHtml(country.id)}">
      <div class="learn-section-head">
        <h3>${escapeHtml(tx("passportStory"))}</h3>
        ${sectionListenBtn("passport")}
      </div>
      <div class="learn-passport-top">
        <div class="learn-passport-cover" data-passport-cover="${escapeHtml(country.id)}">
          ${passportCoverFallback(country, info)}
          <img data-passport-photo alt="" hidden />
        </div>
        <div>
          <p class="learn-passport-color"><i style="background:${escapeHtml(info.coverColorHex)}"></i>${escapeHtml(colorName)}</p>
          <p class="learn-passport-note">${escapeHtml(tx("passportFallback"))}</p>
          ${wiki ? `<a class="learn-passport-credit" data-passport-credit href="${escapeHtml(wiki)}" target="_blank" rel="noopener noreferrer" hidden>${escapeHtml(tx("passportCredit"))}</a>` : ""}
        </div>
      </div>
      <h4>${escapeHtml(tx("passportColor"))}</h4>
      <p>${sentenceHtml("passport-color", colorStory)}</p>
      <h4>${escapeHtml(tx("passportEmblem"))}</h4>
      <p>${sentenceHtml("passport-emblem", emblem)}</p>
    </section>
  `;
}

function countryIds() {
  return countries.map((country) => country.id);
}

function diplomaticNote(countryId) {
  const info = diplomaticOf(countryId);
  if (!info) return "";
  return zh() ? info.noteZh || info.noteEn : info.noteEn;
}

function diplomaticChipHtml(country) {
  return `<button type="button" class="learn-diplo-chip" data-open="${escapeHtml(country.id)}"><img src="https://flagcdn.com/w40/${country.iso2.toLowerCase()}.png" alt="" width="20" height="14" /><span>${escapeHtml(countryName(country))}</span></button>`;
}

function diplomaticListHtml(country) {
  const ids = diplomaticTab === "none" ? nonAlliesOf(country.id, countryIds()) : alliesOf(country.id, countryIds());
  const needle = diplomaticQuery.trim().toLowerCase();
  let list = ids.map((id) => byId.get(id)).filter(Boolean);
  if (diplomaticContinent) list = list.filter((item) => item.continent === diplomaticContinent);
  if (needle) {
    list = list.filter((item) => `${item.name} ${item.nameZh} ${item.iso2} ${item.iso3}`.toLowerCase().includes(needle));
  }
  list.sort((a, b) => countryName(a).localeCompare(countryName(b), zh() ? "zh-Hant" : "en"));
  const crowded = ids.length > DIPLO_CHIP_LIMIT;
  const visible = crowded && !diplomaticExpanded && !needle && !diplomaticContinent ? list.slice(0, DIPLO_CHIP_LIMIT) : list;
  const filters = crowded
    ? `<div class="learn-diplo-tools">
        <input type="search" data-diplo-search value="${escapeHtml(diplomaticQuery)}" placeholder="${escapeHtml(tx("diplomaticSearch"))}" />
        <div class="learn-diplo-continents">
          <button type="button" class="learn-diplo-continent${diplomaticContinent ? "" : " is-on"}" data-diplo-continent="">${escapeHtml(tx("all"))}</button>
          ${CONTINENTS.map((name) => `<button type="button" class="learn-diplo-continent${diplomaticContinent === name ? " is-on" : ""}" data-diplo-continent="${escapeHtml(name)}">${escapeHtml(continentName(name))}</button>`).join("")}
        </div>
      </div>`
    : "";
  const more = crowded && !needle && !diplomaticContinent
    ? `<button type="button" class="learn-diplo-more" data-diplo-more>${escapeHtml(diplomaticExpanded ? tx("diplomaticShowLess") : tx("diplomaticShowAll", { n: list.length }))}</button>`
    : "";
  return `
    ${filters}
    <div class="learn-diplo-chips">${visible.map(diplomaticChipHtml).join("") || `<p class="learn-empty">${escapeHtml(tx("emptyPool"))}</p>`}</div>
    ${more}
  `;
}

function diplomaticHtml(country) {
  if (!diplomaticReady()) {
    return `
      <section class="learn-diplo" data-listen-section="diplomatic" data-diplomatic="${escapeHtml(country.id)}">
        <div class="learn-section-head">
          <h3>${escapeHtml(tx("diplomaticTitle"))}</h3>
        </div>
        <p class="learn-diplo-loading">${escapeHtml(tx("diplomaticLoading"))}</p>
      </section>
    `;
  }
  const info = diplomaticOf(country.id);
  if (!info) return "";
  const allies = alliesOf(country.id, countryIds());
  const none = nonAlliesOf(country.id, countryIds());
  const note = diplomaticNote(country.id);
  const highlightOn = diplomaticHighlight ? " is-on" : "";
  return `
    <section class="learn-diplo" data-listen-section="diplomatic" data-diplomatic="${escapeHtml(country.id)}">
      <div class="learn-section-head">
        <h3>${escapeHtml(tx("diplomaticTitle"))}</h3>
        <div class="learn-diplo-head-actions">
          <button type="button" class="learn-diplo-highlight${highlightOn}" data-diplo-highlight aria-pressed="${diplomaticHighlight ? "true" : "false"}">${escapeHtml(diplomaticHighlight ? tx("diplomaticHighlightOff") : tx("diplomaticHighlight"))}</button>
          ${sectionListenBtn("diplomatic")}
        </div>
      </div>
      <div class="learn-diplo-badges">
        <span class="learn-diplo-badge is-ally">${escapeHtml(tx("diplomaticAlliesCount", { n: allies.length }))}</span>
        <span class="learn-diplo-badge is-none">${escapeHtml(tx("diplomaticNoneCount", { n: none.length }))}</span>
        <span class="learn-diplo-atlas">${escapeHtml(tx("diplomaticAtlas", { n: Math.max(0, countries.length - 1) }))}</span>
      </div>
      <p>${sentenceHtml("diplomatic-note", note)}</p>
      ${info.sourceUrl ? `<a class="learn-diplo-source" href="${escapeHtml(info.sourceUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml(tx("diplomaticSource"))}</a>` : ""}
      <div class="learn-diplo-tabs" role="tablist">
        <button type="button" role="tab" class="learn-diplo-tab${diplomaticTab === "allies" ? " is-on" : ""}" data-diplo-tab="allies" aria-selected="${diplomaticTab === "allies" ? "true" : "false"}">${escapeHtml(tx("diplomaticAllies"))} (${allies.length})</button>
        <button type="button" role="tab" class="learn-diplo-tab${diplomaticTab === "none" ? " is-on" : ""}" data-diplo-tab="none" aria-selected="${diplomaticTab === "none" ? "true" : "false"}">${escapeHtml(tx("diplomaticNone"))} (${none.length})</button>
      </div>
      ${diplomaticListHtml(country)}
    </section>
  `;
}

function greetingHtml(country) {
  const flavor = flavorOf(country);
  const greeting = flavor?.greeting;
  if (!greeting) return "";
  const meaning = zh() ? greeting.meaningZh : greeting.meaning;
  return `
    <div class="learn-hello">
      <div>
        <p class="learn-kicker">${escapeHtml(tx("sayHello"))}</p>
        <strong>${escapeHtml(greeting.native)}</strong>
        <span>${escapeHtml(greeting.roman)} · ${escapeHtml(meaning)}</span>
      </div>
      <button type="button" class="learn-hello-speak" data-speak-hello aria-label="${escapeHtml(tx("hearGreeting"))}">🔊</button>
    </div>
  `;
}

function flavorCardsHtml(country) {
  const flavor = flavorOf(country);
  if (!flavor) {
    return `<p>${sentenceHtml("country-hi", zh() ? country.highlightZh : country.highlight)}</p>`;
  }
  const foods = flavorList(flavor, "food");
  return `
    <div class="learn-flavor">
      <article class="learn-flavor-card">
        <h3>🍽️ ${escapeHtml(tx("foodDrink"))}</h3>
        <ul>${foods.map((item, index) => `<li>${sentenceHtml(`country-food-${index}`, item)}</li>`).join("")}</ul>
      </article>
      <article class="learn-flavor-card">
        <h3>🎭 ${escapeHtml(tx("cultureArts"))}</h3>
        <p>${sentenceHtml("country-culture", flavorText(flavor, "culture"))}</p>
      </article>
      <article class="learn-flavor-card">
        <h3>⭐ ${escapeHtml(tx("famousFor"))}</h3>
        <p>${sentenceHtml("country-famous", flavorText(flavor, "famous"))}</p>
      </article>
      <article class="learn-flavor-card">
        <h3>💡 ${escapeHtml(tx("funFact"))}</h3>
        <p>${sentenceHtml("country-fun", flavorText(flavor, "fun"))}</p>
      </article>
    </div>
  `;
}

async function paintCountryHero(country) {
  if (!country) return;
  const img = document.querySelector(`[data-hero="${country.id}"] [data-hero-photo]`);
  if (!img) return;
  const src = await loadCountryPhoto(country, zh() ? "zh-TW" : "en");
  if (!src || !document.querySelector(`[data-hero="${country.id}"]`)) return;
  img.src = src;
  img.hidden = false;
  img.closest(".learn-hero")?.classList.add("has-photo");
}

async function paintPassportCover(country) {
  if (!country) return;
  const host = document.querySelector(`[data-passport-cover="${country.id}"]`);
  const img = host?.querySelector("[data-passport-photo]");
  if (!host || !img) return;
  const src = await loadPassportCover(country);
  if (!src || !document.querySelector(`[data-passport-cover="${country.id}"]`)) return;
  img.onload = () => {
    img.hidden = false;
    host.classList.add("has-photo");
    host.closest(".learn-passport")?.querySelector("[data-passport-credit]")?.removeAttribute("hidden");
    const note = host.closest(".learn-passport")?.querySelector(".learn-passport-note");
    if (note) note.hidden = true;
  };
  img.onerror = () => {
    img.hidden = true;
    img.removeAttribute("src");
    host.classList.remove("has-photo");
  };
  img.src = src;
}

async function ensureCountryCities(country) {
  if (!country) return country;
  if (country.otherCities?.cities) return country;
  const file = CONTINENT_FILE[country.continent];
  if (!file) {
    country.otherCities = { cities: [] };
    return country;
  }
  if (!continentLoads.has(file)) {
    continentLoads.set(
      file,
      fetch(asset(`data/cities/${file}.json`)).then((response) => {
        if (!response.ok) throw new Error("cities");
        return response.json();
      }),
    );
  }
  try {
    const data = await continentLoads.get(file);
    const block = data?.[country.id] || {};
    country.otherCities = { cities: block.cities || [], note: block.note, noteZh: block.noteZh };
  } catch {
    continentLoads.delete(file);
    country.otherCities = { cities: [] };
  }
  return country;
}

function listenBarHtml(scope = "all") {
  const state = learnSpeechState();
  if (!speechAvailable()) return `<p class="learn-speech-miss">${escapeHtml(tx("speechUnavailable"))}</p>`;
  return `
    <div class="learn-listen">
      <button type="button" class="learn-listen-all" data-listen="${scope}">🔊 ${escapeHtml(tx("listenAll"))}</button>
      <div class="learn-listen-bar" data-listen-bar ${state.active ? "" : "hidden"}>
        <button type="button" data-listen-pause data-pause-label="${escapeHtml(tx("pause"))}" data-resume-label="${escapeHtml(tx("resume"))}">${escapeHtml(state.paused ? tx("resume") : tx("pause"))}</button>
        <button type="button" data-listen-stop>${escapeHtml(tx("stop"))}</button>
        <label>${escapeHtml(tx("speed"))}
          <select data-listen-speed>
            ${[0.85, 1, 1.25].map((value) => `<option value="${value}" ${state.rate === value ? "selected" : ""}>${value}×</option>`).join("")}
          </select>
        </label>
      </div>
    </div>
  `;
}

function sentenceHtml(key, text) {
  return splitSentences(text)
    .map((sentence, index) => `<span class="learn-sentence" data-sentence="${escapeHtml(`${key}-${index}`)}">${escapeHtml(sentence)}</span>`)
    .join(" ");
}

function spokenSentences(section, key, text) {
  return splitSentences(text).map((sentence, index) => ({ id: `${key}-${index}`, section, text: sentence }));
}

function sectionListenBtn(section) {
  if (!speechAvailable()) return "";
  return `<button type="button" class="learn-listen-mini" data-listen="${section}" aria-label="${escapeHtml(tx("listenSection"))}">🔊</button>`;
}

function wikiSearchHtml() {
  return `
    <form class="learn-wiki-search" data-wiki-search>
      <label>${escapeHtml(tx("wikiSearch"))}
        <input type="search" name="wiki" value="${escapeHtml(wikiQuery)}" placeholder="${escapeHtml(tx("wikiPlaceholder"))}" autocomplete="off" />
      </label>
      <button type="submit">${escapeHtml(tx("wikiGo"))}</button>
    </form>
    ${wikiStatus ? `<p class="learn-wiki-status">${escapeHtml(wikiStatus)}</p>` : ""}
    ${wikiHits.length ? `<ul class="learn-wiki-hits">${wikiHits.map((hit, index) => `
      <li>
        <button type="button" data-wiki-hit="${index}">
          ${hit.thumbnail ? `<img src="${escapeHtml(hit.thumbnail)}" alt="" />` : `<span class="learn-wiki-thumb"></span>`}
          <span>
            <strong>${escapeHtml(hit.title)}</strong>
            <em>${escapeHtml(hit.snippet || hit.description || "")}</em>
          </span>
        </button>
      </li>`).join("")}</ul>` : ""}
  `;
}

function citiesHtml(country) {
  const block = country?.otherCities;
  if (!block) {
    return `
      <section class="learn-cities">
        <p class="learn-kicker">${escapeHtml(tx("otherCities"))}</p>
        <p class="learn-city-note">${escapeHtml(tx("loadingCities"))}</p>
        ${wikiSearchHtml()}
      </section>
    `;
  }
  const cities = block.cities || [];
  const note = zh() ? block.noteZh || block.note : block.note;
  return `
    <section class="learn-cities" data-listen-section="cities">
      <div class="learn-section-head">
        <p class="learn-kicker">${escapeHtml(tx("otherCities"))}${cities.length ? ` · ${escapeHtml(tx("cityCount", { n: cities.length }))}` : ""}</p>
        ${sectionListenBtn("cities")}
      </div>
      ${note ? `<p class="learn-city-note">${escapeHtml(note)}</p>` : ""}
      <div class="learn-city-list">
        ${cities.map((city, index) => {
          const name = zh() ? city.nameZh || city.name : city.name;
          const other = zh() ? city.name : city.nameZh;
          return `
            <article class="learn-city" data-open-detail="${index}">
              <header>
                <h4>${escapeHtml(name)}${other && other !== name ? ` <span>${escapeHtml(other)}</span>` : ""}</h4>
                <em>${escapeHtml(zh() ? city.roleZh || city.role : city.role)}</em>
              </header>
              <p class="learn-city-pop">${escapeHtml(tx("aboutPeople", { n: formatNumber(city.population, getLocale()) }))}</p>
              <p>${sentenceHtml(`city-${index}`, zh() ? city.introZh : city.intro)}</p>
              <button type="button" class="learn-detail-link" data-open-detail="${index}">${escapeHtml(tx("viewDetails"))}</button>
              ${city.name === "Sydney" ? `<a class="learn-city-guide-link" href="#/cities/sydney">${escapeHtml(tx("cityGuideOpen"))}</a>` : ""}
            </article>
          `;
        }).join("")}
      </div>
      ${wikiSearchHtml()}
    </section>
  `;
}

function joinSpeech(bits) {
  return bits
    .filter(Boolean)
    .map((bit) => String(bit).replace(/[。.]+$/g, ""))
    .join(zh() ? "。" : ". ");
}

function wikiRecord() {
  if (!wikiPlace) return null;
  return {
    kind: "wiki",
    index: "wiki",
    name: wikiPlace.title,
    nameZh: wikiPlace.title,
    population: null,
    role: tx("wikiBadge"),
    roleZh: "維基百科",
    setting: Number.isFinite(wikiPlace.lat) ? formatCoord(wikiPlace.lat, wikiPlace.lng) : tx("wikiNoCoord"),
    settingZh: Number.isFinite(wikiPlace.lat) ? formatCoord(wikiPlace.lat, wikiPlace.lng) : tx("wikiNoCoord"),
    intro: wikiPlace.extract,
    introZh: wikiPlace.extract,
    lat: wikiPlace.lat,
    lng: wikiPlace.lng,
    detail: { overview: wikiPlace.extract, overviewZh: wikiPlace.extract },
  };
}

function placeRecord(country, index) {
  if (index === "wiki") return wikiRecord();
  if (index === "capital" || index === -1) {
    const info = country.capitalInfo;
    return {
      kind: "capital",
      index: -1,
      name: info.name,
      nameZh: info.nameZh,
      population: info.population,
      role: tx("capitalBadge"),
      roleZh: "首都",
      setting: info.setting,
      settingZh: info.settingZh,
      intro: info.intro,
      introZh: info.introZh,
      lat: info.lat,
      lng: info.lng,
      detail: info.detail,
    };
  }
  const city = country.otherCities?.cities?.[index];
  if (!city) return wikiRecord() || { kind: "city", index, name: "", nameZh: "", lat: country.lat, lng: country.lng, detail: {} };
  const geography = zh() ? city.detail?.geographyZh : city.detail?.geography;
  const setting = city.setting || (geography ? String(geography).split(zh() ? "。" : ".")[0] : "");
  const settingZh = city.settingZh || (city.detail?.geographyZh ? String(city.detail.geographyZh).split("。")[0] : "");
  return { kind: "city", index, ...city, setting, settingZh };
}

function detailPlaces(country) {
  const places = [{ key: "capital", label: zh() ? country.capitalInfo.nameZh : country.capitalInfo.name, badge: tx("capitalBadge") }].concat(
    (country.otherCities?.cities || []).map((city, index) => ({
      key: String(index),
      label: zh() ? city.nameZh : city.name,
      badge: zh() ? city.roleZh : city.role,
    })),
  );
  if (wikiPlace) places.push({ key: "wiki", label: wikiPlace.title, badge: tx("wikiBadge") });
  return places;
}

function speechItems(country, section = "all") {
  const taiwan = byId.get("TW");
  const items = [];
  if (section === "modal") {
    if (detailIndex === "wiki" && wikiPlace) {
      items.push(...spokenSentences("modal", "modal-wiki-title", wikiPlace.title));
      items.push(...spokenSentences("modal", "modal-wiki", wikiPlace.extract || ""));
      return items;
    }
    const place = placeRecord(country, detailIndex);
    const detail = place.detail || {};
    const blocks = [
      ["modal-overview", zh() ? detail.overviewZh : detail.overview],
      ["modal-economy", zh() ? detail.economyZh : detail.economy],
      ["modal-culture", zh() ? detail.cultureZh : detail.culture],
      ["modal-geo", zh() ? detail.geographyZh : detail.geography],
      ...(detail.landmarks || []).map((mark, i) => [`modal-mark-${i}`, `${zh() ? mark.nameZh : mark.name}. ${zh() ? mark.blurbZh : mark.blurb}`]),
    ];
    if (enrichPage?.extract) blocks.push(["modal-wiki", enrichPage.extract]);
    for (const [key, text] of blocks) items.push(...spokenSentences("modal", key, text || ""));
    return items;
  }
  if (section === "flag") {
    const flag = flagStories[country.id];
    if (flag) {
      items.push(...spokenSentences("flag", "flag-origin", zh() ? flag.originZh : flag.origin));
      items.push(...spokenSentences("flag", "flag-symbols", zh() ? flag.symbolsZh : flag.symbols));
    }
    return items;
  }
  if (section === "passport") {
    const info = passportStories[country.id] || passportOf(country);
    if (info) {
      items.push(...spokenSentences("passport", "passport-color", zh() ? info.colorStoryZh : info.colorStory));
      items.push(...spokenSentences("passport", "passport-emblem", zh() ? info.emblemStoryZh : info.emblemStory));
    }
    return items;
  }
  if (section === "diplomatic") {
    items.push(...spokenSentences("diplomatic", "diplomatic-note", diplomaticNote(country.id)));
    return items;
  }
  if (section === "all" || section === "country") {
    const flavor = flavorOf(country);
    items.push(...spokenSentences("country", "country-name", countryName(country)));
    items.push(...spokenSentences("country", "country-hook", flavorText(flavor, "hook") || (zh() ? country.highlightZh : country.highlight)));
    if (flavor?.greeting) {
      items.push(...spokenSentences("country", "country-hello", `${flavor.greeting.native}. ${flavor.greeting.roman}. ${zh() ? flavor.greeting.meaningZh : flavor.greeting.meaning}`));
    }
    if (section === "all") {
      const flag = flagStories[country.id];
      if (flag) {
        items.push(...spokenSentences("flag", "flag-origin", zh() ? flag.originZh : flag.origin));
        items.push(...spokenSentences("flag", "flag-symbols", zh() ? flag.symbolsZh : flag.symbols));
      }
      const passport = passportStories[country.id] || passportOf(country);
      if (passport) {
        items.push(...spokenSentences("passport", "passport-color", zh() ? passport.colorStoryZh : passport.colorStory));
        items.push(...spokenSentences("passport", "passport-emblem", zh() ? passport.emblemStoryZh : passport.emblemStory));
      }
      const diploNote = diplomaticNote(country.id);
      if (diploNote) items.push(...spokenSentences("diplomatic", "diplomatic-note", diploNote));
    }
    flavorList(flavor, "food").forEach((item, index) => {
      items.push(...spokenSentences("country", `country-food-${index}`, item));
    });
    items.push(...spokenSentences("country", "country-culture", flavorText(flavor, "culture")));
    items.push(...spokenSentences("country", "country-famous", flavorText(flavor, "famous")));
    items.push(...spokenSentences("country", "country-fun", flavorText(flavor, "fun")));
    if (country.id !== "TW" && taiwan) {
      items.push(...spokenSentences("country", "country-cmp", tx("compareTw")));
      items.push(...spokenSentences("country", "country-area", `${tx("areaRatio")} ${ratioText(country.area, taiwan.area)}`));
      items.push(...spokenSentences("country", "country-pop", `${tx("popRatio")} ${ratioText(country.population, taiwan.population)}`));
      items.push(...spokenSentences("country", "country-inc", `${tx("incomeRatio")} ${ratioText(country.gdpPerCapita, taiwan.gdpPerCapita)}`));
    }
  }
  if (section === "all" || section === "capital") {
    const info = country.capitalInfo;
    if (info) {
      items.push(...spokenSentences("capital", "capital-name", zh() ? info.nameZh : info.name));
      items.push(...spokenSentences("capital", "capital-set", zh() ? info.settingZh : info.setting));
      items.push(...spokenSentences("capital", "capital-intro", zh() ? info.introZh : info.intro));
    }
  }
  if (section === "all" || section === "cities") {
    const block = country.otherCities;
    if (block?.note || block?.noteZh) items.push(...spokenSentences("cities", "cities-note", zh() ? block.noteZh : block.note));
    (block?.cities || []).forEach((city, index) => {
      items.push(...spokenSentences("cities", `city-${index}`, `${zh() ? city.nameZh : city.name}. ${zh() ? city.introZh : city.intro}`));
    });
  }
  return items;
}

function capitalHtml(country) {
  const info = country?.capitalInfo;
  if (!info) return "";
  const name = zh() ? info.nameZh || info.name : info.name;
  const otherName = zh() ? info.name : info.nameZh;
  const also = Array.isArray(info.also) ? info.also : [];
  const places = Array.isArray(info.places) ? info.places : [];
  return `
    <section class="learn-capital learn-place-card" data-open-detail="capital">
      <div class="learn-section-head">
        <p class="learn-kicker">${escapeHtml(tx("capitalSpotlight"))}</p>
        ${sectionListenBtn("capital")}
      </div>
      <h3>${escapeHtml(name)}${otherName && otherName !== name ? ` <span>${escapeHtml(otherName)}</span>` : ""}</h3>
      <p class="learn-role-tag">${escapeHtml(tx("capitalBadge"))}</p>
      <dl class="learn-capital-meta">
        <div><dt>${escapeHtml(tx("capitalPop"))}</dt><dd>${escapeHtml(tx("aboutPeople", { n: formatNumber(info.population, getLocale()) }))}</dd></div>
        <div><dt>${escapeHtml(tx("setting"))}</dt><dd>${escapeHtml(zh() ? info.settingZh : info.setting)}</dd></div>
      </dl>
      ${also.length ? `<p class="learn-also-label">${escapeHtml(tx("alsoCapitals"))}</p><ul class="learn-capital-also">${also.map((item) => `<li><strong>${escapeHtml(zh() ? item.nameZh || item.name : item.name)}</strong><span>${escapeHtml(zh() ? item.roleZh || item.role : item.role)}</span></li>`).join("")}</ul>` : ""}
      <p>${sentenceHtml("capital-intro", zh() ? info.introZh : info.intro)}</p>
      <button type="button" class="learn-detail-link" data-open-detail="capital">${escapeHtml(tx("viewDetails"))}</button>
    </section>
  `;
}

function continentName(value) {
  return zh() ? CONTINENT_ZH[value] || value : value;
}

function groupName(value) {
  return zh() ? GROUP_ZH[value] || value : value;
}

function readProgress() {
  try {
    const raw = JSON.parse(localStorage.getItem(PROGRESS_KEY) || "null");
    learned = new Set(Array.isArray(raw?.learned) ? raw.learned : []);
  } catch {
    learned = new Set();
  }
}

function writeProgress() {
  try {
    localStorage.setItem(PROGRESS_KEY, JSON.stringify({ learned: [...learned], updated: new Date().toISOString() }));
  } catch {
    /* private mode */
  }
}

function readShowTaiwan() {
  try {
    const raw = localStorage.getItem(SHOW_TW_KEY);
    showTaiwan = raw == null ? true : raw !== "0";
  } catch {
    showTaiwan = true;
  }
}

function writeShowTaiwan() {
  try {
    localStorage.setItem(SHOW_TW_KEY, showTaiwan ? "1" : "0");
  } catch {
    /* private mode */
  }
}

function readQuiz() {
  try {
    const raw = JSON.parse(localStorage.getItem(QUIZ_KEY) || "null");
    if (raw && typeof raw === "object") quizState = { score: 0, streak: 0, best: 0, missed: [], correctIds: [], ...raw };
  } catch {
    /* keep defaults */
  }
}

function writeQuiz() {
  try {
    localStorage.setItem(QUIZ_KEY, JSON.stringify(quizState));
  } catch {
    /* private mode */
  }
}

export async function loadLearnData() {
  if (countries.length) return;
  const [list, shapes, , flags, passports] = await Promise.all([
    fetch(asset("data/learn-countries.json")).then((response) => response.json()),
    fetch(asset("data/learn-countries.geojson")).then((response) => response.json()),
    loadLearnFlavor(),
    fetch(asset("data/learn-flags.json")).then((response) => response.json()).catch(() => ({})),
    loadLearnPassports(),
  ]);
  countries = list;
  byId = new Map(list.map((country) => [country.id, country]));
  geo = shapes;
  flagStories = flags || {};
  passportStories = passports || {};
  readProgress();
  readQuiz();
  readShowTaiwan();
  dailyId = dailyCountryId();
}

export function mountLearn(options = {}) {
  onExplore = options.onExplore || null;
  const root = document.querySelector("#learn-view");
  if (!root || mounted) return;
  mounted = true;
  root.innerHTML = `
    <div class="learn-shell">
      <aside class="learn-side">
        <div class="learn-progress">
          <div class="learn-progress-top"><strong data-learn="progress"></strong><span id="learn-count"></span></div>
          <div class="learn-bar"><span id="learn-bar"></span></div>
          <div id="learn-continents" class="learn-continents"></div>
          <div class="learn-progress-actions">
            <button type="button" id="learn-export"></button>
            <button type="button" id="learn-import"></button>
            <input id="learn-import-file" type="file" accept="application/json" hidden />
          </div>
        </div>
        <div class="learn-daily">
          <button type="button" id="learn-daily"></button>
          <button type="button" id="learn-random"></button>
        </div>
        <label class="learn-search"><span class="sr-only" id="learn-search-label"></span><input id="learn-search" type="search" /></label>
        <ul id="learn-suggest" hidden></ul>
        <div class="learn-tabs" role="tablist">
          <button type="button" data-panel="card"></button>
          <button type="button" data-panel="quiz"></button>
          <button type="button" data-panel="rankings"></button>
          <button type="button" data-panel="list"></button>
        </div>
        <div id="learn-panel" class="learn-panel"></div>
      </aside>
      <div id="learn-detail" class="learn-detail" hidden></div>
      <div id="learn-split" class="learn-split" role="separator" aria-orientation="vertical" tabindex="0"></div>
      <div class="learn-map-wrap">
        <div class="learn-theme">
          <label><span id="learn-theme-label"></span>
            <select id="learn-theme"></select>
          </label>
          <div id="learn-legend" class="learn-legend"></div>
        </div>
        <div id="learn-map"></div>
        <div id="learn-diplo-map" class="learn-diplo-map" hidden></div>
        <div id="learn-tip" class="learn-tip" hidden></div>
      </div>
    </div>
  `;
  bindLearn(root);
  bindLearnSpeech(root);
  bindLearnSplit(root);
  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeDetail();
  });
  createLearnMap(document.querySelector("#learn-map"), geo);
  setLearnPick((id) => {
    if (quiz?.type === "map" && !quiz.answered) answerQuiz(id);
    else openCountry(id);
  });
  setLearnPinPick((kind, index) => {
    const country = byId.get(selectedId);
    if (!country) return;
    if (kind === "wiki") openWikiPlace(country, wikiPlace);
    else openDetail(country, kind === "capital" ? "capital" : String(index));
  });
  setLearnHover((id) => {
    const tip = document.querySelector("#learn-tip");
    if (!tip) return;
    const country = byId.get(id);
    tip.hidden = !country;
    tip.textContent = country ? hoverTipText(country) : "";
  });
  paintLearnChrome();
  renderLearn();
  clockTimer = window.setInterval(() => {
    const node = document.querySelector("#learn-clock");
    const country = byId.get(selectedId);
    if (node && country) node.textContent = localTime(country);
  }, 30000);
}

export function showLearn(countryId) {
  document.querySelector("#learn-view").hidden = false;
  if (!mounted) mountLearn({ onExplore });
  if (countryId && byId.has(countryId)) openCountry(countryId, false);
  else renderLearn();
  requestAnimationFrame(() => resizeLearnMap());
}

export function hideLearn() {
  stopLearnSpeech();
  closeDetail();
  const view = document.querySelector("#learn-view");
  if (view) view.hidden = true;
}

export function refreshLearn() {
  if (!mounted) return;
  stopLearnSpeech();
  paintLearnChrome();
  renderLearn();
  paintMap();
  const country = currentCountry();
  if (country && !country.otherCities) {
    void ensureCountryCities(country).then(() => {
      if (currentCountry()?.id === country.id) renderLearn();
    });
  }
  if (detailIndex != null && detailIndex !== "wiki" && country) void enrichOpenPlace(country);
}

function clampSideWidth(width) {
  const max = Math.max(SIDE_WIDTH_MIN, Math.round(window.innerWidth * 0.65));
  return Math.max(SIDE_WIDTH_MIN, Math.min(max, Math.round(width)));
}

function applySideWidth(width, persist = false) {
  sideWidth = clampSideWidth(width);
  document.querySelector("#learn-view")?.style.setProperty("--learn-side-width", `${sideWidth}px`);
  if (persist) {
    try {
      localStorage.setItem(SIDE_WIDTH_KEY, String(sideWidth));
    } catch {
      /* private mode */
    }
  }
  resizeLearnMap();
  highlightOpenPlace();
}

function readSideWidth() {
  try {
    const raw = Number(localStorage.getItem(SIDE_WIDTH_KEY));
    sideWidth = Number.isFinite(raw) && raw > 0 ? raw : SIDE_WIDTH_DEFAULT;
  } catch {
    sideWidth = SIDE_WIDTH_DEFAULT;
  }
  applySideWidth(sideWidth);
}

function bindLearnSplit(root) {
  readSideWidth();
  const split = root.querySelector("#learn-split");
  const shell = root.querySelector(".learn-shell");
  if (!split || !shell) return;
  split.setAttribute("aria-label", tx("resizePanel"));
  split.title = tx("resizePanel");
  let dragging = false;
  const onMove = (event) => {
    if (!dragging) return;
    applySideWidth(event.clientX - shell.getBoundingClientRect().left);
  };
  const onUp = () => {
    if (!dragging) return;
    dragging = false;
    split.classList.remove("is-dragging");
    shell.classList.remove("is-resizing");
    applySideWidth(sideWidth, true);
    window.removeEventListener("pointermove", onMove);
    window.removeEventListener("pointerup", onUp);
  };
  split.addEventListener("pointerdown", (event) => {
    if (window.innerWidth <= 860) return;
    event.preventDefault();
    dragging = true;
    split.classList.add("is-dragging");
    shell.classList.add("is-resizing");
    split.setPointerCapture?.(event.pointerId);
    window.addEventListener("pointermove", onMove);
    window.addEventListener("pointerup", onUp);
  });
  split.addEventListener("dblclick", () => applySideWidth(SIDE_WIDTH_DEFAULT, true));
  window.addEventListener("resize", () => {
    applySideWidth(sideWidth);
  });
}

function bindLearn(root) {
  root.querySelector("#learn-theme").addEventListener("change", (event) => {
    theme = event.target.value;
    if (theme !== "passportColor") passportFamilyFilter = "";
    diplomaticHighlight = false;
    setLearnAutoFit(true);
    void applyTheme();
  });
  root.querySelector("#learn-legend").addEventListener("click", (event) => {
    const button = event.target.closest("button[data-passport-family]");
    if (!button || theme !== "passportColor") return;
    const family = button.dataset.passportFamily;
    passportFamilyFilter = passportFamilyFilter === family ? "" : family;
    paintMap();
    paintLegend();
  });
  root.querySelectorAll("[data-panel]").forEach((button) => {
    button.addEventListener("click", () => {
      panel = button.dataset.panel;
      if (panel === "quiz" && !quiz) startQuiz();
      renderLearn();
    });
  });
  root.querySelector("#learn-daily").addEventListener("click", () => {
    dailyOverride = "";
    openDaily();
  });
  root.querySelector("#learn-random").addEventListener("click", () => {
    const pool = countries.filter((country) => country.id !== currentDaily().id);
    dailyOverride = pool[Math.floor(Math.random() * pool.length)].id;
    openDaily();
  });
  root.querySelector("#learn-export").addEventListener("click", exportProgress);
  root.querySelector("#learn-import").addEventListener("click", () => root.querySelector("#learn-import-file").click());
  root.querySelector("#learn-import-file").addEventListener("change", importProgress);
  const search = root.querySelector("#learn-search");
  search.addEventListener("input", () => paintSuggest(search.value));
  root.querySelector("#learn-continents").addEventListener("click", (event) => {
    const button = event.target.closest("button[data-continent]");
    if (!button) return;
    continentFilter = continentFilter === button.dataset.continent ? "" : button.dataset.continent;
    panel = "list";
    renderLearn();
  });
}

function paintLearnChrome() {
  const root = document.querySelector("#learn-view");
  if (!root) return;
  root.querySelector("[data-learn=progress]").textContent = tx("progress");
  root.querySelector("#learn-daily").textContent = tx("daily");
  root.querySelector("#learn-random").textContent = tx("random");
  root.querySelector("#learn-search").placeholder = tx("search");
  root.querySelector("#learn-theme-label").textContent = tx("theme");
  root.querySelector("#learn-export").textContent = tx("exportProgress");
  root.querySelector("#learn-import").textContent = tx("importProgress");
  const labels = { card: "card", quiz: "quiz", rankings: "rankings", list: "list" };
  root.querySelectorAll("[data-panel]").forEach((button) => {
    button.textContent = tx(labels[button.dataset.panel]);
    button.setAttribute("aria-selected", button.dataset.panel === panel ? "true" : "false");
  });
  const split = root.querySelector("#learn-split");
  if (split) {
    split.setAttribute("aria-label", tx("resizePanel"));
    split.title = tx("resizePanel");
  }
  const select = root.querySelector("#learn-theme");
  const themeKeys = {
    progress: "progressTheme",
    population: "population",
    area: "area",
    gdpCapita: "gdpCapita",
    gdp: "gdp",
    continent: "continentTheme",
    language: "language",
    religion: "religion",
    passportColor: "passportColorTheme",
    diplomaticCount: "diplomaticCountTheme",
  };
  select.innerHTML = THEMES.map((key) => `<option value="${key}">${escapeHtml(tx(themeKeys[key]))}</option>`).join("");
  select.value = theme;
  paintProgress();
  paintLegend();
}

function paintProgress() {
  const total = countries.length;
  const count = countries.filter((country) => learned.has(country.id)).length;
  const countNode = document.querySelector("#learn-count");
  const bar = document.querySelector("#learn-bar");
  if (countNode) countNode.textContent = tx("learnedOf", { n: count, total });
  if (bar) bar.style.width = `${total ? (count / total) * 100 : 0}%`;
  const box = document.querySelector("#learn-continents");
  if (!box) return;
  box.innerHTML = CONTINENTS.map((name) => {
    const group = countries.filter((country) => country.continent === name);
    const done = group.filter((country) => learned.has(country.id)).length;
    const on = continentFilter === name ? " is-on" : "";
    return `<button type="button" class="learn-continent${on}" data-continent="${name}"><span>${escapeHtml(continentName(name))}</span><strong>${done}/${group.length}</strong></button>`;
  }).join("");
}

function passportInfo(countryId) {
  return passportStories[countryId] || passportOf({ id: countryId });
}

function passportFamilyOf(countryId) {
  const name = String(passportInfo(countryId)?.coverColorName || "").toLowerCase();
  if (!name) return "";
  if (name.includes("black") || name.includes("brown")) return "black";
  if (name.includes("green") || name.includes("teal")) return "green";
  if (name.includes("blue") || name.includes("navy")) return "blue";
  if (name.includes("red") || name.includes("burgundy") || name.includes("maroon") || name.includes("crimson")) return "red";
  return "";
}

function passportFamilyCounts() {
  const counts = { red: 0, blue: 0, green: 0, black: 0 };
  for (const country of countries) {
    const family = passportFamilyOf(country.id);
    if (family) counts[family] += 1;
  }
  return counts;
}

function passportColorLabel(countryId) {
  const info = passportInfo(countryId);
  if (!info) return "";
  return zh() ? info.coverColorNameZh || info.coverColorName : info.coverColorName;
}

function hoverTipText(country) {
  const base = `${country.flag} ${countryName(country)}`;
  if (diplomaticHighlight && selectedId) {
    if (country.id === selectedId) return `${base} · ${tx("diplomaticHoverSelf")}`;
    const allies = new Set(alliesOf(selectedId, countryIds()));
    return `${base} · ${allies.has(country.id) ? tx("diplomaticHoverAlly") : tx("diplomaticHoverNone")}`;
  }
  if (theme === "diplomaticCount") {
    const info = diplomaticOf(country.id);
    if (info) return `${base} · ${tx("diplomaticAlliesCount", { n: info.allyCount })}`;
  }
  if (theme !== "passportColor") return base;
  const color = passportColorLabel(country.id);
  return color ? `${base} · ${color}` : base;
}

function passportThemeHint(country) {
  if (theme !== "passportColor") return "";
  const color = passportColorLabel(country.id);
  if (!color) return "";
  return `<p class="learn-passport-map-hint">${escapeHtml(tx("passportColorTheme"))}: ${escapeHtml(color)}</p>`;
}

async function ensurePassportStories() {
  if (Object.keys(passportStories).length) return passportStories;
  passportStories = (await loadLearnPassports()) || {};
  return passportStories;
}

async function ensureDiplomatic() {
  if (diplomaticReady()) return;
  await loadLearnDiplomatic();
}

async function applyTheme() {
  if (theme === "passportColor") await ensurePassportStories();
  if (theme === "diplomaticCount" || diplomaticHighlight) await ensureDiplomatic();
  renderLearn();
}

function paintDiplomaticMapLegend() {
  const box = document.querySelector("#learn-diplo-map");
  if (!box) return;
  if (!diplomaticHighlight || !selectedId || !diplomaticReady()) {
    box.hidden = true;
    box.innerHTML = "";
    return;
  }
  const country = byId.get(selectedId);
  box.hidden = false;
  box.innerHTML = `
    <strong>${escapeHtml(country ? countryName(country) : "")}</strong>
    <span><i style="background:${DIPLO_SELECTED}"></i>${escapeHtml(tx("diplomaticSelected"))}</span>
    <span><i style="background:${DIPLO_ALLY}"></i>${escapeHtml(tx("diplomaticAllyLegend"))}</span>
    <span><i style="background:${DIPLO_NONE}"></i>${escapeHtml(tx("diplomaticNoneLegend"))}</span>
    <button type="button" data-diplo-close aria-label="${escapeHtml(tx("diplomaticClose"))}">×</button>
  `;
  box.querySelector("[data-diplo-close]")?.addEventListener("click", () => {
    diplomaticHighlight = false;
    setLearnAutoFit(true);
    renderLearn();
    if (selectedId) selectCountryOnMap(selectedId);
  });
}

function paintLegend() {
  const box = document.querySelector("#learn-legend");
  if (!box) return;
  if (theme === "progress") {
    box.innerHTML = `<span><i style="background:#1f8a78"></i>${escapeHtml(tx("legendLearned"))}</span><span><i style="background:#d5ddd8"></i>${escapeHtml(tx("legendOpen"))}</span>`;
    return;
  }
  if (theme === "continent") {
    box.innerHTML = CONTINENTS.map((name) => `<span><i style="background:${CONTINENT_COLOR[name]}"></i>${escapeHtml(continentName(name))}</span>`).join("");
    return;
  }
  if (theme === "language" || theme === "religion") {
    const key = theme === "language" ? "langGroup" : "religionGroup";
    const groups = [...new Set(countries.map((country) => country[key]))];
    box.innerHTML = groups.map((name) => `<span><i style="background:${hashColor(name)}"></i>${escapeHtml(groupName(name))}</span>`).join("");
    return;
  }
  if (theme === "diplomaticCount") {
    const values = countries.map((country) => diplomaticOf(country.id)?.allyCount).filter((value) => Number.isFinite(value)).sort((a, b) => a - b);
    if (!values.length) {
      box.innerHTML = "";
      return;
    }
    const marks = [0, 0.25, 0.5, 0.75, 1].map((part) => values[Math.min(values.length - 1, Math.floor(part * (values.length - 1)))]);
    box.innerHTML = marks.map((value, index) => `<span><i style="background:${ramp(index / 4)}"></i>${escapeHtml(String(value))}</span>`).join("");
    return;
  }
  if (theme === "passportColor") {
    const counts = passportFamilyCounts();
    box.innerHTML = PASSPORT_FAMILIES.map((family) => {
      const on = passportFamilyFilter === family ? " is-on" : "";
      const pressed = passportFamilyFilter === family ? "true" : "false";
      return `<button type="button" class="learn-legend-filter${on}" data-passport-family="${family}" aria-pressed="${pressed}"><i style="background:${PASSPORT_FAMILY_COLOR[family]}"></i>${escapeHtml(tx(`passport${family[0].toUpperCase()}${family.slice(1)}`))} (${counts[family]})</button>`;
    }).join("");
    return;
  }
  const values = countries.map((country) => numeric(country)).filter((value) => value != null).sort((a, b) => a - b);
  const marks = [0, 0.25, 0.5, 0.75, 1].map((part) => values[Math.min(values.length - 1, Math.floor(part * (values.length - 1)))] );
  box.innerHTML = marks.map((value, index) => `<span><i style="background:${ramp(index / 4)}"></i>${escapeHtml(legendValue(value))}</span>`).join("");
}

function numeric(country) {
  if (theme === "population") return country.population;
  if (theme === "area") return country.area;
  if (theme === "gdp") return country.gdp;
  if (theme === "gdpCapita") return country.gdpPerCapita;
  if (theme === "diplomaticCount") return diplomaticOf(country.id)?.allyCount ?? null;
  return null;
}

function paintMap() {
  const colors = {};
  const values = countries.map((country) => numeric(country)).filter((value) => Number.isFinite(value));
  const min = Math.min(...values);
  const max = Math.max(...values);
  for (const country of countries) {
    if (diplomaticHighlight && selectedId && diplomaticReady()) {
      if (country.id === selectedId) colors[country.id] = DIPLO_SELECTED;
      else if (alliesOf(selectedId, countryIds()).includes(country.id)) colors[country.id] = DIPLO_ALLY;
      else colors[country.id] = DIPLO_NONE;
    }
    else if (theme === "progress") colors[country.id] = learned.has(country.id) ? "#1f8a78" : "#d5ddd8";
    else if (theme === "continent") colors[country.id] = CONTINENT_COLOR[country.continent] || "#d5ddd8";
    else if (theme === "language") colors[country.id] = hashColor(country.langGroup);
    else if (theme === "religion") colors[country.id] = hashColor(country.religionGroup);
    else if (theme === "passportColor") {
      const family = passportFamilyOf(country.id);
      if (!family) colors[country.id] = PASSPORT_FAMILY_MUTED;
      else if (passportFamilyFilter && passportFamilyFilter !== family) colors[country.id] = PASSPORT_FAMILY_MUTED;
      else colors[country.id] = PASSPORT_FAMILY_COLOR[family];
    }
    else {
      const value = numeric(country);
      if (!Number.isFinite(value) || max === min) colors[country.id] = "#d5ddd8";
      else colors[country.id] = ramp((Math.log(value + 1) - Math.log(min + 1)) / (Math.log(max + 1) - Math.log(min + 1)));
    }
  }
  paintLearnMap(colors);
  selectCountryOnMap(selectedId);
  highlightOpenPlace();
  paintDiplomaticMapLegend();
}

function mapPad() {
  if (window.innerWidth <= 860) {
    const sheet = detailIndex != null && !document.querySelector("#learn-detail")?.classList.contains("is-collapsed");
    return { top: 52, right: 20, bottom: sheet ? Math.round(window.innerHeight * 0.46) : 28, left: 20 };
  }
  const side = document.querySelector(".learn-side")?.getBoundingClientRect().width || 380;
  const panel = document.querySelector("#learn-detail:not([hidden])")?.getBoundingClientRect().width || 0;
  return { top: 64, right: 36, bottom: 36, left: Math.max(28, Math.round(panel - side + 20)) };
}

function highlightOpenPlace() {
  if (detailIndex == null) return;
  const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
  const place = country ? placeRecord(country, detailIndex) : wikiRecord();
  if (place?.lat) highlightLearnPlace(place.lat, place.lng, mapPad());
}

function ramp(part) {
  const stops = [
    [232, 240, 236],
    [168, 206, 196],
    [79, 154, 142],
    [31, 110, 104],
    [15, 70, 74],
  ];
  const scaled = Math.max(0, Math.min(1, part)) * (stops.length - 1);
  const index = Math.min(stops.length - 2, Math.floor(scaled));
  const mix = scaled - index;
  const a = stops[index];
  const b = stops[index + 1];
  const rgb = a.map((channel, i) => Math.round(channel + (b[i] - channel) * mix));
  return `rgb(${rgb.join(",")})`;
}

function hashColor(value) {
  let hash = 0;
  for (const char of String(value)) hash = (hash * 31 + char.charCodeAt(0)) >>> 0;
  return `hsl(${hash % 360} 42% 62%)`;
}

function renderLearn() {
  paintLearnChrome();
  const host = document.querySelector("#learn-panel");
  if (!host) return;
  if (panel === "quiz") host.innerHTML = quizHtml();
  else if (panel === "rankings") host.innerHTML = rankingsHtml();
  else if (panel === "list") host.innerHTML = listHtml();
  else if (panel === "daily") host.innerHTML = dailyHtml();
  else host.innerHTML = selectedId ? cardHtml(byId.get(selectedId)) : `<p class="learn-empty">${escapeHtml(tx("pickCountry"))}</p>`;
  bindPanel(host);
  paintMap();
  renderDetail();
  paintSpeechChrome();
}

function openCountry(id, fly = true) {
  if (!byId.has(id)) return;
  if (selectedId !== id) {
    stopLearnSpeech();
    closeDetail();
    wikiHits = [];
    wikiQuery = "";
    wikiStatus = "";
    wikiPlace = null;
  }
  selectedId = id;
  panel = "card";
  diplomaticQuery = "";
  diplomaticContinent = "";
  diplomaticExpanded = false;
  renderLearn();
  if (fly) selectCountryOnMap(id);
  const hash = `#/learn/${id}`;
  if (window.location.hash !== hash) history.replaceState(null, "", hash);
  const token = ++cityToken;
  const country = byId.get(id);
  void ensureCountryCities(country).then(() => {
    if (token !== cityToken || selectedId !== id) return;
    renderLearn();
    if (fly) selectCountryOnMap(id);
  });
  const diploToken = ++diplomaticToken;
  void ensureDiplomatic().then(() => {
    if (diploToken !== diplomaticToken || selectedId !== id) return;
    renderLearn();
  });
}

function cardHtml(country) {
  if (!country) return "";
  const taiwan = byId.get("TW");
  const learnedOn = learned.has(country.id);
  return `
    <article class="learn-card">
      ${listenBarHtml()}
      ${heroHtml(country)}
      <header>
        <img src="https://flagcdn.com/w80/${country.iso2.toLowerCase()}.png" alt="" width="48" height="32" />
        <div class="learn-card-title">
          <h2>${escapeHtml(country.flag)} ${escapeHtml(countryName(country))}</h2>
          <p>${escapeHtml(zh() ? country.name : country.nameZh)} · ${escapeHtml(country.iso3)}</p>
          ${passportThemeHint(country)}
        </div>
        ${country.id === "TW" ? "" : `<label class="learn-show-tw"><input type="checkbox" data-show-tw ${showTaiwan ? "checked" : ""} /><span>${escapeHtml(tx("showTaiwan"))}</span></label>`}
      </header>
      ${greetingHtml(country)}
      ${flagStoryHtml(country)}
      ${passportStoryHtml(country)}
      ${diplomaticHtml(country)}
      <dl class="learn-stats">
        <div><dt>${escapeHtml(tx("capital"))}</dt><dd>${escapeHtml(capitalName(country))}</dd></div>
        <div><dt>${escapeHtml(tx("localTime"))}</dt><dd id="learn-clock">${escapeHtml(localTime(country))}</dd></div>
        <div><dt>${escapeHtml(tx("continentTheme"))}</dt><dd>${escapeHtml(continentName(country.continent))} · ${escapeHtml(country.subregion)}</dd></div>
        <div><dt>${escapeHtml(tx("populationLabel"))}</dt><dd>${escapeHtml(formatPopulation(country.population))}${taiwanStat(country, taiwan, "population")}</dd></div>
        <div><dt>${escapeHtml(tx("areaLabel"))}</dt><dd>${escapeHtml(formatArea(country.area))}${taiwanStat(country, taiwan, "area")}</dd></div>
        <div><dt>${escapeHtml(tx("gdpLabel"))}</dt><dd>${escapeHtml(formatGdp(country.gdp))}${taiwanStat(country, taiwan, "gdp")}</dd></div>
        <div><dt>${escapeHtml(tx("gdpCapitaLabel"))}</dt><dd>${escapeHtml(formatGdpCapita(country.gdpPerCapita))}${taiwanStat(country, taiwan, "gdpCapita")}</dd></div>
        <div><dt>${escapeHtml(tx("languages"))}</dt><dd>${escapeHtml((country.languages || []).join(zh() ? "、" : ", ") || "—")}</dd></div>
        <div><dt>${escapeHtml(tx("religionLabel"))}</dt><dd>${escapeHtml(zh() ? country.religionZh : country.religion)}</dd></div>
        <div><dt>${escapeHtml(tx("currency"))}</dt><dd>${escapeHtml(currencyText(country))}</dd></div>
      </dl>
      ${country.id === "TW" ? "" : compareHtml(country, taiwan)}
      <section data-listen-section="country">
        <div class="learn-section-head">
          <h3>${escapeHtml(tx("flavorTitle"))}</h3>
          ${sectionListenBtn("country")}
        </div>
        <p class="learn-country-name-speech">${sentenceHtml("country-name", countryName(country))}</p>
        ${flavorCardsHtml(country)}
      </section>
      ${country.id === "AU" ? `<p class="learn-city-guide-banner"><a href="#/cities/sydney">${escapeHtml(tx("cityGuideOpen"))}</a> · ${escapeHtml(tx("cityGuideBanner"))}</p>` : ""}
      <div data-listen-section="capital">${capitalHtml(country)}</div>
      ${citiesHtml(country)}
      <div class="learn-actions">
        <button type="button" data-learn-act="toggle">${escapeHtml(learnedOn ? tx("marked") : tx("markLearned"))}</button>
        <button type="button" data-learn-act="compare">${escapeHtml(tx("compareOther"))}</button>
        <button type="button" data-learn-act="explore">${escapeHtml(tx("explore"))}</button>
      </div>
    </article>
  `;
}

function taiwanStat(country, taiwan, kind) {
  if (!showTaiwan || !taiwan || country.id === "TW") return "";
  const label = zh() ? "台灣" : "TW";
  let value = "—";
  if (kind === "population") value = formatPopulation(taiwan.population);
  if (kind === "area") value = formatArea(taiwan.area);
  if (kind === "gdp") value = formatGdp(taiwan.gdp);
  if (kind === "gdpCapita") value = formatGdpCapita(taiwan.gdpPerCapita);
  return `<small class="learn-tw-stat">${escapeHtml(label)} ${escapeHtml(value)}</small>`;
}

function compareHtml(country, taiwan) {
  if (!taiwan) return "";
  return `
    <section class="learn-compare">
      <h3>${sentenceHtml("country-cmp", tx("compareTw"))}</h3>
      <ul>
        <li><span>${escapeHtml(tx("areaRatio"))}</span><strong>${sentenceHtml("country-area", ratioText(country.area, taiwan.area))}</strong></li>
        <li><span>${escapeHtml(tx("popRatio"))}</span><strong>${sentenceHtml("country-pop", ratioText(country.population, taiwan.population))}</strong></li>
        <li><span>${escapeHtml(tx("incomeRatio"))}</span><strong>${sentenceHtml("country-inc", ratioText(country.gdpPerCapita, taiwan.gdpPerCapita))}</strong></li>
        <li><span>${escapeHtml(tx("distance"))}</span><strong>${escapeHtml(tx("km", { n: formatNumber(Math.round(haversine(TAIPEI.lat, TAIPEI.lng, country.lat, country.lng)), getLocale()) }))}</strong></li>
        <li><span>${escapeHtml(tx("timeDiff"))}</span><strong>${escapeHtml(timeDiffText(country))}</strong></li>
      </ul>
    </section>
  `;
}

function ratioText(value, base) {
  if (!Number.isFinite(value) || !Number.isFinite(base) || base === 0) return "—";
  const ratio = value / base;
  if (ratio >= 1) return tx("times", { n: ratio >= 10 ? Math.round(ratio) : ratio.toFixed(1) });
  const inverse = base / value;
  return tx("smaller", { n: inverse >= 10 ? Math.round(inverse) : inverse.toFixed(1) });
}

function formatPopulation(value) {
  return formatNumber(value, getLocale());
}

function formatArea(value) {
  if (!Number.isFinite(value)) return "—";
  return `${formatNumber(value, getLocale())} km²`;
}

function trimUnit(value, digits) {
  return value.toFixed(digits).replace(/\.0+$/, "").replace(/(\.\d*[1-9])0+$/, "$1");
}

function formatGdp(value) {
  if (!Number.isFinite(value)) return tx("noGdp");
  const abs = Math.abs(value);
  const sign = value < 0 ? "-" : "";
  if (zh()) {
    if (abs >= 1e12) return `${sign}${trimUnit(abs / 1e12, 2)} 兆美元`;
    if (abs >= 1e8) {
      const yi = abs / 1e8;
      const text = yi >= 100 ? formatNumber(Math.round(yi), getLocale()) : trimUnit(yi, 1);
      return `${sign}${text} 億美元`;
    }
    if (abs >= 1e4) return `${sign}${formatNumber(Math.round(abs / 1e4), getLocale())} 萬美元`;
    return `${sign}${formatNumber(Math.round(abs), getLocale())} 美元`;
  }
  if (abs >= 1e12) return `${sign}$${trimUnit(abs / 1e12, 2)} trillion`;
  if (abs >= 1e9) return `${sign}$${trimUnit(abs / 1e9, 1)} billion`;
  if (abs >= 1e6) return `${sign}$${trimUnit(abs / 1e6, 1)} million`;
  return `${sign}$${formatNumber(Math.round(abs), "en")}`;
}

function formatGdpCapita(value) {
  if (!Number.isFinite(value)) return tx("noGdp");
  return new Intl.NumberFormat(zh() ? "zh-Hant-TW" : "en", { style: "currency", currency: "USD", maximumFractionDigits: 0 }).format(value);
}

function currencyText(country) {
  const item = country.currencies?.[0];
  if (!item) return "—";
  return `${item.name} (${item.code})`;
}

function zoneOf(country) {
  try {
    return tzlookup(country.lat, country.lng);
  } catch {
    return "UTC";
  }
}

function localTime(country) {
  return new Intl.DateTimeFormat(zh() ? "zh-Hant-TW" : "en", {
    timeZone: zoneOf(country),
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  }).format(new Date());
}

function placeTime(lat, lng) {
  let zone = "UTC";
  try {
    zone = tzlookup(lat, lng);
  } catch {
    zone = "UTC";
  }
  return new Intl.DateTimeFormat(zh() ? "zh-Hant-TW" : "en", {
    timeZone: zone,
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  }).format(new Date());
}

function openDetail(country, key) {
  stopLearnSpeech();
  enrichPage = null;
  if (key === "wiki") {
    detailIndex = "wiki";
  } else {
    wikiPlace = null;
    detailIndex = key === "capital" ? -1 : Number(key);
  }
  renderDetail();
  selectCountryOnMap(country.id);
  highlightOpenPlace();
  if (detailIndex !== "wiki") void enrichOpenPlace(country);
}

function closeDetail() {
  if (detailIndex == null) return;
  detailIndex = null;
  wikiPlace = null;
  enrichPage = null;
  stopLearnSpeech();
  renderDetail();
  if (selectedId) selectCountryOnMap(selectedId);
}

function currentCountry() {
  return byId.get(panel === "daily" ? currentDaily().id : selectedId);
}

function findBuiltInPlace(country, title) {
  const needle = String(title || "").toLowerCase();
  const cap = country?.capitalInfo;
  const capNames = [cap?.name, cap?.nameZh, country?.capital, country?.capitalZh].filter(Boolean);
  if (capNames.some((name) => needle.includes(String(name).toLowerCase()) || String(name).toLowerCase().includes(needle))) return "capital";
  const cities = country?.otherCities?.cities || [];
  const index = cities.findIndex((city) => [city.name, city.nameZh].filter(Boolean).some((name) => needle.includes(String(name).toLowerCase()) || String(name).toLowerCase() === needle));
  return index >= 0 ? String(index) : null;
}

async function runWikiSearch(country, query) {
  const needle = String(query || "").trim();
  wikiQuery = needle;
  wikiHits = [];
  if (!needle || !country) {
    wikiStatus = "";
    renderLearn();
    renderDetail();
    return;
  }
  const token = ++wikiToken;
  wikiStatus = tx("wikiSearching");
  renderLearn();
  renderDetail();
  try {
    const hits = await searchWikiCities(needle, zh() ? country.nameZh || country.name : country.name, zh() ? "zh-TW" : "en");
    if (token !== wikiToken) return;
    wikiHits = hits;
    wikiStatus = hits.length ? "" : tx("wikiNone");
  } catch {
    if (token !== wikiToken) return;
    wikiHits = [];
    wikiStatus = tx("wikiFail");
  }
  renderLearn();
  renderDetail();
}

async function openWikiPlace(country, hit) {
  if (!country || !hit?.title) return;
  const builtIn = findBuiltInPlace(country, hit.title);
  if (builtIn) {
    wikiPlace = null;
    openDetail(country, builtIn);
    return;
  }
  stopLearnSpeech();
  wikiStatus = tx("wikiSearching");
  const token = ++wikiToken;
  renderDetail();
  try {
    const page = await loadWikiCity(hit.title, hit.locale || (zh() ? "zh-TW" : "en"));
    if (token !== wikiToken) return;
    wikiPlace = page || hit;
    wikiStatus = "";
    detailIndex = "wiki";
    enrichPage = null;
    renderLearn();
    renderDetail();
    selectCountryOnMap(country.id);
    highlightOpenPlace();
  } catch {
    if (token !== wikiToken) return;
    wikiStatus = tx("wikiFail");
    renderLearn();
    renderDetail();
  }
}

async function enrichOpenPlace(country) {
  if (!country || detailIndex == null || detailIndex === "wiki") return;
  const token = ++enrichToken;
  const place = placeRecord(country, detailIndex);
  try {
    const page = await enrichWikiPlace({
      name: place.name,
      nameZh: place.nameZh,
      countryName: country.name,
      countryNameZh: country.nameZh,
      locale: zh() ? "zh-TW" : "en",
    });
    if (token !== enrichToken || detailIndex === "wiki") return;
    enrichPage = page;
    paintWikiEnrichment();
  } catch {
    /* built-in copy stays visible */
  }
}

function paintWikiEnrichment() {
  const host = document.querySelector("#learn-detail");
  if (!host || host.hidden || !enrichPage) return;
  const photo = host.querySelector("[data-wiki-photo]");
  if (photo && enrichPage.thumbnail) {
    photo.hidden = false;
    photo.innerHTML = `<img src="${escapeHtml(enrichPage.thumbnail)}" alt="${escapeHtml(tx("wikiPhoto"))}" />`;
  }
  const more = host.querySelector("[data-wiki-more]");
  if (more && enrichPage.extract) {
    more.hidden = false;
    more.innerHTML = `
      <summary>${escapeHtml(tx("wikiMore"))}</summary>
      <p>${sentenceHtml("modal-wiki", enrichPage.extract)}</p>
      ${enrichPage.url ? `<a href="${escapeHtml(enrichPage.url)}" target="_blank" rel="noreferrer">${escapeHtml(tx("wikiRead"))}</a>` : ""}
    `;
  }
}

function bindWikiUi(root) {
  root.querySelector("[data-wiki-search]")?.addEventListener("submit", (event) => {
    event.preventDefault();
    const country = currentCountry();
    const input = event.currentTarget.querySelector("input");
    void runWikiSearch(country, input?.value || "");
  });
  root.querySelectorAll("[data-wiki-hit]").forEach((button) => {
    button.addEventListener("click", () => {
      const country = currentCountry();
      const hit = wikiHits[Number(button.dataset.wikiHit)];
      if (country && hit) void openWikiPlace(country, hit);
    });
  });
}

function renderDetail() {
  const host = document.querySelector("#learn-detail");
  if (!host) return;
  const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
  if (detailIndex == null || !country) {
    host.hidden = true;
    host.innerHTML = "";
    host.classList.remove("is-collapsed");
    return;
  }
  const wikiOpen = detailIndex === "wiki";
  const place = wikiOpen ? wikiRecord() : placeRecord(country, detailIndex);
  if (!place) {
    host.hidden = true;
    host.innerHTML = "";
    return;
  }
  const detail = place.detail || {};
  const name = zh() ? place.nameZh || place.name : place.name;
  const other = zh() ? place.name : place.nameZh;
  const places = detailPlaces(country);
  const currentKey = wikiOpen ? "wiki" : detailIndex < 0 ? "capital" : String(detailIndex);
  const order = places.map((item) => item.key);
  const at = order.indexOf(currentKey);
  host.hidden = false;
  const setting = zh() ? place.settingZh || place.setting : place.setting || place.settingZh;
  const photo = wikiOpen ? wikiPlace?.thumbnail : enrichPage?.thumbnail;
  const wikiUrl = wikiOpen ? wikiPlace?.url : enrichPage?.url;
  const canExplore = Number.isFinite(place.lat) && Number.isFinite(place.lng);
  host.innerHTML = `
    <article class="learn-detail-panel" role="dialog" aria-modal="false">
      <header class="learn-detail-top">
        <button type="button" class="learn-detail-back" data-close-detail>${escapeHtml(tx("backToCountry", { name: countryName(country) }))}</button>
        <button type="button" class="learn-detail-map" data-detail-map>${escapeHtml(host.classList.contains("is-collapsed") ? tx("hideMap") : tx("showMap"))}</button>
        <button type="button" class="learn-detail-close" data-close-detail aria-label="${escapeHtml(tx("closeDetail"))}">✕</button>
      </header>
      <div class="learn-detail-title">
        <p class="learn-kicker">${escapeHtml(country.flag)} ${escapeHtml(countryName(country))}</p>
        <h2>${escapeHtml(name)}${other && other !== name ? ` <span>${escapeHtml(other)}</span>` : ""}</h2>
      </div>
      <div class="learn-detail-tabs">
        ${places.map((item) => `<button type="button" data-detail-tab="${item.key}" class="${item.key === currentKey ? "is-on" : ""}">${escapeHtml(item.label)}<small>${escapeHtml(item.badge)}</small></button>`).join("")}
      </div>
      <div class="learn-detail-meta">
        <span class="learn-role-tag">${escapeHtml(place.kind === "capital" ? tx("capitalBadge") : place.kind === "wiki" ? tx("wikiBadge") : zh() ? place.roleZh : place.role)}</span>
        ${Number.isFinite(place.population) ? `<span>${escapeHtml(tx("aboutPeople", { n: formatNumber(place.population, getLocale()) }))}</span>` : ""}
        ${setting ? `<span>${escapeHtml(setting)}</span>` : ""}
        ${canExplore ? `<span>${escapeHtml(tx("localTime"))} ${escapeHtml(placeTime(place.lat, place.lng))}</span>` : ""}
      </div>
      <figure class="learn-wiki-photo" data-wiki-photo ${photo ? "" : "hidden"}>
        ${photo ? `<img src="${escapeHtml(photo)}" alt="${escapeHtml(tx("wikiPhoto"))}" />` : ""}
      </figure>
      ${listenBarHtml("modal")}
      ${wikiOpen ? `
        <section data-listen-section="modal">
          <p>${sentenceHtml("modal-wiki-title", wikiPlace?.title || name)}</p>
          <p>${sentenceHtml("modal-wiki", wikiPlace?.extract || "")}</p>
          ${wikiUrl ? `<p><a class="learn-wiki-link" href="${escapeHtml(wikiUrl)}" target="_blank" rel="noreferrer">${escapeHtml(tx("wikiRead"))}</a></p>` : ""}
        </section>
      ` : `
        <section data-listen-section="modal">
          <h3>${escapeHtml(tx("overviewHistory"))}</h3>
          <p>${sentenceHtml("modal-overview", zh() ? detail.overviewZh : detail.overview)}</p>
          <h3>${escapeHtml(tx("economy"))}</h3>
          <p>${sentenceHtml("modal-economy", zh() ? detail.economyZh : detail.economy)}</p>
          <h3>${escapeHtml(tx("cultureFood"))}</h3>
          <p>${sentenceHtml("modal-culture", zh() ? detail.cultureZh : detail.culture)}</p>
          <h3>${escapeHtml(tx("landmarksDistricts"))}</h3>
          <ul class="learn-detail-marks">
            ${(detail.landmarks || []).map((mark, i) => `<li><strong>${escapeHtml(zh() ? mark.nameZh : mark.name)}</strong><p>${sentenceHtml(`modal-mark-${i}`, zh() ? mark.blurbZh : mark.blurb)}</p></li>`).join("")}
          </ul>
          <h3>${escapeHtml(tx("geographyClimate"))}</h3>
          <p>${sentenceHtml("modal-geo", zh() ? detail.geographyZh : detail.geography)}</p>
          <details class="learn-wiki-more" data-wiki-more ${enrichPage?.extract ? "" : "hidden"}>
            ${enrichPage?.extract ? `<summary>${escapeHtml(tx("wikiMore"))}</summary><p>${sentenceHtml("modal-wiki", enrichPage.extract)}</p>${wikiUrl ? `<a href="${escapeHtml(wikiUrl)}" target="_blank" rel="noreferrer">${escapeHtml(tx("wikiRead"))}</a>` : ""}` : ""}
          </details>
        </section>
      `}
      ${wikiSearchHtml()}
      ${place.name === "Sydney" ? `<p class="learn-city-guide-banner"><a href="#/cities/sydney">${escapeHtml(tx("cityGuideOpen"))}</a> · ${escapeHtml(tx("cityGuideBanner"))}</p>` : ""}
      <footer class="learn-detail-foot">
        <button type="button" data-detail-step="-1">${escapeHtml(tx("prevCity"))}</button>
        <button type="button" class="learn-capital-go" data-detail-explore ${canExplore ? "" : "disabled"}>${escapeHtml(tx("exploreHere"))}</button>
        <button type="button" data-detail-step="1">${escapeHtml(tx("nextCity"))}</button>
      </footer>
    </article>
  `;
  host.querySelectorAll("[data-close-detail]").forEach((node) => node.addEventListener("click", closeDetail));
  host.querySelector("[data-detail-map]")?.addEventListener("click", () => {
    host.classList.toggle("is-collapsed");
    renderDetail();
    highlightOpenPlace();
    resizeLearnMap();
  });
  host.querySelectorAll("[data-detail-tab]").forEach((button) => button.addEventListener("click", () => openDetail(country, button.dataset.detailTab)));
  host.querySelector("[data-listen]")?.addEventListener("click", () => startLearnSpeech(speechItems(country, "modal")));
  host.querySelector("[data-detail-explore]")?.addEventListener("click", () => {
    if (!canExplore) return;
    closeDetail();
    onExplore?.(country, { lat: place.lat, lng: place.lng });
  });
  host.querySelectorAll("[data-detail-step]").forEach((button) => button.addEventListener("click", () => {
    const next = order[(at + Number(button.dataset.detailStep) + order.length) % order.length];
    openDetail(country, next);
  }));
  bindWikiUi(host);
  if (!wikiOpen) paintWikiEnrichment();
  paintSpeechChrome();
}

function offsetMinutes(zone) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: zone,
    hour: "2-digit",
    minute: "2-digit",
    timeZoneName: "shortOffset",
    hourCycle: "h23",
  }).formatToParts(new Date());
  const name = parts.find((part) => part.type === "timeZoneName")?.value || "GMT";
  const match = name.match(/GMT([+-])(\d{1,2})(?::?(\d{2}))?/);
  if (!match) return 0;
  const sign = match[1] === "-" ? -1 : 1;
  return sign * (Number(match[2]) * 60 + Number(match[3] || 0));
}

function timeDiffText(country) {
  const diff = (offsetMinutes(zoneOf(country)) - offsetMinutes(TAIPEI.zone)) / 60;
  if (Math.abs(diff) < 0.1) return tx("sameTime");
  const hours = Math.abs(diff) % 1 === 0 ? String(Math.abs(diff)) : Math.abs(diff).toFixed(1);
  return diff > 0 ? tx("ahead", { h: hours }) : tx("behind", { h: hours });
}

function legendValue(value) {
  if (theme === "gdp") return formatGdp(value);
  if (theme === "gdpCapita") return formatGdpCapita(value);
  if (theme === "area") return formatArea(value);
  if (theme === "population") return formatPopulation(value);
  return formatNumber(value, getLocale());
}

function listHtml() {
  const rows = countries.filter((country) => {
    if (continentFilter && country.continent !== continentFilter) return false;
    if (listFilter === "learned") return learned.has(country.id);
    if (listFilter === "unlearned") return !learned.has(country.id);
    return true;
  });
  return `
    <div class="learn-filters">
      ${["all", "learned", "unlearned"].map((key) => `<button type="button" data-list="${key}" class="${listFilter === key ? "is-on" : ""}">${escapeHtml(tx(key))}</button>`).join("")}
    </div>
    <ul class="learn-list">
      ${rows.map((country) => `<li><button type="button" data-open="${country.id}"><span>${escapeHtml(country.flag)} ${escapeHtml(countryName(country))}</span><em>${learned.has(country.id) ? "✓" : ""}</em></button></li>`).join("")}
    </ul>
  `;
}

function rankingsHtml() {
  const sort = rankingsHtml.sort || "population";
  const rows = [...countries].sort((a, b) => (b[sort] || 0) - (a[sort] || 0));
  const left = byId.get(rankingsHtml.left || "TW") || byId.get("TW");
  const fallback = selectedId && selectedId !== "TW" ? selectedId : "JP";
  const right = byId.get(rankingsHtml.right || fallback) || countries[0];
  return `
    <div class="learn-filters">
      ${[["population", "sortPop"], ["area", "sortArea"], ["gdp", "sortGdp"], ["gdpPerCapita", "sortCapita"]].map(([key, label]) => `<button type="button" data-sort="${key}" class="${sort === key ? "is-on" : ""}">${escapeHtml(tx(label))}</button>`).join("")}
    </div>
    <div class="learn-compare-picks">
      <label>${escapeHtml(tx("left"))}<select data-compare="left">${countryOptions(left.id)}</select></label>
      <label>${escapeHtml(tx("right"))}<select data-compare="right">${countryOptions(right.id)}</select></label>
    </div>
    <table class="learn-table">
      <thead><tr><th></th><th>${escapeHtml(countryName(left))}</th><th>${escapeHtml(countryName(right))}</th></tr></thead>
      <tbody>
        <tr><th>${escapeHtml(tx("populationLabel"))}</th><td>${escapeHtml(formatPopulation(left.population))}</td><td>${escapeHtml(formatPopulation(right.population))}</td></tr>
        <tr><th>${escapeHtml(tx("areaLabel"))}</th><td>${escapeHtml(formatArea(left.area))}</td><td>${escapeHtml(formatArea(right.area))}</td></tr>
        <tr><th>${escapeHtml(tx("gdpLabel"))}</th><td>${escapeHtml(formatGdp(left.gdp))}</td><td>${escapeHtml(formatGdp(right.gdp))}</td></tr>
        <tr><th>${escapeHtml(tx("gdpCapitaLabel"))}</th><td>${escapeHtml(formatGdpCapita(left.gdpPerCapita))}</td><td>${escapeHtml(formatGdpCapita(right.gdpPerCapita))}</td></tr>
      </tbody>
    </table>
    <ol class="learn-rank">
      ${rows.slice(0, 40).map((country, index) => `<li><button type="button" data-open="${country.id}"><span>${index + 1}. ${escapeHtml(countryName(country))}</span><strong>${escapeHtml(rankValue(country, sort))}</strong></button></li>`).join("")}
    </ol>
  `;
}

function rankValue(country, sort) {
  if (sort === "gdp") return formatGdp(country.gdp);
  if (sort === "gdpPerCapita") return formatGdpCapita(country.gdpPerCapita);
  if (sort === "area") return formatArea(country.area);
  return formatPopulation(country.population);
}

function countryOptions(selected) {
  return countries.map((country) => `<option value="${country.id}" ${country.id === selected ? "selected" : ""}>${escapeHtml(countryName(country))}</option>`).join("");
}

function dailyCountryId() {
  const key = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Taipei", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
  let hash = 2166136261;
  for (const char of key) {
    hash ^= char.charCodeAt(0);
    hash = Math.imul(hash, 16777619);
  }
  const ordered = [...countries].sort((a, b) => a.id.localeCompare(b.id));
  return ordered[(hash >>> 0) % ordered.length].id;
}

function currentDaily() {
  return byId.get(dailyOverride || dailyId) || countries[0];
}

function openDaily() {
  stopLearnSpeech();
  closeDetail();
  panel = "daily";
  selectedId = currentDaily().id;
  wikiHits = [];
  wikiQuery = "";
  wikiStatus = "";
  renderLearn();
  const token = ++cityToken;
  const country = currentDaily();
  void ensureCountryCities(country).then(() => {
    if (token !== cityToken || panel !== "daily") return;
    renderLearn();
    selectCountryOnMap(country.id);
  });
  const diploToken = ++diplomaticToken;
  void ensureDiplomatic().then(() => {
    if (diploToken !== diplomaticToken || panel !== "daily") return;
    renderLearn();
  });
}

function dailyHtml() {
  const country = currentDaily();
  const question = quiz?.daily ? quiz : null;
  return `
    <article class="learn-card">
      ${listenBarHtml()}
      <p class="learn-kicker">${escapeHtml(tx("dailyTour"))}</p>
      ${passportThemeHint(country)}
      ${heroHtml(country)}
      ${greetingHtml(country)}
      ${flagStoryHtml(country)}
      ${passportStoryHtml(country)}
      ${diplomaticHtml(country)}
      <section class="learn-step" data-listen-section="country">
        <div class="learn-section-head">
          <p class="learn-step-label">${escapeHtml(tx("stepCountry"))}</p>
          ${sectionListenBtn("country")}
        </div>
        <p class="learn-country-name-speech">${sentenceHtml("country-name", countryName(country))}</p>
        ${flavorCardsHtml(country)}
        ${country.id === "TW" ? "" : compareHtml(country, byId.get("TW"))}
      </section>
      <section class="learn-step" data-listen-section="capital">
        <div class="learn-section-head">
          <p class="learn-step-label">${escapeHtml(tx("stepCapital"))}</p>
          ${sectionListenBtn("capital")}
        </div>
        ${capitalHtml(country)}
      </section>
      <section class="learn-step" data-listen-section="cities">
        <div class="learn-section-head">
          <p class="learn-step-label">${escapeHtml(tx("stepCities"))}</p>
          ${sectionListenBtn("cities")}
        </div>
        ${citiesHtml(country)}
      </section>
      <section>
        <h3>${escapeHtml(tx("check"))}</h3>
        ${question ? quizQuestionHtml(question) : `<button type="button" data-learn-act="daily-quiz">${escapeHtml(tx("check"))}</button>`}
      </section>
      <div class="learn-actions">
        <button type="button" data-learn-act="toggle">${escapeHtml(learned.has(country.id) ? tx("marked") : tx("markLearned"))}</button>
      </div>
    </article>
  `;
}

function startQuiz() {
  const type = quiz?.type || "flag";
  const continent = quiz?.continent || "";
  const poolName = quiz?.pool || "all";
  let pool = countries.filter((country) => !continent || country.continent === continent);
  if (poolName === "unlearned") pool = pool.filter((country) => !learned.has(country.id));
  if (poolName === "missed") pool = pool.filter((country) => quizState.missed.includes(country.id));
  if (!pool.length) {
    quiz = { type, continent, pool: poolName, empty: true };
    return;
  }
  const answer = pool[Math.floor(Math.random() * pool.length)];
  const choices = shuffle([answer, ...shuffle(countries.filter((country) => country.id !== answer.id)).slice(0, 3)]);
  quiz = { type, continent, pool: poolName, answerId: answer.id, choices: choices.map((country) => country.id), answered: false, picked: "", daily: quiz?.daily || false };
}

function quizHtml() {
  if (!quiz) startQuiz();
  return `
    <div class="learn-filters">
      ${[["map", "quizMap"], ["flag", "quizFlag"], ["capital", "quizCapital"], ["fact", "quizFact"]].map(([key, label]) => `<button type="button" data-quiz="${key}" class="${quiz.type === key ? "is-on" : ""}">${escapeHtml(tx(label))}</button>`).join("")}
    </div>
    <div class="learn-filters">
      <select data-quiz-continent>
        <option value="">${escapeHtml(tx("all"))}</option>
        ${CONTINENTS.map((name) => `<option value="${name}" ${quiz.continent === name ? "selected" : ""}>${escapeHtml(continentName(name))}</option>`).join("")}
      </select>
      <select data-quiz-pool>
        <option value="all" ${quiz.pool === "all" ? "selected" : ""}>${escapeHtml(tx("poolAll"))}</option>
        <option value="unlearned" ${quiz.pool === "unlearned" ? "selected" : ""}>${escapeHtml(tx("poolUnlearned"))}</option>
        <option value="missed" ${quiz.pool === "missed" ? "selected" : ""}>${escapeHtml(tx("poolMissed"))}</option>
      </select>
    </div>
    <p class="learn-score">${escapeHtml(tx("score"))} ${quizState.score} · ${escapeHtml(tx("streak"))} ${quizState.streak}</p>
    ${quiz.empty ? `<p>${escapeHtml(tx("emptyPool"))}</p>` : quizQuestionHtml(quiz)}
    <button type="button" data-learn-act="mark-correct">${escapeHtml(tx("markCorrect"))}</button>
  `;
}

function quizQuestionHtml(item) {
  const answer = byId.get(item.answerId);
  if (!answer) return "";
  let prompt = "";
  if (item.type === "map") prompt = tx("findPrompt", { name: countryName(answer) });
  if (item.type === "flag") prompt = tx("flagPrompt");
  if (item.type === "capital") prompt = tx("capitalPrompt", { name: countryName(answer) });
  if (item.type === "fact") prompt = tx("factPrompt");
  const choices = item.type === "map" ? "" : `<div class="learn-choices">${item.choices.map((id) => {
    const country = byId.get(id);
    const label = item.type === "capital" ? capitalName(country) : `${country.flag} ${countryName(country)}`;
    return `<button type="button" data-answer="${id}">${escapeHtml(label)}</button>`;
  }).join("")}</div>`;
  const flag = item.type === "flag" ? `<img class="learn-flag-quiz" src="https://flagcdn.com/w160/${answer.iso2.toLowerCase()}.png" alt="" />` : "";
  const fact = item.type === "fact" ? `<p>${escapeHtml(zh() ? answer.factZh : answer.fact)}</p>` : "";
  const result = item.answered ? `<p class="learn-result">${escapeHtml(item.picked === item.answerId ? tx("correct") : tx("wrong", { name: countryName(answer) }))}</p><button type="button" data-learn-act="next">${escapeHtml(tx("next"))}</button>` : "";
  const hint = item.type === "map" && item.hint ? `<p>${escapeHtml(tx("continentHint", { name: continentName(answer.continent) }))}</p>` : item.type === "map" ? `<button type="button" data-learn-act="hint">${escapeHtml(tx("hint"))}</button>` : "";
  return `<div class="learn-question"><p>${escapeHtml(prompt)}</p>${flag}${fact}${hint}${choices}${result}</div>`;
}

function answerQuiz(id) {
  if (!quiz || quiz.answered || quiz.empty) return;
  quiz.answered = true;
  quiz.picked = id;
  if (id === quiz.answerId) {
    quizState.score += 1;
    quizState.streak += 1;
    quizState.best = Math.max(quizState.best, quizState.streak);
    if (!quizState.correctIds.includes(id)) quizState.correctIds.push(id);
    quizState.missed = quizState.missed.filter((item) => item !== id);
  } else {
    quizState.streak = 0;
    if (!quizState.missed.includes(quiz.answerId)) quizState.missed.push(quiz.answerId);
  }
  writeQuiz();
  renderLearn();
}

function bindPanel(host) {
  host.querySelectorAll("[data-open]").forEach((button) => button.addEventListener("click", () => openCountry(button.dataset.open)));
  host.querySelector("[data-diplo-highlight]")?.addEventListener("click", () => {
    void ensureDiplomatic().then(() => {
      diplomaticHighlight = !diplomaticHighlight;
      setLearnAutoFit(!diplomaticHighlight);
      renderLearn();
      if (diplomaticHighlight) fitLearnWorld();
      else if (selectedId) selectCountryOnMap(selectedId);
    });
  });
  host.querySelectorAll("[data-diplo-tab]").forEach((button) => button.addEventListener("click", () => {
    diplomaticTab = button.dataset.diploTab === "none" ? "none" : "allies";
    diplomaticQuery = "";
    diplomaticContinent = "";
    diplomaticExpanded = false;
    renderLearn();
  }));
  host.querySelector("[data-diplo-search]")?.addEventListener("input", (event) => {
    diplomaticQuery = event.target.value;
    const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
    const chips = host.querySelector(".learn-diplo-chips");
    if (!country || !chips) return;
    const wrap = document.createElement("div");
    wrap.innerHTML = diplomaticListHtml(country);
    const nextChips = wrap.querySelector(".learn-diplo-chips");
    const nextMore = wrap.querySelector("[data-diplo-more]");
    if (nextChips) chips.replaceWith(nextChips);
    const more = host.querySelector("[data-diplo-more]");
    if (more && nextMore) more.replaceWith(nextMore);
    else if (more && !nextMore) more.remove();
    host.querySelectorAll(".learn-diplo-chips [data-open]").forEach((button) => button.addEventListener("click", () => openCountry(button.dataset.open)));
  });
  host.querySelectorAll("[data-diplo-continent]").forEach((button) => button.addEventListener("click", () => {
    diplomaticContinent = button.dataset.diploContinent || "";
    diplomaticExpanded = true;
    renderLearn();
  }));
  host.querySelector("[data-diplo-more]")?.addEventListener("click", () => {
    diplomaticExpanded = !diplomaticExpanded;
    renderLearn();
  });
  host.querySelectorAll("[data-list]").forEach((button) => button.addEventListener("click", () => {
    listFilter = button.dataset.list;
    renderLearn();
  }));
  host.querySelectorAll("[data-sort]").forEach((button) => button.addEventListener("click", () => {
    rankingsHtml.sort = button.dataset.sort;
    renderLearn();
  }));
  host.querySelectorAll("[data-compare]").forEach((select) => select.addEventListener("change", () => {
    rankingsHtml[select.dataset.compare] = select.value;
    renderLearn();
  }));
  host.querySelectorAll("[data-quiz]").forEach((button) => button.addEventListener("click", () => {
    quiz = { ...(quiz || {}), type: button.dataset.quiz, daily: false };
    startQuiz();
    renderLearn();
  }));
  host.querySelector("[data-quiz-continent]")?.addEventListener("change", (event) => {
    quiz.continent = event.target.value;
    startQuiz();
    renderLearn();
  });
  host.querySelector("[data-quiz-pool]")?.addEventListener("change", (event) => {
    quiz.pool = event.target.value;
    startQuiz();
    renderLearn();
  });
  host.querySelectorAll("[data-answer]").forEach((button) => button.addEventListener("click", () => answerQuiz(button.dataset.answer)));
  host.querySelectorAll("[data-learn-act]").forEach((button) => button.addEventListener("click", () => onAction(button.dataset.learnAct)));
  host.querySelector("[data-show-tw]")?.addEventListener("change", (event) => {
    showTaiwan = event.target.checked;
    writeShowTaiwan();
    renderLearn();
  });
  host.querySelectorAll("[data-listen]").forEach((button) => button.addEventListener("click", () => {
    const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
    if (!country) return;
    startLearnSpeech(speechItems(country, button.dataset.listen));
  }));
  host.querySelectorAll("[data-open-detail]").forEach((node) => node.addEventListener("click", (event) => {
    if (event.target.closest("[data-listen]")) return;
    const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
    if (!country) return;
    openDetail(country, node.dataset.openDetail);
  }));
  bindWikiUi(host);
  host.querySelector("[data-speak-hello]")?.addEventListener("click", () => {
    const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
    stopLearnSpeech();
    speakGreeting(flavorOf(country));
  });
  const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
  if (country) {
    void paintCountryHero(country);
    void paintPassportCover(country);
  }
}

function onAction(action) {
  const country = byId.get(panel === "daily" ? currentDaily().id : selectedId);
  if (action === "toggle" && country) {
    if (learned.has(country.id)) learned.delete(country.id);
    else learned.add(country.id);
    writeProgress();
    renderLearn();
  }
  if (action === "compare" && country) {
    panel = "rankings";
    rankingsHtml.left = "TW";
    rankingsHtml.right = country.id;
    renderLearn();
  }
  if (action === "explore" && country) onExplore?.(country);
  if (action === "explore-capital" && country) onExplore?.(country, capitalPin(country));
  if (action === "daily-quiz") {
    quiz = { type: "fact", continent: "", pool: "all", daily: true };
    const answer = currentDaily();
    const choices = shuffle([answer, ...shuffle(countries.filter((item) => item.id !== answer.id)).slice(0, 3)]);
    quiz = { ...quiz, answerId: answer.id, choices: choices.map((item) => item.id), answered: false, picked: "" };
    renderLearn();
  }
  if (action === "hint" && quiz) {
    quiz.hint = true;
    renderLearn();
  }
  if (action === "next") {
    const daily = quiz?.daily;
    startQuiz();
    if (quiz) quiz.daily = daily;
    renderLearn();
  }
  if (action === "mark-correct") {
    for (const id of quizState.correctIds) learned.add(id);
    writeProgress();
    renderLearn();
  }
}

function paintSuggest(query) {
  const list = document.querySelector("#learn-suggest");
  const needle = query.trim().toLowerCase();
  if (!needle) {
    list.hidden = true;
    return;
  }
  const hits = countries.filter((country) => `${country.name} ${country.nameZh} ${country.iso2} ${country.capital} ${country.capitalZh}`.toLowerCase().includes(needle)).slice(0, 8);
  list.hidden = !hits.length;
  list.innerHTML = hits.map((country) => `<li><button type="button" data-open="${country.id}">${escapeHtml(country.flag)} ${escapeHtml(countryName(country))}</button></li>`).join("");
  list.querySelectorAll("[data-open]").forEach((button) => button.addEventListener("click", () => {
    list.hidden = true;
    openCountry(button.dataset.open);
  }));
}

function exportProgress() {
  const blob = new Blob([JSON.stringify({ learned: [...learned], quiz: quizState }, null, 2)], { type: "application/json" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "world-globe-learn-progress.json";
  link.click();
  URL.revokeObjectURL(link.href);
}

async function importProgress(event) {
  const file = event.target.files?.[0];
  event.target.value = "";
  if (!file) return;
  try {
    const raw = JSON.parse(await file.text());
    if (!Array.isArray(raw.learned)) throw new Error("bad");
    learned = new Set(raw.learned.filter((id) => byId.has(id)));
    if (raw.quiz) quizState = { ...quizState, ...raw.quiz };
    writeProgress();
    writeQuiz();
    renderLearn();
  } catch {
    window.alert(tx("importFail"));
  }
}

function shuffle(list) {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

export function destroyLearn() {
  stopLearnSpeech();
  window.clearInterval(clockTimer);
  destroyLearnMap();
  mounted = false;
}
