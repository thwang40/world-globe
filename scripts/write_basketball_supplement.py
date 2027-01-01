#!/usr/bin/env python3
"""Write scripts/basketball-catalog-supplement.json for gen_basketball_catalog.py."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "basketball-catalog-supplement.json"
teams = []
arenas = []
seen = set()


def team(tid, league, name, name_zh, stadium_id=None, conference=None, country=None):
    rec = {"id": tid, "league": league, "name": name, "nameZh": name_zh}
    if stadium_id:
        rec["stadiumId"] = stadium_id
    if conference:
        rec["conference"] = conference
    if country:
        rec["country"] = country
    teams.append(rec)


def arena(aid, league, wiki, name, name_zh, city, city_zh, country, capacity, intro_en, intro_zh, opened=None, shared=False, note_en="", note_zh="", team_ids=None):
    if aid in seen:
        return
    seen.add(aid)
    rec = {
        "aid": aid,
        "league": league,
        "wiki": wiki,
        "name": name,
        "nameZh": name_zh,
        "city": city,
        "cityZh": city_zh,
        "country": country,
        "opened": opened,
        "capacity": capacity,
        "intro_en": intro_en,
        "intro_zh": intro_zh,
        "shared": shared,
        "note_en": note_en,
        "note_zh": note_zh,
    }
    if team_ids:
        rec["teamIds"] = team_ids
    arenas.append(rec)


b1 = [
    ("B.East", "b1-akita", "Akita Northern Happinets", "秋田北部快船", "b1-akita-gym", "CNA Arena Akita", "CNA Arena Akita", "Akita", "秋田", "JP", 5000),
    ("B.East", "b1-altiri", "Altiri Chiba", "千葉阿爾提瑞", "b1-chiba-port", "Chiba Port Arena", "Chiba Port Arena", "Chiba", "千葉", "JP", 7512),
    ("B.East", "b1-alvark", "Alvark Tokyo", "東京阿爾法克", "b1-toyota-tokyo", "Toyota Arena Tokyo", "Toyota Arena Tokyo", "Tokyo", "東京", "JP", 10000),
    ("B.East", "b1-jets", "Chiba Jets", "千葉噴射機", "b1-lala", "LaLa arena TOKYO-BAY", "LaLa arena TOKYO-BAY", "Funabashi", "船橋", "JP", 11000),
    ("B.East", "b1-gunma", "Gunma Crane Thunders", "群馬起重機雷電", "b1-ota", "Ota City General Gymnasium", "太田市立體育館", "Ota", "太田", "JP", 5000),
    ("B.East", "b1-robots", "Ibaraki Robots", "茨城機器人", "b1-mito", "Adastria Mito Arena", "Adastria Mito Arena", "Mito", "水戶", "JP", 5000),
    ("B.East", "b1-brave", "Kawasaki Brave Thunders", "川崎勇者雷霆", "b1-todoroki", "Kawasaki Todoroki Arena", "川崎市立等々力體育館", "Kawasaki", "川崎", "JP", 6500),
    ("B.East", "b1-levanga", "Levanga Hokkaido", "北海道雷班加", "b1-kitayell", "Hokkai Kitayell", "北小樽檢瓶斗體育館", "Sapporo", "札幌", "JP", 8000),
    ("B.East", "b1-89ers", "Sendai 89ers", "仙台89人", "b1-xebio", "Xebio Arena Sendai", "Xebio Arena Sendai", "Sendai", "仙台", "JP", 5038),
    ("B.East", "b1-sunrockers", "Sun Rockers Shibuya", "澀谷太陽搖滾者", "b1-toyota-tokyo", "Toyota Arena Tokyo", "Toyota Arena Tokyo", "Tokyo", "東京", "JP", 10000),
    ("B.East", "b1-grouses", "Toyama Grouses", "富山群馬", "b1-toyama", "Toyama City Gymnasium", "富山市體育館", "Toyama", "富山", "JP", 5006),
    ("B.East", "b1-brex", "Utsunomiya Brex", "宇都宮布雷克斯", "b1-brex", "Brex Arena Utsunomiya", "Brex Arena Utsunomiya", "Utsunomiya", "宇都宮", "JP", 2900),
    ("B.East", "b1-corsairs", "Yokohama B-Corsairs", "橫濱B海盜", "b1-yokohama", "Yokohama International Swimming Pool", "橫濱國際游泳池", "Yokohama", "橫濱", "JP", 5000),
    ("B.West", "b1-dragonflies", "Hiroshima Dragonflies", "廣島蜻蜓", "b1-hiroshima", "Hiroshima Sun Plaza", "廣島 Sun Plaza", "Hiroshima", "廣島", "JP", 6052),
    ("B.West", "b1-storks", "Kobe Storks", "神戶鸛", "b1-kobe", "Kobe World Memorial Hall", "神戶世界紀念大廳", "Kobe", "神戶", "JP", 10168),
    ("B.West", "b1-hannaryz", "Kyoto Hannaryz", "京都漢陽", "b1-kyoto", "Kyoto City Gymnasium", "京都市體育館", "Kyoto", "京都", "JP", 4000),
    ("B.West", "b1-velca", "Nagasaki Velca", "長崎維爾卡", "b1-velca", "Huis Ten Bosch Ocean Dome Arena", "豪斯登堡海洋巨蛋", "Nagasaki", "長崎", "JP", 6000),
    ("B.West", "b1-dolphins", "Nagoya Diamond Dolphins", "名古屋鑽石海豚", "b1-nagoya", "Aichi Prefectural Gymnasium", "愛知縣體育館", "Nagoya", "名古屋", "JP", 17000),
    ("B.West", "b1-evessa", "Osaka Evessa", "大阪Evessa", "b1-osaka", "Ookini Arena Maishima", "Ookini Arena Maishima", "Osaka", "大阪", "JP", 7056),
    ("B.West", "b1-kings", "Ryukyu Golden Kings", "琉球黃金國王", "b1-okinawa", "Okinawa Arena", "沖繩體育館", "Okinawa", "沖繩", "JP", 10000),
    ("B.West", "b1-ballooners", "Saga Ballooners", "佐賀氣球人", "b1-saga", "Saga Arena", "Saga Arena", "Saga", "佐賀", "JP", 8400),
    ("B.West", "b1-neo", "San-en NeoPhoenix", "三遠新星", "b1-sanen", "Toyohashi City General Gymnasium", "豐橋市體育館", "Toyohashi", "豐橋", "JP", 3500),
    ("B.West", "b1-seahorses", "SeaHorses Mikawa", "三河海馬", "b1-mikawa", "Wing Arena Kariya", "Wing Arena Kariya", "Kariya", "刈谷", "JP", 2376),
    ("B.West", "b1-lakes", "Shiga Lakes", "滋賀湖", "b1-shiga", "Shiga Daihatsu Arena", "滋賀大和艇場館", "Otsu", "大津", "JP", 5000),
    ("B.West", "b1-magic", "Shimane Susanoo Magic", "島根須佐之男", "b1-shimane", "Matsue City General Gymnasium", "松江市體育館", "Matsue", "松江", "JP", 4550),
    ("B.West", "b1-bravew", "Shinshu Brave Warriors", "信州勇士", "b1-shinshu", "White Ring", "White Ring", "Chikuma", "千曲", "JP", 7000),
]
for conf, tid, name, nz, aid, wiki, anz, city, czh, country, cap in b1:
    team(tid, "B.PREMIER", name, nz, aid, conf)
    arena(
        aid,
        "B.PREMIER",
        wiki,
        wiki,
        anz,
        city,
        czh,
        country,
        cap,
        f"{wiki} hosts {name} in the B.League Premier (2026–27 season).",
        f"{anz}是 B 普雷米亞聯賽（2026–27 季）{name}的主場。",
        note_en="Shared arena." if aid == "b1-toyota-tokyo" else "",
        note_zh="共用球館。" if aid == "b1-toyota-tokyo" else "",
    )

kbl = [
    ("kbl-anyang", "Anyang Jung Kwan Jang Red Boosters", "安養正官庄", "kbl-anyang", "Anyang Gymnasium", "安養體育館", "Anyang", "安養", "KR", 6690),
    ("kbl-kcc", "Busan KCC Egis", "釜山KCC", "kbl-sajik", "Busan Sajik Gymnasium", "釜山社稷體育館", "Busan", "釜山", "KR", 14099),
    ("kbl-lg", "Changwon LG Sakers", "昌原LG", "kbl-changwon", "Changwon Gymnasium", "昌原體育館", "Changwon", "昌原", "KR", 6000),
    ("kbl-kogas", "Daegu KOGAS Pegasus", "大邱KOGAS", "kbl-daegu", "Daegu Gymnasium", "大邱體育館", "Daegu", "大邱", "KR", 3867),
    ("kbl-sono", "Goyang Sono Skygunners", "高陽索諾", "kbl-goyang", "Goyang Gymnasium", "高陽體育館", "Goyang", "高陽", "KR", 6216),
    ("kbl-thunders", "Seoul Samsung Thunders", "首爾三星雷霆", "kbl-jamsil", "Jamsil Students' Gymnasium", "蠶室學生體育館", "Seoul", "首爾", "KR", 5400),
    ("kbl-knights", "Seoul SK Knights", "首爾SK騎士", "kbl-jamsil", "Jamsil Students' Gymnasium", "蠶室學生體育館", "Seoul", "首爾", "KR", 5400),
    ("kbl-kt", "Suwon KT Sonicboom", "水原KT", "kbl-suwon", "Suwon KT Sonicboom Arena", "水原KT競技場", "Suwon", "水原", "KR", 3660),
    ("kbl-mobis", "Ulsan Hyundai Mobis Phoebus", "蔚山摩比斯", "kbl-ulsan", "Dongchun Gymnasium", "東春體育館", "Ulsan", "蔚山", "KR", 5831),
    ("kbl-db", "Wonju DB Promy", "原州DB", "kbl-wonju", "Wonju Gymnasium", "原州體育館", "Wonju", "原州", "KR", 4600),
]
for tid, name, nz, aid, wiki, anz, city, czh, country, cap in kbl:
    team(tid, "KBL", name, nz, aid)
    arena(
        aid,
        "KBL",
        wiki,
        wiki,
        anz,
        city,
        czh,
        country,
        cap,
        f"{wiki} is a Korean Basketball League arena in {city}.",
        f"{anz}是韓國職業籃球（KBL）{czh}主場。",
        note_en="Shared 2026–27 home of Seoul SK Knights and Seoul Samsung Thunders." if aid == "kbl-jamsil" else "",
        note_zh="首爾 SK 騎士與首爾三星雷霆 2026–27 季共用。" if aid == "kbl-jamsil" else "",
    )

cba_rows = [
    ("cba-duck", "Beijing Ducks", "北京首鋼", "cba-wukesong", "Wukesong Arena", "五棵松體育館", "Beijing", "北京", "CN", 14000),
    ("cba-royal", "Beijing Royal Fighters", "北京紫禁勇士", "cba-national", "Beijing Olympic Sports Center Gymnasium", "國家體育館", "Beijing", "北京", "CN", 18000),
    ("cba-jilin", "Jilin Northeast Tigers", "吉林東北虎", "cba-changchun", "Changchun Gymnasium", "長春體育館", "Changchun", "長春", "CN", 8000),
    ("cba-liaoning", "Liaoning Flying Leopards", "遼寧飛豹", "cba-liaoning", "Liaoning Gymnasium", "遼寧體育館", "Shenyang", "瀋陽", "CN", 12000),
    ("cba-qingdao", "Qingdao Eagles", "青島雄鷹", "cba-guoxin", "Guoxin Gymnasium", "國信體育館", "Qingdao", "青島", "CN", 10000),
    ("cba-shandong", "Shandong Hi-Speed Kirin", "山東麒麟", "cba-shandong", "Shandong Arena", "山東體育館", "Jinan", "濟南", "CN", 12000),
    ("cba-shanxi", "Shanxi Loongs", "山西猛龍", "cba-shanxi", "Shanxi Sports Centre Gymnasium", "山西體育中心", "Taiyuan", "太原", "CN", 10000),
    ("cba-sichuan", "Sichuan Blue Whales", "四川鯨魚", "cba-jinqiang", "Jinqiang International Event Center", "金強國際賽事中心", "Chengdu", "成都", "CN", 18000),
    ("cba-tianjin", "Tianjin Pioneers", "天津先行者", "cba-tianjin", "Tianjin Arena", "天津體育館", "Tianjin", "天津", "CN", 10000),
    ("cba-xinjiang", "Xinjiang Flying Tigers", "新疆飛虎", "cba-urumqi", "Urumqi Olympic Sports Center", "烏魯木齊奧體", "Ürümqi", "烏魯木齊", "CN", 12000),
    ("cba-fujian", "Fujian Sturgeons", "福建鱘", "cba-zuchang", "Zuchang Gymnasium", "祖昌體育館", "Jinjiang", "晉江", "CN", 6000),
    ("cba-guangdong", "Guangdong Southern Tigers", "廣東宏遠", "cba-dongguan", "Bank of Dongguan Basketball Center", "東莞籃球中心", "Dongguan", "東莞", "CN", 16000),
    ("cba-guangzhou", "Guangzhou Loong Lions", "廣州龍獅", "cba-tianhe", "Tianhe Gymnasium", "天河體育館", "Guangzhou", "廣州", "CN", 8000),
    ("cba-jiangsu", "Jiangsu Dragons", "江蘇龍", "cba-suzhou", "Suzhou Sports Center Gymnasium", "蘇州體育中心", "Suzhou", "蘇州", "CN", 8000),
    ("cba-nanjing", "Nanjing Monkey Kings", "南京同曦", "cba-nanjing", "Nanjing Youth Olympic Sports Park Arena", "南京青奧體育公園", "Nanjing", "南京", "CN", 10000),
    ("cba-ningbo", "Ningbo Rockets", "寧波火箭", "cba-ningbo", "Youngor Arena", "雅戈爾體育館", "Ningbo", "寧波", "CN", 8000),
    ("cba-shanghai", "Shanghai Sharks", "上海大鯊魚", "cba-shanghai", "Shanghai Indoor Stadium", "上海體育館", "Shanghai", "上海", "CN", 13000),
    ("cba-shenzhen", "Shenzhen Leopards", "深圳烈豹", "cba-shenzhen", "Shenzhen Gymnasium", "深圳體育館", "Shenzhen", "深圳", "CN", 8000),
    ("cba-golden", "Zhejiang Golden Bulls", "浙江金牛", "cba-binjiang", "Binjiang Gymnasium", "濱江體育館", "Hangzhou", "杭州", "CN", 6000),
    ("cba-lions", "Zhejiang Guangsha Lions", "浙江廣廈", "cba-hangzhou", "Hangzhou Gymnasium", "杭州體育館", "Hangzhou", "杭州", "CN", 8000),
]
for tid, name, nz, aid, wiki, anz, city, czh, country, cap in cba_rows:
    team(tid, "CBA", name, nz, aid)
    arena(aid, "CBA", wiki, wiki, anz, city, czh, country, cap, f"{wiki} hosts CBA games in {city}.", f"{anz}是中國男子籃球職業聯賽（CBA）{czh}主場。")

el = [
    ("el-anadolu", "Anadolu Efes", "安納多盧艾菲斯", "el-bdc", "Basketball Development Center", "籃球發展中心", "Istanbul", "伊斯坦堡", "TR", 10000),
    ("el-besiktas", "Beşiktaş Fuzul", "貝西克塔斯", "el-bdc", "Basketball Development Center", "籃球發展中心", "Istanbul", "伊斯坦堡", "TR", 10000),
    ("el-milan", "Olimpia Milano", "米蘭奧林匹亞", "el-unipol", "Unipol Forum", "Unipol Forum", "Milan", "米蘭", "IT", 12700),
    ("el-barca", "FC Barcelona", "巴塞隆納", "el-palau", "Palau Blaugrana", "帕勞聖喬治宮", "Barcelona", "巴塞隆納", "ES", 7585),
    ("el-bayern", "FC Bayern Munich", "拜仁慕尼黑", "el-sap", "SAP Garden", "SAP Garden", "Munich", "慕尼黑", "DE", 11500),
    ("el-zvezda", "Crvena zvezda", "紅星", "el-belgrade", "Belgrade Arena", "貝爾格勒球館", "Belgrade", "貝爾格勒", "RS", 18386),
    ("el-dubai", "Dubai Basketball", "杜拜籃球", "el-coca", "Coca-Cola Arena", "可口可樂體育館", "Dubai", "杜拜", "AE", 17000),
    ("el-fener", "Fenerbahçe", "費內巴切", "el-ulker", "Ülker Sports and Event Hall", "烏爾克體育館", "Istanbul", "伊斯坦堡", "TR", 13000),
    ("el-hapoel", "Hapoel Tel Aviv", "特拉維夫哈波爾", "el-menora", "Menora Mivtachim Arena", "梅諾拉體育館", "Tel Aviv", "特拉維夫", "IL", 10383),
    ("el-baskonia", "Baskonia", "巴斯克尼亞", "el-buesa", "Buesa Arena", "Buesa Arena", "Vitoria-Gasteiz", "維多利亞", "ES", 15431),
    ("el-asvel", "LDLC ASVEL", "ASVEL", "el-ldlc", "LDLC Arena", "LDLC Arena", "Décines-Charpieu", "里昂", "FR", 12523),
    ("el-maccabi", "Maccabi Tel Aviv", "特拉維夫馬卡比", "el-menora", "Menora Mivtachim Arena", "梅諾拉體育館", "Tel Aviv", "特拉維夫", "IL", 10383),
    ("el-olympiacos", "Olympiacos", "奧林匹亞科斯", "el-sef", "Peace and Friendship Stadium", "和平與友誼體育館", "Piraeus", "比雷埃夫斯", "GR", 12300),
    ("el-panathinaikos", "Panathinaikos", "帕納辛奈克斯", "el-oaka", "Telekom Center Athens", "雅典奧體", "Athens", "雅典", "GR", 19250),
    ("el-paris", "Paris Basketball", "巴黎籃球", "el-adidas", "Adidas Arena", "Adidas Arena", "Paris", "巴黎", "FR", 8000),
    ("el-partizan", "Partizan", "游擊隊", "el-belgrade", "Belgrade Arena", "貝爾格勒球館", "Belgrade", "貝爾格勒", "RS", 18386),
    ("el-real", "Real Madrid", "皇家馬德里", "el-movistar", "WiZink Center", "WiZink Center", "Madrid", "馬德里", "ES", 15000),
    ("el-valencia", "Valencia Basket", "瓦倫西亞", "el-roig", "Roig Arena", "Roig Arena", "Valencia", "瓦倫西亞", "ES", 15600),
    ("el-virtus", "Virtus Bologna", "維圖斯博洛尼亞", "el-unipol-hall", "Unipol Hall", "Unipol Hall", "Bologna", "博洛尼亞", "IT", 11000),
    ("el-zalgiris", "Žalgiris", "Žalgiris", "el-zalgiris-arena", "Žalgirio Arena", "Žalgirio Arena", "Kaunas", "考納斯", "LT", 15415),
]
for tid, name, nz, aid, wiki, anz, city, czh, country, cap in el:
    team(tid, "EuroLeague", name, nz, aid, country=country)
    ne = nz2 = ""
    if aid == "el-bdc":
        ne = "Shared Istanbul home of Anadolu Efes and Beşiktaş (2026–27)."
        nz2 = "2026–27 季安納多盧與貝西克塔斯共用。"
    if aid == "el-belgrade":
        ne = "Shared by Crvena zvezda and Partizan."
        nz2 = "紅星與游擊隊共用。"
    if aid == "el-menora":
        ne = "Tel Aviv EuroLeague clubs may use alternate venues for some games."
        nz2 = "特拉維夫球隊部分賽事可能使用替代場館。"
    arena(aid, "EuroLeague", wiki, wiki, anz, city, czh, country, cap, f"{wiki} is listed as a EuroLeague home venue in {city}.", f"{anz}列為 EuroLeague {czh}主場。", note_en=ne, note_zh=nz2)

nbl_rows = [
    ("nbl-36ers", "Adelaide 36ers", "阿德雷德36人", "nbl-adelaide", "Adelaide Entertainment Centre", "阿德雷德娛樂中心", "Adelaide", "阿德雷德", "AU", 10000),
    ("nbl-bullets", "Brisbane Bullets", "布里斯本子彈", "nbl-brisbane", "Brisbane Entertainment Centre", "布里斯本娛樂中心", "Brisbane", "布里斯本", "AU", 10500),
    ("nbl-taipans", "Cairns Taipans", "凱恩斯蟒蛇", "nbl-cairns", "Cairns Convention Centre", "凱恩斯會展中心", "Cairns", "凱恩斯", "AU", 5300),
    ("nbl-hawks", "Illawarra Hawks", "伊拉瓦拉鷹", "nbl-wollongong", "Wollongong Entertainment Centre", "臥龍崗娛樂中心", "Wollongong", "臥龍崗", "AU", 6000),
    ("nbl-united", "Melbourne United", "墨爾本聯", "nbl-john", "John Cain Arena", "約翰凱恩體育館", "Melbourne", "墨爾本", "AU", 10300),
    ("nbl-breakers", "New Zealand Breakers", "紐西蘭破壞者", "nbl-auckland", "Auckland City Arena", "奧克蘭體育館", "Auckland", "奧克蘭", "NZ", 9740),
    ("nbl-wildcats", "Perth Wildcats", "伯斯野貓", "nbl-perth", "RAC Arena", "RAC Arena", "Perth", "伯斯", "AU", 15500),
    ("nbl-phoenix", "South East Melbourne Phoenix", "東南墨爾本鳳凰", "nbl-john", "John Cain Arena", "約翰凱恩體育館", "Melbourne", "墨爾本", "AU", 10300),
    ("nbl-kings", "Sydney Kings", "雪梨國王", "nbl-sydney", "Sydney SuperDome", "雪梨超級巨蛋", "Sydney", "雪梨", "AU", 18000),
    ("nbl-jackjumpers", "Tasmania JackJumpers", "塔斯馬尼亞跳跳虎", "nbl-hobart", "Derwent Entertainment Centre", "德文特娛樂中心", "Hobart", "荷巴特", "AU", 4340),
]
for tid, name, nz, aid, wiki, anz, city, czh, country, cap in nbl_rows:
    team(tid, "NBL", name, nz, aid)
    arena(aid, "NBL", wiki, wiki, anz, city, czh, country, cap, f"{wiki} hosts NBL games.", f"{anz}是 NBL 主場。")

pba_assign = {
    "pba-araneta": ["pba-ginebra", "pba-smb", "pba-rain", "pba-magnolia"],
    "pba-moa": ["pba-tnt", "pba-meralco", "pba-phoenix"],
    "pba-philsports": ["pba-nlex", "pba-blackwater", "pba-converge"],
    "pba-ynares": ["pba-terrafirma"],
}
pba_teams = [
    ("pba-ginebra", "Barangay Ginebra San Miguel", "巴朗蓋生力啤酒"),
    ("pba-blackwater", "Blackwater Bossing", "黑水老板"),
    ("pba-converge", "Converge FiberXers", "匯聚電信"),
    ("pba-magnolia", "Magnolia Chicken Timplados Hotshots", "北極鳥暖流"),
    ("pba-meralco", "Meralco Bolts", "馬尼拉電力"),
    ("pba-nlex", "NLEX Road Warriors", "NLEX公路勇士"),
    ("pba-phoenix", "Phoenix Super LPG Fuel Masters", "鳳凰燃料大師"),
    ("pba-rain", "Rain or Shine Elasto Painters", "雨人陽光"),
    ("pba-smb", "San Miguel Beermen", "生力啤酒人"),
    ("pba-terrafirma", "Terrafirma Dyip", "大地吉普"),
    ("pba-tnt", "TNT Tropang 5G", "TNT熱電"),
]
for tid, name, nz in pba_teams:
    team(tid, "PBA", name, nz)

arena(
    "pba-araneta",
    "PBA",
    "Smart Araneta Coliseum",
    "Smart Araneta Coliseum",
    "亞利亞達體育館",
    "Quezon City",
    "奎松市",
    "PH",
    25000,
    "Smart Araneta Coliseum in Quezon City is one of the main shared venues for PBA games. PBA franchises do not maintain dedicated home arenas.",
    "奎松市的亞利亞達體育館是 PBA 主要共用場館之一。PBA 球隊沒有固定專屬主場。",
    opened=1960,
    shared=True,
    note_en="PBA teams play across Metro Manila shared venues.",
    note_zh="PBA 球隊在馬尼拉都會區共用各館比賽。",
    team_ids=pba_assign["pba-araneta"],
)
arena(
    "pba-moa",
    "PBA",
    "Mall of Asia Arena",
    "Mall of Asia Arena",
    "MOA競技館",
    "Pasay",
    "帕賽",
    "PH",
    20000,
    "Mall of Asia Arena on Manila Bay hosts many PBA games alongside other events.",
    "馬尼拉灣的 MOA 競技館經常舉辦 PBA 賽事。",
    opened=2012,
    shared=True,
    team_ids=pba_assign["pba-moa"],
)
arena(
    "pba-philsports",
    "PBA",
    "PhilSports Arena",
    "PhilSports Arena",
    "菲體體育館",
    "Pasig",
    "帕西格",
    "PH",
    25000,
    "PhilSports Arena (formerly ULTRA) remains a major indoor venue for Philippine basketball.",
    "菲體體育館（前 ULTRA）仍是菲律賓室內籃球重要場地。",
    opened=1980,
    shared=True,
    team_ids=pba_assign["pba-philsports"],
)
arena(
    "pba-ynares",
    "PBA",
    "Ynares Center",
    "Ynares Center",
    "Ynares中心",
    "Antipolo",
    "安蒂波洛",
    "PH",
    16000,
    "Ynares Center in Antipolo is a PBA venue east of Metro Manila.",
    "安蒂波洛的 Ynares 中心是馬尼拉東側的 PBA 場館。",
    opened=2001,
    shared=True,
    team_ids=pba_assign["pba-ynares"],
)

OUT.write_text(json.dumps({"teams": teams, "arenas": arenas}, ensure_ascii=False, indent=2))
print("wrote", OUT, len(teams), len(arenas))