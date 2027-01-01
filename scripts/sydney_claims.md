# Sydney city guide — claims ledger

Checked date for fetched pages: **2027-01-01** unless noted. Image captures: **2027-01-01** (`scripts/capture-sydney-guide-screenshots.py`).

## Text claims

| Claim | Source URL | Verbatim quote |
| --- | --- | --- |
| China Airlines lists Sydney as a passenger destination. | https://en.wikipedia.org/wiki/China_Airlines_destinations | `>Sydney    Sydney Airport   Passenger` |
| EVA Air lists Sydney among destinations. | https://en.wikipedia.org/wiki/EVA_Air_destinations | `Sydney` (destination list) |
| Sydney on AEDT (UTC+11) vs Taiwan UTC+8 is a three-hour difference during daylight saving. | https://www.timeanddate.com/time/zone/australia/sydney | Page title `Time Zone & Clock Changes in Sydney, New South Wales, Australia` (offset data on page) |
| Cannot walk between international and domestic terminals; transfer options include bus and train. | https://www.sydneyairport.com.au/parking-and-transport/arriving/international/get-to-your-next-flight | `it is not possible to walk between the Domestic and International terminals` |
| Terminal Transfer Bus every 15 minutes 05:30–22:30, trip 10 minutes. | https://www.sydneyairport.com.au/parking-and-transport/arriving/international/get-to-your-next-flight | `runs every 15 minutes between 05:30 and 22:30. The trip takes 10 minutes` |
| Airport Link T1↔T2/T3: 2 minutes; Opal peak AUD 8.50, off-peak 7.30. | https://www.sydneyairport.com.au/parking-and-transport/arriving/international/get-to-your-next-flight | `costs $8.50 one way (peak) and $7.30 (off-peak), per person using an Opal card` |
| Train from airport to city about 13 minutes, about every 10 minutes. | https://www.sydneyairport.com.au/info-sheet/transport-options | `13 minutes by train from the city` and `approximately every 10 minutes` |
| Taxi/rideshare to CBD about 20 minutes, about AUD 45–55 one way. | https://www.sydneyairport.com.au/info-sheet/transport-options | `20 minute ride away and will cost about $45-$55 one way` |
| TRS refunds GST on eligible purchases when leaving Australia. | https://www.sydneyairport.com.au/info-sheet/tourist-refund-scheme-article | `allows the tax paid on the transaction to be reimbursed` |
| Fresh fruit and many foods must be declared or are not permitted. | https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in | `Fresh fruit` … `DON'T BRING` |
| Opal station access fee adult AUD 17.92 airport to other stations (14 Jul 2025). | https://en.wikipedia.org/wiki/Opal_card | `Domestic or International Airport to/from all other stations` … `$17.92` |
| Opal weekday daily cap AUD 19.30; Fri–Sun daily AUD 9.65; weekly AUD 50.00 adult (14 Jul 2025). | https://en.wikipedia.org/wiki/Opal_card | `Daily Monday–Thursday` `$19.30` … `Weekly` `$50.00` |
| New Sydney Fish Market opened 19 January 2026 at Blackwattle Bay. | https://www.infrastructure.nsw.gov.au/projects-nsw/completed/new-sydney-fish-market/ | `officially opened on Monday 19 January 2026` |
| Harry's Cafe de Wheels serves pies in Woolloomooloo since 1945 era. | https://www.harryscafedewheels.com.au/ | `Famous Pies and Hot Dogs since 1945` |

## Screenshot images

| File | Source URL | Capture date |
| --- | --- | --- |
| public/img/cities/sydney/flights-china-airlines.webp | https://www.china-airlines.com/tw/zh/fly/routes-map | 2027-01-01 |
| public/img/cities/sydney/flights-eva-air.webp | https://www.evaair.com/zh-tw/plan-and-book/network/ | 2027-01-01 |
| public/img/cities/sydney/airport-terminal-maps.webp | https://www.sydneyairport.com.au/airport-guide/arriving/international/maps | 2027-01-01 |
| public/img/cities/sydney/airport-t1-arrivals.webp | https://www.sydneyairport.com.au/airport-guide/arriving/international | 2027-01-01 |
| public/img/cities/sydney/abf-food.webp | https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in | 2027-01-01 |
| public/img/cities/sydney/airport-trs.webp | https://www.sydneyairport.com.au/info-sheet/tourist-refund-scheme-article | 2027-01-01 |
| public/img/cities/sydney/airportlink-fares.webp | https://www.airportlink.com.au/ | 2027-01-01 |
| public/img/cities/sydney/transport-trip-planner.webp | https://transportnsw.info/trip | 2027-01-01 |
| public/img/cities/sydney/opal-fares.webp | https://transportnsw.info/tickets-opal/opal-fares | 2027-01-01 |
| public/img/cities/sydney/opal-network-map.webp | https://transportnsw.info/document/6027/opal-network-map-2026.pdf | 2027-01-01 |
| public/img/cities/sydney/sight-opera-house.webp | https://www.sydneyoperahouse.com/visit-us | 2027-01-01 |
| public/img/cities/sydney/sight-bridgeclimb.webp | https://www.bridgeclimb.com/ | 2027-01-01 |
| public/img/cities/sydney/sight-taronga.webp | https://taronga.org.au/sydney-zoo | 2027-01-01 |
| public/img/cities/sydney/sight-blue-mountains.webp | https://www.sydney.com/destinations/blue-mountains | 2027-01-01 |
| public/img/cities/sydney/sight-bondi-walk.webp | https://www.waverley.nsw.gov.au/our-city/walks/bondi-to-coogee-coastal-walk | 2027-01-01 |
| public/img/cities/sydney/food-fish-market.webp | https://www.infrastructure.nsw.gov.au/projects-nsw/completed/new-sydney-fish-market/ | 2027-01-01 |
| public/img/cities/sydney/food-sydney.webp | https://www.sydney.com/things-to-do/food-and-drink | 2027-01-01 |

## Items not verified in this pass

- Exact **2027** nonstop TPE–SYD days, block times and per-airline frequency (airline sites blocked automated timetable fetch; screenshots show route pages only).
- **SmartGate** eligibility detail (reader link to ABF SmartGate page added; not quoted verbatim in ledger).
- **TRS minimum purchase threshold** amount (ATO TRS returned 403 to automated fetch; only programme description from Sydney Airport is stated).
- **Opal fare cap dollar amounts** rendered on transportnsw.info SPA (figures taken from Opal_card article citing Transport for NSW 14 July 2025; hub page screenshot does not show the table in headless HTML).
- **Bus route 420** specific stop sheet (transportnsw route page did not render trip detail in headless HTML).
- **Manly ferry ~20 minutes** and some pin-level transit timings (not individually sourced; wording kept as informal guidance).