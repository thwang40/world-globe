#!/usr/bin/env python3
"""One-off: tighten tennis story homeTeam/visiting to cited facts only."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORY_DIR = ROOT / "scripts" / "tennis-stories"

PATCHES: dict[str, dict[str, dict[str, str]]] = {
    "tennis-ven-wimbledon": {
        "homeTeam": {
            "en": "The All England Lawn Tennis and Croquet Club, a private members' club, hosts The Championships each June and July.",
            "zh": "全英草地網球與槌球俱樂部為私人會員俱樂部，每年六至七月主辦溫布頓錦標賽。",
        },
        "visiting": {
            "en": "Southfields and Wimbledon stations on the District line serve the area; the public queue for ground passes is at Wimbledon Park.",
            "zh": "區域線南菲爾茲站與溫布頓站通往賽區一帶；場地證公開排隊區位於溫布頓公園。",
        },
    },
    "tennis-ven-melbourne-park": {
        "homeTeam": {
            "en": "Tennis Australia owns Melbourne Park and stages the Australian Open.",
            "zh": "澳洲網球協會擁有墨爾本公園並主辦澳洲公開賽。",
        },
        "visiting": {
            "en": "Trams stop on Swan Street and Olympic Boulevard; City Loop trains serve Richmond and Jolimont stations near the precinct.",
            "zh": "電車於斯旺街與奧林匹克大道設站；城環鐵路里奇蒙與喬利蒙站鄰近賽區。",
        },
    },
    "tennis-ven-roland-garros": {
        "homeTeam": {
            "en": "The French Tennis Federation organises Roland Garros at Stade Roland Garros.",
            "zh": "法國網球總會在羅蘭加洛斯球場主辦法國網球公開賽。",
        },
        "visiting": {
            "en": "Paris Métro Line 10 serves Porte d'Auteuil and Michel-Ange–Molitor stations near the gates.",
            "zh": "巴黎地鐵十號線於奧特伊門與米歇爾·安傑—莫利托站服務園區入口。",
        },
    },
    "tennis-ven-flushing-meadows": {
        "homeTeam": {
            "en": "The United States Tennis Association operates the USTA Billie Jean King National Tennis Center and the US Open.",
            "zh": "美國網球協會營運比利·簡·金國家網球中心並主辦美國公開賽。",
        },
        "visiting": {
            "en": "The New York City Subway 7 train stops at Mets–Willets Point; Long Island Rail Road serves the area on busy US Open days.",
            "zh": "紐約地鐵七號線於大都會—威利斯角站停靠；美網繁忙日長島鐵路亦服務該區。",
        },
    },
    "tennis-ven-indian-wells-tennis-garden": {
        "homeTeam": {
            "en": "The BNP Paribas Open (ATP and WTA) is staged at the Indian Wells Tennis Garden.",
            "zh": "BNP Paribas Open（ATP與WTA）在印第安威爾斯網球園舉行。",
        },
        "visiting": {
            "en": "The venue lies in Indian Wells, California, about 30 km southeast of Palm Springs International Airport.",
            "zh": "場館位於加利福尼亞印第安威爾斯，約在棕櫚泉國際機場東南三十公里。",
        },
    },
    "tennis-ven-hard-rock-stadium": {
        "homeTeam": {
            "en": "The Miami Open (ATP and WTA) is held at Hard Rock Stadium in Miami Gardens.",
            "zh": "邁阿密公開賽（ATP與WTA）在邁阿密花園市的硬石體育場舉行。",
        },
        "visiting": {
            "en": "Hard Rock Stadium is on Northwest 199th Street in Miami Gardens, Florida.",
            "zh": "硬石體育場位於佛羅里達州邁阿密花園市西北199街。",
        },
    },
    "tennis-ven-monte-carlo-country-club": {
        "homeTeam": {
            "en": "Monte-Carlo Country Club hosts the ATP Masters 1000 Monte-Carlo Masters.",
            "zh": "摩納哥蒙特卡洛鄉村俱樂部主辦ATP1000蒙地卡羅大師賽。",
        },
        "visiting": {
            "en": "SNCF trains serve Roquebrune-Cap-Martin station below the club on the French Riviera.",
            "zh": "法鐵羅克布呂訥—卡普馬丹站服務俱樂部下方的里維埃拉海岸。",
        },
    },
    "tennis-ven-caja-magica": {
        "homeTeam": {
            "en": "Madrid Open (ATP and WTA) is held at Caja Mágica in the Manzanares park.",
            "zh": "馬德里公開賽（ATP與WTA）在曼薩納雷斯河畔的魔法盒球場舉行。",
        },
        "visiting": {
            "en": "Madrid Metro Line 3 stops at Legazpi and San Fermín–Orcasur near the complex.",
            "zh": "馬德里地鐵三號線於勒加斯基與聖菲爾明—奧卡蘇爾站停靠園區附近。",
        },
    },
    "tennis-ven-foro-italico": {
        "homeTeam": {
            "en": "The Italian Tennis and Padel Federation stages the Internazionali BNL d'Italia at Foro Italico.",
            "zh": "義大利網球與板式網球總會在羅馬福羅·伊塔利科主辦義大利公開賽。",
        },
        "visiting": {
            "en": "Rome tram Line 2 serves the Mancini stop beside the Foro Italico complex.",
            "zh": "羅馬電車二號線於曼奇尼站停靠福羅·伊塔利科園區旁。",
        },
    },
    "tennis-ven-lindner-family-tennis-center": {
        "homeTeam": {
            "en": "The Western & Southern Open (ATP and WTA) is played at the Lindner Family Tennis Center in Mason, Ohio.",
            "zh": "辛辛那提大師賽（ATP與WTA）在俄亥俄州梅森的林德納家族網球中心舉行。",
        },
        "visiting": {
            "en": "The Lindner Family Tennis Center is in Mason, northern Greater Cincinnati, reached from Interstate 71.",
            "zh": "林德納家族網球中心位於大辛辛那提北側的梅森，可由71號州際公路抵達。",
        },
    },
    "tennis-ven-qizhong-forest-sports-city": {
        "homeTeam": {
            "en": "The ATP Masters 1000 Shanghai tournament is held at Qizhong Forest Sports City Arena.",
            "zh": "ATP1000上海大師賽在旗忠森林體育城網球館舉行。",
        },
        "visiting": {
            "en": "Shanghai Metro Line 10 serves the Longwu Road area in Minhang District near the venue.",
            "zh": "上海地鐵十號線服務閔行區龍柏路一帶，鄰近旗忠體育城。",
        },
    },
    "tennis-ven-plenitude-arena": {
        "homeTeam": {
            "en": "The French Tennis Federation stages the Rolex Paris Masters; Racing 92 also uses Paris La Défense Arena.",
            "zh": "法國網球總會主辦羅力士巴黎大師賽；拉辛92橄欖球隊亦使用巴黎拉德芳斯競技場。",
        },
        "visiting": {
            "en": "RER A and Transilien serve Gare de La Défense; Paris Métro Line 1 stops at Esplanade de La Défense.",
            "zh": "RER A與大巴黎快線於拉德芳斯車站服務；巴黎地鐵一號線在拉德芳斯廣場站停靠。",
        },
    },
    "tennis-ven-national-tennis-center-beijing": {
        "homeTeam": {
            "en": "The China Open (ATP and WTA) is held at the National Tennis Center in Beijing.",
            "zh": "中國公開賽（ATP與WTA）在北京國家網球中心舉行。",
        },
        "visiting": {
            "en": "Beijing Subway Line 8 stops at Olympic Sports Center station beside the Olympic Green complex.",
            "zh": "北京地鐵八號線於奧林匹克運動中心站停靠奧運園區旁。",
        },
    },
    "tennis-ven-optics-valley-tennis-center": {
        "homeTeam": {
            "en": "The WTA 1000 Wuhan Open is staged at the Optics Valley International Tennis Center.",
            "zh": "WTA1000武漢公開賽在光谷國際網球中心舉行。",
        },
        "visiting": {
            "en": "Wuhan Metro Line 11 serves Optics Valley station in the East Lake high-tech zone.",
            "zh": "武漢地鐵十一號線於光谷站服務東湖高新區。",
        },
    },
    "tennis-ven-dubai-duty-free-stadium": {
        "homeTeam": {
            "en": "Dubai Duty Free sponsors the WTA 1000 Dubai Tennis Championships at the Aviation Club.",
            "zh": "杜拜免税店集團冠名WTA1000杜拜網球錦標賽，賽事於航空俱樂部球場舉行。",
        },
        "visiting": {
            "en": "The Aviation Club tennis centre is in Al Garhoud, east of Dubai International Airport (DXB).",
            "zh": "航空俱樂部網球中心位於加胡德，在杜拜國際機場東側。",
        },
    },
    "tennis-ven-khalifa-tennis-complex": {
        "homeTeam": {
            "en": "The Qatar Tennis Federation hosts the WTA 500 Qatar Total Open at the Khalifa International Tennis Complex.",
            "zh": "卡達網球總會在哈利法國際網球綜合館主辦卡達公開賽（WTA500）。",
        },
        "visiting": {
            "en": "The complex is in Doha near Hamad International Airport.",
            "zh": "綜合館位於多哈，鄰近哈馬德國際機場。",
        },
    },
    "tennis-ven-iga-stadium": {
        "homeTeam": {
            "en": "Tennis Canada stages the National Bank Open (WTA) at IGA Stadium in Parc Jarry, Montreal.",
            "zh": "加拿大網球協會在蒙特婁賈里公園的IGA體育場主辦國家銀行公開賽（WTA）。",
        },
        "visiting": {
            "en": "Montreal Metro Lines 1 and 5 stop at Jean-Talon and Jarry stations near Parc Jarry.",
            "zh": "蒙特婁地鐵一號與五號線於讓—塔隆與賈里站停靠賈里公園附近。",
        },
    },
    "tennis-ven-sobeys-stadium": {
        "homeTeam": {
            "en": "Tennis Canada stages the National Bank Open (ATP) at Sobeys Stadium on the York University campus in Toronto.",
            "zh": "加拿大網球協會在多倫多約克大學校園的Sobeys體育場主辦國家銀行公開賽（ATP）。",
        },
        "visiting": {
            "en": "Toronto Subway Line 1 stops at York University station on the campus.",
            "zh": "多倫多地鐵一號線於約克大學站停靠校園內。",
        },
    },
    "tennis-ven-pala-alpitour": {
        "homeTeam": {
            "en": "The ATP Finals are held at the Inalpi Arena (Pala Alpitour) in Turin.",
            "zh": "ATP年終總決賽在都靈的伊納爾皮競技場（原帕拉峰競技場）舉行。",
        },
        "visiting": {
            "en": "Turin Porta Susa station links high-speed rail to the Santa Rita area near the arena.",
            "zh": "都靈波塔蘇薩站以高鐵連結競技場附近的聖麗塔一帶。",
        },
    },
}


def main() -> None:
    for sid, sections in PATCHES.items():
        path = STORY_DIR / f"{sid}.json"
        raw = json.loads(path.read_text(encoding="utf-8"))
        for key in ("homeTeam", "visiting"):
            raw["sections"][key] = sections[key]
        path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("patched", len(PATCHES), "tennis venues")


if __name__ == "__main__":
    main()