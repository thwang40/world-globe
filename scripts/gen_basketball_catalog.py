#!/usr/bin/env python3
"""Generate scripts/basketball-catalog.json (team/arena metadata before wiki coords)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "scripts/basketball-catalog.json"
LIONEERS_ZH = "新竹御\u5d7f攻城獅"

teams = []
arena_defs = {}
arena_teams = {}


def team(tid, league, name, name_zh, stadium_id, conference=None, country=None, secondary=None):
    rec = {"id": tid, "league": league, "name": name, "nameZh": name_zh, "stadiumId": stadium_id}
    if conference:
        rec["conference"] = conference
    if country:
        rec["country"] = country
    if secondary:
        rec["secondaryIds"] = secondary
    teams.append(rec)
    arena_teams.setdefault(stadium_id, []).append(tid)


def arena(aid, league, wiki, name, name_zh, city, city_zh, country, opened, capacity, roof="indoor", intro_en="", intro_zh="", secondary=False, shared=False, note_en="", note_zh=""):
    arena_defs[aid] = {
        "id": aid,
        "league": league,
        "wiki": wiki,
        "name": name,
        "nameZh": name_zh,
        "city": city,
        "cityZh": city_zh,
        "country": country,
        "opened": opened,
        "capacity": capacity,
        "surface": "hardwood",
        "roof": roof,
        "introEn": intro_en,
        "introZh": intro_zh,
        "secondary": secondary,
        "sharedVenue": shared,
        "noteEn": note_en,
        "noteZh": note_zh,
    }


# NBA
NBA_ARENAS = [
    ("nba-aac", "American Airlines Center", "American Airlines Center", "Dallas", "達拉斯", "US", 2001, 19200, "American Airlines Center"),
    ("nba-ball", "Ball Arena", "Ball Arena", "Denver", "丹佛", "US", 1999, 19520, "Ball Arena"),
    ("nba-barclays", "Barclays Center", "Barclays Center", "Brooklyn", "布魯克林", "US", 2012, 17732, "Barclays Center"),
    ("nba-capitalone", "Capital One Arena", "Capital One Arena", "Washington, D.C.", "華盛頓", "US", 1997, 20333, "Capital One Arena"),
    ("nba-chase", "Chase Center", "Chase Center", "San Francisco", "舊金山", "US", 2019, 18064, "Chase Center"),
    ("nba-crypto", "Crypto.com Arena", "Crypto.com Arena", "Los Angeles", "洛杉磯", "US", 1999, 18997, "Crypto.com Arena"),
    ("nba-delta", "Delta Center", "Delta Center", "Salt Lake City", "鹽湖城", "US", 1991, 18306, "Delta Center"),
    ("nba-fedex", "FedExForum", "FedExForum", "Memphis", "曼菲斯", "US", 2004, 17794, "FedExForum"),
    ("nba-fiserv", "Fiserv Forum", "Fiserv Forum", "Milwaukee", "密爾瓦基", "US", 2018, 17341, "Fiserv Forum"),
    ("nba-frost", "Frost Bank Center", "Frost Bank Center", "San Antonio", "聖安東尼奧", "US", 2002, 18354, "Frost Bank Center"),
    ("nba-gainbridge", "Gainbridge Fieldhouse", "Gainbridge Fieldhouse", "Indianapolis", "印第安納波利斯", "US", 1999, 17923, "Gainbridge Fieldhouse"),
    ("nba-golden1", "Golden 1 Center", "Golden 1 Center", "Sacramento", "沙加緬度", "US", 2016, 17611, "Golden 1 Center"),
    ("nba-intuit", "Intuit Dome", "Intuit Dome", "Inglewood", "英格伍德", "US", 2024, 18000, "Intuit Dome"),
    ("nba-kaseya", "Kaseya Center", "Kaseya Center", "Miami", "邁阿密", "US", 1999, 19600, "Kaseya Center"),
    ("nba-kia", "Kia Center", "Kia Center", "Orlando", "奧蘭多", "US", 2010, 18846, "Kia Center"),
    ("nba-lca", "Little Caesars Arena", "Little Caesars Arena", "Detroit", "底特律", "US", 2017, 20332, "Little Caesars Arena"),
    ("nba-msg", "Madison Square Garden", "麥迪遜廣場花園", "New York", "紐約", "US", 1968, 19812, "Madison Square Garden"),
    ("nba-moda", "Moda Center", "Moda Center", "Portland", "波特蘭", "US", 1995, 19411, "Moda Center"),
    ("nba-footprint", "Mortgage Matchup Center", "Mortgage Matchup Center", "Phoenix", "鳳凰城", "US", 1992, 17071, "Mortgage Matchup Center"),
    ("nba-paycom", "Paycom Center", "Paycom Center", "Oklahoma City", "奧克拉荷馬市", "US", 2002, 18203, "Paycom Center"),
    ("nba-rocket", "Rocket Arena", "Rocket Arena", "Cleveland", "克里夫蘭", "US", 1994, 19432, "Rocket Mortgage FieldHouse"),
    ("nba-scotiabank", "Scotiabank Arena", "Scotiabank Arena", "Toronto", "多倫多", "CA", 1999, 19800, "Scotiabank Arena"),
    ("nba-smoothie", "Smoothie King Center", "Smoothie King Center", "New Orleans", "紐奧良", "US", 1999, 16867, "Smoothie King Center"),
    ("nba-spectrum", "Spectrum Center", "Spectrum Center", "Charlotte", "夏洛特", "US", 2005, 19077, "Spectrum Center"),
    ("nba-statefarm", "State Farm Arena", "State Farm Arena", "Atlanta", "亞特蘭大", "US", 1999, 17044, "State Farm Arena"),
    ("nba-target", "Target Center", "Target Center", "Minneapolis", "明尼亞波利斯", "US", 1990, 18024, "Target Center"),
    ("nba-td", "TD Garden", "TD Garden", "Boston", "波士頓", "US", 1995, 19156, "TD Garden"),
    ("nba-toyota-hou", "Toyota Center", "Toyota Center", "Houston", "休士頓", "US", 2003, 18055, "Toyota Center"),
    ("nba-united", "United Center", "United Center", "Chicago", "芝加哥", "US", 1994, 20917, "United Center"),
    ("nba-wells", "Xfinity Mobile Arena", "Xfinity Mobile Arena", "Philadelphia", "費城", "US", 1996, 20007, "Xfinity Mobile Arena"),
]
for aid, name, name_zh, city, city_zh, country, opened, cap, wiki in NBA_ARENAS:
    arena(
        aid,
        "NBA",
        wiki,
        name,
        name_zh,
        city,
        city_zh,
        country,
        opened,
        cap,
        intro_en=f"{name} is an NBA arena in {city}. It hosts professional basketball on a hardwood court under a closed roof.",
        intro_zh=f"{name_zh} 位在{city_zh}，是 NBA 室內硬木地板主場之一。",
    )

nba_rows = [
    ("nba-bos", "Boston Celtics", "波士頓塞爾提克", "East", "nba-td"),
    ("nba-bkn", "Brooklyn Nets", "布魯克林籃網", "East", "nba-barclays"),
    ("nba-nyk", "New York Knicks", "紐約尼克", "East", "nba-msg"),
    ("nba-phi", "Philadelphia 76ers", "費城七六人", "East", "nba-wells"),
    ("nba-tor", "Toronto Raptors", "多倫多暴龍", "East", "nba-scotiabank"),
    ("nba-chi", "Chicago Bulls", "芝加哥公牛", "East", "nba-united"),
    ("nba-cle", "Cleveland Cavaliers", "克里夫蘭騎士", "East", "nba-rocket"),
    ("nba-det", "Detroit Pistons", "底特律活塞", "East", "nba-lca"),
    ("nba-ind", "Indiana Pacers", "印第安納溜馬", "East", "nba-gainbridge"),
    ("nba-mil", "Milwaukee Bucks", "密爾瓦基公鹿", "East", "nba-fiserv"),
    ("nba-atl", "Atlanta Hawks", "亞特蘭大老鷹", "East", "nba-statefarm"),
    ("nba-cha", "Charlotte Hornets", "夏洛特黃蜂", "East", "nba-spectrum"),
    ("nba-mia", "Miami Heat", "邁阿密熱火", "East", "nba-kaseya"),
    ("nba-orl", "Orlando Magic", "奧蘭多魔術", "East", "nba-kia"),
    ("nba-was", "Washington Wizards", "華盛頓巫師", "East", "nba-capitalone"),
    ("nba-den", "Denver Nuggets", "丹佛金塊", "West", "nba-ball"),
    ("nba-min", "Minnesota Timberwolves", "明尼蘇達灰狼", "West", "nba-target"),
    ("nba-okc", "Oklahoma City Thunder", "奧克拉荷馬城雷霆", "West", "nba-paycom"),
    ("nba-por", "Portland Trail Blazers", "波特蘭拓荒者", "West", "nba-moda"),
    ("nba-uta", "Utah Jazz", "猶他爵士", "West", "nba-delta"),
    ("nba-gsw", "Golden State Warriors", "金州勇士", "West", "nba-chase"),
    ("nba-lac", "Los Angeles Clippers", "洛杉磯快艇", "West", "nba-intuit"),
    ("nba-lal", "Los Angeles Lakers", "洛杉磯湖人", "West", "nba-crypto"),
    ("nba-phx", "Phoenix Suns", "鳳凰城太陽", "West", "nba-footprint"),
    ("nba-sac", "Sacramento Kings", "沙加緬度國王", "West", "nba-golden1"),
    ("nba-dal", "Dallas Mavericks", "達拉斯獨行俠", "West", "nba-aac"),
    ("nba-hou", "Houston Rockets", "休士頓火箭", "West", "nba-toyota-hou"),
    ("nba-mem", "Memphis Grizzlies", "曼菲斯灰熊", "West", "nba-fedex"),
    ("nba-nop", "New Orleans Pelicans", "紐奧良鵜鶘", "West", "nba-smoothie"),
    ("nba-sas", "San Antonio Spurs", "聖安東尼奧馬刺", "West", "nba-frost"),
]
for tid, name, name_zh, conf, sid in nba_rows:
    team(tid, "NBA", name, name_zh, sid, conf)

# TPBL 2026–27
arena(
    "tpbl-taichung",
    "TPBL",
    "Taichung Intercontinental Mini Egg",
    "Taichung Intercontinental Mini Egg",
    "臺中洲際迷你蛋",
    "Taichung",
    "臺中",
    "TW",
    2017,
    3000,
    intro_en="The Taichung Intercontinental Mini Egg (multipurpose hall on the third floor of the Intercontinental Baseball Creative Park) opened in July 2017 with about 3,000 seats. In the 2026–27 TPBL season the Formosa Dreamers play their home games here.",
    intro_zh="臺中洲際迷你蛋位於洲際棒球文創園區三樓多功能館，2017年7月啟用，約3,000席。2026–27季TPBL福爾摩沙夢想家主場在此舉行。",
)
arena(
    "tpbl-hsinchu",
    "TPBL",
    "Hsinchu County Stadium",
    "Hsinchu County Stadium",
    "新竹縣體育館",
    "Hsinchu County",
    "新竹縣",
    "TW",
    1993,
    10000,
    intro_en="Hsinchu County Stadium is the home arena of the Hsinchu Toplus Lioneers in the Taiwan Professional Basketball League.",
    intro_zh=f"新竹縣體育館是 TPBL {LIONEERS_ZH} 的主場。",
)
arena(
    "tpbl-kaohsiung",
    "TPBL",
    "Kaohsiung Arena",
    "Kaohsiung Arena",
    "高雄巨蛋",
    "Kaohsiung",
    "高雄",
    "TW",
    2008,
    15000,
    intro_en="Kaohsiung Arena is an indoor sports complex and the Kaohsiung Aquas’ TPBL home in the 2026–27 season.",
    intro_zh="高雄巨蛋是室內體育館，2026–27 季為 TPBL 高雄全家海神主場。",
)
arena(
    "tpbl-xinzhuang",
    "TPBL",
    "Xinzhuang Gymnasium",
    "Xinzhuang Gymnasium",
    "新莊體育館",
    "New Taipei",
    "新北",
    "TW",
    1998,
    4500,
    intro_en="Xinzhuang Gymnasium is a compact indoor arena in New Taipei shared by TPBL clubs New Taipei Kings and New Taipei CTBC DEA in 2026–27.",
    intro_zh="新莊體育館是位於新北市的室內球館，2026–27 季由 TPBL 新北國王與新北中信特攻共用。",
)
arena(
    "tpbl-heping-tpbl",
    "TPBL",
    "Taipei Heping Basketball Gymnasium",
    "Taipei Heping Basketball Gymnasium",
    "臺北和平籃球館",
    "Taipei",
    "臺北",
    "TW",
    2017,
    5000,
    intro_en="Taipei Heping Basketball Gymnasium opened in 2017 and is the Taipei Taishin Mars’ TPBL home.",
    intro_zh="臺北和平籃球館 2017 年啟用，是 TPBL 臺北台新戰神的主場。",
)
arena(
    "tpbl-taoyuan",
    "TPBL",
    "Taoyuan Arena",
    "Taoyuan Arena",
    "桃園體育館",
    "Taoyuan",
    "桃園",
    "TW",
    1993,
    15000,
    intro_en="Taoyuan Arena is the Taoyuan Taiwan Beer Leopards’ listed TPBL home for the 2026–27 season.",
    intro_zh="桃園體育館列為 TPBL 桃園台啤永豐雲豹 2026–27 季主場。",
)
team("tpbl-dreamers", "TPBL", "Formosa Dreamers", "福爾摩沙夢想家", "tpbl-taichung")
team("tpbl-lioneers", "TPBL", "Hsinchu Toplus Lioneers", LIONEERS_ZH, "tpbl-hsinchu")
team("tpbl-aquas", "TPBL", "Kaohsiung Aquas", "高雄全家海神", "tpbl-kaohsiung")
team("tpbl-dea", "TPBL", "New Taipei CTBC DEA", "新北中信特攻", "tpbl-xinzhuang")
team("tpbl-kings", "TPBL", "New Taipei Kings", "新北國王", "tpbl-xinzhuang")
team("tpbl-mars", "TPBL", "Taipei Taishin Mars", "臺北台新戰神", "tpbl-heping-tpbl")
team("tpbl-leopards", "TPBL", "Taoyuan Taiwan Beer Leopards", "桃園台啤永豐雲豹", "tpbl-taoyuan")

# P. LEAGUE+
arena(
    "plg-heping",
    "PLG",
    "Taipei Heping Basketball Gymnasium",
    "Taipei Heping Basketball Gymnasium",
    "臺北和平籃球館",
    "Taipei",
    "臺北",
    "TW",
    2017,
    5000,
    intro_en="Taipei Heping Basketball Gymnasium is the home of the Taipei Fubon Braves in P. LEAGUE+.",
    intro_zh="臺北和平籃球館是 P. LEAGUE+ 臺北富邦勇士的主場。",
)
arena(
    "plg-taoyuan",
    "PLG",
    "Taoyuan Arena",
    "Taoyuan Arena",
    "桃園體育館",
    "Taoyuan",
    "桃園",
    "TW",
    1993,
    15000,
    intro_en="Taoyuan Arena is the Taoyuan Pauian Pilots’ P. LEAGUE+ home; the club has also used venues such as Banqiao for selected games.",
    intro_zh="桃園體育館是 P. LEAGUE+ 桃園璞園領航猿主場；球隊部分賽事也曾使用板橋等場館。",
)
arena(
    "plg-hsinchu",
    "PLG",
    "Hsinchu Municipal Gymnasium",
    "Hsinchu Municipal Gymnasium",
    "新竹市立體育館",
    "Hsinchu",
    "新竹",
    "TW",
    1989,
    3000,
    intro_en="Hsinchu Municipal Gymnasium is listed as a Yankey Ark (PLG) home venue, with Miaoli Dome also used for selected games.",
    intro_zh="新竹市立體育館是 PLG 洋基工程方舟主場之一，部分賽事也在苗栗巨蛋舉行。",
)
arena(
    "plg-ncku",
    "PLG",
    "National Cheng Kung University Chung Cheng Gym",
    "NCKU Chung Cheng Gym",
    "成大中正堂",
    "Tainan",
    "臺南",
    "TW",
    1973,
    3000,
    intro_en="NCKU Chung Cheng Gym is the TSG GhostHawks’ PLG home base, with Fengshan Gymnasium in Kaohsiung also used.",
    intro_zh="成大中正堂是 PLG 台鋼獵鷹主場據點，部分賽事也使用高雄鳳山體育館。",
)
team("plg-braves", "PLG", "Taipei Fubon Braves", "臺北富邦勇士", "plg-heping")
team("plg-pilots", "PLG", "Taoyuan Pauian Pilots", "桃園璞園領航猿", "plg-taoyuan")
team("plg-ark", "PLG", "Yankey Ark", "洋基工程方舟", "plg-hsinchu")
team("plg-ghosthawks", "PLG", "TSG GhostHawks", "台鋼獵鷹", "plg-ncku")

# Load supplemental leagues from JSON snippet file if present
SUPP = Path(__file__).with_name("basketball-catalog-supplement.json")
if SUPP.exists():
    blob = json.loads(SUPP.read_text())
    for t in blob.get("teams", []):
        rec = {
            "id": t["id"],
            "league": t["league"],
            "name": t["name"],
            "nameZh": t["nameZh"],
        }
        if t.get("stadiumId"):
            rec["stadiumId"] = t["stadiumId"]
        if t.get("conference"):
            rec["conference"] = t["conference"]
        if t.get("country"):
            rec["country"] = t["country"]
        if t.get("secondaryIds"):
            rec["secondaryIds"] = t["secondaryIds"]
        teams.append(rec)
        if t.get("stadiumId"):
            arena_teams.setdefault(t["stadiumId"], []).append(t["id"])
    for a in blob.get("arenas", []):
        aid = a.get("aid") or a["id"]
        arena(
            aid,
            a["league"],
            a["wiki"],
            a["name"],
            a["nameZh"],
            a["city"],
            a["cityZh"],
            a["country"],
            a.get("opened"),
            a["capacity"],
            a.get("roof", "indoor"),
            a.get("intro_en", a.get("introEn", "")),
            a.get("intro_zh", a.get("introZh", "")),
            a.get("secondary", False),
            a.get("shared", a.get("sharedVenue", False)),
            a.get("note_en", a.get("noteEn", "")),
            a.get("note_zh", a.get("noteZh", "")),
        )
        if a.get("teamIds"):
            arena_teams[aid] = list(a["teamIds"])

# attach teamIds
stadium_list = []
for aid, rec in arena_defs.items():
    rec = dict(rec)
    rec["teamIds"] = arena_teams.get(aid, [])
    stadium_list.append(rec)

payload = {"teams": teams, "stadiums": stadium_list}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2))
from collections import Counter

print("wrote", OUT, "teams", len(teams), "stadiums", len(stadium_list))
print(Counter(t["league"] for t in teams))