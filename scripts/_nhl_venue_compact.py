#!/usr/bin/env python3
"""Compact NHL venue stories (iconic arenas) — imported by nhl_venue_details.py."""
# ruff: noqa: E501


def _e(h, a, m, t, v, sources):
    return {
        "historyEn": h[0],
        "historyZh": h[1],
        "architectureEn": a[0],
        "architectureZh": a[1],
        "momentsEn": m[0],
        "momentsZh": m[1],
        "teamEn": t[0],
        "teamZh": t[1],
        "visitEn": v[0],
        "visitZh": v[1],
        "sources": list(sources),
    }


DETAILS = {
    "nhl-std-bell-centre": _e(
        (
            "Ground was broken on 22 June 1993, two weeks after the Canadiens won their 24th Stanley Cup at the Montreal Forum. The new downtown arena replaced the Forum on 16 March three years later as the Molson Centre, with Montreal beating the Rangers 4–2 on opening night. Bell Canada bought the naming rights in 2002.",
            "1993年6月22日動工，距加拿大人在蒙特婁論壇球場（Montreal Forum）奪下隊史第24座史丹利盃僅約兩週。新館於1996年3月16日啟用，接替論壇球場，初名莫森中心（Molson Centre），首戰以4比2擊敗紐約遊騎兵。2002年由加拿大貝爾取得冠名權，改稱貝爾中心。",
        ),
        (
            "A local consortium designed the three-tier bowl, pitching the stands steeply for better sight lines: red seats in the 100s, a club level between two rings of boxes, and the 300s on top. Periods still end with an old-style siren carried over from the Forum, a feature shared only with Boston's TD Garden. A CA$100 million refurbishment announced in 2015 replaced every seat.",
            "由蒙特婁在地團隊設計，三層看台坡度陡、視線佳：下層100區為紅色座椅，中層俱樂部席夾在兩圈包廂之間，上層為300區。每節結束響起的不是喇叭，而是從論壇球場沿用的老式警笛，全聯盟只有這裡與波士頓TD花園保留。2015年公開的1億加幣翻修計畫更換了全館座椅。",
        ),
        (
            "On 26 April 2010 Jaroslav Halák stopped 53 shots in a 4–1 Game 6 win over top-seeded Washington, and Montreal took the series two nights later. On 24 June 2021, Saint-Jean-Baptiste Day, Artturi Lehkonen's overtime goal eliminated Vegas and sent the Canadiens to their first Final since 1993. Josh Anderson won Game 4 of that Final in overtime here on 5 July, the only game Montreal took from Tampa Bay.",
            "2010年4月26日首輪第六戰，門將Jaroslav Halák擋下53次射門，4比1力退東區第一種子華盛頓首都人，兩天後完成逆轉晉級。2021年6月24日魁北克省慶日，Artturi Lehkonen延長賽進球淘汰維加斯黃金騎士，球隊睽違28年重返總決賽。同年7月5日總決賽第四戰，Josh Anderson在此延長賽致勝，是該系列對坦帕灣雷電唯一一勝。",
        ),
        (
            "Founded in 1909, the Canadiens are older than the NHL itself and hold a record 24 Stanley Cups, the latest from 1993. Fifteen retired numbers hang from the rafters, including Maurice Richard's 9 and Jean Béliveau's 4. When Béliveau died in December 2014, his seat was left empty for the next home game.",
            "加拿大人創立於1909年，比NHL更早成立，24座史丹利盃為聯盟最多，最近一座在1993年。館頂懸掛15個退休背號，包括「火箭」Maurice Richard的9號與Jean Béliveau的4號。2014年12月Béliveau辭世後的首場主場賽事，球團特地為他留下一個空位。",
        ),
        (
            "Take the Metro Orange Line to Lucien-L'Allier or Bonaventure; both link indoors to the arena, and exo commuter trains end at Lucien-L'Allier next door. From Trudeau Airport, the 747 bus runs downtown around the clock. Winter visitors can stay inside by using the underground pedestrian network from Central Station.",
            "搭地鐵橘線至Lucien-L'Allier站或Bonaventure站，兩站皆有室內通道連往球館；exo通勤鐵路終點Lucien-L'Allier車站就在隔壁。從特魯多機場可搭24小時行駛的747路巴士進市區。冬天可由中央車站走地下步道網前往，不必頂著風雪。",
        ),
        (
            "https://en.wikipedia.org/wiki/Bell_Centre",
            "https://www.centrebell.ca/",
            "https://www.nhl.com/canadiens",
        ),
    ),
    "nhl-std-madison-square-garden": _e(
        (
            "This is the fourth arena to carry the name; the first two stood beside Madison Square and the third on Eighth Avenue at 50th Street. It was built over Penn Station's tracks after the station's 1910 Beaux-Arts building was torn down, a loss that led New York to create its Landmarks Preservation Commission.",
            "這是第四座以此為名的場館，前兩座位於麥迪遜廣場旁，第三座在第八大道與50街口。現館於1968年2月11日啟用，蓋在賓州車站月台上方；原本的布雜風格站體為此拆除，輿論譁然，促使紐約市成立地標保護委員會。",
        ),
        (
            "Charles Luckman's round drum hangs its concave ceiling from steel cables, so no columns block the view, and the ice sits several storeys above street level. The $1 billion renovation of 2011–2013 was done over three summers so the Rangers and Knicks could stay. It widened the concourses and added two Chase Bridges, walkways hung from the roof that look straight down on the ice.",
            "Charles Luckman設計的圓筒形建築以鋼索懸吊內凹天花板，場內沒有柱子擋視線，冰面則高於街面數層樓。2011至2013年斥資約10億美元翻修，工程集中在三個夏天，遊騎兵與尼克不必搬家。完工後環廊加寬，並增設兩座懸吊於屋頂下的空中走道，可直接俯瞰冰面。",
        ),
        (
            "On 14 June 1994 the Rangers beat Vancouver 3–2 in Game 7 of the Final; captain Mark Messier scored the winner and ended a 54-year Cup drought. Joe Frazier outpointed Muhammad Ali here in the \"Fight of the Century\" on 8 March 1971. The Final returned in 2014, when the Rangers won Game 4 at home but lost to Los Angeles in five.",
            "1994年6月14日史丹利盃總決賽第七戰，遊騎兵3比2擊敗溫哥華加人，隊長Mark Messier攻入致勝球，終結54年冠軍荒。1971年3月8日拳王阿里與弗雷澤的「世紀之戰」也在此開打，弗雷澤以點數獲勝。2014年總決賽重返花園，遊騎兵在主場拿下第四戰，最終仍以1比4不敵洛杉磯國王。",
        ),
        (
            "The Rangers joined the NHL in 1926 and count as one of the Original Six, with Cups in 1928, 1933, 1940, and 1994. Messier's 11, Brian Leetch's 2, Mike Richter's 35, and Henrik Lundqvist's 30 hang in the rafters. They share the building with the NBA's Knicks.",
            "遊騎兵1926年加入NHL，是「創始六隊」之一，曾在1928、1933、1940與1994年奪冠。館頂掛著Messier的11號、Brian Leetch的2號、Mike Richter的35號與Henrik Lundqvist的30號。球隊與NBA紐約尼克共用場館，冰面與籃球地板經常在一天內完成轉換。",
        ),
        (
            "The arena stands directly above Penn Station, served by LIRR, NJ Transit, and Amtrak. Subway A/C/E trains stop on the Eighth Avenue side and 1/2/3 trains on the Seventh Avenue side, both at 34th St–Penn Station. There is no arena car park, so take the train; the Empire State Building is about ten minutes away on foot.",
            "球館正下方就是賓州車站，長島鐵路（LIRR）、新澤西通勤鐵路（NJ Transit）與美鐵（Amtrak）皆停靠。地鐵A、C、E線停第八大道側，1、2、3線停第七大道側，站名都是34街－賓州車站。館方沒有專屬停車場，建議搭車前往；步行約10分鐘可到帝國大廈。",
        ),
        (
            "https://en.wikipedia.org/wiki/Madison_Square_Garden",
            "https://www.msg.com/madison-square-garden",
            "https://www.nhl.com/rangers",
        ),
    ),
    "nhl-std-scotiabank-saddledome": _e(
        (
            "Calgary built the arena to replace the Stampede Corral and to back its bid for the 1988 Winter Olympics; the Flames lost the opener 4–3 to Edmonton. The June 2013 floods swamped the lower bowl, yet it reopened in time for the next season. Its successor, Scotia Place, is due for 2027–28.",
            "卡加利為取代老舊的Stampede Corral並爭取1988年冬季奧運而興建，1983年10月15日啟用，火焰首戰以3比4不敵艾德蒙頓油人。2013年6月洪水灌入下層看台，仍趕在新球季前修復重開。接替它的新館Scotia Place預計2027–28球季啟用。",
        ),
        (
            "Graham McCourt Architects gave it a concrete roof in the shape of a reverse hyperbolic paraboloid, which everyone immediately called a saddle. The form removes interior columns, cuts the volume to be heated by about a third, and flexes with Calgary's sharp temperature swings. It is the third-oldest arena in the NHL.",
            "Graham McCourt建築事務所設計的混凝土屋頂呈雙曲拋物面，發表時就被說像馬鞍，公開徵名的1,270件投稿有過半含「Saddle」一字。這個造型讓場內沒有柱子，室內體積比傳統球館少約三分之一，節省暖氣，屋頂還能隨卡加利劇烈溫差微幅伸縮。它是目前NHL第三老的球館。",
        ),
        (
            "The 1988 Olympics brought hockey and figure skating here, including Katarina Witt's second straight gold. On 15 April 1989 Joel Otto's overtime goal beat Vancouver in Game 7 and kept the Flames' Cup run alive. In Game 6 of the 2004 Final, Calgary was one goal from the title before Tampa Bay won 3–2 in double overtime.",
            "1988年冬奧的冰球與花式滑冰在此舉行，東德選手維特（Katarina Witt）完成女單二連霸。1989年4月15日首輪第七戰，Joel Otto延長賽進球淘汰溫哥華加人，保住火焰的奪冠之路。2004年總決賽第六戰，火焰只差一球就能封王，卻在二度延長以2比3敗給坦帕灣雷電。",
        ),
        (
            "The Flames moved from Atlanta in 1980 and won their only Stanley Cup in 1989, clinching it at the Montreal Forum. Fans dress in red for the playoffs, the \"C of Red\", and flames shoot from the rafters after home goals. Jarome Iginla, the club's all-time leading scorer, has his number 12 retired here.",
            "火焰1980年由亞特蘭大遷來，1989年在蒙特婁論壇球場封王，是隊史唯一一座史丹利盃。季後賽時全場穿紅衣，形成著名的「紅海」（C of Red），主隊進球後館頂還會噴出火焰。隊史得分王Jarome Iginla的12號已在此退休。",
        ),
        (
            "Ride the CTrain Red Line to Victoria Park/Stampede station and walk east through Stampede Park. Drivers enter from the north on 5th Street East or Olympic Way. The Calgary Stampede fills the grounds for ten days each July, so book rooms early; 17th Avenue nearby has the pre-game bars.",
            "搭CTrain輕軌紅線至Victoria Park/Stampede站，向東穿過牛仔節園區即可步行抵達。開車由北側5th Street East或Olympic Way進入。每年7月園區舉辦為期10天的卡加利牛仔節，住宿宜提早訂；賽前用餐可到附近的17th Avenue。",
        ),
        (
            "https://en.wikipedia.org/wiki/Scotiabank_Saddledome",
            "https://www.scotiabanksaddledome.com/",
            "https://www.nhl.com/flames",
        ),
    ),
}
