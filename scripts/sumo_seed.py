"""Seed constants for the six 2027 grand sumo tournaments (honbasho)."""

SEASON = "2027"

SOURCES = [
    "https://www.sumo.or.jp/EnTicket/year_schedule",
    "https://www.sumo.or.jp/Admission/schedule",
    "https://en.wikipedia.org/wiki/Ry%C5%8Dgoku_Kokugikan",
    "https://en.wikipedia.org/wiki/EDION_Arena_Osaka",
    "https://en.wikipedia.org/wiki/Aichi_International_Arena",
    "https://en.wikipedia.org/wiki/Fukuoka_Kokusai_Center",
]

# id, league tag, name, nameZh, stadiumId, eventStart, eventEnd, filterTags
EVENTS = [
    (
        "sumo-evt-hatsu-2027",
        "Hatsu",
        "January Tournament 2027",
        "2027年一月場所",
        "sumo-std-kokugikan",
        "2027-01-10",
        "2027-01-24",
        ["Hatsu", "RegionTokyo"],
    ),
    (
        "sumo-evt-haru-2027",
        "Haru",
        "March Tournament 2027",
        "2027年三月場所",
        "sumo-std-edion-osaka",
        "2027-03-14",
        "2027-03-28",
        ["Haru", "RegionOsaka"],
    ),
    (
        "sumo-evt-natsu-2027",
        "Natsu",
        "May Tournament 2027",
        "2027年五月場所",
        "sumo-std-kokugikan",
        "2027-05-09",
        "2027-05-23",
        ["Natsu", "RegionTokyo"],
    ),
    (
        "sumo-evt-nagoya-2027",
        "Nagoya",
        "July Tournament 2027",
        "2027年七月場所",
        "sumo-std-ig-arena",
        "2027-07-11",
        "2027-07-25",
        ["Nagoya", "RegionNagoya"],
    ),
    (
        "sumo-evt-aki-2027",
        "Aki",
        "September Tournament 2027",
        "2027年九月場所",
        "sumo-std-kokugikan",
        "2027-09-12",
        "2027-09-26",
        ["Aki", "RegionTokyo"],
    ),
    (
        "sumo-evt-kyushu-2027",
        "Kyushu",
        "November Tournament 2027",
        "2027年十一月場所",
        "sumo-std-fukuoka-kokusai",
        "2027-11-14",
        "2027-11-28",
        ["Kyushu", "RegionFukuoka"],
    ),
]

STADIUMS = {
    "sumo-std-kokugikan": {
        "name": "Ryogoku Kokugikan",
        "nameZh": "兩國國技館",
        "city": "Tokyo",
        "cityZh": "東京",
        "country": "JP",
        "lat": 35.69694,
        "lng": 139.79338,
        "opened": 1985,
        "eventHereSince": 1985,
        "capacity": 11098,
        "mainCourt": "Dohyo",
        "mainCourtZh": "土俵",
        "introEn": (
            "Ryogoku Kokugikan in Sumida, Tokyo is the home of professional sumo and hosts the January, May and September honbasho. "
            "The current arena opened on 9 January 1985 and seats about 11,098 fans. "
            "The Japan Sumo Association has its offices inside the building beside the Edo-Tokyo Museum."
        ),
        "introZh": (
            "東京墨田區的兩國國技館是大相撲本部，每年一月、五月與九月本場所都在此舉行。"
            "現館於一九八五年一月九日啟用，可容納約一萬一千九十八名觀眾。"
            "日本相撲協會總部設在江戶東京博物館旁的這座館內。"
        ),
        "wiki": "Ryōgoku Kokugikan",
    },
    "sumo-std-edion-osaka": {
        "name": "EDION Arena Osaka",
        "nameZh": "愛迪恩競技場大阪",
        "city": "Osaka",
        "cityZh": "大阪",
        "country": "JP",
        "lat": 34.66111,
        "lng": 135.50194,
        "opened": 1987,
        "eventHereSince": 1987,
        "capacity": 8000,
        "mainCourt": "Dohyo",
        "mainCourtZh": "土俵",
        "introEn": (
            "EDION Arena Osaka in Namba hosts the March honbasho every year for the Japan Sumo Association. "
            "The present building opened on 31 January 1987 and holds about 8,000 spectators. "
            "The arena also stages concerts and combat sports between sumo meets."
        ),
        "introZh": (
            "難波一帶的愛迪恩競技場大阪每年為日本相撲協會舉辦三月本場所。"
            "現行建築於一九八七年一月三十一日啟用，約可坐滿八千名觀眾。"
            "本場所以外也常承辦演唱會與格鬥賽事。"
        ),
        "wiki": "EDION Arena Osaka",
    },
    "sumo-std-ig-arena": {
        "name": "IG Arena",
        "nameZh": "IG競技場",
        "nameZhAliases": ["愛知國際競技場"],
        "city": "Nagoya",
        "cityZh": "名古屋",
        "country": "JP",
        "lat": 35.18583,
        "lng": 136.90056,
        "opened": 2025,
        "eventHereSince": 2025,
        "capacity": 7800,
        "capacityNoteEn": "sumo tournament seating per Japan Sumo Association",
        "capacityNoteZh": "日本相撲協會公布的相撲賽事座位數",
        "mainCourt": "Dohyo",
        "mainCourtZh": "土俵",
        "introEn": (
            "IG Arena in Meijo Park, Nagoya replaced the aging Aichi Prefectural Gymnasium for July honbasho. "
            "Architect Kengo Kuma designed the venue, which opened on 13 July 2025 with about 7,800 sumo seats. "
            "The July honbasho remains on the Japan Sumo Association annual calendar at this arena."
        ),
        "introZh": (
            "名古屋名城公園內的 IG競技場取代老舊的愛知縣體育館，承接七月本場所。"
            "建築由隈研吾設計，於二〇二五年七月十三日啟用，相撲賽事約提供七千八百席。"
            "七月場所持續列入日本相撲協會年度本場所賽程。"
        ),
        "wiki": "Aichi International Arena",
    },
    "sumo-std-fukuoka-kokusai": {
        "name": "Fukuoka Kokusai Center",
        "nameZh": "福岡國際中心",
        "city": "Fukuoka",
        "cityZh": "福岡",
        "country": "JP",
        "lat": 33.58917,
        "lng": 130.42028,
        "opened": 1981,
        "eventHereSince": 1981,
        "capacity": 10000,
        "capacityNoteEn": "listed capacity for multi-purpose hall use",
        "capacityNoteZh": "多功能會館常用座位容量",
        "mainCourt": "Dohyo",
        "mainCourtZh": "土俵",
        "introEn": (
            "Fukuoka Kokusai Center in Hakata hosts the November Kyushu honbasho on the Japan Sumo Association calendar. "
            "The hall opened in 1981 and brings six weeks of grand tournament action to western Japan each autumn. "
            "It sits within the Fukuoka Convention Center complex beside Marine Messe Fukuoka."
        ),
        "introZh": (
            "博多區的福岡國際中心在日本相撲協會賽曆上承辦十一月九州本場所。"
            "會館於一九八一年啟用，每年秋季為西日本帶來六週本場所賽事。"
            "它隸屬福岡會議中心園區，與馬林海訊福岡相鄰。"
        ),
        "wiki": "Fukuoka Kokusai Center",
    },
}