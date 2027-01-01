#!/usr/bin/env python3
"""Taiwan Traditional Chinese display names for football clubs."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BY_ID_PATH = ROOT / "scripts/football-team-zh-by-id.json"
WIKI_OVERRIDES_PATH = ROOT / "scripts/football-team-zh-overrides.json"

import sys

sys.path.insert(0, str(ROOT / "scripts"))
from sports_wiki_common import load_json, to_traditional_zh  # noqa: E402

# Taiwan media forms that differ from OpenCC or zh.wikipedia short titles (keyed by team id).
TAIWAN_BY_ID = {
    "epl-hull-city-a-f-c": "赫爾城",
    "laliga-deportivo-alav-s": "阿拉維斯",
    "laliga-athletic-bilbao": "畢爾包競技",
    "laliga-deportivo-de-a-coru-a": "拉科魯尼亞",
    "laliga-elche-cf": "埃爾切",
    "laliga-ca-osasuna": "奧薩蘇納",
    "laliga-rayo-vallecano": "巴列卡諾",
    "laliga-valencia-cf": "瓦倫西亞",
    "bundesliga-fc-augsburg": "奧格斯堡",
    "bundesliga-1-fc-union-berlin": "柏林聯",
    "bundesliga-sv-elversberg": "埃爾弗斯貝格",
    "bundesliga-sc-freiburg": "弗賴堡",
    "bundesliga-hamburger-sv": "漢堡",
    "bundesliga-tsg-1899-hoffenheim": "霍芬漢姆",
    "bundesliga-fc-schalke-04": "沙爾克04",
    "bundesliga-1-fsv-mainz-05": "美因茨05",
    "serie-a-bologna-fc-1909": "博洛尼亞",
    "serie-a-cagliari-calcio": "卡利亞里",
    "serie-a-acf-fiorentina": "佛羅倫斯",
    "serie-a-genoa-cfc": "熱那亞",
    "serie-a-juventus-fc": "尤文圖斯",
    "serie-a-parma-calcio-1913": "帕爾馬",
    "serie-a-udinese-calcio": "烏迪內斯",
    "serie-a-us-sassuolo-calcio": "薩索洛",
    "serie-a-torino-fc": "托里諾",
    "ligue-1-stade-brestois-29": "布雷斯特",
    "ligue-1-le-havre-ac": "勒阿弗爾",
    "ligue-1-lille-osc": "里爾",
    "ligue-1-as-monaco-fc": "摩納哥",
    "ligue-1-paris-saint-germain-fc": "巴黎聖日耳曼",
    "primeira-liga-g-d-estoril-praia": "埃斯托里爾",
    "primeira-liga-c-d-nacional": "國民",
    "primeira-liga-c-s-mar-timo": "馬里迪莫",
    "primeira-liga-rio-ave-f-c": "里奧阿維",
    "primeira-liga-vit-ria-s-c": "維多利亞吉馬良斯",
    "eredivisie-fc-twente": "特溫特",
    "pro-league-royal-antwerp-fc": "安特衛普",
    "pro-league-royal-charleroi-sc": "沙勒羅瓦",
    "pro-league-oud-heverlee-leuven": "魯汶",
    "pro-league-standard-li-ge": "標準列日",
    "premiership-dundee-f-c": "鄧迪",
    "premiership-dundee-united-f-c": "鄧迪聯",
    "premiership-falkirk-f-c": "法爾科克",
    "premiership-kilmarnock-f-c": "基爾馬諾克",
    "premiership-motherwell-f-c": "馬瑟韋爾",
    "premiership-st-johnstone-f-c": "聖約翰斯通",
    "premiership-st-mirren-f-c": "聖美倫",
    "s-per-lig-kocaelispor": "科賈埃利",
    "s-per-lig-konyaspor": "科尼亞",
    "s-per-lig-samsunspor": "薩姆松",
    "s-per-lig-trabzonspor": "特拉布宗",
    "s-rie-a-clube-atl-tico-mineiro": "明尼路",
    "s-rie-a-esporte-clube-bahia": "巴希亞",
    "s-rie-a-coritiba-foot-ball-club": "科里蒂巴",
    "s-rie-a-red-bull-bragantino": "巴拉干天奴紅牛",
    "s-rie-a-sc-internacional": "國際",
    "s-rie-a-esporte-clube-vit-ria": "維多利亞",
    "liga-profesional-club-atl-tico-aldosivi": "阿爾多希維",
    "liga-profesional-atl-tico-tucum-n": "圖庫曼競技",
    "liga-profesional-club-atl-tico-banfield": "班菲爾德",
    "liga-profesional-club-atl-tico-belgrano": "貝爾格拉諾",
    "liga-profesional-defensa-y-justicia": "防衛與司法",
    "liga-profesional-estudiantes-de-la-plata": "學生隊",
    "liga-profesional-club-atl-tico-hurac-n": "颶風",
    "liga-profesional-club-atl-tico-independiente": "獨立",
    "liga-profesional-independiente-rivadavia": "里瓦達維亞獨立",
    "liga-profesional-instituto-atl-tico-central-c-rdoba": "學院",
    "liga-profesional-club-atl-tico-lan-s": "拉努斯",
    "liga-profesional-newell-s-old-boys": "紐維爾老男孩",
    "liga-profesional-club-atl-tico-platense": "普拉騰斯",
    "liga-profesional-racing-club-de-avellaneda": "競賽會",
    "liga-profesional-club-atl-tico-river-plate": "河床",
    "liga-profesional-rosario-central": "羅薩里奧中央",
    "liga-profesional-uni-n-de-santa-fe": "聖菲聯",
    "mls-colorado-rapids": "科羅拉多急流",
    "mls-d-c-united": "華盛頓聯",
    "mls-houston-dynamo-fc": "休斯敦迪納摩",
    "mls-real-salt-lake": "皇家鹽湖城",
    "mls-san-jose-earthquakes": "聖荷西地震",
    "liga-mx-atlante-f-c": "阿藍特",
    "liga-mx-club-necaxa": "內卡沙",
    "liga-mx-santos-laguna": "桑托斯拉古納",
    "liga-mx-toluca-fc": "托盧卡",
    "saudi-pro-league-al-faisaly-fc": "費薩里",
    "saudi-pro-league-al-ittihad-club-jeddah": "伊蒂哈德",
    "saudi-pro-league-al-riyadh-sc": "利雅得",
    "saudi-pro-league-diriyah-club": "迪里耶",
    "chinese-super-league-shandong-taishan-f-c": "山東泰山",
    "chinese-super-league-tianjin-jinmen-tiger-f-c": "天津津門虎",
    "chinese-super-league-zhejiang-professional-f-c": "浙江",
    "chinese-super-league-yunnan-yukun-f-c": "雲南玉昆",
    "chinese-super-league-qingdao-west-coast-f-c": "青島西海岸",
    "chinese-super-league-dalian-yingbo-f-c": "大連英博",
    "chinese-super-league-shenzhen-peng-city-f-c": "深圳新鵬城",
    "chinese-super-league-wuhan-three-towns-f-c": "武漢三鎮",
    "chinese-super-league-qingdao-hainiu-f-c": "青島海牛",
    "chinese-super-league-liaoning-tieren-f-c": "遼寧鐵人",
    "chinese-super-league-chongqing-tonglianglong-f-c": "重慶銅梁龍",
    "a-league-men-adelaide-united-fc": "阿德萊德聯",
    "a-league-men-melbourne-victory-fc": "墨爾本勝利",
    "a-league-men-newcastle-jets-fc": "紐卡索噴射機",
    "a-league-men-perth-glory-fc": "珀斯光榮",
    "tfpl-sunny-bank-ac-taipei": "陽信台北競技",
    "tfpl-taichung-futuro-f-c": "臺中FUTURO",
    "tfpl-taichung-rock-fc": "臺中磐石",
    "tfpl-tainan-city-f-c": "臺南市台鋼",
    "tfpl-taiwan-power-company-f-c": "臺電",
    "tfpl-taiwan-steel-f-c": "台鋼雄鷹",
}

CLUB_SUFFIX_RES = [
    re.compile(r"体育联合会.*$"),
    re.compile(r"體育聯合會.*$"),
    re.compile(r"体育俱乐部.*$"),
    re.compile(r"體育俱樂部.*$"),
    re.compile(r"体育协会.*$"),
    re.compile(r"體育協會.*$"),
    re.compile(r"社会体育.*$"),
    re.compile(r"社會體育.*$"),
    re.compile(r"闪电$"),
    re.compile(r"閃電$"),
    re.compile(r"\s*\(\s*葡萄牙\s*\)\s*$"),
    re.compile(r"\s*\(\s*巴西\s*\)\s*$"),
    re.compile(r"板球与.*$"),
    re.compile(r"板球與.*$"),
    re.compile(r"足球$"),
    re.compile(r"體育$"),
    re.compile(r"体育$"),
    re.compile(r"\s*1909\s*$"),
    re.compile(r"\s*1913\s*$"),
]

STRIP_TAIL = (
    "足球俱樂部",
    "足球俱乐部",
    "體育會",
    "体育会",
    "足球會",
    "足球队",
    "足球隊",
    "俱乐部",
    "俱樂部",
    "竞技",
    "競技",
)


def clean_wiki_team_zh(zh):
    if not zh:
        return ""
    t = to_traditional_zh(zh.strip())
    for pat in CLUB_SUFFIX_RES:
        t = pat.sub("", t).strip()
    for suf in STRIP_TAIL:
        if t.endswith(suf):
            t = t[: -len(suf)].strip()
    t = re.sub(r"\s*F\.C\.\s*$", "", t, flags=re.I)
    t = re.sub(r"\s*FC\s*$", "", t, flags=re.I)
    return t.strip() or zh.strip()


def team_name_zh(team_id, name_en, raw_zh, team_wiki=None):
    by_id = load_json(BY_ID_PATH, {})
    if team_id in by_id:
        return by_id[team_id]
    if team_id in TAIWAN_BY_ID:
        return TAIWAN_BY_ID[team_id]
    wiki_map = load_json(WIKI_OVERRIDES_PATH, {})
    if team_wiki and team_wiki in wiki_map:
        return wiki_map[team_wiki]
    cleaned = clean_wiki_team_zh(raw_zh or name_en or "")
    return cleaned or to_traditional_zh(raw_zh or name_en or "")


def write_by_id_from_catalog(catalog_path=None):
    """Regenerate football-team-zh-by-id.json from catalog (optional maintenance)."""
    catalog_path = catalog_path or (ROOT / "scripts/football-catalog.json")
    blob = json.loads(Path(catalog_path).read_text(encoding="utf-8"))
    out = {}
    for t in blob["teams"]:
        tid = t["id"]
        out[tid] = team_name_zh(tid, t.get("name"), t.get("nameZh"), t.get("teamWiki"))
    BY_ID_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(out)


if __name__ == "__main__":
    n = write_by_id_from_catalog()
    print("wrote", BY_ID_PATH, "teams", n)