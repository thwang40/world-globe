"""Minimal venue cards for host cities whose 2027 competition venue is still TBC on the BWF calendar."""

def _city_detail(city_en, city_zh, event_en, event_zh, sources):
    return {
        "historyEn": (
            f"The BWF 2027 calendar schedules {event_en} in {city_en} with the competition venue still marked TBC. "
            f"Dates and prize level on the published World Tour list govern travel plans until the BWF names a hall."
        ),
        "historyZh": (
            f"羽聯2027年賽曆將{event_zh}訂於{city_zh}舉行，比賽場館仍標示待公佈。"
            f"在羽聯公告場館前，行程宜以公開賽曆的日期與級別為準。"
        ),
        "architectureEn": (
            f"{city_en} will need an indoor hall that meets BWF court and clearance rules once the venue is announced. "
            "Shuttlecock speed, lighting and warm-up courts are set after the draw is staged."
        ),
        "architectureZh": (
            f"主辦方待確定的室內館須符合羽聯場地與燈光規範。"
            "抽籤後會發佈暖身場與已用球速率等細節。"
        ),
        "momentsEn": (
            f"Super tour stops in {city_en} have drawn travelling fans when dates align with public holidays. "
            "Ticket on-sales follow the host association and BWF once the arena is confirmed."
        ),
        "momentsZh": (
            f"{city_zh}承辦巡迴賽時，賽期若連假常吸引遠道球迷。"
            "場館確定後，售票由主辦協會與羽聯公告。"
        ),
        "teamEn": (
            "The national association listed on the BWF calendar organises court requests and accreditation for this week. "
            "Broadcasters receive the venue map only after the arena contract is signed."
        ),
        "teamZh": (
            "賽曆上的主辦協會負責本週場地與記者證協調。"
            "轉播單位在簽約後才收到場館平面圖。"
        ),
        "visitEn": (
            f"Hold flights and hotels in {city_en} until the BWF posts the arena address. "
            "Use metro or airport rail maps for the city centre, then adjust when gates open."
        ),
        "visitZh": (
            f"在羽聯發佈{city_zh}比賽館地址前，可先預留機位與住宿彈性。"
            "市區捷運與機場聯運可在場館公開後再細調動線。"
        ),
        "sources": sources,
    }


CITY_DETAILS = {
    "badminton-pin-jakarta-tbc": _city_detail(
        "Jakarta",
        "雅加達",
        "Indonesia Open 2027",
        "2027年印尼公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/Jakarta",
        ],
    ),
    "badminton-pin-odense-tbc": _city_detail(
        "Odense",
        "歐登塞",
        "Denmark Open 2027",
        "2027年丹麥公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/Odense",
        ],
    ),
    "badminton-pin-delhi-tbc": _city_detail(
        "New Delhi",
        "新德里",
        "India Open 2027",
        "2027年印度公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/New_Delhi",
        ],
    ),
    "badminton-pin-hong-kong-tbc": _city_detail(
        "Hong Kong",
        "香港",
        "Hong Kong Open 2027",
        "2027年香港公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/Hong_Kong",
        ],
    ),
    "badminton-pin-tokyo-tbc": _city_detail(
        "Tokyo",
        "東京",
        "Japan Open 2027",
        "2027年日本公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/Tokyo",
        ],
    ),
    "badminton-pin-paris-tbc": _city_detail(
        "Paris",
        "巴黎",
        "French Open 2027",
        "2027年法國公開賽",
        [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/Paris",
        ],
    ),
    "badminton-pin-finals-tbc": {
        "historyEn": (
            "The BWF calendar lists the 2027 HSBC BWF World Tour Finals on 1–5 December with host city and venue both TBC. "
            "Only season-qualified players reach the eight-man and eight-woman singles groups and the doubles groups."
        ),
        "historyZh": (
            "羽聯賽曆將2027年巡迴賽總決賽訂於12月1日至5日，主辦城市與場館皆待公佈。"
            "僅依年度積分晉級的選手進入單打與雙打的小組八強。"
        ),
        "architectureEn": (
            "Finals week needs a broadcast-ready indoor hall with warm-up gyms and medical rooms sized for the elite field. "
            "The BWF will publish court count after the host bid is ratified."
        ),
        "architectureZh": (
            "總決賽週需要可轉播的室內主館與符合頂尖選手需求的暖身與醫療空間。"
            "場館數量在主辦地確定後由羽聯發佈。"
        ),
        "momentsEn": (
            "The tour Finals crown the year’s Super 1000, 750, 500 and 300 points race in one arena each December. "
            "Hangzhou hosted the 2023 edition at the Olympic Sports Expo Center before this 2027 slot reopened bidding."
        ),
        "momentsZh": (
            "巡迴賽總決賽每年12月統計超級1000、750、500與300的年度積分排名。"
            "杭州奧體博覽城中心曾承辦2023年總決賽；2027年檔期主辦地尚未公告。"
        ),
        "teamEn": (
            "The Badminton World Federation sets the round-robin format and prize fund once the host contract is signed. "
            "2027 prize money remains TBC on the calendar published so far."
        ),
        "teamZh": (
            "羽聯在主辦合約簽訂後發佈小組循環賽制與獎金。"
            "目前公開的2027年賽曆仍待發佈總決賽獎金。"
        ),
        "visitEn": (
            "Do not book flights until the BWF names the 2027 Finals host city. "
            "Prior editions moved between Southeast Asia and China when bids rotated."
        ),
        "visitZh": (
            "在羽聯發佈2027年總決賽主辦城市前，請保留機位彈性。"
            "過往總決賽曾依申辦輪替於東南亞與中國等城市舉行。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/2027_BWF_World_Tour",
            "https://en.wikipedia.org/wiki/2023_BWF_World_Tour_Finals",
        ],
    },
}

assert len(CITY_DETAILS) == 7