"""Seed constants for 2027 ATP / WTA tennis (Grand Slams, Masters/WTA 1000, Finals)."""

SEASON = "2027"

SOURCES = [
    "https://www.atptour.com/-/media/files/calendar-pdfs/2026/2027-atp-tour-calendar-14-january-2026.pdf",
    "https://wtafiles.wtatennis.com/pdf/calendar/WTA_Calendar_2027.pdf",
]

TOURNAMENTS = [
    {
        "id": "tennis-gs-australian-open",
        "league": "GrandSlam",
        "filterTags": ["GrandSlam"],
        "name": "Australian Open",
        "nameZh": "澳洲公開賽",
        "venueId": "tennis-ven-melbourne-park",
        "surface": "hard",
        "eventStart": "2027-01-18",
        "eventEnd": "2027-02-01",
    },
    {
        "id": "tennis-gs-roland-garros",
        "league": "GrandSlam",
        "filterTags": ["GrandSlam"],
        "name": "Roland Garros",
        "nameZh": "羅蘭加洛斯",
        "venueId": "tennis-ven-roland-garros",
        "surface": "clay",
        "eventStart": "2027-05-24",
        "eventEnd": "2027-06-06",
    },
    {
        "id": "tennis-gs-wimbledon",
        "league": "GrandSlam",
        "filterTags": ["GrandSlam"],
        "name": "The Championships, Wimbledon",
        "nameZh": "溫布頓錦標賽",
        "venueId": "tennis-ven-wimbledon",
        "surface": "grass",
        "eventStart": "2027-06-28",
        "eventEnd": "2027-07-11",
    },
    {
        "id": "tennis-gs-us-open",
        "league": "GrandSlam",
        "filterTags": ["GrandSlam"],
        "name": "US Open",
        "nameZh": "美國公開賽",
        "venueId": "tennis-ven-flushing-meadows",
        "surface": "hard",
        "eventStart": "2027-08-30",
        "eventEnd": "2027-09-12",
    },
    {
        "id": "tennis-finals-atp",
        "league": "Finals",
        "filterTags": ["Finals"],
        "name": "Nitto ATP Finals",
        "nameZh": "ATP 年終總決賽",
        "venueId": "tennis-ven-pala-alpitour",
        "surface": "indoorHard",
        "eventStart": "2027-11-15",
        "eventEnd": "2027-11-21",
    },
    {
        "id": "tennis-finals-wta",
        "league": "Finals",
        "filterTags": ["Finals"],
        "name": "WTA Finals",
        "nameZh": "WTA 年終總決賽",
        "venueId": "tennis-ven-spectrum-center",
        "surface": "indoorHard",
        "eventStart": "2027-11-08",
        "eventEnd": "2027-11-14",
    },
    {
        "id": "tennis-wta1000-doha",
        "league": "Tour1000",
        "filterTags": ["Wta1000"],
        "name": "Qatar Ladies Open (WTA 1000)",
        "nameZh": "多哈公開賽（WTA）",
        "venueId": "tennis-ven-khalifa-tennis-complex",
        "surface": "hard",
        "eventStart": "2027-02-07",
        "eventEnd": "2027-02-14",
    },
    {
        "id": "tennis-wta1000-dubai",
        "league": "Tour1000",
        "filterTags": ["Wta1000"],
        "name": "Dubai Duty Free Tennis Championships (WTA 1000)",
        "nameZh": "杜拜網球錦標賽（WTA）",
        "venueId": "tennis-ven-dubai-duty-free-stadium",
        "surface": "hard",
        "eventStart": "2027-02-14",
        "eventEnd": "2027-02-21",
    },
    {
        "id": "tennis-m1000-indian-wells",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000", "Wta1000"],
        "name": "BNP Paribas Open (ATP + WTA)",
        "nameZh": "印第安威爾斯（ATP＋WTA）",
        "venueId": "tennis-ven-indian-wells-tennis-garden",
        "surface": "hard",
        "eventStart": "2027-03-03",
        "eventEnd": "2027-03-14",
    },
    {
        "id": "tennis-m1000-miami",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000", "Wta1000"],
        "name": "Miami Open presented by Itaú (ATP + WTA)",
        "nameZh": "邁阿密公開賽（ATP＋WTA）",
        "venueId": "tennis-ven-hard-rock-stadium",
        "surface": "hard",
        "eventStart": "2027-03-17",
        "eventEnd": "2027-03-28",
        "tourDates": {
            "ATP": {"eventStart": "2027-03-17", "eventEnd": "2027-03-28"},
            "WTA": {"eventStart": "2027-03-16", "eventEnd": "2027-03-28"},
        },
    },
    {
        "id": "tennis-atp-m1000-monte-carlo",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000"],
        "name": "Rolex Monte-Carlo Masters",
        "nameZh": "蒙地卡羅大師賽（ATP）",
        "venueId": "tennis-ven-monte-carlo-country-club",
        "surface": "clay",
        "eventStart": "2027-04-04",
        "eventEnd": "2027-04-11",
    },
    {
        "id": "tennis-m1000-madrid",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000", "Wta1000"],
        "name": "Mutua Madrid Open (ATP + WTA)",
        "nameZh": "馬德里公開賽（ATP＋WTA）",
        "venueId": "tennis-ven-caja-magica",
        "surface": "clay",
        "eventStart": "2027-04-19",
        "eventEnd": "2027-05-02",
    },
    {
        "id": "tennis-m1000-rome",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000", "Wta1000"],
        "name": "Internazionali BNL d'Italia (ATP + WTA)",
        "nameZh": "羅馬大師賽（ATP＋WTA）",
        "venueId": "tennis-ven-foro-italico",
        "surface": "clay",
        "eventStart": "2027-05-03",
        "eventEnd": "2027-05-16",
    },
    {
        "id": "tennis-atp-m1000-toronto",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000"],
        "name": "National Bank Open Presented by Rogers (ATP)",
        "nameZh": "多倫多大師賽（ATP）",
        "venueId": "tennis-ven-sobeys-stadium",
        "surface": "hard",
        "eventStart": "2027-08-01",
        "eventEnd": "2027-08-12",
    },
    {
        "id": "tennis-wta1000-montreal",
        "league": "Tour1000",
        "filterTags": ["Wta1000"],
        "name": "Omnium Banque Nationale présenté par Rogers (WTA 1000)",
        "nameZh": "蒙特婁公開賽（WTA）",
        "venueId": "tennis-ven-iga-stadium",
        "surface": "hard",
        "eventStart": "2027-08-02",
        "eventEnd": "2027-08-15",
    },
    {
        "id": "tennis-m1000-cincinnati",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000", "Wta1000"],
        "name": "Cincinnati Open (ATP + WTA)",
        "nameZh": "辛辛那提公開賽（ATP＋WTA）",
        "venueId": "tennis-ven-lindner-family-tennis-center",
        "surface": "hard",
        "eventStart": "2027-08-09",
        "eventEnd": "2027-08-23",
    },
    {
        "id": "tennis-wta1000-beijing",
        "league": "Tour1000",
        "filterTags": ["Wta1000"],
        "name": "China Open (WTA 1000)",
        "nameZh": "中國公開賽（WTA）",
        "venueId": "tennis-ven-national-tennis-center-beijing",
        "surface": "hard",
        "eventStart": "2027-09-27",
        "eventEnd": "2027-10-04",
    },
    {
        "id": "tennis-atp-m1000-shanghai",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000"],
        "name": "Rolex Shanghai Masters",
        "nameZh": "上海大師賽（ATP）",
        "venueId": "tennis-ven-qizhong-forest-sports-city",
        "surface": "hard",
        "eventStart": "2027-10-06",
        "eventEnd": "2027-10-18",
    },
    {
        "id": "tennis-wta1000-wuhan",
        "league": "Tour1000",
        "filterTags": ["Wta1000"],
        "name": "Wuhan Open (WTA 1000)",
        "nameZh": "武漢公開賽（WTA）",
        "venueId": "tennis-ven-optics-valley-tennis-center",
        "surface": "hard",
        "eventStart": "2027-10-11",
        "eventEnd": "2027-10-17",
    },
    {
        "id": "tennis-atp-m1000-paris",
        "league": "Tour1000",
        "filterTags": ["AtpMasters1000"],
        "name": "Rolex Paris Masters",
        "nameZh": "巴黎大師賽（ATP）",
        "venueId": "tennis-ven-plenitude-arena",
        "surface": "indoorHard",
        "eventStart": "2027-11-01",
        "eventEnd": "2027-11-08",
    },
]

VENUES = {
    "tennis-ven-melbourne-park": {
        "name": "Melbourne Park",
        "nameZh": "墨爾本公園",
        "wiki": "Melbourne Park",
        "lat": -37.8214,
        "lng": 144.9784,
        "city": "Melbourne",
        "cityZh": "墨爾本",
        "country": "AU",
        "mainCourt": "Rod Laver Arena",
        "mainCourtZh": "羅德·拉沃球場",
        "capacity": 14820,
        "venueOpened": 1988,
        "eventHereSince": 1988,
        "introEn": (
            "Melbourne Park is the Australian Open home, where Rod Laver Arena's retractable roof "
            "and the surrounding show courts create a summer festival atmosphere beside the Yarra. "
            "The tournament relocated here in 1988, giving the sport a dedicated tennis precinct "
            "that still anchors the southern hemisphere's opening major."
        ),
        "introZh": (
            "墨爾本公園是澳網基地，羅德·拉沃球場可開合屋頂，周邊外圍球場與雅拉河畔活動帶出盛夏網球嘉年華氛圍。"
            "1988 年澳網遷入此園區，成為南半球年初大滿貫的固定舞台。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Melbourne_Park",
    },
    "tennis-ven-roland-garros": {
        "name": "Stade Roland Garros",
        "nameZh": "羅蘭·加洛斯球場",
        "wiki": "Stade Roland Garros",
        "lat": 48.8467,
        "lng": 2.2531,
        "city": "Paris",
        "cityZh": "巴黎",
        "country": "FR",
        "mainCourt": "Court Philippe-Chatrier",
        "mainCourtZh": "菲利普·夏特里耶球場",
        "capacity": 15225,
        "venueOpened": 1928,
        "eventHereSince": 1928,
        "introEn": (
            "Roland Garros is the world's premier clay showcase, with Philippe-Chatrier's sunken "
            "bowl and the red dust that rewards sliding and heavy topspin. The modern stadium complex "
            "opened in 1928 for France's Davis Cup defense and has hosted the French Open ever since."
        ),
        "introZh": (
            "羅蘭·加洛斯是紅土大滿貫殿堂，夏特里耶球場下沉式座席與粉紅土場塑造滑步與上旋對決。"
            "1928 年園區啟用以捍衛法國戴維斯盃地主，並自此承辦法網。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Stade_Roland_Garros",
    },
    "tennis-ven-wimbledon": {
        "name": "All England Lawn Tennis and Croquet Club",
        "nameZh": "溫布頓全英網球俱樂部",
        "wiki": "All England Lawn Tennis and Croquet Club",
        "lat": 51.4342,
        "lng": -0.2141,
        "city": "London",
        "cityZh": "倫敦",
        "country": "GB",
        "mainCourt": "Centre Court",
        "mainCourtZh": "中央球場",
        "capacity": 14979,
        "venueOpened": 1922,
        "eventHereSince": 1922,
        "introEn": (
            "Wimbledon is grass-court tradition distilled: ivy, strawberries, and Centre Court's "
            "retractable roof on the Church Road grounds the club opened in 1922. The Championships "
            "date to 1877, but the modern All England site and Centre Court era began with this move "
            "from Worple Road."
        ),
        "introZh": (
            "溫布頓象徵草地網球傳統，常春藤、草莓奶油與可開頂中央球場坐落於 1922 年啟用的教堂路園區。"
            "錦標賽在搬至教堂路前曾於沃普爾路舉行，全白著裝與夏日儀式感至今不變。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/All_England_Lawn_Tennis_and_Croquet_Club",
    },
    "tennis-ven-flushing-meadows": {
        "name": "USTA Billie Jean King National Tennis Center",
        "nameZh": "比莉·珍·金國家網球中心",
        "wiki": "USTA Billie Jean King National Tennis Center",
        "lat": 40.7499,
        "lng": -73.8462,
        "city": "New York City",
        "cityZh": "紐約",
        "country": "US",
        "mainCourt": "Arthur Ashe Stadium",
        "mainCourtZh": "亞瑟·艾許球場",
        "capacity": 23771,
        "venueOpened": 1978,
        "eventHereSince": 1978,
        "introEn": (
            "Flushing Meadows hosts the US Open on DecoTurf under Arthur Ashe Stadium's vast shell, "
            "the largest main draw stage in tennis with rowdy night sessions and September heat. "
            "The tournament moved to this Queens campus in 1978, swapping Forest Hills for a purpose-built "
            "slam precinct in Corona Park."
        ),
        "introZh": (
            "法拉盛草地公園的比莉·珍·金中心以亞瑟·艾許球場為核心，DecoTurf 硬地與九月的夜場吶喊塑造美網張力。"
            "1978 年大滿貫自森林山遷至此，確立皇后區的網球專區。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/USTA_Billie_Jean_King_National_Tennis_Center",
    },
    "tennis-ven-pala-alpitour": {
        "name": "Pala Alpitour",
        "nameZh": "阿爾卑斯宮",
        "wiki": "Pala Alpitour",
        "lat": 45.0416,
        "lng": 7.6500,
        "city": "Turin",
        "cityZh": "都靈",
        "country": "IT",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央場地",
        "capacity": 12572,
        "venueOpened": 2014,
        "eventHereSince": 2021,
        "introEn": (
            "Turin's Pala Alpitour opened in 2014 as a steep indoor multipurpose bowl beside the Olympic Park. "
            "The Nitto ATP Finals moved here in 2021, replacing London's O2 with indoor hard courts where the "
            "top eight play round-robin groups before knockout semis and a final."
        ),
        "introZh": (
            "都靈阿爾卑斯宮 2014 年於奧林匹克公園旁啟用，陡立室內巨蛋原為綜合場館。"
            "ATP 年終總決賽 2021 年移師此館室內硬地，前八名循環賽後再爭淘汰冠軍。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Pala_Alpitour",
    },
    "tennis-ven-spectrum-center": {
        "name": "Spectrum Center",
        "nameZh": "光譜中心",
        "wiki": "Spectrum Center",
        "lat": 35.2251,
        "lng": -80.8392,
        "city": "Charlotte",
        "cityZh": "夏洛特",
        "country": "US",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央場地",
        "capacity": 19077,
        "venueOpened": 2005,
        "eventHereSince": 2027,
        "introEn": (
            "Spectrum Center opened in 2005 as the Charlotte Hornets' uptown NBA arena, with steep seating "
            "and a honeycomb facade above Trade Street. "
            "The WTA Finals move their indoor hard-court season finale here in 2027, with practice courts "
            "and fan zones at the nearby convention center."
        ),
        "introZh": (
            "光譜中心 2005 年啟用，為夏洛特黃蜂上城區 NBA 主場，蜂巢立面與陡坡看台是其標誌。"
            "WTA 年終總決賽 2027 年起在館內室內硬地舉辦，練習場與球迷活動延伸至鄰近會展中心。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Spectrum_Center",
    },
    "tennis-ven-khalifa-tennis-complex": {
        "name": "Khalifa International Tennis and Squash Complex",
        "nameZh": "哈里發國際網球與壁球中心",
        "wiki": "Khalifa International Tennis and Squash Complex",
        "lat": 25.2672,
        "lng": 51.5225,
        "city": "Doha",
        "cityZh": "多哈",
        "country": "QA",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 7038,
        "venueOpened": 1993,
        "eventHereSince": 1993,
        "introEn": (
            "Doha's Khalifa complex stages WTA 1000 tennis with a compact center court and desert "
            "evenings that cool hard-court play in February. "
            "The Qatar Ladies Open lineage dates to 1993, helping establish the Gulf as an early-season "
            "hard-court destination."
        ),
        "introZh": (
            "多哈哈里發中心在二月硬地賽提供沙漠晚間涼爽氛圍，中央球場座席緊湊而視野集中。"
            "1993 年起承辦卡達女子賽系，讓海灣成為賽季初硬地重鎮之一。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Khalifa_International_Tennis_and_Squash_Complex",
    },
    "tennis-ven-dubai-duty-free-stadium": {
        "name": "Dubai Duty Free Tennis Stadium",
        "nameZh": "杜拜免稅網球場",
        "wiki": "Dubai Duty Free Tennis Stadium",
        "lat": 25.0903,
        "lng": 55.1408,
        "city": "Dubai",
        "cityZh": "杜拜",
        "country": "AE",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 5000,
        "venueOpened": 2001,
        "eventHereSince": 2001,
        "introEn": (
            "The Dubai Duty Free Stadium sits inside the Aviation Club, giving fans close views of "
            "WTA 1000 night matches under the Gulf skyline. "
            "The championship tier event has been held here since 2001, pairing outdoor hard courts "
            "with a premium hospitality circuit stop."
        ),
        "introZh": (
            "杜拜免稅網球場座落航空俱樂部園區，近距離欣賞 WTA 1000 硬地夜戰與天際線。"
            "2001 年起在此舉辦頂級女子賽，成為中東潮流一站。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Dubai_Duty_Free_Tennis_Championships",
    },
    "tennis-ven-indian-wells-tennis-garden": {
        "name": "Indian Wells Tennis Garden",
        "nameZh": "印第安威爾斯網球園",
        "wiki": "Indian Wells Tennis Garden",
        "lat": 33.7242,
        "lng": -116.3269,
        "city": "Indian Wells",
        "cityZh": "印第安威爾斯",
        "country": "US",
        "mainCourt": "Stadium 1",
        "mainCourtZh": "一號球場",
        "capacity": 16100,
        "venueOpened": 2000,
        "eventHereSince": 2000,
        "introEn": (
            "Indian Wells Tennis Garden is a desert cathedral for the combined ATP and WTA BNP Paribas "
            "Open, with Stadium 1's steep sightlines and row after row of practice courts. "
            "The Tennis Garden opened in 2000, lifting the event from a cozy desert stop into one of "
            "the sport's largest attended tournaments."
        ),
        "introZh": (
            "印第安威爾斯網球園是男女合辦 BNP 公開賽的沙漠殿堂，一號球場視野陡峭、外圍練習場綿延。"
            "2000 年園區啟用，把賽事從小站推向全球觀賽人數前列。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Indian_Wells_Tennis_Garden",
    },
    "tennis-ven-hard-rock-stadium": {
        "name": "Hard Rock Stadium",
        "nameZh": "硬石體育場",
        "wiki": "Hard Rock Stadium",
        "lat": 25.9580,
        "lng": -80.2389,
        "city": "Miami Gardens",
        "cityZh": "邁阿密花園市",
        "country": "US",
        "mainCourt": "Stadium Court",
        "mainCourtZh": "主場地",
        "capacity": 14316,
        "venueOpened": 1987,
        "eventHereSince": 2019,
        "introEn": (
            "Hard Rock Stadium opened in 1987 as the Miami Dolphins' home, and the Miami Open moved its "
            "Masters 1000 centre court inside the NFL venue in 2019. Temporary grandstands turn the "
            "gridiron into a spring hard-court stage for combined ATP and WTA draws."
        ),
        "introZh": (
            "硬石體育場 1987 年啟用，為邁阿密海豚隊主場；邁阿密公開賽 2019 年起在場內架起臨時中央球場。"
            "春季硬地週結合 NFL 級看台規模，承辦男女合辦大師賽。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Hard_Rock_Stadium",
    },
    "tennis-ven-monte-carlo-country-club": {
        "name": "Monte Carlo Country Club",
        "nameZh": "蒙地卡羅鄉村俱樂部",
        "wiki": "Monte Carlo Country Club",
        "lat": 43.7447,
        "lng": 7.4292,
        "city": "Roquebrune-Cap-Martin",
        "cityZh": "羅克布呂訥-卡普馬丹",
        "country": "MC",
        "mainCourt": "Court Rainier III",
        "mainCourtZh": "雷尼爾三世球場",
        "capacity": 10012,
        "venueOpened": 1928,
        "eventHereSince": 1928,
        "introEn": (
            "Clinging to the Mediterranean, Monte Carlo Country Club hosts the first clay Masters of "
            "spring with sea breezes and a hillside fan village. "
            "The Monte Carlo tournament dates to 1897, making it one of the oldest events still on the "
            "modern ATP calendar."
        ),
        "introZh": (
            "俯瞰地中海的蒙地卡羅鄉村俱樂部是春土首站，海風與山坡看台塑造紅土節奏。"
            "1897 年即舉辦蒙地卡羅賽，是現役 ATP 賽程最悠久的分站之一。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Monte_Carlo_Country_Club",
    },
    "tennis-ven-caja-magica": {
        "name": "Caja Mágica",
        "nameZh": "魔法盒球場",
        "wiki": "Manzanares Park Tennis Center",
        "lat": 40.3694,
        "lng": -3.6886,
        "city": "Madrid",
        "cityZh": "馬德里",
        "country": "ES",
        "mainCourt": "Manolo Santana Stadium",
        "mainCourtZh": "曼努埃爾·桑塔納球場",
        "capacity": 12500,
        "venueOpened": 2009,
        "eventHereSince": 2009,
        "introEn": (
            "Madrid's Caja Mágica stacks show courts in a colorful steel shell, with clay that plays "
            "high-bouncing under the Castilian sun for combined ATP and WTA Mutua Madrid Open weeks. "
            "The venue opened in 2009, giving the capital a modern multi-court campus after leaving "
            "the club grounds at the Real Sociedad Hípica."
        ),
        "introZh": (
            "馬德里魔法盒以繽紛鋼構包覆多片球場，高原日照下的紅土彈跳支援男女馬德里公開賽。"
            "2009 年啟用後，首都擁有可同時辦多賽程的現代園區。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Manzanares_Park_Tennis_Center",
    },
    "tennis-ven-foro-italico": {
        "name": "Foro Italico",
        "nameZh": "義大利論壇網球中心",
        "wiki": "Foro Italico",
        "lat": 41.9319,
        "lng": 12.4562,
        "city": "Rome",
        "cityZh": "羅馬",
        "country": "IT",
        "mainCourt": "Campo Centrale",
        "mainCourtZh": "中央球場",
        "capacity": 10900,
        "venueOpened": 1930,
        "eventHereSince": 1930,
        "introEn": (
            "Rome's Foro Italico marbles its Stadio del Tennis with fascist-era statuary and spring "
            "clay that slows rallies on the Masters 1000 Italian fortnight. "
            "The central stadium opened in 1930, and the complex still blends outdoor theatre with "
            "demanding red dirt for ATP and WTA champions each May."
        ),
        "introZh": (
            "羅馬義大利論壇結合大理石看台與雕塑，五月紅土大師賽的慢速彈跳考驗耐心。"
            "1930 年中央球場啟用，至今是男女羅馬賽的經典戶外舞台。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Foro_Italico",
    },
    "tennis-ven-sobeys-stadium": {
        "name": "Sobeys Stadium",
        "nameZh": "Sobeys體育場",
        "wiki": "Aviva Centre",
        "lat": 43.7693,
        "lng": -79.5118,
        "city": "Toronto",
        "cityZh": "多倫多",
        "country": "CA",
        "mainCourt": "Centre Court",
        "mainCourtZh": "中央球場",
        "capacity": 12345,
        "venueOpened": 2004,
        "eventHereSince": 2004,
        "introEn": (
            "Sobeys Stadium at York University hosts the ATP Canadian Masters in Toronto years, with "
            "a canopied center court and hard courts that reward summer serving. "
            "The stadium opened in 2004 for the National Bank Open men's draw when the tour rotates "
            "to Ontario from Montreal."
        ),
        "introZh": (
            "約克大學的 Sobeys 體育場在多倫多承辦 ATP 加拿大大師賽，帶頂中央場硬地利於發球。"
            "2004 年球場啟用，輪值年為安大略帶來男子頂級賽。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Aviva_Centre",
    },
    "tennis-ven-iga-stadium": {
        "name": "IGA Stadium",
        "nameZh": "IGA體育場",
        "wiki": "IGA Stadium",
        "lat": 45.5319,
        "lng": -73.6278,
        "city": "Montreal",
        "cityZh": "蒙特婁",
        "country": "CA",
        "mainCourt": "Stade IGA",
        "mainCourtZh": "IGA中央球場",
        "capacity": 11215,
        "venueOpened": 1996,
        "eventHereSince": 1996,
        "introEn": (
            "Montreal's IGA Stadium anchors the WTA 1000 Canadian Open in Quebec years, a hard-court "
            "week at Jarry Park wrapped in bilingual summer crowds. "
            "The current stadium opened in 1996, superseding the older clay-focused site and keeping "
            "Montreal a staple on the North American summer swing."
        ),
        "introZh": (
            "蒙特婁 IGA 體育場在魁北克輪值年承辦 WTA 加拿大公開賽，賈里公園硬地週吸引雙語球迷。"
            "1996 年新館啟用，鞏固蒙特婁在夏季硬地賽程的地位。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/IGA_Stadium",
    },
    "tennis-ven-lindner-family-tennis-center": {
        "name": "Lindner Family Tennis Center",
        "nameZh": "林德納家族網球中心",
        "wiki": "Lindner Family Tennis Center",
        "lat": 39.3481,
        "lng": -84.2756,
        "city": "Mason",
        "cityZh": "梅森",
        "country": "US",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 11400,
        "venueOpened": 1979,
        "eventHereSince": 1979,
        "introEn": (
            "Mason, Ohio's Lindner Family Tennis Center sprawls with side courts feeding a core "
            "stadium for the Cincinnati Open, a Masters 1000 hard-court bridge into the US Open. "
            "The permanent site opened in 1979, giving Cincinnati a dedicated Masters 1000 campus "
            "now shared by ATP and WTA tours ahead of the US Open."
        ),
        "introZh": (
            "俄亥俄梅森的林德納中心花園式外圍場與中央場銜接辛辛那提硬地大師賽，是美網前哨戰。"
            "1979 年固定園區開幕，成為男女合辦辛辛那提大師賽的專用基地。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Lindner_Family_Tennis_Center",
    },
    "tennis-ven-national-tennis-center-beijing": {
        "name": "National Tennis Center",
        "nameZh": "國家網球中心",
        "wiki": "National Tennis Center (Beijing)",
        "lat": 40.0056,
        "lng": 116.3728,
        "city": "Beijing",
        "cityZh": "北京",
        "country": "CN",
        "mainCourt": "Lotus Court",
        "mainCourtZh": "蓮花球場",
        "capacity": 10000,
        "venueOpened": 2004,
        "eventHereSince": 2004,
        "introEn": (
            "Beijing's National Tennis Center built its lotus-roof show court for Olympic tennis and "
            "now hosts the WTA 1000 China Open on outdoor hard courts in autumn. "
            "The complex opened in 2004 for Olympic preparations, and the China Open has become the "
            "sport's flagship stop in the capital each September."
        ),
        "introZh": (
            "北京國家網球中心蓮花造型主場源自奧運網球館，秋季承辦 WTA 1000 中國公開賽硬地賽。"
            "2004 年園區為奧運啟用，成為首都秋季網球旗艦站。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/National_Tennis_Center_(Beijing)",
    },
    "tennis-ven-qizhong-forest-sports-city": {
        "name": "Qizhong Forest Sports City Arena",
        "nameZh": "旗忠森林體育城網球館",
        "wiki": "Qizhong Forest Sports City Arena",
        "lat": 31.0219,
        "lng": 121.4481,
        "city": "Shanghai",
        "cityZh": "上海",
        "country": "CN",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 15000,
        "venueOpened": 2009,
        "eventHereSince": 2009,
        "introEn": (
            "Shanghai's Qizhong Arena unfurls a sliding magnolia roof over Masters 1000 hard courts "
            "in October, when the Rolex Shanghai Masters closes the Asian autumn swing. "
            "The stadium opened in 2009 as China's first roofed tennis arena built for the ATP's "
            "Shanghai upgrade from a legacy indoor event."
        ),
        "introZh": (
            "上海旗忠森林體育城木蘭花開合屋頂覆蓋十月硬地大師賽，為亞洲秋賽畫下句點。"
            "2009 年啟用中國首座可開頂網球館，承接 ATP 上海大師賽升級。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Qizhong_Forest_Sports_City_Arena",
    },
    "tennis-ven-optics-valley-tennis-center": {
        "name": "Optics Valley International Tennis Center",
        "nameZh": "光谷國際網球中心",
        "wiki": "Optics Valley International Tennis Center",
        "lat": 30.4728,
        "lng": 114.4394,
        "city": "Wuhan",
        "cityZh": "武漢",
        "country": "CN",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 15000,
        "venueOpened": 2014,
        "eventHereSince": 2014,
        "introEn": (
            "Wuhan's Optics Valley center supplies a modern hard-court bowl for the WTA 1000 Wuhan "
            "Open, linking the Yangtze hub to the sport's post-US Open Asian swing. "
            "The venue opened in 2014 as the Wuhan Open debuted, boosting central China's presence "
            "on the women's calendar."
        ),
        "introZh": (
            "武漢光谷國際網球中心提供現代硬地看台，承辦 WTA 1000 武漢公開賽銜接美網後亞洲賽程。"
            "2014 年場館與武漢公開賽同步亮相，強化華中女子賽版圖。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Optics_Valley_International_Tennis_Center",
    },
    "tennis-ven-plenitude-arena": {
        "name": "Plenitude Arena",
        "nameZh": "巴黎拉德芳斯競技場",
        "wiki": "Paris La Défense Arena",
        "lat": 48.8950,
        "lng": 2.2297,
        "city": "Nanterre",
        "cityZh": "南泰爾",
        "country": "FR",
        "mainCourt": "Center Court",
        "mainCourtZh": "中央球場",
        "capacity": 16500,
        "venueOpened": 2017,
        "eventHereSince": 2025,
        "introEn": (
            "Paris La Défense Arena opened in Nanterre in 2017 as a multipurpose bowl, and the Rolex Paris "
            "Masters moved its indoor Masters 1000 centre court here in 2025. "
            "Plenitude branding now names the show court where late-autumn hard courts crown the last "
            "ATP 1000 before Turin."
        ),
        "introZh": (
            "巴黎拉德芳斯競技場 2017 年於南泰爾啟用，多用途巨蛋 2025 年起承接巴黎大師賽中央場。"
            "深秋室內硬地為年終賽前最後一站大師賽，Plenitude 冠名中央場可轉換演唱會與網球。"
        ),
        "sourceUrl": "https://en.wikipedia.org/wiki/Paris_La_Défense_Arena",
    },
}