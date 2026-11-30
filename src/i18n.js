const en = {
  appName: "World Globe Explorer",
  tagline: "An atlas for learning the world",
  searchPlaceholder: "Countries or cities",
  searchLabel: "Search countries or cities",
  noResults: "No matches",
  hint: "Drag to rotate. Pinch or scroll to zoom. Click a country.",
  microHint: "Small countries are the gold dots.",
  about: "Sources",
  close: "Close",
  back: "All countries",
  backCountry: "Country profile",
  mode2d: "Map",
  modeStreet: "Street",
  mode3d: "3D",
  modeSplit: "Split",
  modeSplitHint: "Split 2D and 3D",
  modeGroup: "Map mode",
  homeKicker: "World",
  homeTitle: "Look at the world, then zoom in",
  homeLead:
    "The flat map drives the view on the right. From this far away that view is a free globe. Zoom to a country or a city, or search for one, and it switches to Google’s photorealistic 3D tiles. Only that switch counts as a Google load.",
  homeClick: "Click a country on the map, or search above.",
  basemapGroup: "Basemap",
  basemapOsm: "OSM",
  basemapGoogle: "Google",
  basemapSatellite: "Satellite",
  basemapFail: "Google’s map tiles did not load. The browser key only works on https://thwang40.github.io/.",
  quota2d: "Google 2D tiles this month on this device: {n}",
  quota2dWarn: "This device has used {n} of {cap} free Google 2D tiles this month.",
  placeLabel: "Search Google places",
  placePlaceholder: "Search places, like Taipei 101",
  placeNone: "No places match.",
  placeLoading: "Loading this place…",
  placeOpen: "Open now",
  placeClosed: "Closed now",
  placeDirections: "Directions",
  placeOpenMaps: "Open in Google Maps",
  placeWebsite: "Website",
  placeDisabled: "Google place search is not available yet. Enable Places API (New) for this key in project bjcadweb. It can take a few minutes to start working.",
  placeReferrer: "Google place search only works on https://thwang40.github.io/.",
  placeFail: "Google place search did not answer. Try again in a moment.",
  quotaPlaces: "Places this month: {sessions} sessions, {details} details, {photos} photos",
  quotaPlacesAuto: "Unfinished place searches: {n} of {cap} free.",
  quotaPlacesDetails: "Place details: {n} of {cap} free this month.",
  quotaPlacesPhotos: "Place photos: {n} of {cap} free this month.",
  overview: "Overview",
  geography: "Geography",
  history: "History",
  cities: "Cities",
  capital: "Capital",
  population: "Population",
  area: "Area",
  region: "Region",
  subregion: "Subregion",
  borders: "Borders",
  languages: "Languages",
  currency: "Currency",
  coordinates: "Coordinates",
  address: "Nearest address",
  climate: "Climate and terrain",
  noBorders: "No land borders",
  bordersUnknown: "Border list unavailable",
  loading: "Loading…",
  wikiFail: "The Wikipedia summary could not be loaded. The facts above are from the bundled dataset.",
  wikiCredit: "Text from Wikipedia, CC BY-SA.",
  readMore: "Read on Wikipedia",
  openStreet: "Open Google Street View",
  openPhoto: "Open photo",
  openMapillary: "Mapillary",
  streetNote:
    "Photos on this page come from Panoramax, a public street-level catalog. Coverage is uneven. Google Street View opens in a new tab: it needs no API key, and Google no longer offers a keyless embed.",
  streetEmpty: "No Panoramax photo within about 20 km of this point.",
  streetLoading: "Looking for a street-level photo…",
  photoCredit: "{author} · {license}",
  photoUnknown: "Panoramax contributor",
  panoramaNote: "This is a 360° photo, shown flat.",
  clickHint: "Click the map to inspect any place.",
  majorCities: "Major cities",
  filterCities: "Filter cities",
  approxCity: "This pin uses the country centroid, so it is only approximate.",
  popNote: "{source}, {year}",
  sourceWorldBank: "World Bank",
  sourceNaturalEarth: "Natural Earth estimate",
  sheetExpand: "Show details",
  sheetCollapse: "Show map",
  facts: "Country facts",
  official: "Official name",
  loadingMap: "Loading map…",
  mapFail: "The map tiles could not be loaded. Check your connection and try again.",
  webgl: "This browser could not start the 3D globe.",
  boot: "Loading the atlas…",
  bootFail: "The atlas data could not be loaded.",
  dataNote:
    "Country facts are the open REST Countries dataset, bundled with this site. The old public API was shut down and the new one requires a key, so population is filled from the World Bank when a figure exists.",
  aboutTitle: "About this atlas",
  aboutLead:
    "World Globe Explorer is a static atlas. It runs entirely in your browser. There is no account and no API key.",
  aboutUse:
    "The site opens on a split view: a flat map beside a free globe. Zoom to a country or city and the globe switches to Google’s photorealistic 3D tiles. You can also use a single map, a single 3D view, or street photos. Choose a city, or click the map, for coordinates, a nearby address, and a short history.",
  sourcesTitle: "Data sources",
  madeFor: "Interface languages: English and Traditional Chinese. Country articles follow the language you pick.",
  prevPhoto: "Previous photo",
  nextPhoto: "Next photo",
  photoCount: "{n} of {total}",
  unnamed: "Selected place",
  addressFail: "No nearby address was found.",
  cityHistory: "About this place",
  capitalBadge: "Capital",
  historyMissing: "This article has no separate history section. The overview is the encyclopedia introduction.",
  geographyMissing: "This article has no separate geography section. The overview is the encyclopedia introduction.",
  resultsCountry: "Country",
  resultsCity: "City",
  nearPlace: "{km} km from {name}",
  openCity: "Open {name}",
  emptyCities: "No major cities are in the bundled list.",
  zoom3d: "This close, the 3D view uses Google Photorealistic 3D Tiles. The world globe and the flat map do not. This page loads the Google tiles once.",
  quotaCount: "Google 3D loads this month on this device: {n}",
  quotaDevice: "Counted only in this browser. Other devices are not included.",
  quotaWarn: "This device has used {n} of {cap} free Google 3D root loads this month. Opening 3D again may be billed.",
  quotaUsageLink: "Check official Google usage",
  quotaLimitLink: "Check Google quotas",
  labelsToggle: "Labels",
  tilesLoading: "Loading Google 3D tiles…",
  tilesFail: "Google’s 3D tiles did not load. The browser key only works on https://thwang40.github.io/, so this view fails on any other site. Open the live site, and make sure the Map Tiles API is enabled.",
  tilesFailGeneric: "Google’s 3D tiles did not load. Check the connection and try again.",
  aboutQuota:
    "Each time 3D mode loads Google’s tileset root, this browser counts one load for the calendar month. The free cap is 1,000 root requests a month for Map Tiles API: Photorealistic 3D Tiles. The number is stored only on this device.",
  language: "Language",
  langEn: "English",
  langZh: "Traditional Chinese",
  retry: "Try again",
  km2: "km²",
  facing: "Camera facing {deg}°",
  taken: "Taken {date}",
  wikiSearching: "Looking up the article…",
  placeFacts: "This place",
  clearSearch: "Clear search",
};

const zhTW = {
  appName: "世界地球儀",
  tagline: "用來認識世界的地圖集",
  searchPlaceholder: "搜尋國家或城市",
  searchLabel: "搜尋國家或城市",
  noResults: "沒有符合的結果",
  hint: "拖曳可旋轉，捲動或雙指可縮放，點一下國家即可進入。",
  microHint: "較小的國家以金色圓點表示。",
  about: "資料來源",
  close: "關閉",
  back: "所有國家",
  backCountry: "返回國家",
  mode2d: "地圖",
  modeStreet: "街景",
  mode3d: "立體",
  modeSplit: "分割",
  modeSplitHint: "地圖與立體並排",
  modeGroup: "地圖模式",
  homeKicker: "世界",
  homeTitle: "先看全世界，再拉近",
  homeLead:
    "左邊的平面地圖帶動右邊的畫面。在這個距離，右邊是免費的地球儀。放大到國家或城市，或用搜尋找一個地方，就會換成 Google 的擬真立體圖磚。只有這一次切換會計入 Google 載入。",
  homeClick: "點地圖上的國家，或用上方的搜尋。",
  basemapGroup: "底圖",
  basemapOsm: "OSM",
  basemapGoogle: "Google",
  basemapSatellite: "衛星",
  basemapFail: "Google 的平面圖磚沒有載入。這把瀏覽器金鑰只允許 https://thwang40.github.io/ 使用。",
  quota2d: "這個裝置本月的 Google 2D 圖磚：{n}",
  quota2dWarn: "這個裝置本月已用 {n} 次，免費的 Google 2D 圖磚額度是 {cap} 次。",
  placeLabel: "搜尋 Google 地點",
  placePlaceholder: "搜尋地點，例如台北101",
  placeNone: "沒有符合的地點。",
  placeLoading: "正在載入這個地點…",
  placeOpen: "營業中",
  placeClosed: "休息中",
  placeDirections: "路線",
  placeOpenMaps: "在 Google 地圖開啟",
  placeWebsite: "網站",
  placeDisabled: "Google 地點搜尋還沒有可用。請在專案 bjcadweb 為這把金鑰啟用 Places API (New)。啟用後可能要等幾分鐘。",
  placeReferrer: "Google 地點搜尋只允許 https://thwang40.github.io/ 使用。",
  placeFail: "Google 地點搜尋沒有回應。請稍後再試。",
  quotaPlaces: "本月地點：{sessions} 次工作階段、{details} 次詳情、{photos} 張照片",
  quotaPlacesAuto: "未完成的地點搜尋：{n} / {cap} 次免費。",
  quotaPlacesDetails: "地點詳情：本月 {n} / {cap} 次免費。",
  quotaPlacesPhotos: "地點照片：本月 {n} / {cap} 次免費。",
  overview: "概覽",
  geography: "地理",
  history: "歷史",
  cities: "城市",
  capital: "首都",
  population: "人口",
  area: "面積",
  region: "區域",
  subregion: "次區域",
  borders: "鄰國",
  languages: "語言",
  currency: "貨幣",
  coordinates: "座標",
  address: "最近地址",
  climate: "氣候與地形",
  noBorders: "無陸界鄰國",
  bordersUnknown: "沒有鄰國清單",
  loading: "載入中…",
  wikiFail: "無法載入維基百科摘要。上方的基本資料來自內建資料集。",
  wikiCredit: "文字來自維基百科，採 CC BY-SA 授權。",
  readMore: "在維基百科閱讀",
  openStreet: "開啟 Google 街景",
  openPhoto: "開啟照片",
  openMapillary: "Mapillary",
  streetNote:
    "頁面上的照片來自公開街景目錄 Panoramax，涵蓋範圍並不平均。Google 街景會在新分頁開啟：不需要 API 金鑰，Google 也不再提供免金鑰的嵌入畫面。",
  streetEmpty: "這個地點大約 20 公里內沒有 Panoramax 照片。",
  streetLoading: "正在尋找街景照片…",
  photoCredit: "{author} · {license}",
  photoUnknown: "Panoramax 貢獻者",
  panoramaNote: "這是一張 360° 照片，此處以平面方式顯示。",
  clickHint: "點選地圖上的任何位置即可查看。",
  majorCities: "主要城市",
  filterCities: "篩選城市",
  approxCity: "這個標點用的是國家中心點，只是大約位置。",
  popNote: "{source}，{year}",
  sourceWorldBank: "世界銀行",
  sourceNaturalEarth: "Natural Earth 估計",
  sheetExpand: "顯示資料",
  sheetCollapse: "顯示地圖",
  facts: "國家資料",
  official: "正式名稱",
  loadingMap: "正在載入地圖…",
  mapFail: "地圖圖磚無法載入。請檢查連線後再試一次。",
  webgl: "這個瀏覽器無法啟動 3D 地球。",
  boot: "正在載入地圖集…",
  bootFail: "地圖集資料無法載入。",
  dataNote:
    "國家基本資料使用 REST Countries 的開放資料集，並內建在這個網站裡。舊的公開 API 已關閉，新版需要金鑰，因此人口優先採用世界銀行的數字。",
  aboutTitle: "關於這個地圖集",
  aboutLead: "世界地球儀是一個靜態地圖集，全部在你的瀏覽器裡執行。沒有帳號，也不需要 API 金鑰。",
  aboutUse:
    "網站一打開就是分割畫面：平面地圖旁邊是免費的地球儀。放大到國家或城市時，地球儀會換成 Google 的擬真立體圖磚。也可以改成只有地圖、只有立體，或街景照片。選一個城市，或點地圖上的位置，即可看到座標、附近地址和簡短歷史。",
  sourcesTitle: "資料來源",
  madeFor: "介面語言有英文和繁體中文。國家文章會跟著你選的語言。",
  prevPhoto: "上一張",
  nextPhoto: "下一張",
  photoCount: "第 {n} 張，共 {total} 張",
  unnamed: "選取的地點",
  addressFail: "找不到附近的地址。",
  cityHistory: "關於這個地方",
  capitalBadge: "首都",
  historyMissing: "這個條目沒有獨立的歷史章節。概覽是百科全書的前言。",
  geographyMissing: "這個條目沒有獨立的地理章節。概覽是百科全書的前言。",
  resultsCountry: "國家",
  resultsCity: "城市",
  nearPlace: "距離{name} {km} 公里",
  openCity: "開啟{name}",
  emptyCities: "內建清單沒有這個國家的主要城市。",
  zoom3d: "拉近之後，立體畫面使用 Google Photorealistic 3D Tiles。世界地球儀和平面地圖不會。這個頁面只載入一次 Google 圖磚。",
  quotaCount: "這個裝置本月的 Google 3D 載入次數：{n}",
  quotaDevice: "只計算這個瀏覽器，不含其他裝置。",
  quotaWarn: "這個裝置本月已用 {n} 次，免費額度是 {cap} 次 Google 3D 根載入。再打開立體檢視可能會計費。",
  quotaUsageLink: "查看 Google 正式用量",
  quotaLimitLink: "查看 Google 配額",
  labelsToggle: "標籤",
  tilesLoading: "正在載入 Google 立體圖磚…",
  tilesFail: "Google 的立體圖磚沒有載入。這把瀏覽器金鑰只允許 https://thwang40.github.io/ 使用，在其他網站會失敗。請改開正式網站，並確認已啟用 Map Tiles API。",
  tilesFailGeneric: "Google 的立體圖磚沒有載入。請檢查連線後再試一次。",
  aboutQuota:
    "每次立體模式載入 Google 圖磚根檔，這個瀏覽器就為當月加一。Map Tiles API 的 Photorealistic 3D Tiles 每月有 1,000 次免費根請求。這個數字只存在這台裝置上。",
  language: "語言",
  langEn: "英文",
  langZh: "繁體中文",
  retry: "再試一次",
  km2: "平方公里",
  facing: "鏡頭朝向 {deg}°",
  taken: "拍攝於 {date}",
  wikiSearching: "正在查詢條目…",
  placeFacts: "這個地點",
  clearSearch: "清除搜尋",
};

const dictionaries = { en, "zh-TW": zhTW };

const regions = {
  Africa: "非洲",
  Americas: "美洲",
  Asia: "亞洲",
  Europe: "歐洲",
  Oceania: "大洋洲",
  Antarctic: "南極洲",
  Antarctica: "南極洲",
};

const subregions = {
  "Northern Africa": "北非",
  "Eastern Africa": "東非",
  "Middle Africa": "中非",
  "Southern Africa": "南部非洲",
  "Western Africa": "西非",
  Caribbean: "加勒比",
  "Central America": "中美洲",
  "South America": "南美洲",
  "North America": "北美洲",
  "Central Asia": "中亞",
  "Eastern Asia": "東亞",
  "South-Eastern Asia": "東南亞",
  "Southeast Asia": "東南亞",
  "Southern Asia": "南亞",
  "Western Asia": "西亞",
  "Eastern Europe": "東歐",
  "Northern Europe": "北歐",
  "Southern Europe": "南歐",
  "Western Europe": "西歐",
  "Southeast Europe": "東南歐",
  "Central Europe": "中歐",
  "Australia and New Zealand": "澳洲與紐西蘭",
  Melanesia: "美拉尼西亞",
  Micronesia: "密克羅尼西亞",
  Polynesia: "玻里尼西亞",
};

let locale = "en";
const listeners = new Set();

export function getLocale() {
  return locale;
}

export function setLocale(next) {
  locale = dictionaries[next] ? next : "en";
  try {
    localStorage.setItem("wge-locale", locale);
  } catch {
    /* private mode */
  }
  document.documentElement.lang = locale === "zh-TW" ? "zh-Hant" : "en";
  listeners.forEach((fn) => fn(locale));
}

export function initLocale() {
  let saved = "en";
  try {
    saved = localStorage.getItem("wge-locale") || "en";
  } catch {
    saved = "en";
  }
  setLocale(saved);
}

export function onLocale(fn) {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

export function t(key, vars) {
  const template = dictionaries[locale][key] ?? dictionaries.en[key] ?? key;
  if (!vars) return template;
  return template.replace(/\{(\w+)\}/g, (_, name) => (vars[name] == null ? "" : String(vars[name])));
}

export function regionLabel(value) {
  if (!value) return "—";
  if (locale === "zh-TW" && regions[value]) return regions[value];
  return value;
}

export function subregionLabel(value) {
  if (!value) return "—";
  if (locale === "zh-TW" && subregions[value]) return subregions[value];
  return value;
}
