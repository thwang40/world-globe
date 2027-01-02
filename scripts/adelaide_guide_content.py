#!/usr/bin/env python3
"""Adelaide city travel guide content for World Globe Explorer (EN + zh-TW).
All facts verified from official sources on 2027-01-02 (see scripts/adelaide_claims.md).
"""

CHECKED = "2027-01-02"


def T(v: str) -> dict:
    return {"t": "text", "v": v}


def L(v: str, url: str, checked: str = CHECKED) -> dict:
    return {"t": "link", "v": v, "url": url, "checked": checked}


def P(en: list, zh: list) -> dict:
    return {"type": "p", "segments": {"en": en, "zh": zh}}


def IMG(
    src: str,
    caption_en: str,
    caption_zh: str,
    source_url: str,
    source_title_en: str,
    source_title_zh: str,
    captured: str = CHECKED,
) -> dict:
    return {
        "type": "image",
        "src": f"img/cities/adelaide/{src}",
        "captionEn": caption_en,
        "captionZh": caption_zh,
        "sourceUrl": source_url,
        "sourceTitleEn": source_title_en,
        "sourceTitleZh": source_title_zh,
        "captured": captured,
    }


def CARD(
    title_en: str,
    title_zh: str,
    photo_src: str,
    photo_cap_en: str,
    photo_cap_zh: str,
    photo_url: str,
    photo_credit_en: str,
    photo_credit_zh: str,
    en: list,
    zh: list,
    pin_id: str | None = None,
) -> dict:
    card = {
        "type": "card",
        "titleEn": title_en,
        "titleZh": title_zh,
        "photos": [
            {
                "src": f"img/cities/adelaide/{photo_src}",
                "captionEn": photo_cap_en,
                "captionZh": photo_cap_zh,
                "sourceUrl": photo_url,
                "sourceTitleEn": photo_credit_en,
                "sourceTitleZh": photo_credit_zh,
                "captured": CHECKED,
            }
        ],
        "segments": {"en": en, "zh": zh},
    }
    if pin_id:
        card["pinId"] = pin_id
    return card


def SRC(title_en: str, title_zh: str, url: str, checked: str = CHECKED) -> dict:
    return {"titleEn": title_en, "titleZh": title_zh, "url": url, "checked": checked}


URL_ADL_AIRLINES = "https://adelaideairport.com.au/airlines/"
URL_ADL_CX = "https://adelaideairport.com.au/news/cathay-pacific-returns-to-south-australia"
URL_ETA = "https://immi.homeaffairs.gov.au/help-text/eta/pages/en/information.aspx"
URL_ADL_ARRIVALS = "https://adelaideairport.com.au/arrivals/"
URL_ADL_BUS = "https://adelaideairport.com.au/arrivals/departing-by-public-transport/"
URL_METRO_BUS = "https://www.adelaidemetro.com.au/plan-a-trip/visiting-adelaide/adelaide-airport-bus"
URL_METRO_FARES = "https://www.adelaidemetro.com.au/fares-and-passes/adelaide-metro-fares"
URL_METRO_FARES_2026 = "https://www.adelaidemetro.com.au/about-us/news/news-items/2026/public-transport-fares-are-changing-this-october"
URL_METRO_CC = "https://www.adelaidemetro.com.au/plan-a-trip/free-and-special-transport/city-connector"
URL_METRO_VISIT = "https://www.adelaidemetro.com.au/visiting-adelaide"
URL_AGSA = "https://www.agsa.sa.gov.au/visit/"
URL_SAMUSEUM = "https://www.samuseum.sa.gov.au/visit/plan-your-visit/opening-times-location"
URL_SLSA = "https://www.slsa.sa.gov.au/visit-us"
URL_MARKET = "https://adelaidecentralmarket.com.au/trading-hours/"
URL_BOTANIC = "https://www.botanicgardens.sa.gov.au/visit/adelaide-botanic-garden"
URL_OVAL = "https://www.adelaideoval.com.au/"
URL_GLENELG = "https://southaustralia.com/destinations/adelaide/places/glenelg"
URL_HAHNDORF = "https://southaustralia.com/guides/the-ultimate-guide-to-hahndorf"
URL_BAROSSA = "https://www.barossa.com/"
URL_MCLAREN = "https://mclarenvale.info/"
URL_SEALINK = "https://www.sealink.com.au/kangaroo-island/"
URL_FLINDERS = "https://www.parks.sa.gov.au/park-management/new-in-sa-national-parks/flinders-chase-national-park-visitor-centre/visiting-flinders-chase-national-park"
URL_LOFTY = "https://www.parks.sa.gov.au/insider-tips/best-city-views-adelaide-national-parks"
URL_VILIS = "https://www.vilis.com/"
URL_FRUCHOCS = "https://www.fruchocs.com.au/collections/fruchocs"
URL_HAIGHS = "https://www.haighschocolates.com.au/"
URL_COOPERS = "https://coopers.com.au/pages/our-story"
URL_BALFOURS = "https://www.balfours.com.au/our-story/"


GUIDE = {
    "id": "adelaide",
    "countryId": "AU",
    "name": "Adelaide",
    "nameZh": "阿德萊德",
    "lat": -34.9285,
    "lng": 138.6007,
    "video": {
        "src": "video/cities/adelaide-intro.mp4",
        "poster": "video/cities/adelaide-intro.jpg",
        "titleZh": "3 分鐘看懂阿德萊德",
        "titleEn": "Adelaide in 3 minutes",
        "durationSec": 193,
        "creditsZh": (
            "旁白：繁體中文語音合成（zh-TW-HsiaoChenNeural）。照片來自 Wikimedia Commons："
            "阿德萊德天際線、南澳州立圖書館、南澳博物館與中央市場 Yu Chu Chin（CC BY-SA 4.0）、"
            "阿德萊德機場 Luke848（CC0）、阿德萊德植物園 Ashton 29（CC BY-SA 4.0）、"
            "阿德萊德橢圓球場 DXR（CC BY-SA 4.0）、格萊內爾格 Luke Anderson（CC BY-SA 2.0）、"
            "輕軌 Normangerman（Public domain）、漢多夫 Yeti Hunter（CC BY-SA 3.0）、"
            "袋鼠島神奇岩石 Bernard Gagnon（CC BY-SA 4.0）、豌豆湯肉派（Public domain）、"
            "Farmers Union 冰咖啡 Industrialerror（CC0）、Haigh's 巧克力 Nicole Kearney（CC BY-SA 4.0）、"
            "青蛙蛋糕與吉欽納麵包 Bilby（CC BY-SA 3.0）、生蠔 Edsel Little（CC BY-SA 2.0）、"
            "希臘捲餅 Antonio Fajardo i López（CC BY-SA 3.0）、Coopers 啤酒 calflier001（CC BY-SA 2.0）、"
            "巴羅莎葡萄園 Tanunda（CC BY-SA 3.0）、德式豬腳 Erich Ferdinand（CC BY 2.0）。"
            "截圖來源：各官方網站。"
        ),
        "creditsEn": (
            "Narration: Traditional Chinese text-to-speech (zh-TW-HsiaoChenNeural). Photos from Wikimedia Commons: "
            "Adelaide skyline, State Library of SA, SA Museum and Central Market by Yu Chu Chin (CC BY-SA 4.0), "
            "Adelaide Airport by Luke848 (CC0), Adelaide Botanic Garden by Ashton 29 (CC BY-SA 4.0), "
            "Adelaide Oval by DXR (CC BY-SA 4.0), Glenelg by Luke Anderson (CC BY-SA 2.0), "
            "tram by Normangerman (Public domain), Hahndorf by Yeti Hunter (CC BY-SA 3.0), "
            "Remarkable Rocks by Bernard Gagnon (CC BY-SA 4.0), pie floater (Public domain), "
            "Farmers Union Iced Coffee by Industrialerror (CC0), Haigh's chocolate by Nicole Kearney (CC BY-SA 4.0), "
            "frog cakes and Kitchener bun by Bilby (CC BY-SA 3.0), oysters by Edsel Little (CC BY-SA 2.0), "
            "gyros by Antonio Fajardo i López (CC BY-SA 3.0), Coopers Pale Ale by calflier001 (CC BY-SA 2.0), "
            "Barossa vineyards (CC BY-SA 3.0), Schweinshaxe by Erich Ferdinand (CC BY 2.0). "
            "Screenshots: official websites."
        ),
    },
    "sections": [
        # ── 1. From Taiwan to Adelaide ──
        {
            "id": "from-taiwan",
            "titleEn": "From Taiwan to Adelaide",
            "titleZh": "從台灣到阿德萊德",
            "blocks": [
                P(
                    [
                        T("There are no regular nonstop passenger flights between Taiwan (TPE) and Adelaide (ADL). Adelaide Airport’s international carrier lineup is anchored by Asian and Middle Eastern hub airlines rather than Taiwanese carriers "),
                        L("Adelaide Airport airlines", URL_ADL_AIRLINES),
                        T(", so travellers from Taiwan fly one-stop via an Asian hub or an Australian east-coast gateway."),
                    ],
                    [
                        T("目前台灣（桃園 TPE）與阿德萊德（ADL）之間沒有定期直飛客運航班。阿德萊德機場的國際航線以亞洲及中東轉運航空為主 "),
                        L("阿德萊德機場航空公司清單", URL_ADL_AIRLINES),
                        T("，從台灣出發最實際的做法是經亞洲樞紐或澳洲東岸城市轉機一次。"),
                    ],
                ),
                P(
                    [
                        T("The smoothest single-ticket Asian-hub options are Singapore Airlines via Singapore (TPE–SIN–ADL) and Malaysia Airlines via Kuala Lumpur (TPE–KUL–ADL), both flying directly into Adelaide "),
                        L("Adelaide Airport airlines", URL_ADL_AIRLINES),
                        T(". Cathay Pacific also reinstated seasonal nonstop Hong Kong–Adelaide A350-900 flights three times a week during the southern summer "),
                        L("Cathay Pacific return", URL_ADL_CX),
                        T(", giving Taiwan travellers another convenient one-stop connection via Hong Kong."),
                    ],
                    [
                        T("最順暢的亞洲單一轉機選擇，包括新加坡航空經新加坡樟宜（TPE–SIN–ADL）以及馬來西亞航空經吉隆坡（TPE–KUL–ADL），兩者皆有直飛阿德萊德班機 "),
                        L("阿德萊德機場航空公司清單", URL_ADL_AIRLINES),
                        T("。國泰航空亦於南半球夏季復飛香港直飛阿德萊德每週三班 A350-900 季節航班 "),
                        L("國泰復飛公告", URL_ADL_CX),
                        T("，提供台灣旅客經香港銜接的另一個選項。"),
                    ],
                ),
                P(
                    [
                        T("Alternatively, fly from Taipei to Sydney (SYD), Melbourne (MEL), or Brisbane (BNE) on China Airlines, EVA Air, or Starlux, then transfer to a frequent domestic leg into Adelaide on Qantas, Virgin Australia, or Jetstar "),
                        L("Adelaide Airport airlines", URL_ADL_AIRLINES),
                        T(". Because you clear Australian immigration and customs at your first Australian port of entry, allow at least 2.5 to 3 hours for an international-to-domestic connection."),
                    ],
                    [
                        T("若偏好台籍航空，也可先搭中華航空、長榮航空或星宇航空飛往雪梨（SYD）、墨爾本（MEL）或布里斯本（BNE），再轉乘澳洲航空（Qantas）、維珍澳洲（Virgin Australia）或捷星（Jetstar）國內線前往阿德萊德 "),
                        L("阿德萊德機場航空公司清單", URL_ADL_AIRLINES),
                        T("。由於須在首個抵達的澳洲機場辦理入境與領取託運行李，國際轉國內線建議預留至少 2.5 至 3 小時。"),
                    ],
                ),
                P(
                    [
                        T("South Australia uses a half-hour time zone: Australian Central Daylight Time (ACDT, UTC+10:30, 2.5 hours ahead of Taipei) from the first Sunday in October to the first Sunday in April, and Australian Central Standard Time (ACST, UTC+9:30, 1.5 hours ahead of Taipei) during the southern winter. Taiwan passport holders need an Electronic Travel Authority (subclass 601), applied for in the official Australian ETA mobile app before departure "),
                        L("Home Affairs ETA", URL_ETA),
                        T("."),
                    ],
                    [
                        T("南澳採用特別的半小時時區：每年 10 月第一個週日至隔年 4 月第一個週日實施日光節約時間（ACDT，UTC+10:30），比台北快 2.5 小時；其餘冬季月份為標準時間（ACST，UTC+9:30），比台北快 1.5 小時。持中華民國護照入境澳洲須於出發前透過官方 Australian ETA 手機 App 申請電子旅遊憑證（601 簽證）"),
                        L("澳洲內政部 ETA 說明", URL_ETA),
                        T("。"),
                    ],
                ),
                IMG(
                    "flights-adl-airlines.webp",
                    "Official Adelaide Airport international airlines listing.",
                    "阿德萊德機場官網國際航空公司清單。",
                    URL_ADL_AIRLINES,
                    "Adelaide Airport — Airlines",
                    "Adelaide Airport — 航空公司清單",
                ),
                IMG(
                    "flights-cathay-adl.webp",
                    "Adelaide Airport announcement of Cathay Pacific seasonal Hong Kong–Adelaide A350-900 flights.",
                    "阿德萊德機場官網發布之國泰航空香港－阿德萊德季節性復飛公告。",
                    URL_ADL_CX,
                    "Adelaide Airport — Cathay Pacific returns",
                    "Adelaide Airport — 國泰航空復飛公告",
                ),
                IMG(
                    "flights-eta-homeaffairs.webp",
                    "Australian Department of Home Affairs official ETA (subclass 601) application guidance.",
                    "澳洲內政部官網 ETA 電子旅遊憑證（601 簽證）申請說明。",
                    URL_ETA,
                    "Department of Home Affairs — ETA",
                    "澳洲內政部 — ETA 說明頁",
                ),
            ],
            "sources": [
                SRC("Adelaide Airport — Airlines", "Adelaide Airport — 航空公司清單", URL_ADL_AIRLINES),
                SRC("Adelaide Airport — Cathay Pacific returns to South Australia", "Adelaide Airport — 國泰航空復飛南澳公告", URL_ADL_CX),
                SRC("Department of Home Affairs — ETA information", "澳洲內政部 — ETA 電子旅遊憑證說明", URL_ETA),
            ],
        },

        # ── 2. Adelaide Airport (ADL) ──
        {
            "id": "airport",
            "titleEn": "Adelaide Airport (ADL)",
            "titleZh": "阿德萊德機場 (ADL)",
            "blocks": [
                P(
                    [
                        T("Adelaide Airport (ADL) sits only about 6 km west of the city centre and operates a single integrated terminal for both international and domestic flights. Unlike multi-terminal hubs in Sydney or Melbourne, international arrivals, domestic gates, baggage claim, and ground transport are all under one roof, making walking transfers straightforward "),
                        L("Adelaide Airport arrivals", URL_ADL_ARRIVALS),
                        T("."),
                    ],
                    [
                        T("阿德萊德機場（ADL）距離市中心西側僅約 6 公里，國際線與國內線集中在同一座主航廈內運作。不同於雪梨或墨爾本的多航廈配置，國際抵達、國內登機門、行李提領與地面交通都在同一建築內，步行轉乘與動線非常單純 "),
                        L("阿德萊德機場抵達資訊", URL_ADL_ARRIVALS),
                        T("。"),
                    ],
                ),
                P(
                    [
                        T("On-site car rental desks sit on the ground floor directly beside baggage claim, with vehicle pick-up a short walk away in Terminal Car Park P1 "),
                        L("Adelaide Airport arrivals", URL_ADL_ARRIVALS),
                        T(". Because the airport is close to residential suburbs, a nighttime curfew restricts standard jet flights between 11:00 pm and 6:00 am, so most international arrivals and departures cluster during daytime and evening hours."),
                    ],
                    [
                        T("各大租車櫃檯位於航廈一樓行李提領區旁，領完行李後步行一小段即可到第一航廈停車場（P1）取車 "),
                        L("阿德萊德機場抵達資訊", URL_ADL_ARRIVALS),
                        T("。由於機場緊鄰住宅區，每晚 23:00 至隔日清晨 06:00 實施宵禁，大多數國際班機集中在白天與傍晚起降。"),
                    ],
                ),
                IMG(
                    "airport-terminal-photo.webp",
                    "Adelaide Airport terminal and aircraft apron.",
                    "阿德萊德機場主航廈與機坪實景。",
                    "https://commons.wikimedia.org/wiki/File:Adelaide_International_Airport_1.jpg",
                    "Wikimedia Commons: Luke848 (CC0)",
                    "Wikimedia Commons：Luke848（CC0）",
                ),
                IMG(
                    "airport-arrivals.webp",
                    "Adelaide Airport official arrivals page showing car rental, taxi/rideshare, and bus connections.",
                    "阿德萊德機場官網抵達頁面，彙整租車、計程車與公車資訊。",
                    URL_ADL_ARRIVALS,
                    "Adelaide Airport — Arrivals",
                    "Adelaide Airport — 抵達資訊頁",
                ),
            ],
            "sources": [
                SRC("Adelaide Airport — Arriving at Adelaide Airport", "Adelaide Airport — 抵達資訊", URL_ADL_ARRIVALS),
            ],
        },

        # ── 3. Airport to City Centre ──
        {
            "id": "airport-to-city",
            "titleEn": "Airport to City Centre",
            "titleZh": "機場到市中心",
            "blocks": [
                P(
                    [
                        T("Adelaide has no airport rail link or SkyBus "),
                        L("Adelaide Metro airport bus", URL_METRO_BUS),
                        T(". The easiest public-transport option is Adelaide Metro bus routes J1 and J2, which run directly between Stop 10 on Sir Richard Williams Avenue (a 2–5 minute walk from the terminal, with a luggage trolley park beside the shelter) and the Adelaide CBD "),
                        L("Adelaide Airport bus guide", URL_ADL_BUS),
                        T("."),
                    ],
                    [
                        T("阿德萊德沒有機場火車或 SkyBus "),
                        L("Adelaide Metro 機場公車說明", URL_METRO_BUS),
                        T("。搭大眾運輸進市區最省錢方便的方式，是走出航廈步行約 2 至 5 分鐘到 Sir Richard Williams Avenue 的 10 號站牌（站牌旁設有行李推車停放區），搭乘 Adelaide Metro 的 J1 或 J2 公車直達市中心 "),
                        L("阿德萊德機場公車指南", URL_ADL_BUS),
                        T("。"),
                    ],
                ),
                P(
                    [
                        T("Airport buses charge standard Adelaide Metro fares — no airport surcharge: A$4.75 peak or A$2.70 off-peak using Tap and Pay (Visa, Mastercard, American Express, or smart device), a rechargeable metroCARD (sold at the Stop 10 vending machine), or the Buy & Go app "),
                        L("Adelaide Metro airport bus", URL_METRO_BUS),
                        T(". If you have heavy luggage or are travelling in a group, taxis and rideshare services (Uber, DiDi) depart from the dedicated rank outside the terminal and reach the CBD in roughly 15–20 minutes depending on traffic "),
                        L("Adelaide Airport arrivals", URL_ADL_ARRIVALS),
                        T("."),
                    ],
                    [
                        T("機場公車直接比照一般市區票價、不另收機場附加費：刷信用卡／手機感應（Tap and Pay，支援 Visa、Mastercard、American Express）、metroCARD（10 號站牌設有售票機）或 Buy & Go App，尖峰為 A$4.75、離峰 A$2.70 "),
                        L("Adelaide Metro 機場公車說明", URL_METRO_BUS),
                        T("。若攜帶大型行李或多人同行，可直接於航廈外專屬乘車區搭計程車或叫車（Uber、DiDi），視路況約 15 至 20 分鐘即可抵達市中心 "),
                        L("阿德萊德機場抵達資訊", URL_ADL_ARRIVALS),
                        T("。"),
                    ],
                ),
                IMG(
                    "transfer-airport-bus.webp",
                    "Adelaide Airport official bus page detailing J1 and J2 departures from Stop 10.",
                    "阿德萊德機場官網公車指南，說明 10 號站牌 J1 與 J2 路線。",
                    URL_ADL_BUS,
                    "Adelaide Airport — Public transport",
                    "Adelaide Airport — 大眾運輸頁",
                ),
                IMG(
                    "transfer-metro-airport-bus.webp",
                    "Adelaide Metro official airport bus page confirming standard A$4.75 peak / A$2.70 off-peak fares and Tap and Pay.",
                    "Adelaide Metro 官網機場公車頁面，確認比照一般票價與信用卡感應付費。",
                    URL_METRO_BUS,
                    "Adelaide Metro — Airport bus",
                    "Adelaide Metro — 機場公車頁",
                ),
            ],
            "sources": [
                SRC("Adelaide Airport — Leaving by public transport", "Adelaide Airport — 搭公車離開機場", URL_ADL_BUS),
                SRC("Adelaide Metro — Adelaide Airport bus", "Adelaide Metro — 機場公車說明", URL_METRO_BUS),
                SRC("Adelaide Airport — Arrivals", "Adelaide Airport — 抵達與計程車資訊", URL_ADL_ARRIVALS),
            ],
        },

        # ── 4. Must-see Sights ──
        {
            "id": "sights",
            "titleEn": "Must-see Sights",
            "titleZh": "必去景點",
            "blocks": [
                P(
                    [
                        T("Adelaide’s compact square-mile grid makes exploring effortless. Start on North Terrace, the tree-lined cultural boulevard where the Art Gallery of South Australia "),
                        L("AGSA", URL_AGSA),
                        T(", the five-floor South Australian Museum (open daily 10:00 am–5:00 pm except Christmas Day and Good Friday) "),
                        L("SA Museum", URL_SAMUSEUM),
                        T(", and the State Library of South Australia’s Victorian-era Mortlock Chamber "),
                        L("State Library of SA", URL_SLSA),
                        T(" sit side by side."),
                    ],
                    [
                        T("阿德萊德市中心採工整棋盤式規劃，步行探索十分輕鬆。市區精華集中在綠樹成蔭的北露台（North Terrace）文化大道：南澳美術館（AGSA）"),
                        L("南澳美術館", URL_AGSA),
                        T("、五層樓高的南澳博物館（每日 10:00–17:00 開放，耶誕節與耶穌受難日休館）"),
                        L("南澳博物館", URL_SAMUSEUM),
                        T("，以及南澳州立圖書館華麗的維多利亞式摩洛克廳（Mortlock Chamber）"),
                        L("南澳州立圖書館", URL_SLSA),
                        T("緊鄰相連，半天到一天就能從容走完。"),
                    ],
                ),
                P(
                    [
                        T("Continue east along North Terrace into the 50-hectare Adelaide Botanic Garden "),
                        L("Botanic Gardens of SA", URL_BOTANIC),
                        T(", or cross the River Torrens footbridge to Adelaide Oval for cricket, AFL matches, and stadium tours "),
                        L("Adelaide Oval", URL_OVAL),
                        T(". In the city’s southwest, Adelaide Central Market trades Tuesday to Saturday (closed Sunday and Monday, with Friday evening trading until 9:00 pm) "),
                        L("Central Market hours", URL_MARKET),
                        T(". For the coast, ride the tram west to Glenelg Beach and stroll Jetty Road "),
                        L("Glenelg", URL_GLENELG),
                        T("."),
                    ],
                    [
                        T("沿北露台往東可步入佔地 50 公頃的阿德萊德植物園 "),
                        L("阿德萊德植物園", URL_BOTANIC),
                        T("；往北跨越托倫斯河步行橋即達阿德萊德橢圓球場（Adelaide Oval），能欣賞板球、澳式足球賽事或參加導覽 "),
                        L("阿德萊德橢圓球場", URL_OVAL),
                        T("。市區西南側的阿德萊德中央市場每週二至週六營業（週五開至 21:00，週日與週一休市）"),
                        L("中央市場營業時間", URL_MARKET),
                        T("。想看海吹風，從市區搭輕軌即可直達格萊內爾格海灘（Glenelg）與熱鬧的碼頭路 "),
                        L("格萊內爾格介紹", URL_GLENELG),
                        T("。"),
                    ],
                ),
                P(
                    [
                        T("Beyond the city, South Australia’s day trips are world-class: drive less than 30 minutes into the Adelaide Hills for Hahndorf, Australia’s oldest surviving German settlement "),
                        L("Hahndorf guide", URL_HAHNDORF),
                        T(", and sweeping city views from Mount Lofty Summit "),
                        L("Adelaide Hills parks", URL_LOFTY),
                        T(". Wine lovers can head north to the Barossa Valley "),
                        L("Barossa", URL_BAROSSA),
                        T(" or south to McLaren Vale "),
                        L("McLaren Vale", URL_MCLAREN),
                        T(". With two or more days, take the SeaLink ferry from Cape Jervis to Kangaroo Island for wildlife and Remarkable Rocks in Flinders Chase National Park "),
                        L("SeaLink Kangaroo Island", URL_SEALINK),
                        T(" "),
                        L("Flinders Chase", URL_FLINDERS),
                        T("."),
                    ],
                    [
                        T("郊區一日遊同樣精彩：開車不到 30 分鐘進入阿德萊德山，可造訪澳洲現存最古老的德國移民小鎮漢多夫（Hahndorf）"),
                        L("漢多夫官方指南", URL_HAHNDORF),
                        T("，並登上洛夫蒂山頂（Mount Lofty Summit）俯瞰全城與海灣 "),
                        L("南澳國家公園觀景推薦", URL_LOFTY),
                        T("。喜愛葡萄酒的旅客可往北探訪巴羅莎酒鄉（Barossa Valley）"),
                        L("巴羅莎官網", URL_BAROSSA),
                        T("，或往南走訪麥克拉倫谷（McLaren Vale）"),
                        L("麥克拉倫谷官網", URL_MCLAREN),
                        T("。若行程有兩天以上，推薦從傑維斯角搭 SeaLink 渡輪前往袋鼠島，探訪福林德斯蔡斯國家公園的神奇岩石與野生動物 "),
                        L("SeaLink 袋鼠島渡輪", URL_SEALINK),
                        T(" "),
                        L("福林德斯蔡斯國家公園", URL_FLINDERS),
                        T("。"),
                    ],
                ),
                IMG(
                    "sight-samuseum.webp",
                    "South Australian Museum official opening times (daily 10 am–5 pm) and North Terrace location.",
                    "南澳博物館官網開放時間（每日 10:00–17:00）與北露台位置說明。",
                    URL_SAMUSEUM,
                    "South Australian Museum — Opening times",
                    "南澳博物館 — 開放時間頁",
                ),
                IMG(
                    "sight-central-market.webp",
                    "Adelaide Central Market official weekly trading hours (Tuesday–Saturday).",
                    "阿德萊德中央市場官網每週常態營業時間表（週二至週六）。",
                    URL_MARKET,
                    "Adelaide Central Market — Trading hours",
                    "阿德萊德中央市場 — 營業時間頁",
                ),
                IMG(
                    "sight-botanic-garden.webp",
                    "Adelaide Botanic Garden official visitor page.",
                    "阿德萊德植物園官網參觀資訊頁。",
                    URL_BOTANIC,
                    "Botanic Gardens of South Australia",
                    "南澳植物園官網",
                ),
                IMG(
                    "sight-barossa.webp",
                    "Official Barossa wine region tourism site.",
                    "巴羅莎酒鄉官方旅遊網站。",
                    URL_BAROSSA,
                    "Barossa — Official site",
                    "巴羅莎酒鄉官網",
                ),
                IMG(
                    "sight-hahndorf.webp",
                    "South Australian Tourism Commission official Hahndorf guide.",
                    "南澳旅遊局官網漢多夫德國村介紹。",
                    URL_HAHNDORF,
                    "South Australia — Hahndorf guide",
                    "南澳旅遊局 — 漢多夫指南",
                ),
                IMG(
                    "sight-kangaroo-island.webp",
                    "SeaLink official Kangaroo Island ferry booking page.",
                    "SeaLink 官網袋鼠島渡輪頁面。",
                    URL_SEALINK,
                    "SeaLink — Kangaroo Island",
                    "SeaLink — 袋鼠島渡輪",
                ),
            ],
            "sources": [
                SRC("Art Gallery of South Australia — Visit", "南澳美術館 — 參觀資訊", URL_AGSA),
                SRC("South Australian Museum — Opening times", "南澳博物館 — 開放時間", URL_SAMUSEUM),
                SRC("State Library of South Australia — Visit", "南澳州立圖書館 — 參觀資訊", URL_SLSA),
                SRC("Adelaide Central Market — Trading hours", "阿德萊德中央市場 — 營業時間", URL_MARKET),
                SRC("Adelaide Botanic Garden", "阿德萊德植物園官網", URL_BOTANIC),
                SRC("Adelaide Oval", "阿德萊德橢圓球場官網", URL_OVAL),
                SRC("South Australia — Glenelg", "南澳旅遊局 — 格萊內爾格", URL_GLENELG),
                SRC("South Australia — Hahndorf", "南澳旅遊局 — 漢多夫", URL_HAHNDORF),
                SRC("Barossa — Official site", "巴羅莎酒鄉官網", URL_BAROSSA),
                SRC("McLaren Vale — Official site", "麥克拉倫谷官網", URL_MCLAREN),
                SRC("SeaLink Kangaroo Island", "SeaLink 袋鼠島渡輪", URL_SEALINK),
                SRC("NPWS SA — Flinders Chase National Park", "南澳國家公園 — 福林德斯蔡斯", URL_FLINDERS),
            ],
        },

        # ── 5. Public Transport ──
        {
            "id": "transit",
            "titleEn": "Public Transport",
            "titleZh": "大眾運輸",
            "blocks": [
                P(
                    [
                        T("Adelaide Metro operates all metropolitan buses, trains, and trams under a single flat fare system: every validated fare covers two hours of unlimited transfers across modes "),
                        L("Adelaide Metro fares", URL_METRO_FARES),
                        T(". Under fares effective 1 October 2026, a regular metroCARD, Tap and Pay (Visa/Mastercard/Amex card or phone), or Buy & Go app singletrip costs A$4.75 peak and A$2.70 off-peak "),
                        L("October 2026 fare update", URL_METRO_FARES_2026),
                        T("."),
                    ],
                    [
                        T("Adelaide Metro 整合大阿德萊德地區的公車、火車與輕軌，採單一均一票價制度，每次刷卡感應後兩小時內可跨運具無限次免費轉乘 "),
                        L("Adelaide Metro 票價表", URL_METRO_FARES),
                        T("。依 2026 年 10 月 1 日起實施的最新票價，使用 metroCARD、信用卡／手機感應（Tap and Pay）或 Buy & Go App 單程票，一般成人尖峰為 A$4.75、離峰 A$2.70 "),
                        L("2026 年 10 月票價公告", URL_METRO_FARES_2026),
                        T("。"),
                    ],
                ),
                P(
                    [
                        T("For heavy sightseeing days, a Daytrip pass is A$12.90 (valid until 4:00 am the next morning), and a 3-Day Visitor Pass costs A$29.90 on a Visitor metroCARD (sold at the Adelaide Metro InfoCentre inside Adelaide Railway Station on North Terrace) or in the Buy & Go app "),
                        L("Visiting Adelaide", URL_METRO_VISIT),
                        T("."),
                    ],
                    [
                        T("若一天搭車次數較多，可選購一日券（Daytrip，A$12.90，效期至隔日凌晨 04:00）；連續停留三天則有 3 日遊客券（3-Day Visitor Pass，A$29.90），可直接在 Buy & Go App 購買，或至北露台阿德萊德火車站內的 Adelaide Metro 服務中心購買遊客版 metroCARD "),
                        L("Adelaide Metro 旅客指南", URL_METRO_VISIT),
                        T("。"),
                    ],
                ),
                P(
                    [
                        T("Getting around central Adelaide is largely free: the Free City Connector runs two clockwise/anticlockwise bus loops — routes 98A and 98C cover the CBD and North Adelaide seven days a week, while 99A and 99C loop the inner city on weekdays "),
                        L("City Connector", URL_METRO_CC),
                        T(". Trams are also free between South Terrace, North Terrace, and Adelaide Entertainment Centre, as well as along Jetty Road in Glenelg; you only need to validate a ticket when riding between South Terrace and Brighton Road, Glenelg "),
                        L("Visiting Adelaide", URL_METRO_VISIT),
                        T("."),
                    ],
                    [
                        T("在市中心移動更有超友善的免費服務：免費市區環線公車（City Connector）提供順時針與逆時針雙向行駛，98A／98C 涵蓋市中心與北阿德萊德且天天行駛，99A／99C 則於平日繞行核心商區 "),
                        L("免費市區環線公車", URL_METRO_CC),
                        T("。此外，輕軌從南露台（South Terrace）經北露台至阿德萊德娛樂中心全段免費，格萊內爾格海邊段同樣免收費，僅在南露台至 Brighton Road 之間乘車才須刷卡付費 "),
                        L("Adelaide Metro 旅客指南", URL_METRO_VISIT),
                        T("。"),
                    ],
                ),
                IMG(
                    "transit-fares.webp",
                    "Adelaide Metro official fare table (A$4.75 peak, A$2.70 off-peak, A$12.90 Daytrip, A$29.90 3-Day Visitor Pass).",
                    "Adelaide Metro 官網票價表（一般時段 A$4.75、優惠時段 A$2.70、一日券 A$12.90、三日遊客券 A$29.90）。",
                    URL_METRO_FARES,
                    "Adelaide Metro — Fares",
                    "Adelaide Metro — 票價表",
                ),
                IMG(
                    "transit-city-connector.webp",
                    "Adelaide Metro Free City Connector official page (98A/98C and 99A/99C loops).",
                    "Adelaide Metro 官網免費市區環線公車頁面（98A/98C 與 99A/99C）。",
                    URL_METRO_CC,
                    "Adelaide Metro — City Connector",
                    "Adelaide Metro — 免費市區環線",
                ),
                IMG(
                    "transit-visiting.webp",
                    "Adelaide Metro Visiting Adelaide page showing the free tram zone and Tap and Pay rules.",
                    "Adelaide Metro 官網旅客頁面，說明免費輕軌區間與信用卡感應規則。",
                    URL_METRO_VISIT,
                    "Adelaide Metro — Visiting Adelaide",
                    "Adelaide Metro — 旅客指南",
                ),
            ],
            "sources": [
                SRC("Adelaide Metro — Fares", "Adelaide Metro — 票價總覽", URL_METRO_FARES),
                SRC("Adelaide Metro — October 2026 fare update", "Adelaide Metro — 2026 年 10 月票價更新", URL_METRO_FARES_2026),
                SRC("Adelaide Metro — City Connector", "Adelaide Metro — 免費市區環線", URL_METRO_CC),
                SRC("Adelaide Metro — Visiting Adelaide", "Adelaide Metro — 旅客指南", URL_METRO_VISIT),
            ],
        },

        # ── 6. Must-eat Food ──
        {
            "id": "food",
            "titleEn": "Must-eat Food",
            "titleZh": "必吃美食",
            "blocks": [
                P(
                    [
                        T("South Australia has one of the most distinctive local food identities in Australia — from late-night pie floaters and cult iced coffee to century-old Adelaide chocolatiers, family-brewed ales, Barossa Shiraz, and fresh produce under the roof of Adelaide Central Market."),
                    ],
                    [
                        T("南澳擁有全澳洲最具辨識度的在地飲食文化，從深夜經典的豌豆湯肉派、國民冰咖啡，到百年歷史的阿德萊德手工巧克力、家族精釀啤酒、巴羅莎紅酒，以及阿德萊德中央市場的新鮮農產與海鮮，每一道都值得親自品嚐。"),
                    ],
                ),
                CARD(
                    "Pie Floater",
                    "豌豆湯肉派 (Pie Floater)",
                    "food-pie-floater.webp",
                    "South Australian pie floater — meat pie served in thick green pea soup.",
                    "南澳經典豌豆湯肉派，熱騰騰肉派浸在濃稠綠豌豆湯中。",
                    "https://commons.wikimedia.org/wiki/File:Pie_floater_in_Adelaide_SA.jpg",
                    "Wikimedia Commons (Public domain)",
                    "Wikimedia Commons（Public domain）",
                    [
                        T("Adelaide’s signature heritage comfort dish: a hot Australian meat pie inverted in a bowl of thick green split-pea soup and topped with tomato sauce. Look for it at 24-hour local bakeries such as Café de Vili’s "),
                        L("Vili’s Family Bakery", URL_VILIS),
                        T("."),
                    ],
                    [
                        T("南澳最具代表性的傳統平民美食：將熱呼呼的澳洲肉派放入濃稠的綠豌豆泥湯裡，再淋上番茄醬。阿德萊德在地老字號烘焙坊如 Café de Vili’s 就能輕鬆點到 "),
                        L("Vili’s 官網", URL_VILIS),
                        T("。"),
                    ],
                ),
                CARD(
                    "Farmers Union Iced Coffee",
                    "Farmers Union 冰咖啡",
                    "food-farmers-union.webp",
                    "Classic carton of Farmers Union Iced Coffee.",
                    "經典藍白紙盒裝 Farmers Union 冰咖啡。",
                    "https://commons.wikimedia.org/wiki/File:Farmers_Union_Iced_Coffee_2026.jpg",
                    "Wikimedia Commons: Industrialerror (CC0)",
                    "Wikimedia Commons：Industrialerror（CC0）",
                    [
                        T("A cult-favourite South Australian milk-coffee drink sold in every supermarket and convenience store across Adelaide — locals famously reach for its blue-and-white carton alongside a bakery pie."),
                    ],
                    [
                        T("幾乎在阿德萊德每一間超市與便利商店都看得到的南澳國民飲品，香甜滑順的咖啡牛奶口感，在地人常拿來配肉派或當作日常提神飲料。"),
                    ],
                ),
                CARD(
                    "Menz FruChocs",
                    "FruChocs 巧克力水果球",
                    "food-fruchocs-official.webp",
                    "Official Menz FruChocs product showcase.",
                    "Menz FruChocs 官方商品頁面。",
                    URL_FRUCHOCS,
                    "Menz FruChocs — Official site",
                    "Menz FruChocs 官方網站",
                    [
                        T("Iconic South Australian confectionery made of dried apricot and peach centres coated in milk chocolate, produced in Adelaide by Menz "),
                        L("Menz FruChocs", URL_FRUCHOCS),
                        T(" — an easy, lightweight souvenir to pack home."),
                    ],
                    [
                        T("南澳最具代表性的伴手禮零嘴之一，由在地品牌 Menz 製作，外層是香濃牛奶巧克力，內餡包著酸甜的杏桃與水蜜桃果心 "),
                        L("Menz FruChocs 官網", URL_FRUCHOCS),
                        T("，輕巧又適合帶回台灣分享。"),
                    ],
                ),
                CARD(
                    "Haigh’s Chocolates",
                    "Haigh's 手工巧克力",
                    "food-haighs.webp",
                    "Haigh’s signature chocolate bilby.",
                    "Haigh's 經典澳洲兔耳袋狸造型巧克力。",
                    "https://commons.wikimedia.org/wiki/File:Haighs_Easter_Bilby_Nicole_Kearney.jpg",
                    "Wikimedia Commons: Nicole Kearney (CC BY-SA 4.0)",
                    "Wikimedia Commons：Nicole Kearney（CC BY-SA 4.0）",
                    [
                        T("Australia’s oldest family-owned chocolate maker, founded in Adelaide in 1915. Visit the historic Beehive Corner flagship on Rundle Mall for truffles, chocolate frogs, and seasonal bilbies "),
                        L("Haigh’s Chocolates", URL_HAIGHS),
                        T("."),
                    ],
                    [
                        T("1915 年創立於阿德萊德的澳洲最古老家族手工巧克力品牌，位在 Rundle Mall 蜂巢角（Beehive Corner）的歷史旗艦店必逛，松露巧克力與澳洲動物造型巧克力都很受歡迎 "),
                        L("Haigh's 官網", URL_HAIGHS),
                        T("。"),
                    ],
                    pin_id="haighs-beehive",
                ),
                CARD(
                    "Barossa Valley Shiraz",
                    "巴羅莎希哈紅酒",
                    "food-barossa-wine.webp",
                    "Vineyards across the Barossa Valley near Tanunda.",
                    "巴羅莎酒鄉塔倫達周邊葡萄園風光。",
                    "https://commons.wikimedia.org/wiki/File:Tanunda.jpg",
                    "Wikimedia Commons (CC BY-SA 3.0)",
                    "Wikimedia Commons（CC BY-SA 3.0）",
                    [
                        T("South Australia produces much of Australia’s finest wine, led by bold, velvety Barossa Valley Shiraz and coastal McLaren Vale reds "),
                        L("Barossa", URL_BAROSSA),
                        T(" "),
                        L("McLaren Vale", URL_MCLAREN),
                        T(". Even without leaving the CBD, wine bars along Peel Street and Leigh Street pour top regional bottles by the glass."),
                    ],
                    [
                        T("南澳是澳洲頂級葡萄酒重鎮，以果香飽滿、口感圓潤的巴羅莎希哈（Shiraz）與麥克拉倫谷紅酒最負盛名 "),
                        L("巴羅莎官網", URL_BAROSSA),
                        T(" "),
                        L("麥克拉倫谷官網", URL_MCLAREN),
                        T("。即使沒開車進酒莊，市區 Peel Street 與 Leigh Street 的餐酒館也能單杯品飲多款南澳名釀。"),
                    ],
                    pin_id="barossa-valley",
                ),
                CARD(
                    "Coopers Beer",
                    "Coopers 精釀啤酒",
                    "food-coopers.webp",
                    "Coopers Original Pale Ale bottle and poured glass.",
                    "Coopers 經典原味淡愛爾啤酒（Original Pale Ale）。",
                    "https://commons.wikimedia.org/wiki/File:COOPERS_PALE_ALE_FROM_ADELAIDE_AUSTRALIA_IN_THE_BIER_GARDEN_SAIGON_VIETNAM_JAN_2012_(6964050205).jpg",
                    "Wikimedia Commons: calflier001 (CC BY-SA 2.0)",
                    "Wikimedia Commons：calflier001（CC BY-SA 2.0）",
                    [
                        T("Founded in Adelaide in 1862 by Thomas Cooper and still family-owned six generations later, Coopers is famed for its naturally bottle-conditioned Original Pale Ale and Sparkling Ale "),
                        L("Coopers story", URL_COOPERS),
                        T("."),
                    ],
                    [
                        T("1862 年由 Thomas Cooper 創立於阿德萊德、傳承六代的在地家族酒廠，以瓶內二次發酵的 Original Pale Ale（綠標）與 Sparkling Ale（紅標）最為經典 "),
                        L("Coopers 品牌故事", URL_COOPERS),
                        T("。"),
                    ],
                    pin_id="coopers-brewery",
                ),
                CARD(
                    "Adelaide Yiros",
                    "阿德萊德希臘捲餅 (Yiros)",
                    "food-yiros.webp",
                    "Warm pita yiros wraps filled with grilled meat, salad, and tzatziki.",
                    "熱餅皮包滿碳烤肉片、生菜與優格醬的希臘捲餅 Yiros。",
                    "https://commons.wikimedia.org/wiki/File:Pita_giros.JPG",
                    "Wikimedia Commons: Antonio Fajardo i López (CC BY-SA 3.0)",
                    "Wikimedia Commons：Antonio Fajardo i López（CC BY-SA 3.0）",
                    [
                        T("While other Australian cities call it a kebab or souvlaki, Adelaide locals swear by the yiros — warm pita loaded with spit-roasted lamb or chicken, crisp salad, garlic sauce, and often hot chips."),
                    ],
                    [
                        T("澳洲其他城市多稱 kebab 或 souvlaki，唯有阿德萊德習慣稱為 Yiros。現烤溫熱的希臘餅皮包進滿滿旋轉烤羊肉或雞肉、生菜與大蒜優格醬，是當地最受歡迎的庶民美食之一。"),
                    ],
                    pin_id="gouger-street",
                ),
                CARD(
                    "Balfours Frog Cake",
                    "青蛙蛋糕 (Frog Cake)",
                    "food-frog-cake.webp",
                    "Pink, green, and chocolate Balfours Frog Cakes.",
                    "粉紅、綠色與巧克力三款 Balfours 青蛙蛋糕。",
                    "https://commons.wikimedia.org/wiki/File:Frog_cakes.jpg",
                    "Wikimedia Commons: Bilby (CC BY-SA 3.0)",
                    "Wikimedia Commons：Bilby（CC BY-SA 3.0）",
                    [
                        T("Created by Adelaide’s Balfours Bakery (established in 1853), this whimsical sponge-and-cream cake coated in glossy fondant and shaped like a smiling frog is a recognised South Australian heritage icon "),
                        L("Balfours story", URL_BALFOURS),
                        T("."),
                    ],
                    [
                        T("由 1853 年創立於阿德萊德的老字號 Balfours 烘焙坊打造，海綿蛋糕夾鮮奶油、外層淋上亮面糖霜並做成張嘴微笑的小青蛙造型，是南澳獨具代表性的懷舊甜點 "),
                        L("Balfours 品牌故事", URL_BALFOURS),
                        T("。"),
                    ],
                ),
                CARD(
                    "Kitchener Bun",
                    "吉欽納果醬鮮奶油麵包 (Kitchener Bun)",
                    "food-kitchener-bun.webp",
                    "South Australian Kitchener bun split and filled with fresh cream and jam.",
                    "切開夾入大量鮮奶油與草莓果醬的南澳吉欽納麵包。",
                    "https://commons.wikimedia.org/wiki/File:Kitchener_bun.jpg",
                    "Wikimedia Commons: Bilby (CC BY-SA 3.0)",
                    "Wikimedia Commons：Bilby（CC BY-SA 3.0）",
                    [
                        T("A South Australian bakery staple: a soft fried sweet yeast bun dusted with sugar, split open, and generously filled with raspberry or strawberry jam and whipped cream."),
                    ],
                    [
                        T("南澳烘焙坊幾乎家家都賣的在地招牌點心：外層沾滿細糖的鬆軟炸酵母麵包，中間切開夾進厚厚一層鮮奶油與莓果果醬，香甜不膩。"),
                    ],
                ),
                CARD(
                    "Adelaide Central Market Produce & Cheese",
                    "阿德萊德中央市場農產與起司",
                    "food-central-market.webp",
                    "Adelaide Central Market’s historic brick facade on Gouger Street.",
                    "高格街旁的阿德萊德中央市場紅磚歷史立面。",
                    "https://commons.wikimedia.org/wiki/File:Adelaide_Central_Market_building_in_Adelaide,_July_2026_(028A8380).jpg",
                    "Wikimedia Commons: Yu Chu Chin (CC BY-SA 4.0)",
                    "Wikimedia Commons：Yu Chu Chin（CC BY-SA 4.0）",
                    [
                        T("More than 70 traders pack this historic market hall with South Australian cheeses, smallgoods, pastries, and fresh seasonal fruit, plus adjacent Chinatown eateries along Gouger Street "),
                        L("Central Market hours", URL_MARKET),
                        T("."),
                    ],
                    [
                        T("匯聚逾 70 家攤商的百年室內市場，從南澳職人起司、火腿臘腸、現烤麵包到當季水果應有盡有，緊鄰的高格街（Gouger Street）與唐人街也聚集各式亞洲與在地餐廳 "),
                        L("中央市場營業時間", URL_MARKET),
                        T("。"),
                    ],
                    pin_id="central-market",
                ),
                CARD(
                    "South Australian Oysters",
                    "南澳科芬灣生蠔",
                    "food-oysters.webp",
                    "Freshly shucked oysters served on ice with lemon and dipping sauces.",
                    "冰鎮現開半殼生蠔佐檸檬與醬汁。",
                    "https://commons.wikimedia.org/wiki/File:Oysters_with_mignonette_sauce_and_cocktail_sauce.jpg",
                    "Wikimedia Commons: Edsel Little (CC BY-SA 2.0)",
                    "Wikimedia Commons：Edsel Little（CC BY-SA 2.0）",
                    [
                        T("Clean, cool waters off South Australia’s Eyre Peninsula make Coffin Bay Pacific oysters prized across Australia — order them freshly shucked at Central Market seafood stalls or city wine bars."),
                    ],
                    [
                        T("南澳艾爾半島純淨冰冷的海域孕育出享譽全澳的科芬灣（Coffin Bay）生蠔，肉質飽滿清甜，在中央市場海鮮攤或市區餐酒館都能現開現吃。"),
                    ],
                    pin_id="central-market",
                ),
                CARD(
                    "Hahndorf German Pork Knuckle",
                    "漢多夫德式豬腳",
                    "food-hahndorf-pork.webp",
                    "Crispy roasted German pork knuckle (Schweinshaxe) served with dumplings and beer.",
                    "外皮酥脆的德式烤豬腳佐馬鈴薯球與啤酒。",
                    "https://commons.wikimedia.org/wiki/File:00ane_Haxen.jpg",
                    "Wikimedia Commons: Erich Ferdinand (CC BY 2.0)",
                    "Wikimedia Commons：Erich Ferdinand（CC BY 2.0）",
                    [
                        T("In the Adelaide Hills village of Hahndorf, historic pubs and German restaurants serve crackling pork knuckle, bratwurst, sauerkraut, and apple strudel "),
                        L("Hahndorf guide", URL_HAHNDORF),
                        T("."),
                    ],
                    [
                        T("來到阿德萊德山的漢多夫德國村，必點外皮酥脆的德式烤豬腳、手工香腸、酸菜與蘋果派，搭配在地啤酒或阿德萊德山白酒十分過癮 "),
                        L("漢多夫官方指南", URL_HAHNDORF),
                        T("。"),
                    ],
                    pin_id="hahndorf",
                ),
                IMG(
                    "food-haighs-official.webp",
                    "Haigh’s Chocolates official website.",
                    "Haigh's 手工巧克力官方網站。",
                    URL_HAIGHS,
                    "Haigh’s Chocolates — Official site",
                    "Haigh's 巧克力官網",
                ),
                IMG(
                    "food-coopers-official.webp",
                    "Coopers Brewery official story page (founded in Adelaide in 1862).",
                    "Coopers 精釀啤酒官網品牌故事頁（1862 年創立於阿德萊德）。",
                    URL_COOPERS,
                    "Coopers Brewery — Our story",
                    "Coopers 啤酒 — 品牌故事",
                ),
            ],
            "sources": [
                SRC("Vili’s Family Bakery", "Vili's 烘焙坊官網", URL_VILIS),
                SRC("Menz FruChocs", "Menz FruChocs 官網", URL_FRUCHOCS),
                SRC("Haigh’s Chocolates", "Haigh's 巧克力官網", URL_HAIGHS),
                SRC("Coopers Brewery — Our story", "Coopers 啤酒官網", URL_COOPERS),
                SRC("Balfours — Our story", "Balfours 烘焙坊官網", URL_BALFOURS),
            ],
        },
    ],
    "pins": [
        # Hubs
        {
            "id": "adelaide-airport",
            "nameEn": "Adelaide Airport",
            "nameZh": "阿德萊德機場",
            "lat": -34.9450,
            "lng": 138.5306,
            "summaryEn": "Single integrated international and domestic terminal 6 km west of the CBD.",
            "summaryZh": "距市中心僅約 6 公里的單一整合航廈，國際與國內線同樓轉乘。",
            "transitEn": "Adelaide Metro J1 or J2 bus from Stop 10 to the CBD (A$4.75 peak / A$2.70 off-peak), or 15–20 min by taxi.",
            "transitZh": "由 10 號站牌搭 J1 或 J2 公車直達市區（一般時段 A$4.75／優惠時段 A$2.70），或搭計程車約 15–20 分鐘。",
            "kind": "hub",
            "sectionId": "airport",
            "imageSrc": "img/cities/adelaide/airport-terminal-photo.webp",
            "officialUrl": URL_ADL_ARRIVALS,
        },
        {
            "id": "adelaide-railway-station",
            "nameEn": "Adelaide Railway Station",
            "nameZh": "阿德萊德火車站",
            "lat": -34.9212,
            "lng": 138.5973,
            "summaryEn": "Grand 1920s rail hub on North Terrace; houses the Adelaide Metro InfoCentre for Visitor metroCARDs.",
            "summaryZh": "北露台百年火車站與轉運核心，站內設有 Adelaide Metro 服務中心可買遊客版 metroCARD。",
            "transitEn": "Free tram zone right outside on North Terrace; suburban trains depart here.",
            "transitZh": "門口北露台即為免費輕軌區間，亦為郊區火車總站。",
            "kind": "hub",
            "sectionId": "transit",
            "imageSrc": "img/cities/adelaide/transit-visiting.webp",
            "officialUrl": URL_METRO_VISIT,
        },
        # Sights
        {
            "id": "agsa",
            "nameEn": "Art Gallery of South Australia",
            "nameZh": "南澳美術館",
            "lat": -34.9209,
            "lng": 138.6038,
            "summaryEn": "Premier art museum on North Terrace housing Australian, Indigenous, Asian, and European collections.",
            "summaryZh": "北露台指標美術館，館藏橫跨澳洲原住民、亞洲與歐洲藝術。",
            "transitEn": "Free tram to Art Gallery stop or Free City Connector 98A/98C.",
            "transitZh": "搭免費輕軌至 Art Gallery 站，或搭免費市區環線 98A／98C。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/sight-agsa.webp",
            "officialUrl": URL_AGSA,
        },
        {
            "id": "sa-museum",
            "nameEn": "South Australian Museum",
            "nameZh": "南澳博物館",
            "lat": -34.9207,
            "lng": 138.6034,
            "summaryEn": "Five-floor natural and cultural history museum on North Terrace, open daily 10 am–5 pm.",
            "summaryZh": "北露台五層樓自然與人文歷史博物館，每日 10:00–17:00 開放。",
            "transitEn": "Free tram to Art Gallery stop, steps from AGSA and State Library.",
            "transitZh": "搭免費輕軌至 Art Gallery 站，緊鄰美術館與州立圖書館。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-sa-museum.webp",
            "officialUrl": URL_SAMUSEUM,
        },
        {
            "id": "state-library-sa",
            "nameEn": "State Library of South Australia",
            "nameZh": "南澳州立圖書館",
            "lat": -34.9209,
            "lng": 138.6023,
            "summaryEn": "Home to the ornate Victorian-era Mortlock Chamber on North Terrace.",
            "summaryZh": "北露台文化地標，館內維多利亞式摩洛克廳（Mortlock Chamber）必看。",
            "transitEn": "Free tram to Art Gallery stop on North Terrace.",
            "transitZh": "搭免費輕軌至北露台 Art Gallery 站步行即達。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-slsa.webp",
            "officialUrl": URL_SLSA,
        },
        {
            "id": "adelaide-botanic-garden",
            "nameEn": "Adelaide Botanic Garden",
            "nameZh": "阿德萊德植物園",
            "lat": -34.9182,
            "lng": 138.6107,
            "summaryEn": "50-hectare inner-city botanical oasis featuring the historic Palm House and Bicentennial Conservatory.",
            "summaryZh": "市區 50 公頃綠洲，擁有百年棕櫚溫室與多樣澳洲植物收藏。",
            "transitEn": "Free Botanic Gardens tram terminus or 10-minute walk east along North Terrace.",
            "transitZh": "搭免費輕軌至 Botanic Gardens 終點站，或沿北露台向東步行約 10 分鐘。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-botanic-palm.webp",
            "officialUrl": URL_BOTANIC,
        },
        {
            "id": "adelaide-oval",
            "nameEn": "Adelaide Oval",
            "nameZh": "阿德萊德橢圓球場",
            "lat": -34.9155,
            "lng": 138.5961,
            "summaryEn": "Iconic cricket and AFL stadium north of the River Torrens, linked to the CBD by a pedestrian bridge.",
            "summaryZh": "托倫斯河北岸的指標板球與澳式足球主場，與市區以步行橋相連。",
            "transitEn": "Walk 8 minutes north from Adelaide Railway Station across the Riverbank Footbridge.",
            "transitZh": "由阿德萊德火車站跨過托倫斯河步行橋約 8 分鐘即達。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-adelaide-oval.webp",
            "officialUrl": URL_OVAL,
        },
        {
            "id": "glenelg",
            "nameEn": "Glenelg Beach",
            "nameZh": "格萊內爾格海灘",
            "lat": -34.9800,
            "lng": 138.5125,
            "summaryEn": "Adelaide’s favourite seaside suburb with a sandy beach, jetty, historic town hall, and Jetty Road dining.",
            "summaryZh": "阿德萊德最受歡迎的海濱小鎮，擁有沙灘、棧橋、歷史市政廳與熱鬧碼頭路。",
            "transitEn": "Direct Glenelg tram from Victoria Square or North Terrace (~30–35 min).",
            "transitZh": "由市中心維多利亞廣場或北露台搭輕軌直達，車程約 30–35 分鐘。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-glenelg-beach.webp",
            "officialUrl": URL_GLENELG,
        },
        {
            "id": "mount-lofty",
            "nameEn": "Mount Lofty Summit",
            "nameZh": "洛夫蒂山頂",
            "lat": -34.9742,
            "lng": 138.7089,
            "summaryEn": "Panoramic Adelaide Hills lookout over the city plains and Gulf St Vincent.",
            "summaryZh": "阿德萊德山制高觀景台，可一覽市區平原與聖文森特灣全景。",
            "transitEn": "About 20–25 minutes by car from the CBD via the South Eastern Freeway.",
            "transitZh": "由市區走東南高速公路開車約 20–25 分鐘。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-skyline.webp",
            "officialUrl": URL_LOFTY,
        },
        {
            "id": "hahndorf",
            "nameEn": "Hahndorf",
            "nameZh": "漢多夫德國村",
            "lat": -35.0315,
            "lng": 138.8075,
            "summaryEn": "Australia’s oldest surviving German settlement in the Adelaide Hills, lined with bakeries, pubs, and craft shops.",
            "summaryZh": "澳洲現存最古老的德國移民小鎮，主街林立德式餐館、烘焙坊與手作小店。",
            "transitEn": "Less than 30 minutes by car from the CBD, or Adelaide Metro bus 864/864F from Currie Street.",
            "transitZh": "自駕不到 30 分鐘，或由市區搭 Adelaide Metro 864／864F 公車直達。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-hahndorf.webp",
            "officialUrl": URL_HAHNDORF,
        },
        {
            "id": "barossa-valley",
            "nameEn": "Barossa Valley",
            "nameZh": "巴羅莎酒鄉",
            "lat": -34.5333,
            "lng": 138.9500,
            "summaryEn": "World-renowned South Australian wine region famous for old-vine Shiraz and historic cellar doors.",
            "summaryZh": "享譽全球的南澳葡萄酒產區，以老藤希哈紅酒與歷史酒莊聞名。",
            "transitEn": "About 1 hour northeast of Adelaide by car or day-tour coach.",
            "transitZh": "自阿德萊德市區向東北開車或參加一日酒莊團約 1 小時。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/food-barossa-wine.webp",
            "officialUrl": URL_BAROSSA,
            "excludeFromBounds": True,
        },
        {
            "id": "mclaren-vale",
            "nameEn": "McLaren Vale",
            "nameZh": "麥克拉倫谷",
            "lat": -35.2194,
            "lng": 138.5436,
            "summaryEn": "Coastal wine region south of Adelaide known for Shiraz, Grenache, and scenic cellar doors.",
            "summaryZh": "阿德萊德南側的濱海酒鄉，以希哈、格納希紅酒與特色酒莊著稱。",
            "transitEn": "About 45 minutes south of Adelaide by car.",
            "transitZh": "由阿德萊德市區向南自駕約 45 分鐘。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/sight-barossa.webp",
            "officialUrl": URL_MCLAREN,
            "excludeFromBounds": True,
        },
        {
            "id": "kangaroo-island",
            "nameEn": "Kangaroo Island",
            "nameZh": "袋鼠島",
            "lat": -35.7752,
            "lng": 137.2142,
            "summaryEn": "Wildlife sanctuary and coastal wilderness home to Remarkable Rocks in Flinders Chase National Park.",
            "summaryZh": "南澳代表性生態離島，擁有野生袋鼠海獅與福林德斯蔡斯國家公園神奇岩石。",
            "transitEn": "Drive ~1.5 hr to Cape Jervis, then 45-min SeaLink ferry to Penneshaw (or regional flight from ADL).",
            "transitZh": "開車約 1.5 小時至傑維斯角轉搭 45 分鐘 SeaLink 渡輪，或由 ADL 搭區域班機。",
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/adelaide/photo-remarkable-rocks.webp",
            "officialUrl": URL_SEALINK,
            "excludeFromBounds": True,
        },
        # Food
        {
            "id": "central-market",
            "nameEn": "Adelaide Central Market",
            "nameZh": "阿德萊德中央市場",
            "lat": -34.9293,
            "lng": 138.5975,
            "summaryEn": "Historic indoor food market with 70+ stalls of SA cheeses, Coffin Bay oysters, pastries, and produce.",
            "summaryZh": "百年室內美食市場，逾 70 家攤商販售南澳起司、科芬灣生蠔與新鮮農產。",
            "transitEn": "Free tram to Victoria Square, then a 3-minute walk west.",
            "transitZh": "搭免費輕軌至 Victoria Square 站向西步行 3 分鐘。",
            "kind": "food",
            "sectionId": "food",
            "imageSrc": "img/cities/adelaide/food-central-market.webp",
            "officialUrl": URL_MARKET,
        },
        {
            "id": "haighs-beehive",
            "nameEn": "Haigh’s Chocolates Beehive Corner",
            "nameZh": "Haigh's 蜂巢角旗艦店",
            "lat": -34.9228,
            "lng": 138.5999,
            "summaryEn": "Flagship store of Australia’s oldest family-owned chocolatier (est. 1915) at the entrance to Rundle Mall.",
            "summaryZh": "1915 年創立的澳洲最古老家族手工巧克力品牌旗艦店，坐落 Rundle Mall 入口。",
            "transitEn": "Free tram to Rundle Mall stop on King William Street.",
            "transitZh": "搭免費輕軌至 King William Street 上的 Rundle Mall 站即達。",
            "kind": "food",
            "sectionId": "food",
            "imageSrc": "img/cities/adelaide/food-haighs.webp",
            "officialUrl": URL_HAIGHS,
        },
        {
            "id": "coopers-brewery",
            "nameEn": "Coopers Brewery",
            "nameZh": "Coopers 精釀酒廠",
            "lat": -34.8758,
            "lng": 138.5736,
            "summaryEn": "Six-generation Adelaide family brewery founded in 1862, home of Original Pale Ale and Sparkling Ale.",
            "summaryZh": "1862 年創立、傳承六代的阿德萊德家族精釀酒廠，招牌為綠標與紅標愛爾啤酒。",
            "transitEn": "About 15 minutes northwest of the CBD by car or taxi to Regency Park.",
            "transitZh": "由市中心向西北搭計程車或自駕至 Regency Park 約 15 分鐘。",
            "kind": "food",
            "sectionId": "food",
            "imageSrc": "img/cities/adelaide/food-coopers.webp",
            "officialUrl": URL_COOPERS,
        },
        {
            "id": "gouger-street",
            "nameEn": "Gouger Street & Chinatown",
            "nameZh": "高格街與唐人街",
            "lat": -34.9301,
            "lng": 138.5959,
            "summaryEn": "Adelaide’s liveliest dining strip beside Central Market for yiros, seafood, Asian cuisine, and late-night eats.",
            "summaryZh": "緊鄰中央市場的阿德萊德美食主街，匯集希臘捲餅 Yiros、海鮮與亞洲餐廳。",
            "transitEn": "Free tram to Victoria Square, then a 4-minute walk west.",
            "transitZh": "搭免費輕軌至 Victoria Square 站向西步行 4 分鐘。",
            "kind": "food",
            "sectionId": "food",
            "imageSrc": "img/cities/adelaide/food-yiros.webp",
            "officialUrl": URL_MARKET,
        },
    ],
}
