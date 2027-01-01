"""Merge map pin kinds, guide links, thumbnails, and official URLs into Sydney guide JSON."""


def enrich_sydney_pins(payload: dict) -> None:
    meta = {
        "opera-house": {
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/sydney/sight-opera-house.webp",
            "officialUrl": "https://www.sydneyoperahouse.com/visit-us",
        },
        "harbour-bridge": {
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/sydney/sight-bridgeclimb.webp",
            "officialUrl": "https://www.bridgeclimb.com/",
        },
        "the-rocks": {
            "kind": "sight",
            "sectionId": "sights",
            "officialUrl": "https://www.sydney.com/destinations/sydney/sydney-city/the-rocks",
        },
        "circular-quay": {
            "kind": "hub",
            "sectionId": "transit",
            "officialUrl": "https://transportnsw.info/plan/trip/t#/station/21",
        },
        "botanic-garden": {
            "kind": "sight",
            "sectionId": "sights",
            "officialUrl": "https://www.botanicgardens.org.au/royal-botanic-garden",
        },
        "darling-harbour": {
            "kind": "sight",
            "sectionId": "sights",
            "officialUrl": "https://www.darlingharbour.com/",
        },
        "bondi-beach": {
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/sydney/sight-bondi-walk.webp",
            "officialUrl": "https://www.waverley.nsw.gov.au/our-city/walks/bondi-to-coogee-coastal-walk",
        },
        "manly": {
            "kind": "sight",
            "sectionId": "sights",
            "officialUrl": "https://transportnsw.info/routes/details/fren/061FL2/061FL2",
        },
        "taronga-zoo": {
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/sydney/sight-taronga.webp",
            "officialUrl": "https://taronga.org.au/sydney-zoo",
        },
        "qvb": {
            "kind": "sight",
            "sectionId": "sights",
            "officialUrl": "https://www.qvb.com.au/",
        },
        "katoomba": {
            "kind": "sight",
            "sectionId": "sights",
            "imageSrc": "img/cities/sydney/sight-blue-mountains.webp",
            "officialUrl": "https://www.sydney.com/destinations/blue-mountains",
        },
        "fish-market": {
            "kind": "food",
            "sectionId": "food",
            "imageSrc": "img/cities/sydney/food-fish-market.webp",
            "officialUrl": "https://www.sydneyfishmarket.com.au/",
        },
        "haymarket": {
            "kind": "food",
            "sectionId": "food",
            "officialUrl": "https://www.sydney.com/destinations/sydney/sydney-city/haymarket",
        },
        "cabramatta": {
            "kind": "food",
            "sectionId": "food",
            "officialUrl": "https://www.sydney.com/destinations/sydney/sydney-west/cabramatta",
        },
        "harrys-pie": {
            "kind": "food",
            "sectionId": "food",
            "officialUrl": "https://www.harryscafedewheels.com.au/",
        },
        "sydney-airport": {
            "kind": "hub",
            "sectionId": "airport",
            "imageSrc": "img/cities/sydney/airport-t1-arrivals.webp",
            "officialUrl": "https://www.sydneyairport.com.au/",
        },
        "central-station": {
            "kind": "hub",
            "sectionId": "airport-to-city",
            "officialUrl": "https://transportnsw.info/plan/trip/t#/station/21",
        },
    }
    extra_pins = [
        {
            "id": "sydney-airport",
            "nameEn": "Sydney Airport SYD",
            "nameZh": "雪梨機場",
            "lat": -33.9461,
            "lng": 151.177,
            "summaryEn": "International and domestic terminals for TPE–SYD flights.",
            "summaryZh": "台北—雪梨航班使用的國際與國內航廈。",
            "transitEn": "Train T8 Airport Line; airport station access fee applies on top of Opal caps.",
            "transitZh": "機場鐵路 T8；車站附加費不計入 Opal 日週上限。",
        },
        {
            "id": "central-station",
            "nameEn": "Central Station",
            "nameZh": "中央車站",
            "lat": -33.8833,
            "lng": 151.2065,
            "summaryEn": "Main rail hub for suburban lines, NSW TrainLink and airport trains.",
            "summaryZh": "市郊鐵路、城際火車與機場線的主要鐵道樞紐。",
            "transitEn": "All suburban lines, light rail L2/L3, and T8 to the airport.",
            "transitZh": "市郊各路線、輕軌 L2/L3，以及 T8 機場線。",
        },
    ]
    by_id = {p["id"]: p for p in payload.get("pins") or []}
    for pin in extra_pins:
        if pin["id"] not in by_id:
            payload.setdefault("pins", []).append(pin)
            by_id[pin["id"]] = pin
    for pin in payload.get("pins") or []:
        pid = pin.get("id")
        if pid and pid in meta:
            for key, val in meta[pid].items():
                pin[key] = val
        pin.setdefault("kind", "sight")