#!/usr/bin/env python3
"""Generate scripts/football-stadium-labels.json (display names + cities)."""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/football-catalog.json"
ALIASES_PATH = ROOT / "scripts/football-wiki-aliases.json"
WIKI_BY_ID_PATH = ROOT / "scripts/football-stadium-wiki-by-id.json"
WIKI_PATH = Path("/tmp/football-wiki.json")
FACTS_PATH = Path("/tmp/football-wiki-facts.json")
OUT = ROOT / "scripts/football-stadium-labels.json"
CITY_ZH_MAP_PATH = ROOT / "scripts/football-city-zh-map.json"
CITY_ZH_CACHE_PATH = ROOT / "scripts/football-city-zh-cache.json"
UA = "WorldGlobeLearn/1.0 (educational football stadium dataset)"

CITY_EN_NORMALIZE = {
    "Chiba Prefecture": "Chiba",
    "Kanagawa Prefecture": "Yokohama",
    "Osaka Prefecture": "Suita",
    "Hyōgo Prefecture": "Kobe",
    "Hiroshima Prefecture": "Hiroshima",
    "Shizuoka Prefecture": "Shizuoka",
    "Saitama Prefecture": "Saitama",
    "Fukuoka Prefecture": "Fukuoka",
    "Okayama Prefecture": "Okayama",
    "Nagasaki Prefecture": "Nagasaki",
    "Kyoto Prefecture": "Kyoto",
    "Aichi Prefecture": "Nagoya",
    "Easter Road": "Edinburgh",
    "West Bridgford": "Nottingham",
    "Miami Freedom Park": "Miami",
    "Monaco}}": "Monaco",
    "Downtown West": "Philadelphia",
    "Puebla (city)": "Puebla",
    "Newcastle": "Newcastle upon Tyne",
}

CITY_ZH_MANUAL = {
    "Birmingham": "伯明翰",
    "Bournemouth": "伯恩茅斯",
    "Burnley": "伯恩利",
    "Leeds": "里茲",
    "Newcastle upon Tyne": "紐卡索",
    "Wolverhampton": "伍爾弗漢普頓",
    "Sunderland": "桑德蘭",
    "Nottingham": "諾丁漢",
    "Christchurch": "基督城",
    "Wellington": "威靈頓",
    "Chiba": "千葉",
    "Yokohama": "橫濱",
    "Suita": "吹田",
    "Kobe": "神戶",
    "Incheon": "仁川",
    "Taichung City": "臺中",
    "Taipei City": "臺北",
    "Tainan City": "臺南",
    "Kaohsiung City": "高雄",
    "Taoyuan City": "桃園",
    "New Taipei City": "新北",
    "Vila das Aves": "阿維斯",
    "Buenos Aires": "布宜諾斯艾利斯",
    "Rio de Janeiro": "里約熱內盧",
    "São Paulo": "聖保羅",
    "Porto Alegre": "阿雷格里港",
    "Miami": "邁阿密",
    "Monaco": "摩納哥",
    "Philadelphia": "費城",
    "Antwerp": "安特衛普",
    "Ar Rass": "阿爾拉薩",
    "Başakşehir": "巴夏克謝希爾",
    "Bruges": "布魯日",
    "Cornellà de Llobregat": "科內利亞德略布雷加特",
    "Eyüpsultan": "埃于普蘇丹",
    "Fatih": "法蒂赫",
    "Florencio Varela": "弗洛倫西奧·巴雷拉",
    "Florida Este": "東佛羅里達",
    "Gaziantep": "加濟安泰普",
    "Genoa": "熱那亞",
    "Getafe": "赫塔費",
    "Göztepe": "戈茲特佩",
    "Harmah": "哈爾馬",
    "Heidenheim an der Brenz": "海登海姆",
    "Junín": "胡寧",
    "Kadıköy": "卡德柯伊",
    "Liège": "列日",
    "Longeville-lès-Metz": "隆日維萊萊梅斯",
    "Majmaah": "邁季邁阿赫",
    "Mendoza": "門多薩",
    "Mercier–Hochelaga-Maisonneuve": "蒙特利爾",
    "Nagai Park": "大阪",
    "Ok-dong": "高陽",
    "Río Cuarto": "里奧夸爾托",
    "Saihat": "賽哈特",
    "San Sebastián": "聖塞瓦斯蒂安",
    "Sassuolo": "薩索洛",
    "Shizuoka": "靜岡",
    "Tabuk": "塔布克",
    "Toluca": "托盧卡",
    "Turin": "杜林",
    "Victoria": "維多利亞",
    "Yenimahalle": "耶尼馬哈勒",
    "Vigo": "維戈",
    "Coventry": "考文垂",
    "Ipswich": "伊普斯威奇",
    "Hull": "赫爾",
    "Kingston upon Hull": "赫爾",
    "A Coruña": "拉科魯尼亞",
    "Málaga": "馬拉加",
    "Paderborn": "帕德博恩",
    "Schalke": "沙爾克04",
    "Beveren": "貝弗倫",
    "Villarreal": "比利亞雷亞爾",
    "Diyarbakır": "迪亞巴克爾",
    "Erzurum": "埃爾祖魯姆",
    "Frosinone": "弗羅西諾內",
    "Gelsenkirchen": "蓋爾森基興",
    "Kasımpaşa": "卡西姆帕沙",
    "Kortrijk": "科特賴克",
    "Le Mans": "勒芒",
    "Leeuwarden": "呂伐登",
    "Lommel": "洛默爾",
    "Monza": "蒙扎",
    "Reggio Emilia": "雷焦艾米利亞",
    "Santander": "桑坦德",
    "Spiesen-Elversberg": "施皮森-埃爾弗斯貝格",
    "The Hague": "海牙",
    "Tilburg": "蒂爾堡",
    "Troyes": "特魯瓦",
    "Venice": "威尼斯",
    "Çorum": "喬魯姆",
}

sys_path = ROOT / "scripts"
import sys

sys.path.insert(0, str(sys_path))
from sports_wiki_common import (  # noqa: E402
    CITY_INVALID_RE,
    clean_location_cell,
    looks_like_venue_display_name,
    to_traditional_zh,
)

VENUE_DISPLAY_OVERRIDES = {
    "Stamford Bridge (stadium)": "Stamford Bridge",
    "San Mamés Stadium (2013)": "San Mamés Stadium",
    "Red Bull Arena (Leipzig)": "Red Bull Arena",
    "Stade Jean-Bouin (Paris)": "Stade Jean-Bouin",
    "Estádio de São Miguel (Ponta Delgada)": "Estádio de São Miguel",
    "Estadio Monumental (Buenos Aires)": "Estadio Mas Monumental",
    "Toyota Stadium (Texas)": "Toyota Stadium",
    "Estadio Universitario (UANL)": "Estadio Universitario",
    "Nissan Stadium (Yokohama)": "Nissan Stadium",
    "Toyota Stadium (Japan)": "Toyota Stadium",
    "Sydney Football Stadium (2022)": "Allianz Stadium",
    "Te Kaha (stadium)": "One New Zealand Stadium",
    "Wellington Regional Stadium": "One New Zealand Stadium",
}

DISPLAY_NAME_BY_WIKI = {
    **VENUE_DISPLAY_OVERRIDES,
    "City of Manchester Stadium": "Etihad Stadium",
    "Spotify Camp Nou": "Camp Nou",
    "Şenol Güneş Stadium": "Papara Park",
    "Şenol Güneş Sports Complex": "Papara Park",
    "Westfalenstadion": "Signal Iduna Park",
    "Volksparkstadion": "Volksparkstadion",
    "Deutsche Bank Park": "Deutsche Bank Park",
    "Waldstadion (Frankfurt)": "Deutsche Bank Park",
    "McDiarmid Park": "McDiarmid Park",
    "Estadio Libertadores de América": "Estadio Libertadores de América – Ricardo Enrique Bochini",
}

LABELS_BY_ID = {
    "std-camp-nou": {
        "name": "Camp Nou",
        "nameZh": "諾坎普球場",
        "city": "Barcelona",
        "cityZh": "巴塞隆納",
    },
    "std-enol-g-ne-stadium": {
        "name": "Papara Park",
        "nameZh": "帕帕拉公園球場",
        "city": "Trabzon",
        "cityZh": "特拉布宗",
    },
    "std-estadio-florencio-sola": {
        "name": "Estadio Florencio Sola",
        "nameZh": "弗洛倫西奧·索拉球場",
        "city": "Banfield, Buenos Aires",
        "cityZh": "班菲爾德",
    },
    "std-anfield": {"name": "Anfield", "nameZh": "安菲爾德球場", "city": "Liverpool", "cityZh": "利物浦"},
    "std-old-trafford": {
        "name": "Old Trafford",
        "nameZh": "老特拉福德球場",
        "city": "Manchester",
        "cityZh": "曼徹斯特",
    },
    "std-emirates-stadium": {
        "name": "Emirates Stadium",
        "nameZh": "酋長球場",
        "city": "London",
        "cityZh": "倫敦",
    },
    "std-tottenham-hotspur-stadium": {
        "name": "Tottenham Hotspur Stadium",
        "nameZh": "托特納姆熱刺球場",
        "city": "London",
        "cityZh": "倫敦",
    },
    "std-london-stadium": {"name": "London Stadium", "nameZh": "倫敦球場", "city": "London", "cityZh": "倫敦"},
    "std-san-siro": {"name": "San Siro", "nameZh": "聖西羅球場", "city": "Milan", "cityZh": "米蘭"},
    "std-brentford-community-stadium": {
        "name": "Brentford Community Stadium",
        "nameZh": "布倫特福德社群球場",
        "city": "London",
        "cityZh": "倫敦",
    },
    "std-nubank-parque": {
        "name": "Allianz Parque",
        "nameZh": "安聯公園",
        "city": "São Paulo",
        "cityZh": "聖保羅",
    },
    "std-allianz-arena": {"name": "Allianz Arena", "nameZh": "安聯球場", "city": "Munich", "cityZh": "慕尼黑"},
    "std-bernab-u-stadium": {
        "name": "Santiago Bernabéu Stadium",
        "nameZh": "伯納烏球場",
        "city": "Madrid",
        "cityZh": "馬德里",
    },
    "std-kashima-soccer-stadium": {
        "name": "Kashima Soccer Stadium",
        "nameZh": "鹿島足球場",
        "city": "Kashima",
        "cityZh": "鹿嶋",
    },
    "std-etihad-stadium": {"name": "Etihad Stadium", "nameZh": "阿提哈德球場", "city": "Manchester", "cityZh": "曼徹斯特"},
    "std-te-kaha-stadium": {
        "name": "One New Zealand Stadium",
        "nameZh": "One New Zealand 體育場",
        "city": "Christchurch",
        "cityZh": "基督城",
    },
    "std-complexo-desportivo-fc-alverca": {
        "name": "Complexo Desportivo FC Alverca",
        "nameZh": "阿爾韋卡足球綜合設施",
        "city": "Alverca do Ribatejo",
        "cityZh": "阿爾韋卡",
    },
}

CITY_ZH = {
    "London": "倫敦",
    "Manchester": "曼徹斯特",
    "Liverpool": "利物浦",
    "Barcelona": "巴塞隆納",
    "Madrid": "馬德里",
    "Milan": "米蘭",
    "Munich": "慕尼黑",
    "Paris": "巴黎",
    "Lisbon": "里斯本",
    "Porto": "波爾圖",
    "Seoul": "首爾",
    "Busan": "釜山",
    "Tokyo": "東京",
    "Osaka": "大阪",
    "Glasgow": "格拉斯哥",
    "Edinburgh": "愛丁堡",
    "Amsterdam": "阿姆斯特丹",
    "Brussels": "布魯塞爾",
    "Istanbul": "伊斯坦堡",
    "Trabzon": "特拉布宗",
    "Mexico City": "墨西哥城",
    "Los Angeles": "洛杉磯",
    "Houston": "休士頓",
    "Chicago": "芝加哥",
    "Atlanta": "亞特蘭大",
    "Seattle": "西雅圖",
    "Portland": "波特蘭",
    "Sydney": "雪梨",
    "Melbourne": "墨爾本",
    "Beijing": "北京",
    "Shanghai": "上海",
    "Shenzhen": "深圳",
    "Taipei": "臺北",
    "Taichung": "臺中",
    "Tainan": "臺南",
    "Kaohsiung": "高雄",
    "Alverca do Ribatejo": "阿爾韋卡",
}


def load(path, default=None):
    if not path.exists():
        return default if default is not None else {}
    return json.loads(path.read_text(encoding="utf-8"))


def wiki_key(wiki, aliases):
    return aliases.get(wiki, wiki)


def normalize_city_en(city):
    if not city:
        return ""
    key = city.split(",")[0].strip()
    key = CITY_EN_NORMALIZE.get(key, key)
    return key


def wiki_api(**params):
    params["format"] = "json"
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError("wiki_api failed after retries")


def wd_search_labels(city_zh_map, city_keys):
    cache = load(CITY_ZH_CACHE_PATH, {})
    todo = [
        k
        for k in sorted(set(city_keys))
        if k and not city_zh_map.get(k) and not cache.get(k)
    ]
    for name in todo:
        url = (
            "https://www.wikidata.org/w/api.php?"
            + urllib.parse.urlencode(
                {
                    "action": "wbsearchentities",
                    "search": name,
                    "language": "en",
                    "format": "json",
                }
            )
        )
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read())
        except Exception:
            time.sleep(0.5)
            continue
        hits = data.get("search") or []
        if not hits:
            time.sleep(0.2)
            continue
        qid = hits[0].get("id")
        if not qid:
            continue
        ent_url = (
            "https://www.wikidata.org/w/api.php?"
            + urllib.parse.urlencode(
                {
                    "action": "wbgetentities",
                    "ids": qid,
                    "props": "labels",
                    "languages": "zh-hant|zh|en",
                    "format": "json",
                }
            )
        )
        req2 = urllib.request.Request(ent_url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req2, timeout=30) as resp2:
                ent_data = json.loads(resp2.read())
        except Exception:
            time.sleep(2.0)
            continue
        labels = (ent_data.get("entities", {}).get(qid, {}) or {}).get("labels", {})
        zh = (
            (labels.get("zh-hant") or {}).get("value")
            or (labels.get("zh") or {}).get("value")
        )
        if zh and re.search(r"[\u4e00-\u9fff]", zh):
            cache[name] = to_traditional_zh(zh)
        time.sleep(0.15)
    for k, v in cache.items():
        if k not in city_zh_map and v:
            city_zh_map[k] = v
    CITY_ZH_CACHE_PATH.write_text(
        json.dumps(cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def fetch_city_zh_langlinks(city_zh_map, city_keys):
    cache = load(CITY_ZH_CACHE_PATH, {})
    todo = [
        k
        for k in sorted(set(city_keys))
        if k and not city_zh_map.get(k) and not cache.get(k)
    ]
    for i in range(0, len(todo), 20):
        batch = todo[i : i + 20]
        data = wiki_api(
            action="query",
            redirects=1,
            titles="|".join(batch),
            prop="langlinks",
            lllang="zh",
        )
        pages = data.get("query", {}).get("pages", {})
        redirs = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
        by_title = {p.get("title"): p for p in pages.values()}
        for title in batch:
            resolved = redirs.get(title, title)
            page = by_title.get(resolved) or by_title.get(title) or {}
            zh = None
            for link in page.get("langlinks") or []:
                if link.get("lang") == "zh":
                    zh = link.get("*")
                    break
            if zh:
                cache[title] = to_traditional_zh(zh)
        time.sleep(0.35)
    for k, v in cache.items():
        if k not in city_zh_map and v:
            city_zh_map[k] = v
    CITY_ZH_CACHE_PATH.write_text(
        json.dumps(cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def strip_paren_disambig(name):
    if not name:
        return name
    if name in VENUE_DISPLAY_OVERRIDES:
        return VENUE_DISPLAY_OVERRIDES[name]
    m = re.match(r"^(.*)\s+\([^)]+\)\s*$", name.strip())
    if m:
        core = m.group(1).strip()
        return VENUE_DISPLAY_OVERRIDES.get(name, core)
    return name


def pick_display_name(stadium_id, catalog_name, wiki_title, resolved):
    if stadium_id in LABELS_BY_ID and LABELS_BY_ID[stadium_id].get("name"):
        return LABELS_BY_ID[stadium_id]["name"]
    base = resolved or wiki_title or catalog_name
    base = DISPLAY_NAME_BY_WIKI.get(base, base)
    base = strip_paren_disambig(base)
    if looks_like_venue_display_name(base):
        return base
    if looks_like_venue_display_name(wiki_title):
        return DISPLAY_NAME_BY_WIKI.get(wiki_title, wiki_title)
    if looks_like_venue_display_name(catalog_name):
        return DISPLAY_NAME_BY_WIKI.get(catalog_name, catalog_name)
    return DISPLAY_NAME_BY_WIKI.get(resolved or wiki_title, resolved or wiki_title or catalog_name)


def pick_name_zh(stadium_id, name_en, wiki_info):
    if stadium_id in LABELS_BY_ID and LABELS_BY_ID[stadium_id].get("nameZh"):
        return LABELS_BY_ID[stadium_id]["nameZh"]
    zt = wiki_info.get("zhTitle") if wiki_info else None
    if zt:
        zt = to_traditional_zh(zt)
        if re.search(r"[\u4e00-\u9fff]", zt):
            return zt
    if looks_like_venue_display_name(name_en):
        return name_en
    return name_en


def pick_city(stadium_id, catalog_city, facts, wiki_extract, city_zh_map):
    if stadium_id in LABELS_BY_ID:
        o = LABELS_BY_ID[stadium_id]
        if o.get("city"):
            return o["city"], o.get("cityZh") or CITY_ZH.get(o["city"], "")
    cat = clean_location_cell(catalog_city)
    if cat and not CITY_INVALID_RE.search(cat):
        key = cat.split(",")[0].strip()
        return cat, city_zh_map.get(key, CITY_ZH.get(key, ""))
    city = (facts or {}).get("city")
    city_zh = (facts or {}).get("cityZh") or ""
    if city:
        city = normalize_city_en(city)
        if not city_zh:
            city_zh = city_zh_map.get(city, CITY_ZH.get(city, CITY_ZH_MANUAL.get(city, "")))
        return city, city_zh or to_traditional_zh(city_zh)
    if wiki_extract:
        m = re.search(
            r"\bin\s+([A-Z][A-Za-z .'-]{2,45}?)(?:,|\s+England|\s+Germany|\.\s)",
            wiki_extract,
        )
        if m:
            c = m.group(1).strip()
            return c, city_zh_map.get(c, CITY_ZH.get(c, ""))
    return "", ""


def main():
    online = "--fetch-zh-cities" in sys.argv
    blob = load(CATALOG)
    city_zh_map = {
        **load(CITY_ZH_CACHE_PATH, {}),
        **load(CITY_ZH_MAP_PATH, {}),
        **CITY_ZH,
        **CITY_ZH_MANUAL,
    }
    aliases = load(ALIASES_PATH)
    wiki_by_id = load(WIKI_BY_ID_PATH)
    wiki_all = load(WIKI_PATH)
    facts_all = load(FACTS_PATH)
    out = {}
    for raw in blob["stadiums"]:
        sid = raw["id"]
        wiki = wiki_by_id.get(sid) or raw.get("wiki")
        qk = wiki_key(wiki, aliases)
        wiki_info = wiki_all.get(qk) or wiki_all.get(wiki) or {}
        facts = facts_all.get(wiki) or facts_all.get(qk) or {}
        resolved = facts.get("resolved") or wiki_info.get("resolved") or wiki
        name = pick_display_name(sid, raw.get("name") or "", wiki, resolved)
        name_zh = pick_name_zh(sid, name, wiki_info)
        city, city_zh = pick_city(sid, raw.get("city"), facts, wiki_info.get("extract"), city_zh_map)
        city = normalize_city_en(city) if city else ""
        if city_zh and not re.search(r"[\u4e00-\u9fff]", city_zh):
            city_zh = ""
        if city and not city_zh:
            city_zh = city_zh_map.get(city, CITY_ZH_MANUAL.get(city, ""))
        city_zh = to_traditional_zh(city_zh) if city_zh else ""
        out[sid] = {
            "name": name,
            "nameZh": name_zh,
            "city": city,
            "cityZh": city_zh,
        }
    city_keys = [v["city"] for v in out.values() if v.get("city")]
    if online:
        fetch_city_zh_langlinks(city_zh_map, city_keys)
    for sid, row in out.items():
        city = row.get("city") or ""
        if city and not row.get("cityZh"):
            row["cityZh"] = (
                city_zh_map.get(city, CITY_ZH_MANUAL.get(city, ""))
            )
            row["cityZh"] = to_traditional_zh(row["cityZh"]) if row.get("cityZh") else ""
    still = [v["city"] for v in out.values() if v.get("city") and not v.get("cityZh")]
    if still and online:
        wd_search_labels(city_zh_map, still)
        for sid, row in out.items():
            city = row.get("city") or ""
            if city and not row.get("cityZh"):
                row["cityZh"] = (
                    city_zh_map.get(city, CITY_ZH_MANUAL.get(city, ""))
                )
                row["cityZh"] = to_traditional_zh(row["cityZh"]) if row.get("cityZh") else ""
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    bad = [k for k, v in out.items() if not v.get("city") or CITY_INVALID_RE.search(v.get("city", ""))]
    print("wrote", OUT, "stadiums", len(out), "missing_city", len(bad))
    if bad[:10]:
        print("sample missing", bad[:10])


if __name__ == "__main__":
    main()