"""Seed constants for the 2027 golf majors, The Players and the Ryder Cup.

``opened`` is the year the course first opened; ``eventHereSince`` is the year
the listed 2027 event (or its direct predecessor) was first played there.
``lengthYards`` is the setup named in ``lengthNote``.
"""

SEASON = "2027"

SOURCES = [
    "https://www.pgatour.com/article/news/latest/2026/08/26/pga-tour-announces-2027-schedule-through-tour-championship",
    "https://www.skysports.com/golf/news/13563739/golf-majors-in-2027-schedule-dates-venues-for-the-open-us-open-ryder-cup-and-more",
    "https://www.golfchannel.com/lpga/news/lpgas-2027-schedule-features-33-events-upped-prize-money-smarter-routing",
    "https://www.lpga.com/tournaments",
    "https://www.theplayers.com/tickets",
    "https://www.rydercup.com/news-media/dates-announced-for-the-2027-ryder-cup",
    "https://www.randa.org/en/articles/the-open-returns-to-the-home-of-golf-in-2027",
]

# id, league, filterTags, name, nameZh, stadiumId, eventStart, eventEnd
EVENTS = [
    ("golf-evt-players", "Players", [], "The Players Championship", "球員錦標賽",
     "golf-crs-tpc-sawgrass", "2027-03-11", "2027-03-14"),
    ("golf-evt-masters", "MensMajor", ["Famous"], "Masters Tournament", "名人賽",
     "golf-crs-augusta-national", "2027-04-08", "2027-04-11"),
    ("golf-evt-chevron", "WomensMajor", [], "The Chevron Championship", "雪佛龍錦標賽",
     "golf-crs-memorial-park", "2027-04-22", "2027-04-25"),
    ("golf-evt-pga-championship", "MensMajor", [], "PGA Championship", "PGA錦標賽",
     "golf-crs-pga-frisco", "2027-05-20", "2027-05-23"),
    ("golf-evt-us-womens-open", "WomensMajor", [], "US Women's Open", "美國女子公開賽",
     "golf-crs-inverness", "2027-06-03", "2027-06-06"),
    ("golf-evt-us-open", "MensMajor", ["Famous"], "US Open", "美國公開賽",
     "golf-crs-pebble-beach", "2027-06-17", "2027-06-20"),
    ("golf-evt-womens-pga", "WomensMajor", [], "KPMG Women's PGA Championship", "KPMG女子PGA錦標賽",
     "golf-crs-congressional", "2027-06-24", "2027-06-27"),
    ("golf-evt-evian", "WomensMajor", [], "The Amundi Evian Championship", "阿蒙迪愛維養錦標賽",
     "golf-crs-evian", "2027-07-08", "2027-07-11"),
    ("golf-evt-open", "MensMajor", ["Famous"], "The Open Championship", "英國公開賽",
     "golf-crs-st-andrews", "2027-07-15", "2027-07-18"),
    ("golf-evt-womens-open", "WomensMajor", [], "AIG Women's Open", "AIG英國女子公開賽",
     "golf-crs-royal-st-georges", "2027-07-29", "2027-08-01"),
    ("golf-evt-ryder-cup", "RyderCup", [], "Ryder Cup", "萊德盃",
     "golf-crs-adare-manor", "2027-09-17", "2027-09-19"),
]

STADIUMS = {
    "golf-crs-augusta-national": {
        "name": "Augusta National Golf Club",
        "nameZh": "奧古斯塔國家高爾夫俱樂部",
        "city": "Augusta",
        "cityZh": "奧古斯塔",
        "country": "US",
        "lat": 33.5025,
        "lng": -82.02,
        "opened": 1933,
        "eventHereSince": 1934,
        "par": 72,
        "lengthYards": 7565,
        "lengthNoteEn": "tournament tees",
        "lengthNoteZh": "賽事發球臺",
        "designer": "Bobby Jones, Alister MacKenzie",
        "designerZh": "鮑比·瓊斯、阿利斯特·麥肯齊",
        "introEn": (
            "Augusta National is the permanent home of the Masters, known around the world for its flowering holes "
            "and Amen Corner. The Masters is the only men's major played on the same course every year."
        ),
        "introZh": "奧古斯塔國家高爾夫俱樂部是名人賽的固定舞台，花木扶疏的球洞與「阿門角」舉世聞名。名人賽也是男子四大賽中唯一年年在同一座球場舉行的一站。",
        "wiki": "Augusta National Golf Club",
        "sourceUrl": "https://en.wikipedia.org/wiki/Augusta_National_Golf_Club",
    },
    "golf-crs-pga-frisco": {
        "name": "Fields Ranch East at PGA Frisco",
        "nameZh": "PGA Frisco 菲爾茲牧場東場",
        "city": "Frisco",
        "cityZh": "弗里斯科",
        "country": "US",
        "lat": 33.214,
        "lng": -96.85,
        "opened": 2023,
        "eventHereSince": 2027,
        "par": 72,
        "lengthYards": 7863,
        "lengthNoteEn": "maximum length",
        "lengthNoteZh": "最長設定",
        "designer": "Gil Hanse, Jim Wagner",
        "designerZh": "吉爾·漢斯、吉姆·華格納",
        "introEn": (
            "Fields Ranch East at PGA Frisco is a sprawling public course beside the Texas headquarters of the PGA of America. "
            "It stages the 2027 PGA Championship."
        ),
        "introZh": "菲爾茲牧場東場是緊鄰美國 PGA 協會德州總部的大型公眾球場。2027 年在此舉辦 PGA 錦標賽。",
        "wiki": "Omni PGA Frisco Resort & Spa",
        "sourceUrl": "https://en.wikipedia.org/wiki/Omni_PGA_Frisco_Resort_%26_Spa",
    },
    "golf-crs-pebble-beach": {
        "name": "Pebble Beach Golf Links",
        "nameZh": "圓石灘高爾夫球場",
        "city": "Pebble Beach",
        "cityZh": "圓石灘",
        "country": "US",
        "lat": 36.5686,
        "lng": -121.9506,
        "opened": 1919,
        "eventHereSince": 1972,
        "par": 71,
        "lengthYards": 7124,
        "lengthNoteEn": "2027 US Open setup, subject to change",
        "lengthNoteZh": "2027 美國公開賽設定，可能調整",
        "designer": "Jack Neville, Douglas Grant",
        "designerZh": "傑克·內維爾、道格拉斯·格蘭特",
        "introEn": (
            "Pebble Beach Golf Links runs along California's Monterey coast and is open to the public. "
            "It hosts the US Open for the seventh time in 2027."
        ),
        "introZh": "圓石灘高爾夫球場沿加州蒙特雷海岸展開，是一般球友也能預約的公眾球場。2027 年第 7 次舉辦美國公開賽。",
        "wiki": "Pebble Beach Golf Links",
        "sourceUrl": "https://en.wikipedia.org/wiki/Pebble_Beach_Golf_Links",
    },
    "golf-crs-st-andrews": {
        "name": "Old Course at St Andrews",
        "nameZh": "聖安德魯斯老球場",
        "city": "St Andrews",
        "cityZh": "聖安德魯斯",
        "country": "GB",
        "lat": 56.343,
        "lng": -2.803,
        "opened": None,
        "openedUnknown": True,
        "openedLabelEn": "Early 15th century (no single date)",
        "openedLabelZh": "15 世紀初（無單一啟用年份）",
        "eventHereSince": 1873,
        "par": 72,
        "lengthYards": 7445,
        "lengthNoteEn": "2027 Open setup",
        "lengthNoteZh": "2027 英國公開賽設定",
        "designer": "Evolved over centuries; Old Tom Morris shaped the modern layout",
        "designerZh": "歷經數百年演變；老湯姆·莫里斯奠定現代格局",
        "introEn": (
            "The Old Course at St Andrews in Scotland is known as the home of golf, a public links played since the early 15th century. "
            "The 155th Open returns here in 2027."
        ),
        "introZh": "蘇格蘭的聖安德魯斯老球場素有「高爾夫故鄉」之稱，是 15 世紀初就有人打球的公共林克斯球場。2027 年第 155 屆英國公開賽重返此地。",
        "wiki": "Old Course at St Andrews",
        "sourceUrl": "https://en.wikipedia.org/wiki/Old_Course_at_St_Andrews",
    },
    "golf-crs-memorial-park": {
        "name": "Memorial Park Golf Course",
        "nameZh": "紀念公園高爾夫球場",
        "city": "Houston",
        "cityZh": "休士頓",
        "country": "US",
        "lat": 29.7648,
        "lng": -95.441,
        "opened": 1936,
        "eventHereSince": 2026,
        "par": 72,
        "lengthYards": 6811,
        "lengthNoteEn": "2026 Chevron Championship setup",
        "lengthNoteZh": "2026 雪佛龍錦標賽設定",
        "designer": "John Bredemus; Tom Doak (2019 renovation)",
        "designerZh": "約翰·布雷迪馬斯；湯姆·多克（2019 改造）",
        "introEn": (
            "Memorial Park is Houston's city-owned course inside a large urban park. "
            "It became the home of the Chevron Championship in 2026."
        ),
        "introZh": "紀念公園高爾夫球場是休士頓的市立公眾球場，位在大型都會公園裡。2026 年起成為雪佛龍錦標賽的舉辦地。",
        "wiki": "Memorial Park, Houston",
        "sourceUrl": "https://en.wikipedia.org/wiki/Memorial_Park_Golf_Course",
    },
    "golf-crs-inverness": {
        "name": "Inverness Club",
        "nameZh": "因弗內斯俱樂部",
        "city": "Toledo",
        "cityZh": "托雷多",
        "country": "US",
        "lat": 41.6464,
        "lng": -83.6503,
        "opened": 1903,
        "eventHereSince": 2027,
        "par": 71,
        "lengthYards": 6916,
        "lengthNoteEn": "2027 US Women's Open setup, subject to change",
        "lengthNoteZh": "2027 美國女子公開賽設定，可能調整",
        "designer": "Donald Ross; Andrew Green (restoration)",
        "designerZh": "唐納德·羅斯；安德魯·格林（修復）",
        "introEn": (
            "Inverness Club in Toledo, Ohio, is a Donald Ross design with a long championship history. "
            "It hosts its first US Women's Open in 2027."
        ),
        "introZh": "因弗內斯俱樂部位於俄亥俄州，是唐納德·羅斯設計的歷史名場。2027 年首次舉辦美國女子公開賽。",
        "wiki": "Inverness Club",
        "sourceUrl": "https://en.wikipedia.org/wiki/Inverness_Club",
    },
    "golf-crs-congressional": {
        "name": "Congressional Country Club Blue Course",
        "nameZh": "國會鄉村俱樂部藍球場",
        "city": "Bethesda",
        "cityZh": "貝塞斯達",
        "country": "US",
        "lat": 38.996,
        "lng": -77.177,
        "opened": 1924,
        "eventHereSince": 2022,
        "par": 72,
        "lengthYards": 7820,
        "lengthNoteEn": "back tees; the 2022 Women's PGA setup was 6,894 yards",
        "lengthNoteZh": "最後方發球臺；2022 女子 PGA 賽事為 6,894 碼",
        "designer": "Devereux Emmet; Andrew Green (2019–21 rebuild)",
        "designerZh": "德弗羅·埃米特；安德魯·格林（2019–21 改造）",
        "introEn": (
            "The Blue Course at Congressional Country Club in Bethesda, near Washington, has staged US Opens and other major championships. "
            "The KPMG Women's PGA Championship returns in 2027."
        ),
        "introZh": "國會鄉村俱樂部藍球場位在華府近郊的貝塞斯達，舉辦過美國公開賽等多項大賽。2027 年 KPMG 女子 PGA 錦標賽重返此地。",
        "wiki": "Congressional Country Club",
        "sourceUrl": "https://en.wikipedia.org/wiki/Congressional_Country_Club",
    },
    "golf-crs-evian": {
        "name": "Evian Resort Golf Club",
        "nameZh": "愛維養度假村高爾夫俱樂部",
        "city": "Évian-les-Bains",
        "cityZh": "埃維昂萊班",
        "country": "FR",
        "lat": 46.3933,
        "lng": 6.5689,
        "opened": 1904,
        "eventHereSince": 1994,
        "par": 71,
        "lengthYards": 6479,
        "lengthNoteEn": "2026 championship setup",
        "lengthNoteZh": "2026 賽事設定",
        "designer": "Willie Park Jr; Cabell Robinson (1988–90 redesign)",
        "designerZh": "小威利·帕克；卡貝爾·羅賓森（1988–90 改造）",
        "introEn": (
            "Evian Resort Golf Club looks down on Lake Geneva from the French side of the Alps. "
            "It stages the Amundi Evian Championship, the only major in continental Europe."
        ),
        "introZh": "愛維養度假村高爾夫俱樂部依傍阿爾卑斯山、俯瞰日內瓦湖。這裡舉辦歐陸唯一的大賽：阿蒙迪愛維養錦標賽。",
        "wiki": "Evian Resort Golf Club",
        "sourceUrl": "https://en.wikipedia.org/wiki/Evian_Resort_Golf_Club",
    },
    "golf-crs-royal-st-georges": {
        "name": "Royal St George's Golf Club",
        "nameZh": "皇家聖喬治高爾夫俱樂部",
        "city": "Sandwich",
        "cityZh": "桑威奇",
        "country": "GB",
        "lat": 51.274,
        "lng": 1.367,
        "opened": 1887,
        "eventHereSince": 2027,
        "par": 70,
        "lengthYards": 6630,
        "lengthNoteEn": "2027 AIG Women's Open setup; 7,204 yards from the Open tees",
        "lengthNoteZh": "2027 AIG 女子公開賽設定；男子公開賽發球臺 7,204 碼",
        "designer": "Laidlaw Purves",
        "designerZh": "雷德洛·珀維斯",
        "introEn": (
            "Royal St George's in Sandwich is a classic Kent links among the dunes. "
            "In 2027 it stages its first AIG Women's Open."
        ),
        "introZh": "皇家聖喬治高爾夫俱樂部是英格蘭肯特郡桑威奇的經典沙丘林克斯球場。2027 年首次舉辦 AIG 英國女子公開賽。",
        "wiki": "Royal St George's Golf Club",
        "sourceUrl": "https://en.wikipedia.org/wiki/Royal_St_George%27s_Golf_Club",
    },
    "golf-crs-tpc-sawgrass": {
        "name": "TPC Sawgrass Stadium Course",
        "nameZh": "TPC鋸齒草球場",
        "city": "Ponte Vedra Beach",
        "cityZh": "龐特維德拉海灘",
        "country": "US",
        "lat": 30.198,
        "lng": -81.394,
        "opened": 1980,
        "eventHereSince": 1982,
        "par": 72,
        "lengthYards": 7352,
        "lengthNoteEn": "2027 Players setup",
        "lengthNoteZh": "2027 球員錦標賽設定",
        "designer": "Pete Dye, Alice Dye",
        "designerZh": "皮特·戴、愛麗絲·戴",
        "introEn": (
            "TPC Sawgrass in Ponte Vedra Beach, Florida, is home to the island green at the 17th and to The Players Championship. "
            "The PGA Tour has its headquarters here."
        ),
        "introZh": "TPC鋸齒草球場位於佛羅里達州龐特維德拉海灘，第 17 洞的島果嶺聞名全球。這裡是球員錦標賽的固定舞台，也是 PGA Tour 總部所在。",
        "wiki": "TPC at Sawgrass",
        "sourceUrl": "https://en.wikipedia.org/wiki/TPC_at_Sawgrass",
    },
    "golf-crs-adare-manor": {
        "name": "Adare Manor",
        "nameZh": "阿代爾莊園",
        "city": "Adare",
        "cityZh": "阿代爾",
        "country": "IE",
        "lat": 52.5639,
        "lng": -8.7786,
        "opened": 1995,
        "eventHereSince": 2027,
        "par": 72,
        "lengthYards": 7509,
        "lengthNoteEn": "championship length",
        "lengthNoteZh": "錦標賽長度",
        "designer": "Robert Trent Jones Sr; Tom Fazio (2016–18 rebuild)",
        "designerZh": "老羅伯特·特倫特·瓊斯；湯姆·法齊奧（2016–18 重建）",
        "introEn": (
            "The Golf Course at Adare Manor wraps around a neo-Gothic manor beside the River Maigue in County Limerick. "
            "It hosts the 2027 Ryder Cup."
        ),
        "introZh": "阿代爾莊園位於愛爾蘭利默里克郡梅格河畔，球場環繞新哥德式莊園。2027 年在此舉辦萊德盃。",
        "wiki": "Adare Manor",
        "sourceUrl": "https://en.wikipedia.org/wiki/Adare_Manor",
    },
}
