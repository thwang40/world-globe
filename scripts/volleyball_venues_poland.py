#!/usr/bin/env python3
"""Polish volleyball venue stories (men's and women's TAURON Liga)."""
# ruff: noqa: E501

from _volleyball_venue_compact import _e

_PL = "https://pl.wikipedia.org/wiki/"
_MEN = _PL + "Tauron_Liga_(mężczyzn)"
_WOMEN = "https://websites.volleystation.com/website/23/en/phase-6036-tlk-2627-fz/teams/"

DETAILS = {
    "vb-std-osir-zawiercie": _e(
        (
            "The OSiR II hall on Blanowska Street was built next to Primary School No 6. It started with room for about 1,000 people and 702 seats.",
            "OSiR II體育館位於Blanowska街、緊鄰第6小學，啟用時約可容1,000人，其中座位702席。",
        ),
        (
            "When Warta reached the top league in 2017, mobile stands were bought to meet league requirements, lifting capacity to 1,500.",
            "2017年Warta升上頂級聯賽後，為符合賽事規定添購活動看台，容量提高到1,500人。",
        ),
        (
            "Warta's rise made this small hall a Champions League address: the club reached the final in both 2025 and 2026.",
            "Warta的崛起讓這座小館登上歐洲版圖，球隊2025與2026年連兩年打進歐洲冠軍聯賽決賽。",
        ),
        (
            "The Zawiercie volleyball section dates to 1972 and was revived in 2011. It won the Polish Cup and Super Cup in 2024 and its first national title in 2025-26.",
            "Zawiercie的排球隊始於1972年，2011年重新組隊；2024年包下波蘭盃與超級盃，2025-26球季首度奪得全國冠軍。",
        ),
        (
            "The hall is at 40 Blanowska Street in Zawiercie, in the Silesian region. Seats are limited, so buy early.",
            "地址為Zawiercie市Blanowska街40號。座位有限，建議提早購票。",
        ),
        (
            _PL + "Hala_widowiskowo-sportowa_OSiR_II_w_Zawierciu",
            _PL + "Warta_Zawiercie_(piłka_siatkowa)",
            _MEN,
        ),
    ),
    "vb-std-globus": _e(
        (
            "Lublin planned a bigger arena in the late 1990s because the old hall on Zygmuntowskie Avenue was too small for the city's European handball nights. Construction began in 1999.",
            "Lublin原有的舊館常容不下手球女將的歐戰觀眾，市政府於1990年代末規畫新館，1999年開工。",
        ),
        (
            "The arena offers up to 5,821 seats, including 1,424 on the floor, under a roof reaching 23.8 metres.",
            "最多可設5,821席（含場內1,424席），館內最高23.8公尺。",
        ),
        (
            "In October 2021 the city council named the building after Tomasz Wójtowicz, one of Poland's greatest volleyball players.",
            "2021年10月，市議會以波蘭排球名將Tomasz Wójtowicz為本館命名。",
        ),
        (
            "LUK Lublin, founded in August 2013, plays here. It took a medal in the Polish championship in 2025 and again in 2026, and won the CEV Challenge Cup in 2025.",
            "LUK Lublin於2013年8月成立，2025與2026年連兩年拿下波蘭聯賽獎牌，2025年並贏得CEV挑戰盃。",
        ),
        (
            "The hall is in Lublin with a paid car park of 228 spaces next door.",
            "球館旁設有228格付費停車場，開車前往相當方便。",
        ),
        (
            _PL + "Hala_Sportowo-Widowiskowa_„Globus”",
            _PL + "Luk_Lublin",
            _MEN,
        ),
    ),
    "vb-std-torwar": _e(
        (
            "In January 1953 Warsaw chose to build its first artificial ice rink beside the old Agrykola park. Julian Brzuchowski and Danuta Breda-Brzuchowska designed the roofed building, raised over the following four years.",
            "華沙決定在Agrykola公園一隅興建首座人工冰場，由Brzuchowski夫婦設計，1957年全部完工。",
        ),
        (
            "The site uses a natural slope as a windbreak and as support for the stands. The name joins the Polish words for skating track and Warsaw, and the hall now holds about 4,800.",
            "選址利用天然坡地擋暖風、撐看台；館名由「滑道」與「華沙」兩字組成，目前約可容4,800人。",
        ),
        (
            "The arena was rebuilt in the late 1990s and was one of the venues of EuroBasket 2009.",
            "1990年代末進行大改建，2009年也是歐洲男籃錦標賽場館之一。",
        ),
        (
            "Projekt Warszawa continues a volleyball section begun at the Warsaw University of Technology in 1954. It won the CEV Challenge Cup in 2024, and a farewell game in May 2025 retired Andrzej Wrona's number 8 here.",
            "Projekt Warszawa承襲1954年華沙理工大學排球隊的傳統，2024年贏得挑戰盃；2025年5月在此舉行Andrzej Wrona告別賽，8號球衣永久退役。",
        ),
        (
            "The hall is at 6a Łazienkowska Street, beside Legia's sports grounds and close to central Warsaw.",
            "地址為Łazienkowska街6a號，鄰近Legia運動園區，離市中心不遠。",
        ),
        (
            _PL + "Hala_Torwar",
            _PL + "Projekt_Warszawa",
            _MEN,
        ),
    ),
    "vb-std-podpromie": _e(
        (
            "Designed by Professor Stanisław Kuś, the Podpromie centre became Rzeszów's main arena and carries the name of Jan Strzelczyk.",
            "由Stanisław Kuś教授設計的Podpromie中心，是熱舒夫（Rzeszów）的主要大型場館，亦以Jan Strzelczyk命名。",
        ),
        (
            "It has 4,304 seats and can take up to 7,000 people, with facilities adapted for spectators with disabilities.",
            "固定座位4,304席、最多可容7,000人，無障礙設施完善。",
        ),
        (
            "Rzeszów volleyball moved into a new generation here, with men's and women's title contenders sharing the floor.",
            "男女兩支爭冠級球隊在此輪番登場，讓熱舒夫成為波蘭排球重鎮之一。",
        ),
        (
            "Resovia's volleyball section dates to 1937 and has seven Polish titles, including four between 1971 and 1975. The women of DevelopRes, founded in 2012, were champions in 2025.",
            "Resovia排球隊可追溯到1937年，擁有7座波蘭冠軍；2012年成立的DevelopRes女排則在2025年登頂。",
        ),
        (
            "The arena sits in central Rzeszów near the riverside boulevards and Olszynki park.",
            "球館在市中心，鄰近河濱步道與Olszynki公園。",
        ),
        (
            _PL + "Hala_Podpromie_w_Rzeszowie",
            _PL + "Resovia_(piłka_siatkowa)",
            _PL + "KS_DevelopRes_Rzeszów",
            _MEN,
            _WOMEN,
        ),
    ),
    "vb-std-energia-belchatow": _e(
        (
            "The Energia hall on Dąbrowskiego Street is linked to Primary School No 1 and is named after Edward Najgebauer, a former head of the Bełchatów power plant.",
            "Dąbrowskiego街的Energia館與第1小學相連，館名紀念Bełchatów電廠前總裁Edward Najgebauer。",
        ),
        (
            "There are 2,277 seats and 4,610 square metres of usable space, with a floor that can be split into three sectors.",
            "館內有2,277個座位、使用面積4,610平方公尺，地板可分隔為三區。",
        ),
        (
            "Skra have played their home matches here since August 2006, and the hall is certified for CEV Champions League volleyball.",
            "球館啟用那年8月起Skra就在此打主場，並取得歐洲冠軍聯賽認證。",
        ),
        (
            "Skra's volleyball section began in 1957, and the club holds nine Polish titles and seven cups. It reached the 2012 Champions League final and twice finished second at the Club World Championship.",
            "Skra排球隊成立於1957年，手握9座聯賽與7座盃賽冠軍，2012年打進歐冠決賽，兩度獲世界俱樂部亞軍。",
        ),
        (
            "Bełchatów is a power-industry town in the Łódź region, and the football stadium of GKS is nearby.",
            "Bełchatów是羅茲省的能源工業城，球館附近就是GKS足球場。",
        ),
        (
            _PL + "Hala_„Energia”",
            _PL + "Skra_Bełchatów",
            _MEN,
        ),
    ),
    "vb-std-urania": _e(
        (
            "Olsztyn opened Urania as its main hall and closed it in 2021 for a complete reconstruction. Only the reinforced concrete ring of the main arena was kept.",
            "Olsztyn的主要場館Urania於2021年封館重建，僅保留主場的鋼筋混凝土環形結構，新館2023年12月重新開放。",
        ),
        (
            "Urban Architect designed the new building, which seats 4,046, including 1,463 on mobile stands, under a roof 29 metres high at its peak.",
            "由Urban Architect事務所設計的新館可坐4,046人（含1,463席活動看台），屋頂最高29公尺。",
        ),
        (
            "The first match in the rebuilt arena was played on 17 December 2023, and Olsztyn is due to host World Championship matches in 2027.",
            "重建後首場比賽於2023年12月17日舉行，2027年男排世錦賽也將以Olsztyn為比賽城市之一。",
        ),
        (
            "AZS Olsztyn have played in Urania since 1983 and count five Polish titles and seven cups.",
            "AZS Olsztyn自1983年起以此為主場，累積5座波蘭聯賽冠軍與7座盃賽冠軍。",
        ),
        (
            "Urania stands at 44 Piłsudskiego Avenue in central Olsztyn and has an underground car park.",
            "地址為Piłsudskiego大道44號，附設地下停車場。",
        ),
        (
            "https://hala.olsztyn.eu/o-nas/",
            "https://www.energaindykpolazs.pl/hala-sportowa/",
            _PL + "Hala_Urania",
            _PL + "AZS_Olsztyn_(piłka_siatkowa)",
        ),
    ),
    "vb-std-azoty": _e(
        (
            "The Azoty hall serves the Azoty estate of Kędzierzyn-Koźle and took the name of former club president Kazimierz Pietrzyk in September 2025.",
            "Azoty體育館服務Kędzierzyn-Koźle市的Azoty社區，2025年9月以球隊前主席Kazimierz Pietrzyk命名。",
        ),
        (
            "It has 3,000 permanent seats and can be expanded to 6,000, with air conditioning and 60 monitoring cameras.",
            "固定座位3,000席、可擴充至6,000席，配有空調與60支監視攝影機。",
        ),
        (
            "Its opening match was a 3-0 Polish win over Slovakia in a men's international, and the family of a late club president has donated memorabilia for a display here.",
            "啟用首戰是波蘭男排以3比0擊敗斯洛伐克，館內也規畫展出前主席家屬捐贈的球隊紀念品。",
        ),
        (
            "ZAKSA, founded in March 1994 out of Chemik's volleyball section, has won the Champions League three times and the Polish title nine times.",
            "ZAKSA於1994年3月由Chemik排球隊改組而成，三度贏得歐洲冠軍聯賽、九度稱霸波蘭。",
        ),
        (
            "The arena is on the Azoty estate about 3 km from the town centre.",
            "球館在距市中心約3公里的Azoty社區。",
        ),
        (
            _PL + "Hala_Widowiskowo-Sportowa_Azoty",
            _PL + "ZAKSA_Kędzierzyn-Koźle",
            _MEN,
        ),
    ),
    "vb-std-ergo-arena": _e(
        (
            "Gdańsk and Sopot built Ergo Arena between 2007 and 2010. In 2009 the two cities adjusted their boundary so that the line splits the building into two equal halves.",
            "格但斯克與索波特兩市自2007年起合建Ergo Arena；2009年兩市還調整市界，讓界線正好把球館一分為二。",
        ),
        (
            "The multi-use arena has 7,657 fixed seats and 3,752 retractable ones, and can reach about 15,000 with standing room.",
            "固定座位7,657席、活動看台3,752席，加上站位最多約1萬5,000人。",
        ),
        (
            "Its official inauguration featured the men's national volleyball teams of Poland and Brazil.",
            "啟用典禮的重頭戲，是波蘭與巴西男排國家隊對戰。",
        ),
        (
            "Trefl Gdańsk, founded in 2005, climbed from the third tier and won the Polish Cup in 2015 and 2018 and was league runner-up in 2015.",
            "2005年成立的Trefl Gdańsk從第三級聯賽一路升級，2015與2018年贏得波蘭盃，2015年並獲聯賽亞軍。",
        ),
        (
            "The arena stands about 3 km from central Sopot and 1 km from the shore of the Gulf of Gdańsk.",
            "球館距索波特市中心約3公里，離格但斯克灣海岸約1公里。",
        ),
        (
            _PL + "Ergo_Arena",
            _PL + "Trefl_Gdańsk",
            _MEN,
        ),
    ),
    "vb-std-suwalki-arena": _e(
        (
            "Work on Suwałki Arena began in November 2017, and the cornerstone act was sealed in April 2018 beside the municipal stadium.",
            "Suwałki Arena於2017年11月動工，2018年4月在市立體育場旁舉行奠基儀式。",
        ),
        (
            "The compact arena holds 2,165 spectators and is run by the city sports and recreation centre.",
            "球館可容2,165名觀眾，由市立運動休閒中心管理。",
        ),
        (
            "On opening day Ślepsk Malow beat Indykpol AZS Olsztyn 3-1 in a league match.",
            "啟用當天Ślepsk Malow就以3比1擊敗AZS Olsztyn。",
        ),
        (
            "Ślepsk began in Augustów in 2004, moved to Suwałki in 2009, used a school gym and the city sports hall, and won promotion to the top league in 2018-19.",
            "2004年起步於Augustów的Ślepsk於2009年遷到Suwałki，先後借用中學體育館與市立球館，2018-19球季首度升上頂級聯賽。",
        ),
        (
            "Suwałki lies in Poland's north-east near the Lithuanian border, and the arena is next to the municipal stadium.",
            "Suwałki位於波蘭東北角、鄰近立陶宛邊境，球館就在市立體育場旁。",
        ),
        (
            _PL + "Suwałki_Arena",
            _PL + "Ślepsk_Malow_Suwałki",
            _MEN,
        ),
    ),
    "vb-std-jastrzebie": _e(
        (
            "The town's first sports hall, opened in July 1971, served coal-mine workers. A later modernisation was halted over substandard materials, and the city rebuilt the arena at a cost of 44 million zloty, reopening it in September 2011.",
            "鎮上第一座體育館於1971年7月啟用、服務煤礦員工；後續整修因建材不符規範停工，市府改採全面重建，耗資4,400萬茲羅提後重新開放。",
        ),
        (
            "The current arena holds 3,000 spectators.",
            "現館可容3,000名觀眾。",
        ),
        (
            "In 2026-27 the Ukrainian club Barkom plays its Polish league home matches here, bringing Lviv volleyball to Silesia.",
            "2026-27球季，烏克蘭球隊Barkom把波蘭聯賽主場設在此地，讓利沃夫排球在西利西亞落腳。",
        ),
        (
            "Barkom was founded in Lviv in 2009, won its first Ukrainian title in 2017-18 and has also collected Ukrainian cups and super cups.",
            "Barkom於2009年在利沃夫成立，2017-18球季首度奪得烏克蘭聯賽冠軍，也拿過盃賽與超級盃。",
        ),
        (
            "Jastrzębie-Zdrój is a mining and spa town in the south of the Silesian region.",
            "Jastrzębie-Zdrój是西利西亞省南部的礦業與療養小城。",
        ),
        (
            _PL + "Hala_Widowiskowo-Sportowa_w_Jastrzębiu-Zdroju",
            _PL + "Jastrzębie_Barkom",
            _MEN,
        ),
    ),
    "vb-std-arena-gorzow": _e(
        (
            "Arena Gorzów was built in Słowiański Park next to the Słowianka sports centre. Fort Polska prepared the final design and the building cost about 111 million zloty.",
            "Arena Gorzów建在Słowiański公園內、緊鄰Słowianka運動中心，由Fort Polska完成設計，總造價約1.11億茲羅提。",
        ),
        (
            "The main hall seats 5,050, and a training hall adds 141 more places.",
            "主館座位5,050席，訓練館另有141席。",
        ),
        (
            "The first league game inside was a women's basketball match on 16 December 2023 watched by nearly 4,000 people.",
            "館內首場聯賽是啟用當月16日的女子籃球賽，將近4,000名球迷到場。",
        ),
        (
            "Gorzów's top-flight men's side was created in May 2024 by merging Cuprum Lubin with the company behind the city's second-division team.",
            "Gorzów的頂級男排於2024年5月由Cuprum Lubin與當地二級球隊公司合併而成。",
        ),
        (
            "The arena is on the northern edge of the Staszica estate in Gorzów Wielkopolski.",
            "球館位於Gorzów Wielkopolski的Staszica社區北側。",
        ),
        (
            _PL + "Arena_Gorzów",
            _PL + "Cuprum_Stilon_Gorzów",
            _MEN,
        ),
    ),
    "vb-std-chelm-mosir": _e(
        (
            "Chełm's municipal hall at 2a Graniczna Street was opened with President Aleksander Kwaśniewski attending and was upgraded in 2025.",
            "Chełm市立體育館位於Graniczna街2a號，啟用典禮由時任總統Kwaśniewski出席，2025年完成升級。",
        ),
        (
            "It is a small hall with about 1,500 seats, including 70 for disabled spectators, and parking for 250 cars.",
            "屬於小型球館，約有1,500席（含70個身障席），周邊可停250輛車。",
        ),
        (
            "The club's climb to the top division brought PlusLiga-level volleyball to the city for the first time.",
            "球隊歷史性升級，讓這座城市首次迎來頂級男排。",
        ),
        (
            "ChKS Chełm was created in 2020 by merging UKS Tempo Chełm, founded in 1996, with Arka Wojsławice.",
            "ChKS Chełm於2020年由1996年成立的UKS Tempo Chełm與Arka Wojsławice合併而成。",
        ),
        (
            "Chełm is in eastern Poland near the Ukrainian border, and the hall is on Graniczna Street.",
            "Chełm位於波蘭東部、鄰近烏克蘭邊境，地址為Graniczna街2a號。",
        ),
        (
            "https://mosir.chelm.pl/miejska-hala-sportowa/",
            "https://www.supertydzien.pl/artykul/43119,od-historycznego-awansu-po-plan-nowej-hali-nowe-rozdanie-w-chks-i-ambitna-misja-prezes-kamili-grzywaczewskiej",
            _PL + "ChKS_Chełm",
        ),
    ),
    "vb-std-hala-czestochowa": _e(
        (
            "The Częstochowa hall rose on the site of a small playing field from 2010 and now carries the sponsor name DMD Arena.",
            "Częstochowa體育館在一塊小球場原址興建，2010年開工，目前冠名DMD Arena。",
        ),
        (
            "It holds 7,100 seats, of which 5,843 are permanent, and meets FIVB and FIBA requirements.",
            "共7,100席（固定5,843席），符合國際排總與國際籃總標準。",
        ),
        (
            "The inaugural event was the men's volleyball Super Cup between PGE Skra Bełchatów and Asseco Resovia, and the building won a second-class national construction award.",
            "啟用首秀是PGE Skra對Asseco Resovia的男排超級盃，建築本身還獲得波蘭年度營建競賽二等獎。",
        ),
        (
            "Norwid grew out of the youth club of a city high school named for poet Cyprian Norwid and joined the PlusLiga in 2023-24.",
            "Norwid源自以詩人Norwid命名的中學青年隊，2023-24球季登上PlusLiga。",
        ),
        (
            "The arena is at 4 Żużlowa Street in the Zawodzie-Dąbie district, next to the speedway stadium.",
            "地址在Zawodzie-Dąbie區Żużlowa街4號，就在賽車場旁。",
        ),
        (
            _PL + "Hala_Sportowa_Częstochowa",
            _PL + "Norwid_Częstochowa",
            _MEN,
        ),
    ),
    "vb-std-arena-katowice-hala": _e(
        (
            "The hall is part of the Arena Katowice complex on Nowa Bukowa Street, built together with the new municipal football stadium.",
            "本館是Nowa Bukowa街Arena Katowice園區的一部分，與新市立足球場一起興建。",
        ),
        (
            "It has 3,002 seats beside the 15,000-seat stadium, meets international federation standards and has VIP boxes, press areas and big screens.",
            "可容3,002人，與1萬5,000席的足球場相連，符合國際排總等標準，設有VIP包廂、記者席、餐飲區與大螢幕。",
        ),
        (
            "Its opening volleyball match was a Poland against Romania game ahead of the under-21 world championship.",
            "啟用戰是U21世界錦標賽前波蘭對羅馬尼亞的排球賽。",
        ),
        (
            "GKS Katowice revived its men's volleyball section in July 2016 and has played and trained in the new hall since 2025-26.",
            "GKS Katowice於2016年7月重建男排部門，如今在新館比賽與訓練。",
        ),
        (
            "The complex sits in the Załęska Hałda-Brynów district right beside the A4 motorway.",
            "園區位於Załęska Hałda-Brynów區，緊鄰A4高速公路，自行開車前往相當方便。",
        ),
        (
            "https://katowice.naszemiasto.pl/mecz-otwarcia-hali-areny-katowice-dla-wtajemniczonych-polska-zagrala-z-rumunia-przed-mistrzostwami-swiata-do-lat-21-zdjecia/ar/c2p2-27568495",
            "https://siatkowka.gkskatowice.eu/hala",
            "https://en.wikipedia.org/wiki/Arena_Katowice",
            _PL + "GKS_Katowice_(piłka_siatkowa)",
        ),
    ),
    "vb-std-bielsko-hala": _e(
        (
            "The hall in the Olszówka district was designed by the Bauren studio of Rybnik and built between 2009 and 2010.",
            "位於Olszówka區的體育館由Rybnik的Bauren建築事務所設計，2009年起興建。",
        ),
        (
            "It has 3,000 fixed seats, and about 1,500 chairs can be added on the floor for other events, on roughly 6,600 square metres.",
            "固定座位3,000席，舉辦其他活動時可再於場內加約1,500席，總面積約6,600平方公尺。",
        ),
        (
            "The first match was a BKS meeting with the Czech club Prostějov.",
            "啟用戰由BKS女排迎戰捷克球隊Prostějov。",
        ),
        (
            "BKS Stal is a multi-sport club founded in 1922; its women's volleyball team dates to 1951 and won the CRZZ Cup in 1955.",
            "BKS Stal是1922年成立的綜合體育會，女排始於1951年，1955年贏得CRZZ盃。",
        ),
        (
            "Officially named for Zbigniew Pietrzykowski, it is on Karbowa Street with more than 300 free parking places.",
            "球館官方以Zbigniew Pietrzykowski命名，位於Karbowa街26號，周邊有超過300個免費車位。",
        ),
        (
            _PL + "Hala_Widowiskowo-Sportowa_w_Bielsku-Białej",
            "https://www.bbosir.bielsko.pl/obiekty/hala-wielofunkcyjna-sportowo-widowiskowo-wystawiennicza-imienia-zbigniewa-pietrzykowskiego",
            _PL + "BKS_Stal_Bielsko-Biała",
            _WOMEN,
        ),
    ),
    "vb-std-mielec-mosir": _e(
        (
            "Mielec's new municipal sports hall stands on the former Hangar Arena site on Solskiego Street and replaced the demolished old hall.",
            "Mielec新市立體育館建在原Hangar Arena舊址、位於Solskiego街，取代已拆除的舊館。",
        ),
        (
            "The arena holds more than 3,000 spectators, in a 145 million złoty complex with an eight-lane 25-metre pool, a climbing wall and a cryotherapy chamber.",
            "可容超過3,000名觀眾；整個園區造價1億4,500萬茲羅提，另有8水道25公尺泳池、攀岩牆與低溫艙。",
        ),
        (
            "The city marked its opening as the return of a proper home for indoor sport after years without one.",
            "啟用時當地以「終於有了新球館」形容，結束多年缺少主場的日子。",
        ),
        (
            "Stal Mielec's women's volleyball section was founded in 1952 from a teacher-training school team and was the club's oldest women's section.",
            "Stal Mielec女排於1952年由師範學校球隊組成，是球會歷史最久的女子部門。",
        ),
        (
            "The hall is on Solskiego Street in Mielec, in the Subcarpathian region.",
            "地址為Mielec市Solskiego街1號，位於喀爾巴阡山麓省。",
        ),
        (
            "https://mosir.mielec.pl/hala-widowiskowo-sportowa-mosir/",
            "https://hej.mielec.pl/pl/19_wiadomosci-z-regionu/635_miasto-mielec/76379_nareszcie-nowa-hala-sportowa-w-mielcu-otwarta-foto-.html",
            "https://gospodarkapodkarpacka.pl/news/view/58173/nowa-hala-widowiskowo-sportowa-w-mielcu-uroczyscie-otwarta",
            _PL + "Stal_Mielec_(piłka_siatkowa_kobiet)",
        ),
    ),
    "vb-std-sport-arena-lodz": _e(
        (
            "Bonae Res of Kraków designed the arena, construction started in October 2016 and the works were finished in December 2017. It has been named after basketball great Józef Żyliński since September 2018.",
            "由克拉科夫Bonae Res事務所設計，2016年10月開工、2017年12月完工；啟用後以籃球名將Józef Żyliński命名。",
        ),
        (
            "Up to 3,017 people fit inside, with 2,129 fixed seats and 888 telescopic ones, and the building cost 38 million zloty.",
            "可容3,017人（固定2,129席、伸縮888席），造價3,800萬茲羅提。",
        ),
        (
            "Two Łódź women's volleyball sides share it, so city derbies are played on a single floor.",
            "兩支羅茲女排共用這座球館，城市德比就在同一塊地板上演。",
        ),
        (
            "ŁKS were Polish champions in 1983, 2019 and 2023. Budowlani, formed as a separate section in 2006, won the league and cup double in 2026.",
            "ŁKS曾在1983、2019與2023年奪冠；2006年成立的Budowlani則在2026年包下聯賽與盃賽雙冠。",
        ),
        (
            "The arena is on Unii Lubelskiej Street in Łódź.",
            "地址為羅茲Unii Lubelskiej街2號。",
        ),
        (
            _PL + "Sport_Arena_Łódź_im._Józefa_Żylińskiego",
            "https://www.lkscommerceconlodz.pl/hala/",
            _PL + "ŁKS_Łódź_(piłka_siatkowa_kobiet)",
            _PL + "Budowlani_Łódź_(piłka_siatkowa_kobiet)",
            _WOMEN,
        ),
    ),
    "vb-std-enea-arena-szczecin": _e(
        (
            "Enea Arena took shape on the Zawadzkiego-Klonowica estate from 2011, designed by the Chodor-Projekt office.",
            "Enea Arena自2011年起在Zawadzkiego-Klonowica社區興建，由Chodor-Projekt事務所設計。",
        ),
        (
            "It offers 5,055 fixed seats, about 25,500 square metres of usable space and an 850 square metre training hall with its own stand.",
            "固定座位5,055席，使用面積約2萬5,500平方公尺，另有附看台的850平方公尺訓練館。",
        ),
        (
            "Besides volleyball it can stage athletics, handball, basketball, tennis and gymnastics.",
            "除了排球，也能舉辦田徑、手球、籃球、網球與體操賽事。",
        ),
        (
            "Chemik Police, founded in 1988, holds eleven Polish titles, including a run of nine in a row that ended in 2022, and ten national cups.",
            "Chemik Police成立於1988年，11度奪下波蘭冠軍（含一段延續到2022年的九連霸），另有10座盃賽冠軍。",
        ),
        (
            "Trams 1, 3, 5 and 7 stop near the arena, and there are 562 car parking spaces.",
            "1、3、5、7號電車可達，停車場有562個車位。",
        ),
        (
            _PL + "Enea_Arena",
            _PL + "Chemik_Police_(piłka_siatkowa_kobiet)",
            _WOMEN,
        ),
    ),
    "vb-std-luczniczka": _e(
        (
            "Inter-Bud of Bydgoszcz built the hall between 2001 and 2002. Its name refers to the statue of the archer, a city symbol, and to the archery range that once stood on the site.",
            "由當地Inter-Bud公司興建，2001年開工；館名源自城市象徵「女弓箭手」雕像，以及原址曾有的射箭場。",
        ),
        (
            "Designed by Zenon Nowacki, it holds about 6,878 with fold-out stands and chairs and also has a bowling alley and fitness club.",
            "由建築師Zenon Nowacki設計，加上活動看台與座椅約可容6,878人，館內另有保齡球館與健身俱樂部。",
        ),
        (
            "It has staged World League volleyball, the 2009 women's European Championship and the 2014 men's World Championship.",
            "曾舉辦世界男排聯賽、2009年歐洲女排錦標賽與2014年男排世錦賽。",
        ),
        (
            "Pałac Bydgoszcz, founded in 1982, plays in the top league under the sponsor name Metalkas Pałac.",
            "成立於1982年的Pałac Bydgoszcz，冠名Metalkas Pałac角逐頂級聯賽。",
        ),
        (
            "The hall is on Toruńska Street, beside the archery grounds that moved next door.",
            "地址為Toruńska街59號，遷建後的射箭場就在旁邊。",
        ),
        (
            _PL + "Hala_Sportowo-Widowiskowa_Immobile_Łuczniczka",
            _PL + "KS_Pałac_Bydgoszcz",
            _WOMEN,
        ),
    ),
    "vb-std-radom-rcs": _e(
        (
            "Radom's new Sports Centre hall on Struga Street received its occupancy permit in December 2021 after a long build.",
            "Radom運動中心新體育館位於Struga街，歷經長期工程，終於在12月取得使用許可。",
        ),
        (
            "The arena holds 5,029 and has carried the name Enea Radom Sports Centre since May 2026.",
            "可容5,029人，2026年5月起冠名Enea Radom運動中心。",
        ),
        (
            "Radomka's Grand Prix PLS win in 2024 is among the club's recent highlights.",
            "Radomka在2024年贏得PLS Grand Prix，是近年代表成績。",
        ),
        (
            "Radomka was founded in Radom in 1971 as SKF Radomka, first reached the top flight in 1980 and merged with the local university sports club in 1998.",
            "Radomka於1971年以SKF Radomka名義成立，1980年首度升上頂級聯賽，1998年與當地理工大學體育會合併。",
        ),
        (
            "The hall is on Struga Street in Radom, about 100 km south of Warsaw.",
            "地址為Struga街63號，Radom位於華沙以南約100公里。",
        ),
        (
            "https://mosir.radom.pl/2021/12/03/hala-rcs-z-pozwoleniem-na-uzytkowanie/",
            "https://media.enea.pl/pr/869262/hala-sportowo-widowiskowa-w-radomiu-z-nowa-nazwa-enea-radomskie-centrum-sportu",
            "https://en.wikipedia.org/wiki/Radomskie_Centrum_Sportu",
            _PL + "Radomka_Radom",
        ),
    ),
    "vb-std-arena-kalisz": _e(
        (
            "Arena Kalisz on Wyszyńskiego Street was built from September 2005 to November 2006 and is run by the city sports and recreation centre.",
            "Wyszyńskiego街的Arena Kalisz於2005年9月開工，由市立運動休閒中心營運。",
        ),
        (
            "Its stands seat 3,164, and the city's MKS Kalisz handball team plays here too.",
            "看台可坐3,164人，當地手球隊MKS Kalisz也以這裡為主場。",
        ),
        (
            "It hosted the Polish Basketball League All-Star game in 2011 and the women's volleyball Polish Cup in April 2016, plus trade fairs and concerts.",
            "曾舉辦2011年波蘭籃球明星賽與2016年4月的女排波蘭盃，也舉行展覽與演唱會。",
        ),
        (
            "MKS Kalisz took Trefl Proxima Kraków's league place in 2018-19 and carries on a city volleyball line that included Augusto, champions in 1997 and 1998.",
            "MKS Kalisz於2018-19球季取得頂級聯賽席位，延續當地Augusto女排1997、1998兩奪冠軍的傳統。",
        ),
        (
            "Zbigniew Wojkowski's monument to handball players has stood outside the hall since 2018.",
            "館前自2018年起立有雕塑家Zbigniew Wojkowski創作的手球員紀念像。",
        ),
        (
            _PL + "Arena_Kalisz",
            _PL + "MKS_Kalisz_(piłka_siatkowa)",
            _WOMEN,
        ),
    ),
    "vb-std-mogilno-hala": _e(
        (
            "Financed by the town with regional and sports-ministry co-funding, the hall at Grobla 1b opened on 7 September 2012.",
            "Mogilno的Grobla街1b號體育館由鎮政府出資、省府與體育部共同補助，9月7日啟用。",
        ),
        (
            "The floor measures 25 by 47 metres and the 920 seats are split into 14 sectors, with a climbing wall, bowling lanes and a gym in the building.",
            "主場地25乘47公尺，920個座位分成14區，館內還有攀岩牆、保齡球道與健身房。",
        ),
        (
            "Sokół played their first top-flight match on 28 September 2024 and stayed up by finishing 11th that season.",
            "球隊2024年9月28日完成頂級聯賽首戰，首季排名第11成功保級。",
        ),
        (
            "Volleyball enthusiast Tadeusz Witek got the club going in 1989; Sokół won the second tier in 2023-24 and have played in the top league since 2024-25.",
            "俱樂部1989年由排球愛好者Tadeusz Witek推動成立；2023-24球季拿下二級聯賽冠軍，2024-25起角逐頂級聯賽。",
        ),
        (
            "Mogilno is a small town in the Kuyavian-Pomeranian region.",
            "Mogilno是庫亞維-波美拉尼亞省的小鎮。",
        ),
        (
            "https://mogilnosport.pl/o-nas/",
            "https://mogilno.pl/asp/hala-widowiskowosportowa,235",
            _PL + "Sokół_Mogilno",
        ),
    ),
    "vb-std-stegu-arena": _e(
        (
            "Governor Józef Buziński championed the round hall, long known as Okrąglak, which opened with a joint council session. He later had an identical Urania built in Olsztyn from the Opole plans.",
            "圓形的Okrąglak館由省長Józef Buziński力推，以省市議會聯合會議揭幕；他後來調任Olsztyn，還照同一套圖紙蓋了Urania。",
        ),
        (
            "Architect Jerzy Gottfried and engineer Władysław Feiferek designed it for up to 4,000 people, and it won the building minister's annual award. It was modernised between 2014 and 2017.",
            "建築師Jerzy Gottfried與結構工程師Władysław Feiferek設計，可容4,000人，曾獲建設部長年度獎；2014至2017年整修。",
        ),
        (
            "The arena also works as a concert hall and stages basketball, handball, badminton and futsal.",
            "除排球外，也舉辦音樂會、籃球、手球、羽球與五人制足球。",
        ),
        (
            "UNI Opole was created in 2016 with the University of Opole, won the second tier in its first season and reached the top league by winning the first division in 2020-21.",
            "2016年與奧波萊大學合作成立的UNI Opole，首季即拿下二級聯賽冠軍，2020-21球季再奪甲級冠軍升上Tauron聯賽。",
        ),
        (
            "The arena is on Oleska Street and belongs to the city sports and recreation centre.",
            "地址為Oleska街70號，由市立運動休閒中心所有。",
        ),
        (
            _PL + "Stegu_Arena",
            _PL + "UNI_Opole",
            _WOMEN,
        ),
    ),
    "vb-std-hala-orbita": _e(
        (
            "Orbita is a Wrocław complex by architect Marek Dziekoński, who also designed the Racławice Panorama rotunda, and its main rink opened to skaters in 1998.",
            "Orbita是Wrocław的體育娛樂園區，由建築師Marek Dziekoński設計（拉茨瓦維采全景畫圓廳也出自其手），主館全尺寸冰場1998年開放。",
        ),
        (
            "The large hall seats about 3,000 under a roof 29 metres high inside, and a smaller hall serves as rink or side court.",
            "大館約可坐3,000人，內部高29公尺，另有小館作冰場或副場。",
        ),
        (
            "Concerts, combat sports, congresses and trade fairs share the calendar with volleyball.",
            "除了排球，這裡也舉辦演唱會、格鬥賽事、研討會與展覽。",
        ),
        (
            "#VolleyWrocław is the city's women's club; it was league runner-up in 2014 and won the Grand Prix PLS from 2021 to 2023.",
            "#VolleyWrocław女排2014年獲聯賽亞軍，2021至2023年連續贏得PLS Grand Prix。",
        ),
        (
            "The venue is in Wrocław and is fully air conditioned and heated.",
            "球館位於弗羅茨瓦夫，全館空調並有暖氣。",
        ),
        (
            _PL + "Hala_„Orbita”",
            _PL + "VolleyWrocław",
            _WOMEN,
        ),
    ),
}
