#!/usr/bin/env python3
import json
from pathlib import Path

from esports_seed import STADIUMS


def generic_ti(sid, year, venue_en, venue_zh, city_en, champ_en, champ_zh, url):
    return {
        "stadiumId": sid,
        "sources": [url, "https://en.wikipedia.org/wiki/The_International_(esports)"],
        "claims": [
            {"text": f"The International {year} main event used {venue_en}", "url": url},
            {"text": f"{champ_en} won The International {year}", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
            {"text": "Valve produces The International as Dota 2's annual championship", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
            {"text": f"The event was held in {city_en}", "url": url},
        ],
        "sections": {
            "history": {
                "en": f"The International {year} brought top Dota 2 teams to {venue_en} in {city_en}. Valve ran the TI {year} main-event bracket on a double-elimination stage.",
                "zh": f"國際邀請賽{year}年將頂尖《DOTA2》隊伍帶到{venue_zh}。VALVE 以雙敗淘汰主賽制進行。",
            },
            "architecture": {
                "en": f"{venue_en} provided the broadcast floor, analyst desks, and crowd seating for TI {year}.",
                "zh": f"{venue_zh}為該屆賽事提供主舞台轉播區、賽評席與觀眾席。",
            },
            "moments": {
                "en": f"{champ_en} lifted the Aegis of Champions after the {year} grand final.",
                "zh": f"{champ_zh}在{year}年總決賽後舉起不朽盾。",
            },
            "homeTeam": {
                "en": f"The International {year} direct invites combined DPC points with regional qualifier results that summer.",
                "zh": f"國際邀請賽{year}年直邀席次結合當季積分與當年夏季區域外卡賽結果。",
            },
            "visiting": {
                "en": f"Spectators bought The International {year} tickets through Valve’s event site when the lottery opened.",
                "zh": f"國際邀請賽{year}年門票在 VALVE 活動頁抽選或限量販售時售罄。",
            },
        },
    }


STORIES = {
    "esports-std-worlds-nagoya-tbc": {
        "stadiumId": "esports-std-worlds-nagoya-tbc",
        "nameZh": "2027 世界賽瑞士輪賽場待公佈",
        "sources": [
            "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond",
            "https://prtimes.com/main/html/rd/p/000000766.000024470.html",
        ],
        "claims": [
            {"text": "Nagoya will host the Swiss Stage, marking a historic first for the World Championship", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "Worlds will be held in Japan and South Korea in 2027", "url": "https://prtimes.com/main/html/rd/p/000000766.000024470.html"},
            {"text": "Swiss Stage: Nagoya, Japan (venue to be announced later)", "url": "https://prtimes.com/main/html/rd/p/000000766.000024470.html"},
            {"text": "Worlds 2027 is planned for the second half of 2027", "url": "https://prtimes.com/main/html/rd/p/000000766.000024470.html"},
        ],
        "sections": {
            "history": {
                "en": "Riot Games expanded the 2027 League of Legends World Championship into Japan and South Korea. Nagoya was named for the Swiss Stage in November 2026, giving Japanese fans their first on-site Worlds matches.",
                "zh": "在 2027 世界賽瑞士輪賽場待公佈之前，RIOT 已將二〇二七年英雄聯盟世界賽擴大到日本與韓國。二〇二六年十一月公佈名古屋承辦瑞士輪，讓日本觀眾首度在現場看世界賽。",
            },
            "architecture": {
                "en": "Riot Games Japan lists the Nagoya arena as to be announced later. Until a building is confirmed, the map keeps a city-level pin in Nagoya rather than a specific hall.",
                "zh": "2027 世界賽瑞士輪賽場待公佈期間，日本 RIOT GAMES 僅鎖定名古屋城市。在場館確定前，地圖以名古屋市層級標示，而非鎖定單一館址。",
            },
            "moments": {
                "en": "Japan hosted League of Legends as an Asian Games demonstration title in 2023. A full Worlds Swiss Stage in Nagoya would be the country’s first World Championship stage outside online viewing parties.",
                "zh": "日本曾在二〇二三亞運示範賽舉辦《英雄聯盟》。若名古屋舉辦世界賽瑞士輪，將是該國首座面對面世界賽主舞台，而非僅限觀賽聚會。",
            },
            "homeTeam": {
                "en": "Worlds 2027 Swiss Stage matches will decide which teams reach the Knockout Stage in South Korea. Riot has not finalized whether the Play-In path will use Demacia Cup instead of a traditional Play-In stage.",
                "zh": "世界賽瑞士輪將決定哪些隊伍進入韓國淘汰賽。RIOT 尚未最終決定入圍賽是否改以德瑪西亞盃取代傳統 Play-In。",
            },
            "visiting": {
                "en": "Fans should wait for Riot ticket news once Nagoya’s venue and dates are announced. Chubu Centrair International Airport serves Nagoya with rail links into the city center.",
                "zh": "球迷宜等 RIOT 公佈名古屋賽場與日期後再規劃購票。中部國際機場有鐵路連接名古屋市中心。",
            },
        },
    },
}

# Load remainder from inline definitions in main
def _build_rest():
    rest = {}
    rest["esports-std-worlds-playin-tbc"] = {
        "stadiumId": "esports-std-worlds-playin-tbc",
        "nameZh": "2027 世界賽入圍賽待公佈",
        "sources": ["https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"],
        "claims": [
            {"text": "Riot is evaluating whether the Demacia Cup could replace the traditional Worlds Play-In Stage in 2027", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "No decisions have been finalized", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "Riot will share more information as those plans develop", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "Quarterfinals and Semifinals: Suwon Convention Center, Suwon, South Korea", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
        ],
        "sections": {
            "history": {"en": "Worlds Play-In has historically sent minor-region champions into the Swiss Stage. Riot said in November 2026 that positive feedback on the Demacia Cup might change how teams qualify for Worlds 2027.", "zh": "2027 世界賽入圍賽待公佈期間，Play-In 傳統上讓次級賽區冠軍進入瑞士輪。RIOT 於二〇二六年十一月稱德瑪西亞盃迴響良好，可能改變二〇二七年世界賽資格路線。"},
            "architecture": {"en": "Without a confirmed Play-In host, the app shows a placeholder rather than a specific arena capacity or opened year.", "zh": "2027 世界賽入圍賽待公佈期間，應用程式僅顯示占位標記，不包含具體館容量或啟用年分。"},
            "moments": {"en": "Upset victories in Play-In rounds have become fan-favorite storylines before Swiss play begins.", "zh": "Play-In 冷門晉級向來是瑞士輪開打前的熱門劇情。"},
            "homeTeam": {"en": "If Demacia Cup replaces Play-In, domestic league champions could face different schedules to earn Worlds slots.", "zh": "若德瑪西亞盃取代 Play-In，各區聯盟冠軍爭奪世界賽席次的時程可能與以往不同。"},
            "visiting": {"en": "Follow lolesports.com and regional League sites for the final qualification path and ticket window.", "zh": "請留意 lolesports.com 與各區聯盟網站，掌握最終資格賽制與售票時間。"},
        },
    }
    rest["esports-std-suwon-cc"] = {
        "stadiumId": "esports-std-suwon-cc",
        "sources": ["https://lolesports.com/en-US/news/lol-esports-2027-and-beyond", "https://en.wikipedia.org/wiki/Suwon_Convention_Center"],
        "claims": [
            {"text": "Quarterfinals and Semifinals: Suwon Convention Center, Suwon, South Korea", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "Suwon Convention Center opened in 2010", "url": "https://en.wikipedia.org/wiki/Suwon_Convention_Center"},
            {"text": "The building is in Iui-dong, Yeongtong-gu", "url": "https://en.wikipedia.org/wiki/Suwon_Convention_Center"},
            {"text": "Worlds will head to South Korea for the entire Knockout Stage", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
        ],
        "sections": {
            "history": {"en": "Suwon Convention Center opened in 2010 in Yeongtong-gu. Riot picked the hall for Worlds 2027 quarterfinals and semifinals when it announced the Japan–Korea plan.", "zh": "水原會議中心於二〇一〇年在靈通區開幕。RIOT 公佈日韓共同主辦時，指定此地承辦二〇二七年世界賽八強與四強。"},
            "architecture": {"en": "Exhibition halls can be partitioned for multiple stages or a single main arena.", "zh": "展覽廳可分隔成多舞台或單一主舞台，方便電競製作團隊調度。"},
            "moments": {"en": "Suwon sits between Seoul and Incheon in Gyeonggi-do, making it a practical knockout hub after the Swiss Stage leaves Nagoya.", "zh": "水原位於京畿道，介於首爾與仁川之間，瑞士輪在名古屋結束後是承辦淘汰賽的合理中繼點。"},
            "homeTeam": {"en": "LCK fans can reach Suwon on Seoul Metro Line 1 to Suwon Station.", "zh": "LCK 球迷可乘首爾地鐵一號線至水原站，再轉公車前往靈通區會場。"},
            "visiting": {"en": "Ticket details for Worlds 2027 in Suwon will publish on LoL Esports channels once Riot confirms November match dates.", "zh": "RIOT 確認十一月賽程後，水原場次售票資訊將在 LoL Esports 官方渠道公佈。"},
        },
    }
    rest["esports-std-seoul-arena"] = {
        "stadiumId": "esports-std-seoul-arena",
        "sources": [
            "https://english.seoul.go.kr/worlds-top-lol-teams-to-compete-at-seoul-arena-as-city-hosts-2027-lol-world-championship-finals/",
            "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond",
        ],
        "claims": [
            {"text": "Worlds Final: Seoul Arena, Seoul, South Korea", "url": "https://lolesports.com/en-US/news/lol-esports-2027-and-beyond"},
            {"text": "Seoul will host the 2027 final at Seoul Arena in Changdong, Dobong-gu", "url": "https://english.seoul.go.kr/worlds-top-lol-teams-to-compete-at-seoul-arena-as-city-hosts-2027-lol-world-championship-finals/"},
            {"text": "Seoul hosted the 2014 final at Sangam World Cup Stadium and the 2023 final at Gocheok Sky Dome", "url": "https://english.seoul.go.kr/worlds-top-lol-teams-to-compete-at-seoul-arena-as-city-hosts-2027-lol-world-championship-finals/"},
            {"text": "The final is planned for November 13, 2027", "url": "https://news.seoul.go.kr/economy/archives/575236"},
        ],
        "sections": {
            "history": {
                "en": "Seoul Arena is under construction in Changdong, Dobong-gu. The Seoul Metropolitan Government announced in November 2026 that Riot chose it for the Worlds 2027 final.",
                "zh": "首爾競技場在道峯區昌洞興建，定位大型表演文化設施。首爾市二〇二六年十一月宣布 RIOT 選定此地舉辦二〇二七年世界賽決賽，延續韓國作為《英雄聯盟》世界賽核心主辦地的角色。",
            },
            "architecture": {
                "en": "The project aims to give northeastern Seoul a modern indoor arena sized for global tours.",
                "zh": "工程目標是為首爾東北部打造可容納國際巡演的室內巨蛋，並讓世界賽決賽週的製播設備與動線一次到位，取代過去在棒球巨蛋臨時搭台的作法。",
            },
            "moments": {
                "en": "Seoul previously hosted Worlds finals in 2014 at Sangam World Cup Stadium and in 2023 at Gocheok Sky Dome.",
                "zh": "首爾曾於二〇一四年在上巖世界盃球場、二〇二三年在高尺天空巨蛋舉辦決賽，韓國觀眾對世界賽決賽週的應援文化已相當成熟。",
            },
            "homeTeam": {
                "en": "Seoul cited transit, hotels, and prior international esports experience when bidding.",
                "zh": "首爾申辦時強調地鐵網、旅館量能與過往世界賽經驗，並與水原淘汰賽場形成一北一南的韓國承辦帶。",
            },
            "visiting": {
                "en": "Seoul plans fan festivities around the November 13 final window once construction timelines align.",
                "zh": "在施工與 RIOT 營運時程對齊後，首爾打算在十一月十三日決賽週前後舉辦粉絲活動與城市行銷，詳細封街與票務仍待雙方簽約後公佈。",
            },
        },
    }
    rest["esports-std-lol-park"] = {
        "stadiumId": "esports-std-lol-park",
        "nameZh": "LoL Park",
        "sources": ["https://en.wikipedia.org/wiki/LoL_Park"],
        "claims": [
            {"text": "LoL Park opened on 12 January 2018", "url": "https://en.wikipedia.org/wiki/LoL_Park"},
            {"text": "It is on the third floor of the Gran Seoul building", "url": "https://en.wikipedia.org/wiki/LoL_Park"},
            {"text": "LoL Park serves as the central broadcast studio for the LCK", "url": "https://en.wikipedia.org/wiki/LoL_Park"},
            {"text": "Audience capacity is about 500", "url": "https://en.wikipedia.org/wiki/LoL_Park"},
        ],
        "sections": {
            "history": {
                "en": "LoL Park opened on 12 January 2018 above Gran Seoul in Hongdae.",
                "zh": "LoL Park 於二〇一八年一月十二日在弘大格蘭首爾開幕，把 LCK 常規賽從分散場館收斂到單一直播基地，方便跨隊與跨週製播。",
            },
            "architecture": {
                "en": "The 500-seat floor wraps around a single main stage visible from outside.",
                "zh": "約五百座位環繞單一主舞台，玻璃外牆讓弘大街景的行人也能看見選手席與賽評桌，成為韓國電競地標外觀。",
            },
            "moments": {
                "en": "Weekend LCK matches still draw lines of fans who watch through the façade.",
                "zh": "LCK 周末賽即使滿座，仍常有球迷在玻璃外排隊觀賽，周末夜晚的弘大因此多了集體加油的聲浪。",
            },
            "homeTeam": {
                "en": "All ten LCK teams rotate into LoL Park during regular-season weeks.",
                "zh": "十支 LCK 隊伍在常規賽週輪流進駐 LoL Park 集中製播，同一週可連續直播多場 BO3 而不換城市。",
            },
            "visiting": {
                "en": "Hongik University Station on Seoul Metro Line 2 is the usual subway stop.",
                "zh": "造訪者多半搭乘地鐵二號線弘益大學站，再步行進入 Gran Seoul 三樓取票或排隊現場席。",
            },
        },
    }
    rest["esports-std-spodek"] = {
        "stadiumId": "esports-std-spodek",
        "nameZh": "天空鬥篷球場",
        "sources": ["https://en.wikipedia.org/wiki/Spodek", "https://en.wikipedia.org/wiki/Intel_Extreme_Masters"],
        "claims": [
            {"text": "Spodek opened in 1971", "url": "https://en.wikipedia.org/wiki/Spodek"},
            {"text": "IEM Katowice has used Spodek for major finals", "url": "https://en.wikipedia.org/wiki/Intel_Extreme_Masters"},
            {"text": "Capacity is about 11,332 for concerts", "url": "https://en.wikipedia.org/wiki/Spodek"},
            {"text": "Katowice is in Silesia, Poland", "url": "https://en.wikipedia.org/wiki/Spodek"},
        ],
        "sections": {
            "history": {
                "en": "Spodek opened in 1971 as a symbol of Katowice. Intel Extreme Masters made the city an annual Counter-Strike pilgrimage.",
                "zh": "天空鬥篷球場一九七一年開幕，飛碟造型成為上西里西亞地標。IEM 卡托維治每年冬季聚集全球《絕對武力》觀眾，讓這座城市成為電競朝聖點。",
            },
            "architecture": {
                "en": "The arena hangs from steel cables with a 35-meter internal height.",
                "zh": "館體由鋼索懸掛，內部淨高約三十五米，可吊掛大型燈架與轉播平台，適合賽季瞬間改裝成反恐決賽舞台。",
            },
            "moments": {
                "en": "Sold-out IEM Katowice crowds regularly pack Spodek for Sunday CS finals.",
                "zh": "IEM 卡托維治週日決賽常在天空鬥篷球場滿座，波蘭與中歐觀眾的加油聲已成賽事品牌象徵。",
            },
            "homeTeam": {
                "en": "ESL runs IEM Katowice each winter around the Spodek plaza.",
                "zh": "ESL 每年冬季在球場廣場周邊設合作攤位與粉絲活動，決賽週整個街區都像電競嘉年華。",
            },
            "visiting": {
                "en": "Katowice Główny railway station is a short tram ride from Spodek.",
                "zh": "從卡托維治火車站搭電車不久即可抵達球場，寒冬夜間散場時電車班次會配合決賽日加密。",
            },
        },
    }
    rest["esports-std-lanxess"] = {
        "stadiumId": "esports-std-lanxess",
        "nameZh": "朗盛競技場",
        "sources": ["https://en.wikipedia.org/wiki/Lanxess_Arena", "https://en.wikipedia.org/wiki/Intel_Extreme_Masters"],
        "claims": [
            {"text": "LANXESS arena opened in 1998", "url": "https://en.wikipedia.org/wiki/Lanxess_Arena"},
            {"text": "IEM Cologne is held each August", "url": "https://en.wikipedia.org/wiki/Intel_Extreme_Masters"},
            {"text": "Capacity is 18,724 for concerts", "url": "https://en.wikipedia.org/wiki/Lanxess_Arena"},
            {"text": "The arena is on Willy-Brandt-Platz beside the Rhine", "url": "https://en.wikipedia.org/wiki/Lanxess_Arena"},
        ],
        "sections": {
            "history": {"en": "LANXESS arena opened in 1998 on Willy-Brandt-Platz. Intel Extreme Masters added a summer stop called IEM Cologne.", "zh": "朗盛競技場一九九八年於威利·布蘭特廣場開幕，後來 IEM 加入夏季科隆站。"},
            "architecture": {"en": "The bowl lists 18,724 seats for concerts and similar end-stage esports finals.", "zh": "館內端舞台佈局列明約一萬八千七百二十四座位，適合電競決賽。"},
            "moments": {"en": "IEM Cologne mixes Counter-Strike playoffs with League of Legends showmatches.", "zh": "科隆 IEM 在館內結合《絕對武力》季後賽與《英雄聯盟》表演賽。"},
            "homeTeam": {"en": "Kölner Haie play DEL home games here between esports weeks.", "zh": "科隆鯊魚在電競週空檔於此進行 DEL 主場比賽。"},
            "visiting": {"en": "Deutzer Freiheit bridge links the arena to Cologne Hauptbahnhof.", "zh": "道依茨自由橋連接競技場與科隆中央車站。"},
        },
    }
    rest["esports-std-ti-2027-tbc"] = {
        "stadiumId": "esports-std-ti-2027-tbc",
        "nameZh": "國際邀請賽2027賽場待公佈",
        "sources": ["https://en.wikipedia.org/wiki/The_International_(esports)"],
        "claims": [
            {"text": "Valve has not announced The International 2027 host city or venue", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
            {"text": "Team Spirit won The International 2026 in Shanghai", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
            {"text": "TI moved across Cologne, Seattle, Vancouver, Shanghai, Bucharest, Singapore, Copenhagen, and Hamburg in recent years", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
            {"text": "Valve is headquartered in the Seattle area", "url": "https://en.wikipedia.org/wiki/The_International_(esports)"},
        ],
        "sections": {
            "history": {"en": "After TI 2026 in Shanghai, Valve has not named where the 2027 Aegis battle will land.", "zh": "國際邀請賽2027賽場待公佈：二〇二六年 TI 在上海落幕後，VALVE 尚未公佈二〇二七年不朽盾爭奪戰地點。"},
            "architecture": {"en": "Until a building is chosen, the map shows a provisional pin near Seattle.", "zh": "國際邀請賽2027賽場待公佈期間，地圖僅在西雅圖一帶顯示暫定標記。"},
            "moments": {"en": "Recent Internationals rotated between Europe and Asia.", "zh": "近年 TI 在歐洲與亞洲輪流舉行。"},
            "homeTeam": {"en": "Qualification for TI 2027 will follow Valve’s invite rules announced each season.", "zh": "二〇二七年 TI 席位將依 VALVE 當季公佈的邀請規則決定。"},
            "visiting": {"en": "Fans should watch dota2.com for the host city reveal.", "zh": "球迷應留意 dota2.com 的主辦城市公佈。"},
        },
    }
    ti = {
        "esports-std-koelnmesse": ("2011", "Koelnmesse", "科隆展覽中心", "Cologne", "Natus Vincere", "Na`Vi", "https://en.wikipedia.org/wiki/The_International_2011"),
        "esports-std-benaroya": ("2012", "Benaroya Hall", "班納羅亞音樂廳", "Seattle", "Invictus Gaming", "IG", "https://en.wikipedia.org/wiki/The_International_2012"),
        "esports-std-rogers": ("2018", "Rogers Arena", "羅傑斯競技場", "Vancouver", "OG", "OG", "https://en.wikipedia.org/wiki/The_International_2018"),
        "esports-std-mercedes-benz-shanghai": ("2019", "Mercedes-Benz Arena Shanghai", "上海梅賽德斯賓士競技場", "Shanghai", "OG", "OG", "https://en.wikipedia.org/wiki/The_International_2019"),
        "esports-std-arena-nationala": ("2021", "Arena Națională", "國家競技場", "Bucharest", "Team Spirit", "Team Spirit", "https://en.wikipedia.org/wiki/The_International_2021"),
        "esports-std-singapore-indoor": ("2022", "Singapore Indoor Stadium", "新加坡室內體育館", "Singapore", "Tundra Esports", "Tundra Esports", "https://en.wikipedia.org/wiki/The_International_2022"),
        "esports-std-royal-arena": ("2024", "Royal Arena", "皇家競技場", "Copenhagen", "Team Liquid", "Team Liquid", "https://en.wikipedia.org/wiki/The_International_2024"),
        "esports-std-barclays-hamburg": ("2025", "Barclays Arena", "巴克萊競技場", "Hamburg", "Team Falcons", "Team Falcons", "https://en.wikipedia.org/wiki/The_International_2025"),
        "esports-std-oriental-shanghai": ("2026", "Oriental Sports Center", "東方體育中心", "Shanghai", "Team Spirit", "Team Spirit", "https://en.wikipedia.org/wiki/The_International_2026"),
    }
    for sid, tup in ti.items():
        rest[sid] = generic_ti(sid, *tup)
    rest["esports-std-benaroya"]["sections"]["moments"]["en"] += " Invictus Gaming also won TI3 there in 2013."
    rest["esports-std-benaroya"]["sections"]["moments"]["zh"] += " IG 亦於二〇一三年在同館奪得 TI3。"
    rest["esports-std-climate-pledge"] = generic_ti(
        "esports-std-climate-pledge",
        "2023",
        "Climate Pledge Arena",
        "氣候宣言競技場",
        "Seattle",
        "Team Spirit",
        "Team Spirit",
        "https://en.wikipedia.org/wiki/The_International_2023",
    )
    rest["esports-std-climate-pledge"]["sections"]["history"]["en"] = (
        "KeyArena hosted TI from 2014 through 2017 before renovation. Climate Pledge Arena reopened on the same Seattle Center block and hosted The International 2023."
    )
    rest["esports-std-climate-pledge"]["sections"]["history"]["zh"] = (
        "KeyArena 於二〇一四至二〇一七年承辦多屆 TI，二〇一八年因翻修改至溫哥華。氣候宣言競技場在原址重生後，於二〇二三年把國際邀請賽帶回西雅圖中心同一街區。"
    )
    rest["esports-std-climate-pledge"]["sections"]["architecture"]["zh"] = (
        "新館保留歷史外牆意象，內部則為不透鋼屋頂與現代轉播動線，可同時容納冰球、演唱會與《DOTA2》主舞台。"
    )
    rest["esports-std-climate-pledge"]["sections"]["moments"]["zh"] = (
        "Team Spirit 於二〇二三年在此以三比零奪冠，讓西雅圖再次見證 TI 冠軍舉盾瞬間。"
    )
    return rest


def main():
    stories = {**STORIES, **_build_rest()}
    missing = [s for s in STADIUMS if s not in stories]
    if missing:
        raise SystemExit(f"missing: {missing}")
    out = Path(__file__).resolve().parent / "esports-stories"
    out.mkdir(exist_ok=True)
    for sid, story in stories.items():
        (out / f"{sid}.json").write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", len(stories), "stories")


if __name__ == "__main__":
    main()