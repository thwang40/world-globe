import { asset } from "./format.js";

const coverCache = new Map();
let passports = null;

export async function loadLearnPassports() {
  if (passports) return passports;
  try {
    const response = await fetch(asset("data/learn-passports.json"));
    passports = response.ok ? await response.json() : {};
  } catch {
    passports = {};
  }
  return passports;
}

export function passportOf(country) {
  return passports?.[country?.id] || null;
}

function usableCover(src) {
  return Boolean(src) && !/Flag_of|flag_of|Visa_requirements|Commons-logo|EPassport[_-]?logo|Us-passport|PassportMeme|\.oga|\.ogg|icon\.png|colonial passport|coat[_ ]of[_ ]arms|data-page|biographical|specimen|especimen|proposed|former[_ ]cover|passport[_ ]types|New_paraguayan_passport/i.test(src);
}

function scoreImage(title) {
  const name = String(title || "");
  if (!/passport|passaport|reisepass|pasaporte|護照/i.test(name)) return -1;
  if (/flag|visa|logo|commons|symbol|map|stamp|interior|biopage|page \d|voting|refugee|certificate of identity|dominion|us-passport|meme|\.oga|\.ogg|icon|colonial|coat of arms|data-page|biographical|specimen|especimen|proposed|former cover|passport types|sample/i.test(name)) return -1;
  let score = 1;
  if (/cover|front|outside/i.test(name)) score += 3;
  if (/202[0-9]|201[5-9]|biometric|e-?passport/i.test(name)) score += 4;
  if (/\bnz passport\b|nz passport\.jpg|nzE-passport/i.test(name)) score += 5;
  if (/191[0-9]|192[0-9]|193[0-9]|194[0-9]|195[0-9]|196[0-9]|197[0-9]|198[0-9]|diplomatic|official|emergency|temporary|service/i.test(name)) score -= 8;
  return score;
}

async function wikiQuery(extra) {
  const params = new URLSearchParams({ action: "query", format: "json", origin: "*", redirects: "1", ...extra });
  const response = await fetch(`https://en.wikipedia.org/w/api.php?${params}`);
  if (!response.ok) throw new Error("wiki");
  return response.json();
}

function firstPage(data) {
  const pages = data?.query?.pages || {};
  return Object.values(pages)[0] || null;
}

async function thumbForFile(fileTitle) {
  const data = await wikiQuery({
    titles: fileTitle,
    prop: "imageinfo",
    iiprop: "url",
    iiurlwidth: "400",
  });
  const page = firstPage(data);
  const info = page?.imageinfo?.[0];
  return info?.thumburl || info?.url || "";
}

export async function loadPassportCover(country) {
  const info = passportOf(country);
  if (!info?.wikiTitle && !info?.coverFile) return "";
  if (coverCache.has(country.id)) return coverCache.get(country.id);
  let src = "";
  try {
    if (info.coverFile) src = await thumbForFile(info.coverFile);
    if (!usableCover(src) && info.wikiTitle) {
      const data = await wikiQuery({
        titles: info.wikiTitle,
        prop: "pageimages",
        pithumbsize: "400",
      });
      src = firstPage(data)?.thumbnail?.source || "";
    }
    if (!usableCover(src) && info.wikiTitle) {
      const images = await wikiQuery({
        titles: info.wikiTitle,
        prop: "images",
        imlimit: "200",
      });
      const files = (firstPage(images)?.images || [])
        .map((item) => item.title)
        .map((title) => [scoreImage(title), title])
        .filter(([score]) => score > 0)
        .sort((a, b) => b[0] - a[0]);
      if (files[0]) src = await thumbForFile(files[0][1]);
    }
  } catch {
    src = "";
  }
  if (!usableCover(src)) src = "";
  coverCache.set(country.id, src);
  return src;
}

export function passportWikiUrl(country) {
  const title = passportOf(country)?.wikiTitle;
  return title ? `https://en.wikipedia.org/wiki/${encodeURIComponent(title.replace(/ /g, "_"))}` : "";
}
