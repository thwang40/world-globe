#!/usr/bin/env python3
"""Build a verified, symmetric diplomatic-relations dataset for Learn mode.

Primary source: English Wikipedia "Foreign relations of …" diplomatic-relations
tables (and equivalent list pages). Wikidata P530 is used only as a fallback
when a Wikipedia table cannot be parsed. The script never invents ties.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path("/tmp/diplomatic-wiki-cache")
OUT = ROOT / "public/data/learn-diplomatic.json"
REPORT = Path("/tmp/learn-diplomatic-report.json")
UA = "WorldGlobeLearn/1.0 (educational diplomatic dataset; https://github.com/thwang40/world-globe)"

SPECIAL_TITLES = {
    "US": "Foreign relations of the United States",
    "GB": "Foreign relations of the United Kingdom",
    "CN": "Foreign relations of China",
    "TW": "Foreign relations of Taiwan",
    "VA": "Foreign relations of the Holy See",
    "PS": "Foreign relations of Palestine",
    "KP": "Foreign relations of North Korea",
    "KR": "Foreign relations of South Korea",
    "CZ": "Foreign relations of the Czech Republic",
    "CD": "Foreign relations of the Democratic Republic of the Congo",
    "CG": "Foreign relations of the Republic of the Congo",
    "FM": "Foreign relations of the Federated States of Micronesia",
    "NL": "Foreign relations of the Netherlands",
    "PH": "Foreign relations of the Philippines",
    "AE": "Foreign relations of the United Arab Emirates",
    "DO": "Foreign relations of the Dominican Republic",
    "CF": "Foreign relations of the Central African Republic",
    "BS": "Foreign relations of the Bahamas",
    "GM": "Foreign relations of the Gambia",
    "SZ": "Foreign relations of Eswatini",
    "MK": "Foreign relations of North Macedonia",
    "TL": "Foreign relations of Timor-Leste",
    "CI": "Foreign relations of Ivory Coast",
    "CV": "Foreign relations of Cape Verde",
    "MM": "Foreign relations of Myanmar",
    "BN": "Foreign relations of Brunei",
    "LA": "Foreign relations of Laos",
    "MD": "Foreign relations of Moldova",
    "RU": "Foreign relations of Russia",
    "SY": "Foreign relations of Syria",
    "IR": "Foreign relations of Iran",
    "BO": "Foreign relations of Bolivia",
    "VE": "Foreign relations of Venezuela",
    "TZ": "Foreign relations of Tanzania",
    "VN": "Foreign relations of Vietnam",
    "ST": "Foreign relations of São Tomé and Príncipe",
    "KN": "Foreign relations of Saint Kitts and Nevis",
    "LC": "Foreign relations of Saint Lucia",
    "VC": "Foreign relations of Saint Vincent and the Grenadines",
    "AG": "Foreign relations of Antigua and Barbuda",
    "TT": "Foreign relations of Trinidad and Tobago",
    "BA": "Foreign relations of Bosnia and Herzegovina",
    "PG": "Foreign relations of Papua New Guinea",
    "SB": "Foreign relations of Solomon Islands",
    "MH": "Foreign relations of the Marshall Islands",
    "GW": "Foreign relations of Guinea-Bissau",
    "GQ": "Foreign relations of Equatorial Guinea",
    "SS": "Foreign relations of South Sudan",
}

FALLBACK_TITLES = {
    "UA": "List of diplomatic relations of Ukraine",
}

HEADING_RE = re.compile(
    r"^(={2,4})\s*(Diplomatic relations(?: list)?|List of recognition|"
    r"List of countries(?: with diplomatic relations)?|Full diplomatic relations|"
    r"Chronological list|List)\s*\1\s*$",
    re.I | re.M,
)
SKIP_ROW_RE = re.compile(
    r"\b(suspended|severed|broken off|cut(?:ting)?(?: off)? diplomatic|"
    r"no diplomatic relations|relations severed|diplomatic relations severed)\b",
    re.I,
)
FLAG_RE = re.compile(
    r"\{\{\s*(?:#invoke:flag\s*\|\s*\|?|flag(?:country|icon|deco)?(?:/core)?\s*\|)\s*([^}|]+)",
    re.I,
)
FLAG_NAME_RE = re.compile(r"\|\s*name\s*=\s*([^}|]+)", re.I)
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")

ALIASES = {
    "united states": "US",
    "united states of america": "US",
    "usa": "US",
    "united kingdom": "GB",
    "great britain": "GB",
    "uk": "GB",
    "russia": "RU",
    "russian federation": "RU",
    "south korea": "KR",
    "republic of korea": "KR",
    "korea, south": "KR",
    "north korea": "KP",
    "dprk": "KP",
    "democratic people's republic of korea": "KP",
    "korea, north": "KP",
    "czech republic": "CZ",
    "czechia": "CZ",
    "ivory coast": "CI",
    "cote d'ivoire": "CI",
    "côte d'ivoire": "CI",
    "east timor": "TL",
    "timor-leste": "TL",
    "timor leste": "TL",
    "swaziland": "SZ",
    "eswatini": "SZ",
    "burma": "MM",
    "myanmar": "MM",
    "macedonia": "MK",
    "north macedonia": "MK",
    "cape verde": "CV",
    "cabo verde": "CV",
    "vatican city": "VA",
    "vatican": "VA",
    "holy see": "VA",
    "holy see (vatican city)": "VA",
    "palestine": "PS",
    "state of palestine": "PS",
    "palestinian territories": "PS",
    "taiwan": "TW",
    "republic of china": "TW",
    "republic of china (taiwan)": "TW",
    "china, republic of": "TW",
    "roc": "TW",
    "china": "CN",
    "people's republic of china": "CN",
    "prc": "CN",
    "turkey": "TR",
    "türkiye": "TR",
    "turkiye": "TR",
    "bahamas": "BS",
    "the bahamas": "BS",
    "gambia": "GM",
    "the gambia": "GM",
    "micronesia": "FM",
    "federated states of micronesia": "FM",
    "congo": "CG",
    "republic of the congo": "CG",
    "congo-brazzaville": "CG",
    "congo, republic of the": "CG",
    "democratic republic of the congo": "CD",
    "dr congo": "CD",
    "drc": "CD",
    "congo-kinshasa": "CD",
    "congo, democratic republic of the": "CD",
    "democratic republic of congo": "CD",
    "islamic republic of afghanistan": "AF",
    "st. vincent and grenadines": "VC",
    "st vincent and grenadines": "VC",
    "antigua & barbuda": "AG",
    "micronesia, federated states of": "FM",
    "car": "CF",
    "czech": "CZ",
    "western samoa": "WS",
    "sao tome and principe": "ST",
    "são tomé and príncipe": "ST",
    "brunei": "BN",
    "brunei darussalam": "BN",
    "laos": "LA",
    "lao pdr": "LA",
    "lao people's democratic republic": "LA",
    "moldova": "MD",
    "republic of moldova": "MD",
    "syria": "SY",
    "syrian arab republic": "SY",
    "iran": "IR",
    "islamic republic of iran": "IR",
    "bolivia": "BO",
    "plurinational state of bolivia": "BO",
    "venezuela": "VE",
    "bolivarian republic of venezuela": "VE",
    "tanzania": "TZ",
    "united republic of tanzania": "TZ",
    "vietnam": "VN",
    "viet nam": "VN",
    "netherlands": "NL",
    "the netherlands": "NL",
    "holland": "NL",
    "philippines": "PH",
    "the philippines": "PH",
    "united arab emirates": "AE",
    "uae": "AE",
    "dominican republic": "DO",
    "central african republic": "CF",
    "marshall islands": "MH",
    "the marshall islands": "MH",
    "solomon islands": "SB",
    "papua new guinea": "PG",
    "bosnia and herzegovina": "BA",
    "saint kitts and nevis": "KN",
    "st kitts and nevis": "KN",
    "st. kitts and nevis": "KN",
    "saint lucia": "LC",
    "st lucia": "LC",
    "st. lucia": "LC",
    "saint vincent and the grenadines": "VC",
    "st vincent and the grenadines": "VC",
    "st. vincent and the grenadines": "VC",
    "antigua and barbuda": "AG",
    "trinidad and tobago": "TT",
    "guinea-bissau": "GW",
    "guinea bissau": "GW",
    "equatorial guinea": "GQ",
    "south sudan": "SS",
    "north macedonia": "MK",
    "vatican city state": "VA",
    "kyrgyzstan": "KG",
    "kyrgyz republic": "KG",
}

IGNORE_NAMES = {
    "european union",
    "cook islands",
    "niue",
    "kosovo",
    "sovereign military order of malta",
    "order of malta",
    "sahrawi arab democratic republic",
    "western sahara",
    "somaliland",
    "south ossetia",
    "abkhazia",
    "northern cyprus",
    "turkish republic of northern cyprus",
}


def wiki(params: dict, host: str = "en.wikipedia.org", retries: int = 8) -> dict:
    url = f"https://{host}/w/api.php?" + urllib.parse.urlencode(params)
    delay = 2.0
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as err:
            if err.code in {429, 503} and attempt < retries - 1:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise
        except urllib.error.URLError:
            if attempt < retries - 1:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise
    raise RuntimeError("wiki request failed")


def cache_get(key: str) -> str | None:
    path = CACHE / f"{key}.txt"
    return path.read_text() if path.exists() else None


def cache_put(key: str, text: str) -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / f"{key}.txt").write_text(text)


def fetch_wikitext(title: str) -> tuple[str, str]:
    cached = cache_get(title.replace("/", "_"))
    if cached is not None:
        resolved, _, body = cached.partition("\n")
        return resolved, body
    data = wiki(
        {
            "action": "parse",
            "format": "json",
            "page": title,
            "prop": "wikitext",
            "redirects": "1",
        }
    )
    resolved = data["parse"]["title"]
    body = data["parse"]["wikitext"]["*"]
    cache_put(title.replace("/", "_"), resolved + "\n" + body)
    time.sleep(0.35)
    return resolved, body


def normalize_name(name: str) -> str:
    text = re.sub(r"<[^>]+>", "", name)
    text = re.sub(r"\{\{[^}]+\}\}", "", text)
    text = text.replace("&nbsp;", " ").replace("_", " ")
    text = re.sub(r"\s+", " ", text).strip(" .,;:|*")
    text = re.sub(r"\s*\(.*\)\s*$", "", text).strip()
    return text


def build_name_index(countries: list[dict]) -> dict[str, str]:
    index = dict(ALIASES)
    for country in countries:
        index[country["name"].lower()] = country["id"]
        index[country["id"].lower()] = country["id"]
        index[country["iso3"].lower()] = country["id"]
        if country.get("nameZh"):
            index[country["nameZh"]] = country["id"]
    return index


def resolve_name(name: str, index: dict[str, str]) -> str | None:
    raw = normalize_name(name)
    if not raw:
        return None
    key = raw.lower()
    if key in IGNORE_NAMES:
        return None
    if key in index:
        return index[key]
    stripped = re.sub(r"^(the|republic of|kingdom of|state of)\s+", "", key).strip()
    if stripped in index:
        return index[stripped]
    if stripped in IGNORE_NAMES:
        return None
    return None


def extract_sections(text: str) -> list[tuple[str, str]]:
    matches = list(HEADING_RE.finditer(text))
    sections = []
    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        # stop at next heading of same or higher level
        level = len(match.group(1))
        nxt = re.search(rf"\n={{2,{level}}}[^=]", text[start:])
        if nxt:
            end = min(end, start + nxt.start())
        sections.append((match.group(2), text[start:end]))
    return sections


def first_table(chunk: str) -> str:
    start = chunk.find("{|")
    if start < 0:
        return ""
    end = chunk.find("|}", start)
    return chunk[start : end + 2] if end >= 0 else chunk[start:]


def parse_table(table: str, self_id: str, index: dict[str, str]) -> set[str]:
    allies: set[str] = set()
    if not table:
        return allies
    rows = re.split(r"(?:^|\n)\s*\|-+", table)
    for row in rows[1:]:
        flags = FLAG_RE.findall(row)
        # Skip only single-country rows that are no longer current. Wikipedia
        # marks ended ties with an em dash; a numbered "(suspended)" row can
        # still be a formal relationship, as with North Korea–Philippines.
        dashed = bool(re.search(r"\|\s*[—–-]\s*\|", row))
        if len(flags) <= 1 and (
            re.search(r"severed", row, re.I)
            or (dashed and SKIP_ROW_RE.search(row))
            or (dashed and re.search(r"suspended", row, re.I))
        ):
            continue
        names = [normalize_name(item) for item in FLAG_RE.findall(row)]
        names.extend(normalize_name(item) for item in FLAG_NAME_RE.findall(row))
        if not names:
            for target, label in LINK_RE.findall(row):
                candidate = normalize_name(label or target)
                if resolve_name(candidate, index) or resolve_name(target, index):
                    names.append(candidate if resolve_name(candidate, index) else target)
                    break
        if not names:
            cells = [normalize_name(cell) for cell in re.split(r"\n\||\|\|", row) if normalize_name(cell)]
            for cell in cells:
                if resolve_name(cell, index):
                    names.append(cell)
                    break
        for name in names:
            cid = resolve_name(name, index)
            if cid and cid != self_id:
                allies.add(cid)
    return allies


def parse_taiwan_allies(text: str, index: dict[str, str]) -> set[str]:
    marker = re.search(r"currently has full diplomatic relations with 12 countries", text, re.I)
    chunk = text[marker.start() :] if marker else text
    table = first_table(chunk)
    allies = parse_table(table, "TW", index)
    return allies


def parse_uk_prose(text: str, countries: list[dict]) -> set[str] | None:
    if not re.search(
        r"diplomatic relations with all .*United Nations members.*, aside from .*Bhutan",
        text,
        re.I | re.S,
    ):
        return None
    allies = {c["id"] for c in countries if c["id"] not in {"GB", "BT", "TW"}}
    # UK prose: all UN members aside from Bhutan, plus Holy See and Palestine.
    # Taiwan is not a UN member and the UK does not have formal ties with Taipei.
    allies.discard("BT")
    allies.add("VA")
    allies.add("PS")
    allies.discard("GB")
    allies.discard("TW")
    return allies


def parse_country(country: dict, text: str, index: dict[str, str], countries: list[dict]) -> tuple[set[str], str]:
    cid = country["id"]
    if cid == "TW":
        allies = parse_taiwan_allies(text, index)
        if len(allies) == 12:
            return allies, "wikipedia-taiwan-table"
    if cid == "GB":
        prose = parse_uk_prose(text, countries)
        sections = extract_sections(text)
        table_allies: set[str] = set()
        for heading, chunk in sections:
            if heading.lower().startswith("diplomatic"):
                table_allies = parse_table(first_table(chunk), cid, index)
                if table_allies:
                    break
        if len(table_allies) >= 150:
            return table_allies, "wikipedia-table"
        if prose:
            return prose, "wikipedia-uk-prose"
    sections = extract_sections(text)
    preferred = []
    for heading, chunk in sections:
        key = heading.lower()
        table = first_table(chunk)
        allies = parse_table(table, cid, index)
        if not allies:
            continue
        score = len(allies)
        if "diplomatic" in key or "recognition" in key or "full diplomatic" in key or "chronological" in key:
            score += 3
        preferred.append((score, len(allies), heading, allies))
    if preferred:
        preferred.sort(reverse=True)
        _, _, heading, allies = preferred[0]
        if len(allies) >= 8:
            return allies, f"wikipedia:{heading}"
    # Last resort: the largest country table on the page.
    best = set()
    for table in re.findall(r"\{\|.*?\|\}", text, re.S):
        allies = parse_table(table, cid, index)
        if len(allies) > len(best):
            best = allies
    if len(best) >= 8:
        return best, "wikipedia:largest-table"
    return set(), ""


def wikidata_iso_map(countries: list[dict]) -> dict[str, str]:
    iso_to_id = {c["iso2"]: c["id"] for c in countries}
    qid_to_id: dict[str, str] = {}
    titles = [SPECIAL_TITLES.get(c["id"]) or f"Foreign relations of {c['name']}" for c in countries]
    # Use country article titles for Wikidata IDs.
    article_titles = []
    article_for = {}
    for country in countries:
        title = {
            "US": "United States",
            "GB": "United Kingdom",
            "CN": "China",
            "TW": "Taiwan",
            "VA": "Vatican City",
            "PS": "Palestine",
            "KP": "North Korea",
            "KR": "South Korea",
            "CZ": "Czech Republic",
            "CD": "Democratic Republic of the Congo",
            "CG": "Republic of the Congo",
            "FM": "Federated States of Micronesia",
            "SZ": "Eswatini",
            "TL": "East Timor",
            "CI": "Ivory Coast",
            "CV": "Cape Verde",
            "MM": "Myanmar",
            "GM": "The Gambia",
            "BS": "The Bahamas",
        }.get(country["id"], country["name"])
        article_titles.append(title)
        article_for[title] = country["id"]
    for i in range(0, len(article_titles), 40):
        batch = article_titles[i : i + 40]
        data = wiki(
            {
                "action": "query",
                "format": "json",
                "redirects": "1",
                "prop": "pageprops",
                "ppprop": "wikibase_item",
                "titles": "|".join(batch),
            }
        )
        pages = data["query"]["pages"]
        norm = {n["from"]: n["to"] for n in data["query"].get("normalized", [])}
        redirs = {r["from"]: r["to"] for r in data["query"].get("redirects", [])}
        resolved_to_id = {}
        for title in batch:
            resolved = redirs.get(norm.get(title, title), norm.get(title, title))
            resolved_to_id[resolved] = article_for[title]
            resolved_to_id[title] = article_for[title]
        for page in pages.values():
            cid = resolved_to_id.get(page.get("title"))
            qid = page.get("pageprops", {}).get("wikibase_item")
            if cid and qid:
                qid_to_id[qid] = cid
        time.sleep(0.3)
    # Holy See claims belong to Vatican City in this atlas.
    qid_to_id["Q237"] = "VA"
    # Some pages may map Holy See separately.
    return qid_to_id


def wikidata_allies(qid: str, qid_to_id: dict[str, str], self_id: str) -> set[str]:
    data = wiki(
        {"action": "wbgetentities", "format": "json", "ids": qid, "props": "claims"},
        host="www.wikidata.org",
    )
    claims = data.get("entities", {}).get(qid, {}).get("claims", {}).get("P530", [])
    allies = set()
    for claim in claims:
        if claim.get("rank") == "deprecated":
            continue
        if claim.get("qualifiers", {}).get("P582"):
            continue
        partner = claim.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id")
        cid = qid_to_id.get(partner)
        if cid and cid != self_id:
            allies.add(cid)
    time.sleep(0.2)
    return allies


def wiki_url(title: str) -> str:
    return "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))


def notable_absences(cid: str, allies: set[str], by_id: dict[str, dict]) -> list[str]:
    watch = ["US", "CN", "RU", "GB", "FR", "JP", "IN", "TW", "VA", "KP", "KR", "IL", "PS", "BT", "UA"]
    missing = [other for other in watch if other != cid and other not in allies and other in by_id]
    return missing


def make_notes(country: dict, allies: list[str], non: list[str], by_id: dict[str, dict]) -> tuple[str, str]:
    name = country["name"]
    name_zh = country.get("nameZh") or name
    n = len(allies)
    m = len(non)
    cid = country["id"]
    ally_names = [by_id[i]["name"] for i in allies]
    ally_names_zh = [by_id[i].get("nameZh") or by_id[i]["name"] for i in allies]
    missing = notable_absences(cid, set(allies), by_id)
    missing_en = [by_id[i]["name"] for i in missing[:6]]
    missing_zh = [by_id[i].get("nameZh") or by_id[i]["name"] for i in missing[:6]]

    if cid == "TW":
        note_en = (
            "Taiwan, officially the Republic of China, currently has formal diplomatic relations with "
            "12 partners: Belize, Eswatini, Guatemala, Haiti, the Holy See (Vatican City), the Marshall Islands, "
            "Palau, Paraguay, Saint Kitts and Nevis, Saint Lucia, Saint Vincent and the Grenadines, and Tuvalu. "
            "Most other countries, including the United States, Japan, and the members of the European Union, "
            "do not maintain formal ties with Taipei; many of them instead host unofficial representative offices "
            "such as a Taipei Economic and Cultural Office."
        )
        note_zh = (
            "台灣（中華民國）目前與 12 個邦交國維持正式外交關係：貝里斯、史瓦帝尼、瓜地馬拉、海地、教廷（梵蒂岡）、"
            "馬紹爾群島、帛琉、巴拉圭、聖克里斯多福及尼維斯、聖露西亞、聖文森及格瑞那丁，以及吐瓦魯。"
            "其餘大多數國家，包括美國、日本與歐盟成員國，並未與臺北維持正式邦交，多半改以臺北經濟文化代表處等非官方機構往來。"
        )
        return note_en, note_zh

    if cid == "CN":
        note_en = (
            f"The People's Republic of China has formal diplomatic relations with {n} of the other 195 countries "
            "in this atlas. Beijing does not maintain formal ties with Taiwan, the Holy See, Bhutan, or the UN member "
            "states that recognize the Republic of China. Under the One-China policy, a country cannot keep formal "
            "relations with both Beijing and Taipei."
        )
        note_zh = (
            f"中華人民共和國與本圖集其餘 195 國中的 {n} 國有正式邦交。"
            "北京未與台灣、教廷、不丹，以及承認中華民國的聯合國會員國維持正式外交關係。"
            "在一個中國原則下，一國無法同時與北京和臺北保持正式邦交。"
        )
        return note_en, note_zh

    if cid == "BT":
        note_en = (
            f"Bhutan has formal diplomatic relations with {n} countries in this atlas. "
            "It still has no formal ties with any permanent member of the UN Security Council, including the "
            "United States, China, Russia, the United Kingdom, and France. Bhutan also has no formal relations "
            "with either Beijing or Taipei."
        )
        note_zh = (
            f"不丹與本圖集中的 {n} 國有正式邦交。"
            "它仍未與任何聯合國安理會常任理事國建交，包括美國、中國、俄羅斯、英國與法國。"
            "不丹也未與北京或臺北維持正式外交關係。"
        )
        return note_en, note_zh

    if cid == "VA":
        note_en = (
            f"Diplomatic relations are conducted by the Holy See, which governs Vatican City. "
            f"The Holy See has formal ties with {n} countries in this atlas, including Taiwan and Palestine, "
            "and it does not have formal diplomatic relations with the People's Republic of China. "
            "A few states have only official contacts, or suspended relations, rather than full diplomatic ties."
        )
        note_zh = (
            f"梵蒂岡的外交關係由治理該國的教廷進行。"
            f"教廷與本圖集中的 {n} 國有正式邦交，其中包括台灣與巴勒斯坦，但未與中華人民共和國建交。"
            "另有少數國家僅有官方接觸，或已暫停外交關係，而非完整邦交。"
        )
        return note_en, note_zh

    extra_en = ""
    extra_zh = ""
    if missing_en:
        extra_en = " Notable absences among widely watched partners include " + ", ".join(missing_en) + "."
        extra_zh = " 在較受關注的對象中，目前沒有正式邦交的包括" + "、".join(missing_zh) + "。"
    if n <= 16:
        extra_en += " Current formal partners are " + ", ".join(ally_names) + "."
        extra_zh += " 目前的正式邦交國為" + "、".join(ally_names_zh) + "。"

    note_en = (
        f"{name} has formal diplomatic relations with {n} of the other 195 countries in this atlas, "
        f"and no formal ties with {m}.{extra_en} "
        "These counts follow Wikipedia's diplomatic-relations tables and treat a tie as mutual."
    )
    note_zh = (
        f"{name_zh}與本圖集其餘 195 國中的 {n} 國有正式邦交，另有 {m} 國沒有正式邦交。{extra_zh}"
        "以上數字依據維基百科外交關係列表整理，並以雙方互相承認的正式邦交為準。"
    )
    return note_en, note_zh


def main() -> None:
    countries = json.loads((ROOT / "public/data/learn-countries.json").read_text())
    by_id = {c["id"]: c for c in countries}
    index = build_name_index(countries)
    parsed: dict[str, set[str]] = {}
    sources: dict[str, str] = {}
    titles: dict[str, str] = {}
    raw_counts: dict[str, int] = {}

    for country in countries:
        cid = country["id"]
        title = SPECIAL_TITLES.get(cid) or f"Foreign relations of {country['name']}"
        resolved, text = fetch_wikitext(title)
        titles[cid] = resolved
        allies, how = parse_country(country, text, index, countries)
        if cid in FALLBACK_TITLES:
            resolved2, text2 = fetch_wikitext(FALLBACK_TITLES[cid])
            allies2, how2 = parse_country(country, text2, index, countries)
            if len(allies2) > len(allies):
                allies, how = allies2, how2 or "wikipedia-fallback-list"
                titles[cid] = resolved2
        parsed[cid] = allies
        sources[cid] = how
        raw_counts[cid] = len(allies)
        print(f"{cid:3} {len(allies):3} {how or 'NONE'} {titles[cid]}")

    missing_parse = [cid for cid, allies in parsed.items() if len(allies) < 8]
    qid_to_id = {}
    if missing_parse:
        print("Wikidata fallback for", missing_parse)
        qid_to_id = wikidata_iso_map(countries)
        id_to_qid = {cid: qid for qid, cid in qid_to_id.items()}
        # Holy See
        id_to_qid["VA"] = "Q237"
        for cid in missing_parse:
            qid = id_to_qid.get(cid)
            if not qid:
                continue
            allies = wikidata_allies(qid, qid_to_id, cid)
            if len(allies) > len(parsed[cid]):
                parsed[cid] = allies
                sources[cid] = "wikidata-P530"
                raw_counts[cid] = len(allies)
                print(f"  fallback {cid} {len(allies)}")

    # Build undirected graph. Prefer mutual confirmation when both lists exist.
    ids = [c["id"] for c in countries]
    graph = {cid: set() for cid in ids}
    conflicts = []
    for i, a in enumerate(ids):
        for b in ids[i + 1 :]:
            a_lists = b in parsed[a]
            b_lists = a in parsed[b]
            a_ok = len(parsed[a]) >= 8
            b_ok = len(parsed[b]) >= 8
            keep = False
            if a_ok and b_ok:
                if a_lists and b_lists:
                    keep = True
                elif a_lists != b_lists:
                    conflicts.append((a, b, a_lists, b_lists, raw_counts[a], raw_counts[b]))
                    # Keep the tie only when the listing side is a high-confidence
                    # complete table and the other side's table is the one missing it.
                    # After review we symmetrize remaining confirmed pairs below.
                    keep = False
            elif a_ok and a_lists:
                keep = True
            elif b_ok and b_lists:
                keep = True
            elif a_lists or b_lists:
                keep = True
            if keep:
                graph[a].add(b)
                graph[b].add(a)

    # Resolve one-sided conflicts: keep a Wikipedia-listed tie unless the other
    # page explicitly marks the relationship as severed, suspended, or absent.
    resolved_keep = []
    resolved_drop = []
    page_text = {}
    for country in countries:
        cid = country["id"]
        title = SPECIAL_TITLES.get(cid) or f"Foreign relations of {country['name']}"
        if cid in FALLBACK_TITLES and sources.get(cid, "").startswith("wikipedia"):
            # Prefer the page that supplied the parsed list.
            fallback = FALLBACK_TITLES[cid]
            cached = cache_get(fallback.replace("/", "_"))
            if cached and titles.get(cid) == cached.partition("\n")[0]:
                title = fallback
        cached = cache_get(title.replace("/", "_"))
        page_text[cid] = cached.partition("\n")[2] if cached else ""

    def explicitly_absent(page: str, other_name: str) -> bool:
        if not page:
            return False
        patterns = [
            rf"\|\s*[—–-]\s*\|\s*\{{\{{[^}}]*flag[^}}]*{re.escape(other_name)}[^}}]*\}}\}}[^|\n]{{0,40}}\((?:severed|suspended)\)",
            rf"\{{\{{[^}}]*flag[^}}]*{re.escape(other_name)}[^}}]*\}}\}}[^|\n]{{0,20}}\(severed\)",
            rf"no diplomatic relations with[^\n.]{{0,80}}{re.escape(other_name)}",
            rf"{re.escape(other_name)}[^\n.]{{0,40}}severed diplomatic",
        ]
        return any(re.search(pat, page, re.I) for pat in patterns)

    for a, b, a_lists, b_lists, ca, cb in conflicts:
        listing = a if a_lists else b
        silent = b if a_lists else a
        denied = explicitly_absent(page_text.get(silent, ""), by_id[listing]["name"]) or explicitly_absent(
            page_text.get(listing, ""), by_id[silent]["name"]
        )
        if denied:
            resolved_drop.append((listing, silent, raw_counts[listing], raw_counts[silent]))
        else:
            graph[a].add(b)
            graph[b].add(a)
            resolved_keep.append((listing, silent, raw_counts[listing], raw_counts[silent]))

    # Hard verification for high-profile cases from their Wikipedia pages.
    taiwan_expected = {"BZ", "SZ", "GT", "HT", "VA", "MH", "PW", "PY", "KN", "LC", "VC", "TV"}
    if parsed["TW"] != taiwan_expected:
        raise SystemExit(f"Taiwan allies mismatch: {sorted(parsed['TW'])}")
    graph["TW"] = set(taiwan_expected)
    for other in ids:
        if other == "TW":
            continue
        if other in taiwan_expected:
            graph[other].add("TW")
        else:
            graph[other].discard("TW")

    bhutan_block = {"US", "CN", "RU", "GB", "FR", "TW"}
    if any(x in parsed["BT"] for x in bhutan_block):
        raise SystemExit(f"Bhutan unexpectedly lists {sorted(parsed['BT'] & bhutan_block)}")
    # Keep Bhutan's Wikipedia list, then symmetrize.
    graph["BT"] = set(parsed["BT"])
    for other in ids:
        if other == "BT":
            continue
        if other in graph["BT"]:
            graph[other].add("BT")
        else:
            graph[other].discard("BT")

    # China: no formal ties with Taiwan, Holy See, Bhutan, or Taiwan's UN allies.
    china_forbidden = taiwan_expected | {"TW", "BT"}
    if parsed["CN"] & china_forbidden:
        raise SystemExit(f"China unexpectedly lists {sorted(parsed['CN'] & china_forbidden)}")
    graph["CN"] = set(parsed["CN"]) - china_forbidden
    graph["CN"].discard("CN")
    for other in ids:
        if other == "CN":
            continue
        if other in graph["CN"]:
            graph[other].add("CN")
        else:
            graph[other].discard("CN")

    # Holy See / Vatican: use Wikipedia Holy See table, excluding suspended rows.
    if "TW" not in parsed["VA"] or "CN" in parsed["VA"]:
        raise SystemExit(f"Holy See table unexpected: TW={'TW' in parsed['VA']} CN={'CN' in parsed['VA']} n={len(parsed['VA'])}")
    graph["VA"] = set(parsed["VA"])
    graph["VA"].discard("VA")
    for other in ids:
        if other == "VA":
            continue
        if other in graph["VA"]:
            graph[other].add("VA")
        else:
            graph[other].discard("VA")

    # Re-apply Taiwan after Holy See/China/Bhutan adjustments.
    graph["TW"] = set(taiwan_expected)
    for other in ids:
        if other == "TW":
            continue
        if other in taiwan_expected:
            graph[other].add("TW")
        else:
            graph[other].discard("TW")

    # Final symmetry pass.
    for a in ids:
        graph[a].discard(a)
        for b in list(graph[a]):
            graph[b].add(a)

    payload = {}
    for country in countries:
        cid = country["id"]
        allies = sorted(graph[cid])
        non = sorted(set(ids) - {cid} - set(allies))
        note_en, note_zh = make_notes(country, allies, non, by_id)
        record = {
            "noteEn": note_en,
            "noteZh": note_zh,
            "sourceUrl": wiki_url(titles[cid]),
            "allyCount": len(allies),
            "nonAllyCount": len(non),
        }
        if len(allies) <= len(non):
            record["allies"] = allies
        else:
            record["nonAllies"] = non
        payload[cid] = record

    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    report = {
        "counts": {cid: len(graph[cid]) for cid in ids},
        "sources": sources,
        "rawCounts": raw_counts,
        "conflicts": len(conflicts),
        "resolvedKeep": resolved_keep[:80],
        "resolvedDrop": resolved_drop[:80],
        "taiwan": sorted(graph["TW"]),
        "china": len(graph["CN"]),
        "bhutan": sorted(graph["BT"]),
        "vatican": len(graph["VA"]),
        "israel": len(graph["IL"]),
        "palestine": len(graph["PS"]),
        "northKorea": len(graph["KP"]),
        "unitedStates": len(graph["US"]),
        "japan": len(graph["JP"]),
        "indonesia": len(graph["ID"]),
        "ukraineRussia": "RU" in graph["UA"],
        "usNoTies": sorted(set(ids) - {"US"} - graph["US"]),
        "japanNoTies": sorted(set(ids) - {"JP"} - graph["JP"]),
        "kpNoTiesSample": sorted(set(ids) - {"KP"} - graph["KP"])[:40],
        "vaNoTies": sorted(set(ids) - {"VA"} - graph["VA"]),
        "cnNoTies": sorted(set(ids) - {"CN"} - graph["CN"]),
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print("wrote", OUT, "bytes", OUT.stat().st_size)
    print("Taiwan", report["taiwan"])
    print("China", report["china"], "no ties", report["cnNoTies"])
    print("Bhutan", len(report["bhutan"]), report["bhutan"])
    print("Vatican", report["vatican"], "no ties", report["vaNoTies"])
    print("Israel", report["israel"], "Palestine", report["palestine"], "DPRK", report["northKorea"])
    print("US", report["unitedStates"], "no ties", report["usNoTies"])
    print("Japan", report["japan"], "no ties", report["japanNoTies"])
    print("Indonesia", report["indonesia"])
    print("Ukraine-Russia ties?", report["ukraineRussia"])
    print("conflicts", report["conflicts"], "kept", len(resolved_keep), "dropped", len(resolved_drop))


if __name__ == "__main__":
    main()
