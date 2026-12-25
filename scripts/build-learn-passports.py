#!/usr/bin/env python3
"""Write local passport cover colors, Wikipedia titles, and design stories."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WIKI = {
    "AF": "Afghan passport", "AL": "Albanian passport", "DZ": "Algerian passport", "AD": "Andorran passport",
    "AO": "Angolan passport", "AG": "Antiguan and Barbudan passport", "AR": "Argentine passport", "AM": "Armenian passport",
    "AU": "Australian passport", "AT": "Austrian passport", "AZ": "Azerbaijani passport", "BS": "Bahamian passport",
    "BH": "Bahraini passport", "BD": "Bangladeshi passport", "BB": "Barbados passport", "BY": "Belarusian passport",
    "BE": "Belgian passport", "BZ": "Belizean passport", "BJ": "Beninese passport", "BT": "Bhutanese passport",
    "BO": "Bolivian passport", "BA": "Bosnia and Herzegovina passport", "BW": "Botswana passport", "BR": "Brazilian passport",
    "BN": "Bruneian passport", "BG": "Bulgarian passport", "BF": "Burkinabe passport", "BI": "Burundian passport",
    "KH": "Cambodian passport", "CM": "Cameroonian passport", "CA": "Canadian passport", "CV": "Cape Verdean passport",
    "CF": "Central African passport", "TD": "Chadian passport", "CL": "Chilean passport", "CN": "Chinese passport",
    "CO": "Colombian passport", "KM": "Comorian passport", "CG": "Republic of the Congo passport", "CR": "Costa Rican passport",
    "HR": "Croatian passport", "CU": "Cuban passport", "CY": "Cypriot passport", "CZ": "Czech passport",
    "CD": "Democratic Republic of the Congo passport", "DK": "Danish passport", "DJ": "Djiboutian passport",
    "DM": "Commonwealth of Dominica passport", "DO": "Dominican Republic passport", "EC": "Ecuadorian passport",
    "EG": "Egyptian passport", "SV": "Salvadoran passport", "GQ": "Equatorial Guinean passport", "ER": "Eritrean passport",
    "EE": "Estonian passport", "SZ": "Swazi passport", "ET": "Ethiopian passport", "FJ": "Fijian passport",
    "FI": "Finnish passport", "FR": "French passport", "GA": "Gabonese passport", "GM": "Gambian passport",
    "GE": "Georgian passport", "DE": "German passport", "GH": "Ghanaian passport", "GR": "Greek passport",
    "GD": "Grenadian passport", "GT": "Guatemalan passport", "GN": "Guinean passport", "GW": "Guinea-Bissau passport",
    "GY": "Guyanese passport", "HT": "Haitian passport", "HN": "Honduran passport", "HU": "Hungarian passport",
    "IS": "Icelandic passport", "IN": "Indian passport", "ID": "Indonesian passport", "IR": "Iranian passport",
    "IQ": "Iraqi passport", "IE": "Irish passport", "IL": "Israeli passport", "IT": "Italian passport",
    "CI": "Ivorian passport", "JM": "Jamaican passport", "JP": "Japanese passport", "JO": "Jordanian passport",
    "KZ": "Kazakhstani passport", "KE": "Kenyan passport", "KI": "Kiribati passport", "KW": "Kuwaiti passport",
    "KG": "Kyrgyzstani passport", "LA": "Laotian passport", "LV": "Latvian passport", "LB": "Lebanese passport",
    "LS": "Lesotho passport", "LR": "Liberian passport", "LY": "Libyan passport", "LI": "Liechtenstein passport",
    "LT": "Lithuanian passport", "LU": "Luxembourgish passport", "MG": "Malagasy passport", "MW": "Malawian passport",
    "MY": "Malaysian passport", "MV": "Maldivian passport", "ML": "Malian passport", "MT": "Maltese passport",
    "MH": "Marshallese passport", "MR": "Mauritanian passport", "MU": "Mauritian passport", "MX": "Mexican passport",
    "FM": "Micronesian passport", "MD": "Moldovan passport", "MC": "Monégasque passport", "MN": "Mongolian passport",
    "ME": "Montenegrin passport", "MA": "Moroccan passport", "MZ": "Mozambican passport", "MM": "Myanmar passport",
    "NA": "Namibian passport", "NR": "Nauruan passport", "NP": "Nepalese passport", "NL": "Dutch passport",
    "NZ": "New Zealand passport", "NI": "Nicaraguan passport", "NE": "Nigerien passport", "NG": "Nigerian passport",
    "KP": "North Korean passport", "MK": "North Macedonian passport", "NO": "Norwegian passport", "OM": "Omani passport",
    "PK": "Pakistani passport", "PW": "Palauan passport", "PS": "Palestinian passport", "PA": "Panamanian passport",
    "PG": "Papua New Guinean passport", "PY": "Paraguayan passport", "PE": "Peruvian passport", "PH": "Philippine passport",
    "PL": "Polish passport", "PT": "Portuguese passport", "QA": "Qatari passport", "RO": "Romanian passport",
    "RU": "Russian passport", "RW": "Rwandan passport", "KN": "Saint Kitts and Nevis passport", "LC": "Saint Lucian passport",
    "VC": "Saint Vincent and the Grenadines passport", "WS": "Samoan passport", "SM": "San Marino passport",
    "SA": "Saudi passport", "SN": "Senegalese passport", "RS": "Serbian passport", "SC": "Seychellois passport",
    "SL": "Sierra Leonean passport", "SG": "Singapore passport", "SK": "Slovak passport", "SI": "Slovenian passport",
    "SB": "Solomon Islands passport", "SO": "Somali passport", "ZA": "South African passport", "KR": "South Korean passport",
    "SS": "South Sudanese passport", "ES": "Spanish passport", "LK": "Sri Lankan passport", "SD": "Sudanese passport",
    "SR": "Surinamese passport", "SE": "Swedish passport", "CH": "Swiss passport", "SY": "Syrian passport",
    "ST": "Santomean passport", "TW": "Taiwan passport", "TJ": "Tajik passport", "TZ": "Tanzanian passport",
    "TH": "Thai passport", "TL": "Timor-Leste passport", "TG": "Togolese passport", "TO": "Tongan passport",
    "TT": "Trinidad and Tobago passport", "TN": "Tunisian passport", "TM": "Turkmen passport", "TV": "Tuvaluan passport",
    "TR": "Turkish passport", "UG": "Ugandan passport", "UA": "Ukrainian passport", "AE": "Emirati passport",
    "GB": "British passport", "US": "United States passport", "UY": "Uruguayan passport", "UZ": "Uzbekistan passport",
    "VU": "Vanuatu passport", "VA": "Vatican City and Holy See passports", "VE": "Venezuelan passport",
    "VN": "Vietnamese passport", "YE": "Yemeni passport", "ZM": "Zambian passport", "ZW": "Zimbabwean passport",
}

# hex, EN name, ZH name, group key
COLORS = {
    "burgundy": ("#6b1d2a", "Burgundy red", "酒紅色"),
    "green": ("#12402b", "Dark green", "墨綠色"),
    "navy": ("#16294a", "Navy blue", "深藍色"),
    "black": ("#1a1a1f", "Black", "黑色"),
    "crimson": ("#9b1b30", "Crimson red", "緋紅色"),
    "red": ("#c8102e", "Bright red", "鮮紅色"),
    "maroon": ("#6e1f2a", "Maroon", "褐紅色"),
    "teal": ("#0f5c62", "Teal green", "藍綠色"),
    "blue": ("#1d4e89", "Blue", "藍色"),
}

EU = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()
GREEN = "DZ BH BD BN KM EG GM GN GW ID IR JO KW MY MV MR MA NE NG PK PS QA SA SN SD TN TR AE YE BJ BF CM CV TD CI DJ GQ ML ML MR NE SN SL TG".split()
# Indonesia current cover is red; keep ID out of green below.
GREEN = [c for c in GREEN if c != "ID"]
NAVY = "US CA AU IN KR CN_SKIP MX AR CL CO PE UY PY BO EC VE GY SR CU DO HT JM TT BS BB BZ CR PA GT HN SV NI FJ PG SB WS TO VU NR TV PW FM MH KI IL UA GE AM AZ KZ UZ TM KG TJ MN PH LK NP BT MM KH LA BN TL ZA KE TZ UG RW ET ZM ZW BW NA MW MZ AO CD CG GA GQ CF SS SO ER DJ LY IQ SY LB OM AF KP".split()
NAVY = [c for c in NAVY if c != "CN_SKIP"]

COLOR_OF = {}
for cid in EU:
    COLOR_OF[cid] = "burgundy"
for cid in GREEN:
    COLOR_OF[cid] = "green"
for cid in NAVY:
    COLOR_OF.setdefault(cid, "navy")

SPECIAL_COLOR = {
    "JP": "crimson", "TW": "green", "ID": "teal", "NZ": "black", "CH": "red", "GB": "navy",
    "CN": "crimson", "SG": "red", "TH": "maroon", "VN": "green", "MY": "red", "NO": "red",
    "IS": "navy", "LI": "navy", "MC": "red", "SM": "burgundy", "VA": "red", "AD": "burgundy",
    "AL": "burgundy", "BA": "navy", "ME": "burgundy", "MK": "burgundy", "RS": "burgundy",
    "MD": "navy", "BY": "navy", "RU": "burgundy", "UA": "navy", "TR": "burgundy",
    "BR": "navy", "AR": "navy", "UY": "navy", "PY": "navy", "BO": "green",
    "GY": "green", "SR": "green", "JM": "navy", "TT": "navy", "BB": "navy", "BS": "navy",
    "AG": "navy", "DM": "navy", "GD": "navy", "KN": "navy", "LC": "navy", "VC": "navy",
    "HT": "navy", "CU": "navy", "DO": "navy", "BZ": "navy", "GY": "green",
    "AU": "navy", "FJ": "navy", "PG": "navy", "SB": "navy", "VU": "navy", "WS": "navy",
    "TO": "navy", "KI": "navy", "TV": "navy", "NR": "navy", "PW": "navy", "FM": "navy", "MH": "navy",
    "ZA": "green", "BW": "navy", "NA": "navy", "LS": "navy", "SZ": "navy", "MW": "navy",
    "ZM": "green", "ZW": "navy", "MZ": "green", "AO": "navy", "MG": "green", "MU": "navy",
    "SC": "navy", "KM": "green", "ST": "green", "CV": "green", "GW": "green",
    "GH": "green", "LR": "navy", "SL": "green", "GM": "green", "GN": "green",
    "ML": "green", "BF": "green", "NE": "green", "NG": "green", "BJ": "green", "TG": "green",
    "CI": "green", "SN": "green", "MR": "green", "CM": "green", "TD": "green", "CF": "green",
    "CG": "green", "CD": "navy", "GA": "green", "GQ": "green", "BI": "green", "RW": "navy",
    "KE": "navy", "TZ": "navy", "UG": "navy", "SS": "navy", "SD": "green", "ET": "navy",
    "SO": "green", "DJ": "green", "ER": "green", "EG": "green", "LY": "green", "TN": "green",
    "MA": "green", "DZ": "green", "MR": "green", "EH": "green",
    "SA": "green", "AE": "green", "QA": "green", "KW": "green", "BH": "green", "OM": "green",
    "YE": "green", "JO": "green", "IQ": "green", "SY": "navy", "LB": "navy", "PS": "green",
    "IR": "green", "AF": "green", "PK": "green", "BD": "green", "MV": "green",
    "IN": "navy", "LK": "navy", "NP": "navy", "BT": "navy", "MM": "navy", "TH": "maroon",
    "KH": "burgundy", "LA": "navy", "VN": "navy", "MY": "red", "SG": "red", "BN": "red",
    "PH": "maroon", "TL": "burgundy", "ID": "teal", "CN": "crimson", "KP": "navy", "KR": "navy",
    "JP": "crimson", "TW": "green", "MN": "navy", "KZ": "navy", "UZ": "green", "TM": "green",
    "KG": "navy", "TJ": "green", "AZ": "navy", "AM": "navy", "GE": "navy",
    "IL": "navy", "CY": "burgundy", "MT": "burgundy", "TR": "burgundy",
    "US": "navy", "CA": "navy", "MX": "green", "GT": "navy", "BZ": "navy", "SV": "navy",
    "HN": "navy", "NI": "navy", "CR": "navy", "PA": "navy", "CU": "navy",
    "CO": "navy", "VE": "navy", "EC": "navy", "PE": "maroon", "CL": "navy",
    "AR": "navy", "UY": "navy", "PY": "navy", "BO": "green", "BR": "navy",
    "GB": "navy", "IE": "burgundy", "IS": "navy", "NO": "red", "CH": "red", "NZ": "black",
}

GROUP_STORY = {
    "burgundy": (
        "This burgundy cover follows the European Union passport colour used by member states, a shared look that became standard after the 1980s.",
        "這本酒紅色封面沿用歐盟成員國護照的共同色系，1980 年代後逐漸成為標準外觀。",
    ),
    "green": (
        "The dark green cover is common among many Islamic, African, and some Asian states, where green is a traditional colour of faith, land, or regional identity.",
        "墨綠色封面常見於許多伊斯蘭、非洲與部分亞洲國家，綠色常連結信仰、土地或區域認同。",
    ),
    "navy": (
        "The navy cover belongs to a widespread New World, Commonwealth, and East Asian passport tradition, chosen for a formal, durable diplomatic look.",
        "深藍色封面屬於美洲、大英國協與東亞常見的護照傳統，看起來正式而耐用。",
    ),
    "black": (
        "The black cover is a distinctive national choice, giving the booklet a formal, high-contrast look against silver or gold foil.",
        "黑色封面是鮮明的國家選擇，與銀色或金色燙印形成正式而高對比的外觀。",
    ),
    "crimson": (
        "The crimson or deep red cover is a long-standing East Asian diplomatic colour, used to signal a formal national travel document.",
        "緋紅或深紅封面是東亞常見的正式旅行證件顏色，用來標示國家護照。",
    ),
    "red": (
        "The bright red cover is a bold national colour, often tied to the flag or a historic state emblem.",
        "鮮紅色封面是醒目的國家代表色，常與國旗或歷史國徽相連。",
    ),
    "maroon": (
        "The maroon cover sits between red and brown, a traditional diplomatic shade used by several countries.",
        "褐紅色封面介於紅與棕之間，是若干國家沿用的傳統外交色。",
    ),
    "teal": (
        "The teal-green cover recalls an earlier generation of this country's passport before a later redesign.",
        "藍綠色封面令人想起這個國家較早一代的護照，後來才改版。",
    ),
    "blue": (
        "The blue cover is a classic diplomatic colour used to distinguish the national passport.",
        "藍色封面是經典的外交證件顏色，用來辨識國家護照。",
    ),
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

OVERRIDES = {
    "JP": {
        "color": (
            "Japan’s ordinary 10-year passport uses a crimson-red cover, while the 5-year passport is navy. The red booklet is the one most travellers know.",
            "日本一般十年效期護照是緋紅色封面，五年效期則是深藍色。多數旅客熟悉的是這本紅色護照。",
        ),
        "emblem": (
            "The cover shows the 16-petal chrysanthemum seal, with Japanese and English titles and the ICAO biometric e-passport symbol.",
            "封面有十六瓣菊花紋章，並印有日文與英文名稱，以及國際民航組織的生物特徵電子護照標誌。",
        ),
    },
    "TW": {
        "color": (
            "Taiwan’s passport uses a dark green cover. The 2021 redesign kept that green while enlarging the word TAIWAN on the front.",
            "台灣護照採用墨綠色封面。2021 年改版仍維持綠色，並把封面的 TAIWAN 字樣放大。",
        ),
        "emblem": (
            "The cover carries the national emblem, REPUBLIC OF CHINA and TAIWAN lettering, and the biometric symbol.",
            "封面有國徽、REPUBLIC OF CHINA 與 TAIWAN 字樣，以及生物特徵電子護照標誌。",
        ),
    },
    "ID": {
        "color": (
            "Indonesia moved from a teal-green cover to a red-and-white design that echoes the national flag, Sang Saka Merah Putih.",
            "印尼護照從藍綠色封面改為呼應國旗「聖紅白旗」的紅白設計。",
        ),
        "emblem": (
            "The cover features the Garuda Pancasila emblem, with Indonesian and English titles and the biometric symbol.",
            "封面有鷹徽 Pancasila，並印有印尼文與英文名稱，以及生物特徵電子護照標誌。",
        ),
    },
    "NZ": {
        "color": (
            "New Zealand’s passport is black, a distinctive cover that sets it apart from Australia’s navy booklet.",
            "紐西蘭護照是黑色封面，和澳洲的深藍色護照明顯不同。",
        ),
        "emblem": (
            "The cover shows the silver fern and the coat of arms, with English and Māori titles and the biometric symbol.",
            "封面有銀色蕨葉與國徽，並印有英文與毛利文名稱，以及生物特徵電子護照標誌。",
        ),
    },
    "CH": {
        "color": (
            "Switzerland’s passport is bright red, matching the national colour rather than the EU burgundy used by many neighbours.",
            "瑞士護照是鮮紅色，呼應國家代表色，而不是許多鄰國使用的歐盟酒紅色。",
        ),
        "emblem": (
            "The cover shows the white Swiss cross, with titles in German, French, Italian, Romansh, and English.",
            "封面有白色瑞士十字，並以德、法、義、羅曼什與英文標示。",
        ),
    },
    "US": {
        "color": (
            "The United States passport uses a navy-blue cover, a long-standing American diplomatic colour.",
            "美國護照採用深藍色封面，是美國長久以來的外交證件顏色。",
        ),
        "emblem": (
            "The cover shows the Great Seal bald eagle, with gold foil lettering and the biometric symbol.",
            "封面有國璽上的白頭海鵰，並以金色燙印文字與生物特徵標誌裝飾。",
        ),
    },
    "GB": {
        "color": (
            "The current British passport returned to a dark navy cover after the earlier burgundy European Union design.",
            "現行英國護照在先前的歐盟酒紅色之後，恢復深海軍藍封面。",
        ),
        "emblem": (
            "The cover shows the Royal Arms, with gold foil titles and the biometric symbol.",
            "封面有王室紋章，並以金色燙印名稱與生物特徵標誌裝飾。",
        ),
    },
    "BR": {
        "color": (
            "Brazil’s passport uses a navy-blue cover in the Mercosur and South American diplomatic tradition.",
            "巴西護照採用深藍色封面，屬於南方共同市場與南美洲的外交證件傳統。",
        ),
        "emblem": (
            "The cover shows the national arms with the Southern Cross theme, plus Mercosur lettering and the biometric symbol.",
            "封面有帶南十字意象的國徽，並有南方共同市場字樣與生物特徵標誌。",
        ),
    },
    "KR": {
        "color": (
            "South Korea’s passport uses a navy-green cover, a formal East Asian diplomatic colour.",
            "南韓護照採用深藍綠色封面，是東亞正式的外交證件顏色。",
        ),
        "emblem": (
            "The cover shows the national emblem with the taegeuk motif, Korean and English titles, and the biometric symbol.",
            "封面有太極意象的國徽、韓文與英文名稱，以及生物特徵電子護照標誌。",
        ),
    },
    "CN": {
        "color": (
            "China’s passport uses a crimson-red cover, matching a long-standing national colour.",
            "中國護照採用緋紅色封面，呼應長久以來的國家代表色。",
        ),
        "emblem": (
            "The cover shows the national emblem, with Chinese and English titles and the biometric symbol.",
            "封面有國徽、中文與英文名稱，以及生物特徵電子護照標誌。",
        ),
    },
    "FR": {
        "color": (
            "France’s passport is EU burgundy, the shared European cover colour.",
            "法國護照是歐盟酒紅色，屬於歐洲共同的封面色。",
        ),
        "emblem": (
            "The cover shows the French Republic emblem, with French and English titles and the biometric symbol.",
            "封面有法蘭西共和國徽記、法文與英文名稱，以及生物特徵標誌。",
        ),
    },
    "DE": {
        "color": (
            "Germany’s passport is EU burgundy, with a formal gold-foil layout.",
            "德國護照是歐盟酒紅色，並以正式的金色燙印編排。",
        ),
        "emblem": (
            "The cover shows the federal eagle, with German and English titles and the biometric symbol.",
            "封面有聯邦之鷹、德文與英文名稱，以及生物特徵標誌。",
        ),
    },
    "SG": {
        "color": (
            "Singapore’s passport uses a red cover, a distinctive national colour in Southeast Asia.",
            "新加坡護照採用紅色封面，是東南亞鮮明的國家代表色。",
        ),
        "emblem": (
            "The cover shows the national coat of arms, with English, Malay, Chinese, and Tamil titles.",
            "封面有國徽，並以英文、馬來文、中文與坦米爾文標示。",
        ),
    },
    "AU": {
        "color": (
            "Australia’s passport uses a navy cover, a Commonwealth diplomatic colour.",
            "澳洲護照採用深藍色封面，屬於大英國協的外交證件顏色。",
        ),
        "emblem": (
            "The cover shows the Commonwealth Coat of Arms, with gold foil titles and the biometric symbol.",
            "封面有聯邦國徽、金色燙印名稱，以及生物特徵標誌。",
        ),
    },
    "CA": {
        "color": (
            "Canada’s passport uses a navy cover, a formal North American diplomatic colour.",
            "加拿大護照採用深藍色封面，是北美正式的外交證件顏色。",
        ),
        "emblem": (
            "The cover shows the Canadian coat of arms, with English and French titles and the biometric symbol.",
            "封面有加拿大國徽、英文與法文名稱，以及生物特徵標誌。",
        ),
    },
    "IN": {
        "color": (
            "India’s passport uses a navy-blue cover, the standard Indian travel-document colour.",
            "印度護照採用深藍色封面，是印度旅行證件的標準顏色。",
        ),
        "emblem": (
            "The cover shows the Lion Capital of Ashoka, with Hindi and English titles and the biometric symbol.",
            "封面有阿育王獅柱國徽、印地文與英文名稱，以及生物特徵標誌。",
        ),
    },
}


def emblem_story(name, name_zh):
    return (
        f"The cover of the {name} passport carries the national emblem or seal, the country name, and the ICAO biometric e-passport symbol used on modern chip passports.",
        f"{name_zh}護照封面有國徽或印信、國名，以及現代晶片護照使用的國際民航組織生物特徵電子護照標誌。",
    )


def main():
    countries = json.loads((ROOT / "public/data/learn-countries.json").read_text())
    out = {}
    missing = []
    for country in countries:
        cid = country["id"]
        if cid not in WIKI:
            missing.append(cid)
            continue
        group = SPECIAL_COLOR.get(cid) or COLOR_OF.get(cid) or "navy"
        hex_, en_name, zh_name = COLORS[group]
        color_story, color_story_zh = GROUP_STORY[group]
        emblem, emblem_zh = emblem_story(country["name"], country["nameZh"])
        if cid in OVERRIDES:
            color_story, color_story_zh = OVERRIDES[cid]["color"]
            emblem, emblem_zh = OVERRIDES[cid]["emblem"]
        out[cid] = {
            "wikiTitle": WIKI[cid],
            "coverColorHex": hex_,
            "coverColorName": en_name,
            "coverColorNameZh": zh_name,
            "colorStory": color_story,
            "colorStoryZh": color_story_zh,
            "emblemStory": emblem,
            "emblemStoryZh": emblem_zh,
        }
        if cid in COVER_FILE:
            out[cid]["coverFile"] = COVER_FILE[cid]
    dest = ROOT / "public/data/learn-passports.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print(f"wrote {dest} count={len(out)} missing={missing}")


if __name__ == "__main__":
    main()
