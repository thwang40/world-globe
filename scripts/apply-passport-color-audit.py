#!/usr/bin/env python3
"""Apply the passport cover color audit to learn-passports.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public/data/learn-passports.json"
COUNTRIES = {c["id"]: c for c in json.loads((ROOT / "public/data/learn-countries.json").read_text())}

COLORS = {
    "black": ("#1a1a1f", "Black", "黑色"),
    "teal": ("#136c7a", "Teal green", "藍綠色"),
    "green": ("#12402b", "Dark green", "墨綠色"),
    "navy": ("#16294a", "Navy blue", "深藍色"),
    "blue": ("#1d4e89", "Blue", "藍色"),
    "maroon": ("#750b0b", "Maroon", "栗紅色"),
    "burgundy": ("#6b1d2a", "Burgundy red", "酒紅色"),
    "crimson": ("#9b1b30", "Crimson red", "緋紅色"),
    "red": ("#c8102e", "Bright red", "鮮紅色"),
    "brown": ("#5a3a28", "Brown", "棕色"),
}

# family, optional hex override
FIX = {
    "PH": ("maroon", "#750b0b"),
    "ID": ("teal", "#136c7a"),
    "AM": ("navy", "#1a2744"),
    "AZ": ("green", "#0d3b2e"),
    "BH": ("red", "#9e2a31"),
    "BO": ("burgundy", "#582028"),
    "BN": ("red", "#b13b34"),
    "BI": ("navy", "#1d1f2f"),
    "KH": ("burgundy", "#561a1b"),
    "CM": ("black", "#2a2e30"),
    "CA": ("navy", "#16294a"),
    "CV": ("navy", "#021c6c"),
    "CF": ("black", "#2c3130"),
    "CO": ("burgundy", "#82001f"),
    "HR": ("navy", "#1c2430"),
    "DJ": ("navy", "#2a519a"),
    "EC": ("burgundy", "#4c180f"),
    "ER": ("navy", "#0a2330"),
    "ET": ("burgundy", "#6d2b4c"),
    "GE": ("burgundy", "#5f2828"),
    "GR": ("burgundy", "#6b1d2a"),
    "GD": ("teal", "#252f34"),
    "IR": ("burgundy", "#381a1f"),
    "IQ": ("navy", "#2b3561"),
    "JO": ("navy", "#2a313b"),
    "KZ": ("teal", "#036c96"),
    "KW": ("navy", "#283c7c"),
    "LY": ("navy", "#191d5d"),
    "MG": ("burgundy", "#571927"),
    "MV": ("red", "#b33a2f"),
    "MD": ("burgundy", "#4a1f28"),
    "MN": ("red", "#db1a2d"),
    "MZ": ("navy", "#1d2743"),
    "MM": ("red", "#9d212b"),
    "NP": ("burgundy", "#5f1a11"),
    "OM": ("burgundy", "#5d1c18"),
    "PS": ("black", "#1c1b18"),
    "PY": ("navy", "#1a3350"),
    "QA": ("burgundy", "#3f2223"),
    "RW": ("teal", "#0e8fb0"),
    "SM": ("navy", "#033e73"),
    "SN": ("red", "#8c2d3e"),
    "SC": ("burgundy", "#5c232c"),
    "SB": ("green", "#2c3f34"),
    "SO": ("navy", "#202758"),
    "SD": ("navy", "#202b31"),
    "SR": ("navy", "#141b3c"),
    "ST": ("maroon", "#3b1b0f"),
    "TJ": ("brown", "#3d2a1b"),
    "TL": ("burgundy", "#5b202e"),
    "AE": ("navy", "#162648"),
    "GB": ("navy", "#16294a"),
    "UY": ("navy", "#16294a"),
    "UZ": ("burgundy", "#53191c"),
    "VU": ("teal", "#37816f"),
    "VA": ("green", "#154941"),
    "VN": ("navy", "#2a3d78"),
    "YE": ("navy", "#0f0335"),
    "ZW": ("green", "#2b4233"),
    "AO": ("black", "#111111"),
    "AG": ("black", "#28292d"),
    "DM": ("black", "#2a2c2b"),
    "DO": ("black", "#3a3c3a"),
    "TT": ("black", "#2a2e32"),
    "SY": ("green", "#0d3b32"),
    "LS": ("green", "#0d3b2a"),
    "MW": ("black", "#1a1e1a"),
    "NA": ("green", "#173330"),
    "ZA": ("green", "#1d3a32"),
    "GQ": ("green", "#1d4a32"),
    "ML": ("green", "#12402b"),
    "KM": ("green", "#12402b"),
    "TO": ("green", "#12240d"),
}

COVER_FILE = {
    "GB": "File:British Passport 122025.svg",
    "CA": "File:Canadian passport (official; 2023).svg",
    "GQ": "File:Equatorial Guinean passport.jpg",
    "GR": "File:Greek Passport (2006).svg",
    "UY": "File:Pasaporte de la República Oriental del Uruguay-2015.png",
    "ZA": "File:Passport of South Africa.jpg",
    "AM": "File:Armenia Passport.svg",
    "GT": "File:Guatemalan passport.jpg",
    "MK": "File:Macedonain Passport.jpg",
    "PY": "File:PARAGUAY PASSPORT PIC.webp",
}

SPECIAL_STORY = {
    "PH": (
        "The Philippine ordinary passport uses a maroon cover. The front reads PILIPINAS and PASAPORTE and carries the coat of arms of the Philippines.",
        "菲律賓一般護照採用栗紅色封面。封面寫著 PILIPINAS 與 PASAPORTE，並有菲律賓國徽。",
    ),
    "ID": (
        "The widely circulating Indonesian passport cover is teal green. Indonesia has also unveiled a red-and-white redesign that echoes the national flag.",
        "目前廣泛流通的印尼護照封面是藍綠色。印尼也曾公布呼應國旗的紅白改版設計。",
    ),
    "JP": (
        "Japan’s ordinary 10-year passport uses a crimson-red cover, while the 5-year passport is navy. The red booklet is the one most travellers know.",
        "日本一般十年效期護照是緋紅色封面，五年效期則是深藍色。多數旅客熟悉的是這本紅色護照。",
    ),
    "TW": (
        "Taiwan’s passport uses a dark green cover. The 2021 redesign kept that green while enlarging the word TAIWAN on the front.",
        "台灣護照採用墨綠色封面。2021 年改版仍維持綠色，並把封面的 TAIWAN 字樣放大。",
    ),
    "NZ": (
        "New Zealand’s passport is black, a distinctive cover that sets it apart from Australia’s navy booklet.",
        "紐西蘭護照是黑色封面，和澳洲的深藍色護照明顯不同。",
    ),
    "CH": (
        "Switzerland’s passport is bright red, matching the national colour rather than the EU burgundy used by many neighbours.",
        "瑞士護照是鮮紅色，呼應國家代表色，而不是許多鄰國使用的歐盟酒紅色。",
    ),
    "GB": (
        "The current British passport uses a navy blue cover, the colour of the post-2020 United Kingdom booklet.",
        "現行英國護照採用深藍色封面，也就是 2020 年後英國護照的顏色。",
    ),
    "HR": (
        "Croatia’s ordinary passport uses a dark navy blue cover, the colour shown on the current biometric booklet.",
        "克羅埃西亞一般護照採用深藍色封面，也就是現行生物特徵護照的顏色。",
    ),
    "VN": (
        "Vietnam’s ordinary passport uses a navy blue cover, with the national emblem and gold lettering.",
        "越南一般護照採用深藍色封面，並有國徽與金色文字。",
    ),
    "ZA": (
        "South Africa’s ordinary passport uses a dark green cover, the colour behind the nickname Green Mamba.",
        "南非一般護照採用墨綠色封面，也就是俗稱 Green Mamba 的那本護照顏色。",
    ),
    "AM": (
        "Armenia’s ordinary passport uses a navy blue cover. A burgundy redesign has been proposed, but the widely circulating booklet remains navy.",
        "亞美尼亞一般護照採用深藍色封面。雖然曾公布酒紅色改版提案，目前廣泛流通的仍是深藍色護照。",
    ),
}

SPECIAL_EMBLEM = {
    "PH": (
        "The cover shows the coat of arms of the Philippines, with PILIPINAS and PASAPORTE in gold, plus the biometric symbol.",
        "封面有菲律賓國徽，金色字樣 PILIPINAS 與 PASAPORTE，以及生物特徵電子護照標誌。",
    ),
    "ID": (
        "The teal cover features the Garuda Pancasila emblem, with REPUBLIK INDONESIA and PASPOR lettering and the biometric symbol.",
        "藍綠色封面有鷹徽 Pancasila，並印有 REPUBLIK INDONESIA 與 PASPOR，以及生物特徵電子護照標誌。",
    ),
}


def family_of(name: str) -> str:
    text = (name or "").lower()
    for key, token in [
        ("black", "black"), ("teal", "teal"), ("green", "green"), ("navy", "navy"),
        ("blue", "blue"), ("maroon", "maroon"), ("burgundy", "burgundy"),
        ("crimson", "crimson"), ("red", "red"), ("brown", "brown"),
    ]:
        if token in text:
            return key
    return "navy"


def story_for(cid, family):
    if cid in SPECIAL_STORY:
        return SPECIAL_STORY[cid]
    country = COUNTRIES[cid]
    hex_, en, zh = COLORS[family]
    return (
        f"{country['name']}'s ordinary passport uses a {en.lower()} cover. The colour badge matches this cover.",
        f"{country['nameZh']}的一般護照採用{zh}封面。色票與這本護照封面一致。",
    )


def main():
    data = json.loads(DATA.read_text())
    before = {cid: (row["coverColorName"], row["coverColorHex"], row["colorStory"]) for cid, row in data.items()}
    changed = []
    for cid, row in data.items():
        family = family_of(row["coverColorName"])
        hex_ = row["coverColorHex"]
        if cid in FIX:
            family, hex_ = FIX[cid]
        en, zh = COLORS[family][1], COLORS[family][2]
        story, story_zh = story_for(cid, family)
        row["coverColorHex"] = hex_ or COLORS[family][0]
        row["coverColorName"] = en
        row["coverColorNameZh"] = zh
        row["colorStory"] = story
        row["colorStoryZh"] = story_zh
        if cid in SPECIAL_EMBLEM:
            row["emblemStory"], row["emblemStoryZh"] = SPECIAL_EMBLEM[cid]
        if cid in COVER_FILE:
            row["coverFile"] = COVER_FILE[cid]
        elif "coverFile" in row:
            del row["coverFile"]
        if before[cid] != (row["coverColorName"], row["coverColorHex"], row["colorStory"]):
            changed.append(cid)
    DATA.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print(f"updated {DATA} changed={len(changed)}")
    print(" ".join(changed))
    for cid in ("PH", "ID", "GB", "HR", "VN", "ZA"):
        row = data[cid]
        print(cid, row["coverColorName"], row["coverColorHex"], row["colorStory"][:80])


if __name__ == "__main__":
    main()
