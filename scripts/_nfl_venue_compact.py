#!/usr/bin/env python3
"""Compact NFL venue stories — import into nfl_venue_details.py DETAILS."""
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
    "nfl-std-lambeau-field": _e(
        (
            "Green Bay replaced cramped City Stadium with a larger south-side bowl on the same campus; in 1965 the field was renamed for founder Curly Lambeau.",
            "綠灣在校區內以更大的碗形看台取代狹窄的市立球場，於1957年啟用；1965年為紀念創辦人柯利·蘭博改名蘭博球場。",
        ),
        (
            "The steep south bowl sits on natural grass fans nicknamed the \"Frozen Tundra\"—a nod to brutal winter air that can plunge well below zero. A 2003 south-end expansion added club seats, elevators, and heated concourses without flattening the classic sightlines.",
            "南看台坡度陡、天然草皮，球迷暱稱「冰凍苔原」，意指嚴冬氣溫可遠低於零度。2003年南端擴建增設俱樂部席、電梯與暖廊，仍保留經典視線。",
        ),
        (
            "The Ice Bowl on 31 Dec 1967 decided the NFL Championship here at roughly −13 °F (−25 °C); Bart Starr's one-yard quarterback sneak beat Dallas 13–10. On 26 Dec 1993 LeRoy Butler's interception jump into the stands began the Lambeau Leap tradition.",
            "1967年12月31日「冰碗」國聯冠軍賽在此進行，場溫約−13°F（−25°C）；巴特·斯塔爾一碼四分襲殺助包裝工13比10擊敗牛仔。1993年12月26日李羅伊·巴特勒抄截後跳入看台，開啟「蘭博跳躍」傳統。",
        ),
        (
            "The Green Bay Packers list 13 NFL championships and wear the league's smallest-market halo: decades-long season-ticket waiting lists and cold-weather rituals define home games.",
            "綠灣包裝工擁有十三次NFL冠軍紀錄，季票候補名單常年排隊，寒冬主場文化與小市場傳奇是球隊標誌。",
        ),
        (
            "Drivers use I-41 or US-141 and follow stadium parking signs off Lombardi Avenue; game days add shuttle lots at nearby high schools. Green Bay Austin Straubel International Airport (GRB) is about six miles east, with ride-shares and taxis meeting flights.",
            "開車可經41號州際或141號國道，於朗巴迪大道依標示入場停車；賽日另有高中場地轉運停車。奧斯汀·史特勞貝爾國際機場（GRB）在東側約10公里，可叫車或計程車銜接。",
        ),
        (
            "https://en.wikipedia.org/wiki/Lambeau_Field",
            "https://www.packers.com/history/lambeau-field",
        ),
    ),
    "nfl-std-metlife-stadium": _e(
        (
            "East Rutherford's MetLife Stadium sits in the New Jersey Meadowlands, replacing Giants Stadium as a purpose-built shared NFL home for the Giants and Jets.",
            "位於東盧瑟福德的MetLife體育場2010年在梅多蘭茲啟用，取代巨人體育場，成為巨人與噴射機共用的NFL主場。",
        ),
        (
            "HOK's exterior alternates Giants blue and Jets green pylons around an open-air steel bowl listed near 82,500 seats, with four giant HD boards ringing the oval.",
            "HOK設計的外牆以巨人藍與噴射機綠立柱交錯，開放式鋼構碗形看台列席約82,500，四周環繞四塊巨型高畫質螢幕。",
        ),
        (
            "The New York Giants won Super Bowls XXI, XXV, XLII, and XLVI; the New York Jets' only title came in Super Bowl III after the 1968 season. FIFA will stage the 2026 World Cup final here on 19 July 2026 under the temporary name New York New Jersey Stadium.",
            "紐約巨人摘下列四、二十五、四十二、四十六屆超級盃；紐約噴射機唯一冠軍為1968球季後的第三屆超級盃。國際足總將於2026年7月19日在此舉行世界盃決賽，賽時暫稱紐約紐澤西體育場。",
        ),
        (
            "Two tenants share one address: the Giants wear blue and chase NFC East titles, while the Jets in green host AFC East rivals and occasional playoff pushes.",
            "巨人穿藍衣徵戰國聯東區，噴射機綠衣鎮守美聯東區，同址兩隊輪流把季後賽壓力帶回梅多蘭茲。",
        ),
        (
            "NJ Transit Meadowlands Rail Line runs from Secaucus Junction (connecting to Penn Station New York) to Meadowlands Station beside the stadium on event days. NJ Turnpike exit 16W and Route 3 feed stadium parking with game-day bus holds on nearby highways.",
            "賽日可搭新澤西交通 Meadowlands 鐵路線，自 Secaucus Junction（可轉紐約賓州車站）至球場旁 Meadowlands 站。紐澤西收費公路16W出口與3號公路通往停車區，外圍公路賽日有巴士管制。",
        ),
        (
            "https://en.wikipedia.org/wiki/MetLife_Stadium",
            "https://www.metlifestadium.com/",
        ),
    ),
}