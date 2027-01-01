"""Seed constants for 2027 WTT Grand Smash, Champions, Finals and ITTF Worlds."""

SEASON = "2027"

SOURCES = [
    "https://wttwebcmsprod.blob.core.windows.net/technicaldocuments/WTT%202027%20Calendar_20%20NOV.pdf",
    "https://www.ittf.com/2027-events-calendar/",
    "https://www.worldtabletennis.com/eventslist",
    "https://en.wikipedia.org/wiki/2027_WTT_Series",
    "https://en.wikipedia.org/wiki/2027_World_Table_Tennis_Championships",
]


def _ev(eid, league, name, name_zh, venue_id, start, end):
    return {
        "id": eid,
        "league": league,
        "filterTags": [league],
        "name": name,
        "nameZh": name_zh,
        "venueId": venue_id,
        "surface": "indoorHard",
        "eventStart": start,
        "eventEnd": end,
    }


TOURNAMENTS = [
    _ev(
        "tt-ch-shanghai",
        "Champions",
        "WTT Champions Shanghai 2027",
        "上海冠軍賽 2027",
        "tt-ven-oriental-shanghai",
        "2027-01-19",
        "2027-01-24",
    ),
    _ev(
        "tt-gs-singapore",
        "GrandSmash",
        "Singapore Smash 2027",
        "新加坡大滿貫賽 2027",
        "tt-ven-ocbc-arena",
        "2027-02-18",
        "2027-02-28",
    ),
    _ev(
        "tt-ch-chongqing",
        "Champions",
        "WTT Champions Chongqing 2027",
        "重慶冠軍賽 2027",
        "tt-ven-chongqing-tbc",
        "2027-03-09",
        "2027-03-14",
    ),
    _ev(
        "tt-wc-astana",
        "Worlds",
        "ITTF World Championships Finals Astana 2027",
        "世界桌球錦標賽決賽 阿斯塔納 2027",
        "tt-ven-barys-astana",
        "2027-05-22",
        "2027-05-30",
    ),
    _ev(
        "tt-gs-us",
        "GrandSmash",
        "United States Smash 2027",
        "美國大滿貫賽 2027",
        "tt-ven-us-tbc",
        "2027-06-25",
        "2027-07-04",
    ),
    _ev(
        "tt-gs-europe",
        "GrandSmash",
        "Europe Smash 2027",
        "歐洲大滿貫賽 2027",
        "tt-ven-europe-tbc",
        "2027-08-05",
        "2027-08-15",
    ),
    _ev(
        "tt-ch-astana",
        "Champions",
        "WTT Champions Astana 2027",
        "阿斯塔納冠軍賽 2027",
        "tt-ven-astana-champions-tbc",
        "2027-08-24",
        "2027-08-29",
    ),
    _ev(
        "tt-ch-japan",
        "Champions",
        "WTT Champions Japan 2027",
        "日本冠軍賽 2027",
        "tt-ven-japan-tbc",
        "2027-08-31",
        "2027-09-05",
    ),
    _ev(
        "tt-ch-asia",
        "Champions",
        "WTT Champions Asia 2027",
        "亞洲冠軍賽 2027",
        "tt-ven-asia-tbc",
        "2027-09-14",
        "2027-09-19",
    ),
    _ev(
        "tt-gs-china",
        "GrandSmash",
        "China Smash 2027",
        "中國大滿貫賽 2027",
        "tt-ven-beijing-tbc",
        "2027-09-30",
        "2027-10-10",
    ),
    _ev(
        "tt-ch-france",
        "Champions",
        "WTT Champions France 2027",
        "法國冠軍賽 2027",
        "tt-ven-france-tbc",
        "2027-11-02",
        "2027-11-07",
    ),
    _ev(
        "tt-finals-hk",
        "Finals",
        "WTT Finals Hong Kong 2027",
        "香港總決賽 2027",
        "tt-ven-hongkong-tbc",
        "2027-12-07",
        "2027-12-12",
    ),
]


def _venue(
    vid,
    name,
    name_zh,
    city,
    city_zh,
    country,
    lat,
    lng,
    main_court,
    main_court_zh,
    capacity,
    opened,
    event_since,
    intro_en,
    intro_zh,
    wiki,
    source_url,
    *,
    capacity_unknown=False,
    venue_unannounced=False,
    opened_unknown=False,
):
    rec = {
        "name": name,
        "nameZh": name_zh,
        "city": city,
        "cityZh": city_zh,
        "country": country,
        "lat": lat,
        "lng": lng,
        "mainCourt": main_court,
        "mainCourtZh": main_court_zh,
        "capacity": capacity,
        "venueOpened": opened,
        "eventHereSince": event_since,
        "introEn": intro_en,
        "introZh": intro_zh,
        "wiki": wiki,
        "sourceUrl": source_url,
    }
    if capacity_unknown:
        rec["capacityUnknown"] = True
    if venue_unannounced:
        rec["venueUnannounced"] = True
    if opened_unknown:
        rec["openedUnknown"] = True
    return rec


VENUES = {
    "tt-ven-ocbc-arena": _venue(
        "tt-ven-ocbc-arena",
        "OCBC Arena at The Kallang",
        "加冷匯 OCBC 體育館",
        "Singapore",
        "新加坡",
        "SG",
        1.3032,
        103.8748,
        "OCBC Arena",
        "OCBC 體育館",
        3000,
        2014,
        2027,
        (
            "OCBC Arena sits inside The Kallang sports precinct beside the National Stadium and the Kallang Basin. "
            "The indoor hall hosts WTT Singapore Smash as one of four Grand Smash stops on the 2027 calendar from 18 to 28 February."
        ),
        (
            "OCBC 體育館位於加冷匯體育園區，毗鄰國家體育場與加冷河灣。 "
            "2027 年 2 月 18 日至 28 日，新加坡大滿貫賽於此舉行，為 WTT 四站大滿貫賽之一。"
        ),
        "The Kallang",
        "https://en.wikipedia.org/wiki/The_Kallang",
    ),
    "tt-ven-oriental-shanghai": _venue(
        "tt-ven-oriental-shanghai",
        "Shanghai Oriental Sports Center Indoor Stadium",
        "上海東方體育中心室內體育館",
        "Shanghai",
        "上海",
        "CN",
        31.1596,
        121.4729,
        "Indoor Stadium",
        "室內體育館",
        18000,
        2011,
        2027,
        (
            "The SPD Bank Oriental Sports Center opened in July 2011 on the Huangpu River with an 18,000-seat indoor arena. "
            "WTT Champions Shanghai opens the 2027 WTT season here from 19 to 24 January."
        ),
        (
            "浦東東方體育中心 2011 年 7 月啟用，室內體育館可容納 18,000 人，鄰近黃浦江畔。 "
            "2027 年 1 月 19 日至 24 日，上海冠軍賽於此揭幕 WTT 賽季。"
        ),
        "Shanghai Oriental Sports Center",
        "https://en.wikipedia.org/wiki/Shanghai_Oriental_Sports_Center",
    ),
    "tt-ven-barys-astana": _venue(
        "tt-ven-barys-astana",
        "Barys Arena",
        "巴雷斯卡拉冰球館",
        "Astana",
        "阿斯塔納",
        "KZ",
        51.1557,
        71.4653,
        "Main arena floor",
        "主場地",
        8000,
        2015,
        2027,
        (
            "Barys Arena opened in August 2015 as a multi-purpose indoor bowl built for Barys Astana ice hockey. "
            "Astana hosts the ITTF World Championships Finals from 22 to 30 May 2027, the first world championships staged in Kazakhstan."
        ),
        (
            "巴雷斯卡拉冰球館 2015 年 8 月啟用，為多功能室內巨蛋，亦是 Barys 冰球隊主場。 "
            "2027 年 5 月 22 日至 30 日，世界桌球錦標賽決賽於阿斯塔納舉行，為哈薩克首次承辦世界錦標賽。"
        ),
        "Barys Arena",
        "https://en.wikipedia.org/wiki/Barys_Arena",
    ),
    "tt-ven-chongqing-tbc": _venue(
        "tt-ven-chongqing-tbc",
        "WTT Champions Chongqing venue TBC",
        "重慶冠軍賽賽場待公佈",
        "Chongqing",
        "重慶",
        "CN",
        29.563,
        106.551,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Champions Chongqing is scheduled for 9 to 14 March 2027 in Chongqing. "
            "World Table Tennis has not yet named the competition hall; this pin marks the host city until the venue is confirmed."
        ),
        (
            "重慶冠軍賽排定於 2027 年 3 月 9 日至 14 日在重慶舉行。"
            "世界桌球尚未公佈比賽場館，地圖暫以主辦城市標示，待官方確認後更新。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-us-tbc": _venue(
        "tt-ven-us-tbc",
        "United States Smash venue TBC",
        "美國大滿貫賽賽場待公佈",
        "United States",
        "美國",
        "US",
        39.8283,
        -98.5795,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "United States Smash is listed on the 2027 WTT calendar for 25 June to 4 July in the United States. "
            "The host city and arena remain to be confirmed shortly per World Table Tennis."
        ),
        (
            "2027 年 WTT 賽程將美國大滿貫賽定於 6 月 25 日至 7 月 4 日於美國舉行。"
            "主辦城市與場館尚待世界桌球稍後確認。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-europe-tbc": _venue(
        "tt-ven-europe-tbc",
        "Europe Smash host and venue TBC",
        "歐洲大滿貫賽賽場待公佈",
        "Europe",
        "歐洲",
        "EU",
        50.1109,
        8.6821,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "Europe Smash is scheduled for 5 to 15 August 2027 on the published WTT calendar with host and venue still to be confirmed."
        ),
        (
            "歐洲大滿貫賽排定於 2027 年 8 月 5 日至 15 日舉行。"
            "主辦地與場館尚待世界桌球確認。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-astana-champions-tbc": _venue(
        "tt-ven-astana-champions-tbc",
        "WTT Champions Astana venue TBC",
        "阿斯塔納冠軍賽賽場待公佈",
        "Astana",
        "阿斯塔納",
        "KZ",
        51.1694,
        71.4491,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Champions Astana runs from 24 to 29 August 2027 in Kazakhstan's capital. "
            "The competition venue has not been announced on the ITTF events calendar."
        ),
        (
            "阿斯塔納冠軍賽排定於 2027 年 8 月 24 日至 29 日在哈薩克首都舉行。"
            "國際乒聯賽程尚未公佈具體比賽場館。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-japan-tbc": _venue(
        "tt-ven-japan-tbc",
        "WTT Champions Japan venue TBC",
        "日本冠軍賽賽場待公佈",
        "Japan",
        "日本",
        "JP",
        35.6762,
        139.6503,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Champions Japan is set for 31 August to 5 September 2027. "
            "The host city and hall are listed as to be confirmed on the 2027 WTT schedule."
        ),
        (
            "日本冠軍賽排定於 2027 年 8 月 31 日至 9 月 5 日舉行。"
            "主辦城市與場館在 2027 WTT 賽程中仍標示為待確認。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-asia-tbc": _venue(
        "tt-ven-asia-tbc",
        "WTT Champions Asia host and venue TBC",
        "亞洲冠軍賽賽場待公佈",
        "Asia",
        "亞洲",
        "AS",
        1.3521,
        103.8198,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Champions Asia is scheduled for 14 to 19 September 2027 with host and venue to be confirmed shortly on the WTT calendar."
        ),
        (
            "亞洲冠軍賽排定於 2027 年 9 月 14 日至 19 日舉行。"
            "主辦地與場館在世界桌球賽程中標示為稍後確認。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-beijing-tbc": _venue(
        "tt-ven-beijing-tbc",
        "China Smash Beijing venue TBC",
        "中國大滿貫賽北京賽場待公佈",
        "Beijing",
        "北京",
        "CN",
        39.9042,
        116.4074,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "China Smash returns to Beijing from 30 September to 10 October 2027 as a Grand Smash on the WTT circuit. "
            "World Table Tennis has listed the host city while the specific arena remains to be announced."
        ),
        (
            "中國大滿貫賽 2027 年 9 月 30 日至 10 月 10 日再次於北京舉行，為 WTT 大滿貫賽等級。"
            "主辦城市已公佈，具體場館尚待確認。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-france-tbc": _venue(
        "tt-ven-france-tbc",
        "WTT Champions France venue TBC",
        "法國冠軍賽賽場待公佈",
        "France",
        "法國",
        "FR",
        48.8566,
        2.3522,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Champions France is scheduled for 2 to 7 November 2027 in France with the competition venue still unannounced."
        ),
        (
            "法國冠軍賽排定於 2027 年 11 月 2 日至 7 日在法國舉行。"
            "比賽場館尚未公佈。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
    "tt-ven-hongkong-tbc": _venue(
        "tt-ven-hongkong-tbc",
        "WTT Finals Hong Kong venue TBC",
        "香港總決賽賽場待公佈",
        "Hong Kong",
        "香港",
        "HK",
        22.3193,
        114.1694,
        "Main hall TBC",
        "待公佈",
        None,
        None,
        2027,
        (
            "WTT Finals Hong Kong closes the 2027 WTT season from 7 to 12 December with the world's top-ranked qualifiers. "
            "The finals arena in Hong Kong has not yet been named on the published calendar."
        ),
        (
            "香港總決賽定於 2027 年 12 月 7 日至 12 日為 WTT 賽季收官，匯集年度排名前列選手。"
            "香港比賽場館在已發布賽程中尚未公佈。"
        ),
        "2027 WTT Series",
        "https://en.wikipedia.org/wiki/2027_WTT_Series",
        capacity_unknown=True,
        venue_unannounced=True,
        opened_unknown=True,
    ),
}