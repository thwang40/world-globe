const cache = new Map();

function wikiHost(locale) {
  return locale === "zh-TW" ? "zh.wikipedia.org" : "en.wikipedia.org";
}

function otherLocale(locale) {
  return locale === "zh-TW" ? "en" : "zh-TW";
}

function wikiParams(locale, extra) {
  const params = new URLSearchParams({ format: "json", origin: "*", ...extra });
  if (locale === "zh-TW") params.set("variant", "zh-tw");
  return params;
}

async function wikiFetch(locale, extra) {
  const url = `https://${wikiHost(locale)}/w/api.php?${wikiParams(locale, extra)}`;
  const response = await fetch(url);
  if (!response.ok) throw new Error("wiki");
  return response.json();
}

async function convertZhTw(texts) {
  const list = (texts || []).map((item) => String(item || ""));
  if (!list.some(Boolean)) return list;
  const marker = "\n⟦WGE⟧\n";
  const payload = list.map((item) => item.replace(/[\[\]{}|<>]/g, " ")).join(marker);
  if (payload.length > 1200) {
    const converted = [];
    for (const item of list) converted.push((await convertZhTw([item]))[0]);
    return converted;
  }
  try {
    const data = await wikiFetch("zh-TW", {
      action: "parse",
      text: payload,
      contentmodel: "wikitext",
      prop: "text",
      disablelimitreport: "1",
    });
    const converted = stripHtml(data?.parse?.text?.["*"] || "")
      .split("⟦WGE⟧")
      .map((item) => item.trim());
    if (converted.length === list.length) return converted;
  } catch {
    /* keep original strings */
  }
  return list;
}

async function localizeRecord(page, locale) {
  if (!page || locale !== "zh-TW") return page;
  const [title] = await convertZhTw([page.title]);
  return { ...page, title: title || page.title };
}

function stripHtml(value) {
  return String(value || "")
    .replace(/<[^>]+>/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

function isDisambiguation(page) {
  const blob = `${page?.title || ""} ${page?.description || ""} ${page?.snippet || ""}`.toLowerCase();
  return /disambiguation|消歧義|消歧义|維基媒體消歧義頁|维基媒体消歧义页/.test(blob);
}

function firstCoord(page) {
  const list = page?.coordinates || [];
  return list.find((item) => item.primary != null) || list[0] || null;
}

function pageRecord(page, locale) {
  if (!page || page.missing != null) return null;
  const coord = firstCoord(page);
  return {
    title: page.title,
    extract: page.extract || "",
    snippet: stripHtml(page.extract || page.snippet || page.description || ""),
    description: page.description || "",
    thumbnail: page.thumbnail?.source || "",
    url: page.fullurl || page.canonicalurl || `https://${wikiHost(locale)}/wiki/${encodeURIComponent(page.title)}`,
    lat: coord?.lat,
    lng: coord?.lon,
    locale,
    wikibase: page.pageprops?.wikibase_item || "",
    langlinks: page.langlinks || [],
  };
}

function scoreHit(hit, needle) {
  const q = String(needle || "").toLowerCase();
  const title = String(hit.title || "").toLowerCase();
  const desc = `${hit.description || ""} ${hit.snippet || ""}`.toLowerCase();
  let score = 0;
  if (title === q || title.startsWith(`${q} `) || title.startsWith(`${q}(`) || title.startsWith(`${q}（`)) score += 10;
  if (title.includes(q)) score += 5;
  if (Number.isFinite(hit.lat) && Number.isFinite(hit.lng)) score += 4;
  if (/city|town|城市|市$|縣轄市|县辖市|capital|首都|省會|省会|港/.test(`${title} ${desc}`)) score += 3;
  if (/station|車站|车站|airport|機場|机场|university|大學|大学|football|羽毛球|election|爆炸|空難|空难|本線|本线|鐵路|铁路/.test(`${title} ${desc}`)) score -= 6;
  return score;
}

async function searchOnce(query, countryName, locale) {
  const data = await wikiFetch(locale, {
    action: "query",
    generator: "search",
    gsrsearch: `${query} ${countryName}`.trim(),
    gsrlimit: "8",
    prop: "pageimages|extracts|coordinates|description|info",
    piprop: "thumbnail",
    pithumbsize: "160",
    exintro: "1",
    explaintext: "1",
    exsentences: "2",
    coprimary: "all",
    colimit: "3",
    inprop: "url",
  });
  const pages = Object.values(data?.query?.pages || {});
  const hits = pages
    .map((page) => pageRecord(page, locale))
    .filter((page) => page && !isDisambiguation(page))
    .map((page) => ({ ...page, score: scoreHit(page, query) }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 6);
  if (locale !== "zh-TW" || !hits.length) return hits;
  const titles = await convertZhTw(hits.map((hit) => hit.title));
  return hits.map((hit, index) => ({
    ...hit,
    title: titles[index] || hit.title,
  }));
}

export async function searchWikiCities(query, countryName, locale) {
  const needle = String(query || "").trim();
  if (!needle) return [];
  const lang = locale === "zh-TW" ? "zh-TW" : "en";
  const key = `search:${lang}:${countryName}:${needle}`;
  if (cache.has(key)) return cache.get(key);
  let results = [];
  try {
    results = await searchOnce(needle, countryName, lang);
  } catch {
    results = [];
  }
  if (!results.length) {
    try {
      results = await searchOnce(needle, countryName, otherLocale(lang));
    } catch {
      results = [];
    }
  }
  cache.set(key, results);
  return results;
}

async function loadOnce(title, locale) {
  const data = await wikiFetch(locale, {
    action: "query",
    prop: "extracts|pageimages|coordinates|info|description|pageprops|langlinks",
    exintro: "1",
    explaintext: "1",
    piprop: "thumbnail",
    pithumbsize: "640",
    coprimary: "all",
    colimit: "5",
    inprop: "url",
    ppprop: "wikibase_item",
    lllang: locale === "zh-TW" ? "en" : "zh",
    redirects: "1",
    titles: title,
  });
  return pageRecord(Object.values(data?.query?.pages || {})[0], locale);
}

async function fillCoordinates(page) {
  if (!page || (Number.isFinite(page.lat) && Number.isFinite(page.lng))) return page;
  const link = (page.langlinks || []).find((item) => item.lang === "en" || item.lang === "zh");
  if (!link?.["*"]) return page;
  const other = page.locale === "zh-TW" ? "en" : "zh-TW";
  try {
    const extra = await loadOnce(link["*"], other);
    if (extra && Number.isFinite(extra.lat) && Number.isFinite(extra.lng)) {
      page.lat = extra.lat;
      page.lng = extra.lng;
    }
    if (!page.thumbnail && extra?.thumbnail) page.thumbnail = extra.thumbnail;
  } catch {
    /* keep original page */
  }
  return page;
}

export async function loadWikiCity(title, locale) {
  const lang = locale === "zh-TW" ? "zh-TW" : "en";
  const key = `page:${lang}:${title}`;
  if (cache.has(key)) return cache.get(key);
  let page = null;
  try {
    page = await loadOnce(title, lang);
  } catch {
    page = null;
  }
  if (!page?.extract) {
    try {
      page = (await loadOnce(title, otherLocale(lang))) || page;
    } catch {
      /* keep first result */
    }
  }
  page = await fillCoordinates(page);
  page = await localizeRecord(page, page?.locale || lang);
  cache.set(key, page);
  return page;
}

export async function enrichWikiPlace({ name, nameZh, countryName, countryNameZh, locale }) {
  const lang = locale === "zh-TW" ? "zh-TW" : "en";
  const key = `enrich:${lang}:${countryName}:${name}:${nameZh || ""}`;
  if (cache.has(key)) return cache.get(key);
  const titles =
    lang === "zh-TW"
      ? [nameZh, nameZh ? `${nameZh}市` : "", nameZh && countryNameZh ? `${nameZh} (${countryNameZh})` : "", nameZh && countryNameZh ? `${nameZh}（${countryNameZh}）` : "", name]
      : [name, countryName ? `${name}, ${countryName}` : "", nameZh];
  let page = null;
  for (const title of titles.filter(Boolean)) {
    try {
      const found = await loadWikiCity(title, lang);
      if (found?.extract && !isDisambiguation(found)) {
        page = found;
        break;
      }
    } catch {
      /* try next title */
    }
  }
  if (!page?.extract) {
    const hits = await searchWikiCities(lang === "zh-TW" ? nameZh || name : name, lang === "zh-TW" ? countryNameZh || countryName : countryName, lang);
    if (hits[0]) page = await loadWikiCity(hits[0].title, hits[0].locale || lang);
  }
  cache.set(key, page);
  return page;
}
