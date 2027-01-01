#!/usr/bin/env python3
"""Japanese SV.League venue stories (men and women)."""
# ruff: noqa: E501

from _volleyball_venue_compact import _e

_JA = "https://ja.wikipedia.org/wiki/"
_SEASON = "https://www.svleague.jp/news/detail/100091/"


def _sv(slug):
    return f"https://www.svleague.jp/team/{slug}/"


DETAILS = {
    "vb-std-asahikawa": _e(
        (
            "Asahikawa's city gymnasium opened in 1979 inside Hanasaki Sports Park and is managed by the city sports association. Since April 2024 it has been branded Recruit Staffing Rick and Sue Asahikawa Gymnasium.",
            "旭川市總合體育館位於花咲運動公園內，由市體育協會管理；2024年4月起冠名「Recruit Staffing Rick & Sue旭川體育館」。",
        ),
        (
            "Besides the main court with spectator seats it has four smaller gym rooms, and the fixed seating is only about 1,500.",
            "除主競技場外另有4間體育室與訓練室，固定觀眾席僅約1,500席。",
        ),
        (
            "The limited capacity has become a local talking point because the new SV League asks for much bigger arenas, and a rebuilding plan is being discussed.",
            "由於SV聯賽要求至少5,000人的場館，這座小館的容量問題成為地方話題，改建計畫也持續討論。",
        ),
        (
            "Voreas grew out of a company team founded in 2011 and reached the second-tier ranks in 2017. The Asahikawa club now plays in SV League MEN.",
            "Voreas北海道前身是2011年成立的企業球隊，2017-18球季進入挑戰聯賽，如今是SV聯賽男子組球隊。",
        ),
        (
            "Most home games are played here, though bigger dates sometimes move to the Taisetsu Arena, so check each fixture.",
            "多數主場賽事在此舉行，大場面偶爾移師旭川大雪Arena，購票前請確認場地。",
        ),
        (
            _JA + "旭川市総合体育館",
            _JA + "ヴォレアス北海道",
            _sv("voreas"),
            _SEASON,
        ),
    ),
    "vb-std-sapporo46": _e(
        (
            "The Chuo gymnasium traces back to a martial-arts hall the city bought in 1946 and reopened in 1966 as Sapporo's first modern gym. Ageing facilities led to a move onto the former Hokkaido Gas factory site in the Kita 4 Higashi 6 redevelopment.",
            "中央體育館的前身可追溯到1946年市府收購的武道館，1966年改為札幌首座現代化綜合體育館；老舊後遷建到北海道瓦斯舊工廠用地的「北4東6」再開發區。",
        ),
        (
            "The naming-rights arena holds about 2,500, and an energy centre run by Hokkaido Gas supplies the district with power and heat.",
            "冠名「北瓦斯Arena札幌46」，約可容2,500人，區內由北海道瓦斯能源中心供電供熱。",
        ),
        (
            "It is also used by futsal club Espolada Hokkaido, so the calendar mixes volleyball with indoor football.",
            "日本五人制足球聯賽的Espolada北海道也以此為主場，排球與室內足球輪番登場。",
        ),
        (
            "Yellow Stars began in 2016 as the volleyball section of the Safilva community sports club and entered the SV League for 2026-27.",
            "Yellow Stars於2016年以Safilva綜合型運動俱樂部排球部起步，2026-27球季躋身SV聯賽。",
        ),
        (
            "It sits in Chuo ward close to the city centre, an easy add-on to a Sapporo trip.",
            "球館位於札幌市中央區、離市中心很近，很適合排進札幌行程。",
        ),
        (
            _JA + "札幌市中央体育館",
            _JA + "北海道イエロースターズ",
            _sv("hokkaidoys"),
            _SEASON,
        ),
    ),
    "vb-std-yoyogi-2": _e(
        (
            "The Yoyogi national stadium was built for the Tokyo Olympics, and its second gymnasium staged the basketball tournament while the main hall held swimming.",
            "代代木國立競技場為東京奧運而建，當年第一體育館作為游泳場館、第二體育館則舉行籃球賽。",
        ),
        (
            "Kenzo Tange handled the design and Yoshikatsu Tsuboi the structure, creating landmarks of post-war architecture that became national Important Cultural Properties in 2021.",
            "丹下健三負責建築設計、坪井善勝負責結構設計，是戰後現代建築的代表作，2021年列為日本國家重要文化財。",
        ),
        (
            "At the Tokyo 2020 Games the second gym hosted handball, while the Paralympics brought badminton and wheelchair rugby.",
            "2020東京奧運期間這裡舉行手球賽，帕運則在此進行羽球與輪椅橄欖球。",
        ),
        (
            "Great Bears were launched in June 2022 when Nature Lab took over the FC Tokyo team, with pink among the club colours.",
            "東京Great Bears於2022年6月由Nature Lab接手FC東京排球隊成立，粉紅色是隊色之一。",
        ),
        (
            "The address is 2-1-1 Jinnan in Shibuya, and the second gym opens onto a plaza facing Shibuya station and Koen-dori.",
            "地址為澀谷區神南2-1-1，第二體育館南側廣場面向澀谷車站與澀谷公園通。",
        ),
        (
            _JA + "国立代々木競技場",
            _JA + "東京グレートベアーズ",
            _sv("tokyogb"),
        ),
    ),
    "vb-std-matsumoto": _e(
        (
            "The Matsumoto city gymnasium was finished next to the prefectural culture hall and has used the Air Water Arena name since April 2024.",
            "松本市綜合體育館落成於長野縣松本文化會館旁，2024年4月起使用「Air Water Arena松本」之名。",
        ),
        (
            "The main arena seats up to 5,132 and fits three volleyball courts, with a separate sub-arena for warm-ups.",
            "主競技場最多5,132席、可鋪3面排球場，另設副場供熱身。",
        ),
        (
            "It hosted pool C of the 1998 and 2010 volleyball world championships and Japan's matches in the 2004 World League.",
            "曾是1998年與2010年排球世界錦標賽C組賽場，2004年世界聯賽日本隊賽事也在此舉行。",
        ),
        (
            "The Tridents were founded in 2008 as VC Nagano to chase a place in the V League and reached the top division in 2018.",
            "Tridents前身是2008年為挑戰V聯賽而成立的VC長野，2018年升上最高級別聯賽。",
        ),
        (
            "Two large car parks with about 650 spaces sit beside the arena, which also hosts Shinshu University's entrance ceremony.",
            "館旁兩座停車場合計約650格，信州大學入學式也在這裡舉行。",
        ),
        (
            _JA + "松本市総合体育館",
            _JA + "信州松本トライデンツ",
            _sv("matsumototd"),
        ),
    ),
    "vb-std-koryo": _e(
        (
            "Numazu replaced its 1973 civic gymnasium with Koryo Arena in the Koryo Park area, merging two older sports halls into one.",
            "沼津市在香陵公園一帶興建香陵Arena，取代1973年啟用的市民體育館，並整併兩座舊運動場館。",
        ),
        (
            "The four-storey reinforced-concrete complex has about 16,600 square metres of floor space, and its main arena seats about 2,030.",
            "4層鋼筋混凝土建築、總樓地板約1萬6,600平方公尺，主競技場約2,030席。",
        ),
        (
            "The Arrows play eight home matches here in 2026-27, including visits from Osaka Bluteon and Hokkaido Yellow Stars.",
            "2026-27球季有8場主場在此舉行，對手包括大阪Bluteon與北海道Yellow Stars。",
        ),
        (
            "Toray Arrows Shizuoka began in 1947 as a nine-a-side team at Toray's Shiga plant before moving to the Mishima factory in Shizuoka. In 2024 it joined the women's side under a wholly owned Toray Arrows company.",
            "東麗Arrows靜岡源自1947年東洋嫘縈滋賀工廠的9人制球隊，後遷至靜岡三島工廠；2024年與女隊一起改由東麗全資子公司營運。",
        ),
        (
            "The address is 15-1 Miyuki-cho in Numazu. The league registers the Mishima gym as the club base but other home dates move around, so check the venue for each match.",
            "地址為沼津市御幸町15-1；聯賽登錄的主場是三島市民體育館，其他主場另有移師，購票前請逐場確認場地。",
        ),
        (
            "https://izu.keizai.biz/headline/1640/",
            "https://corp.mizuno.com/jp/news-release/2023/20230221",
            "https://city.numazu.shizuoka.jp/shisei/pr/press/pdf/2026/20261030_4.pdf",
            "https://www.city.atami.lg.jp/kenko/sports/1017722.html",
            _JA + "東レアローズ静岡",
            _sv("trshizuoka"),
        ),
    ),
    "vb-std-okazaki": _e(
        (
            "The gymnasium in Okazaki Central General Park was completed in September 1991 and has been run by Okazaki Public Service since 2006.",
            "岡崎中央綜合公園總合體育館於1991年9月竣工，2006年起由岡崎Public Service擔任指定管理者。",
        ),
        (
            "The main hall fits four volleyball courts with 2,372 fixed and 2,301 movable seats, next to a separate martial-arts building.",
            "主館可鋪4面排球場，固定席2,372、活動席2,301，旁邊另有武道館。",
        ),
        (
            "The floor was renewed in fiscal 2008, and karate at the 1994 National Sports Festival and a 2016 grand sumo tour stop were held here.",
            "2008年度完成地板翻新；1994年愛知國體的空手道賽事與2016年大相撲岡崎場所也在此舉行。",
        ),
        (
            "JTEKT's team began in the 1950s as a Toyoda Machine Works nine-a-side side and won promotion to the V Premier League in 2013.",
            "JTEKT Stings源自1950年代豐田工機的9人制排球部，2013年升上V超級聯賽。",
        ),
        (
            "Take a Meitetsu bus from Higashi-Okazaki station to the Central General Park stop.",
            "可從名鐵東岡崎站搭名鐵巴士，在「中央總合公園」站下車。",
        ),
        (
            _JA + "岡崎中央総合公園総合体育館",
            _JA + "ジェイテクトSTINGS愛知",
            _sv("stingsaichi"),
        ),
    ),
    "vb-std-entrio": _e(
        (
            "Toyoda Gosei built Entrio for its 70th anniversary on former marshalling-yard land by the east exit of Inazawa station, finishing it in September.",
            "豐田合成為創立70週年，在稻澤站東口的舊調車場用地興建Entrio，2020年9月完工。",
        ),
        (
            "The name joins three bonds (en) of work, community and sport with the word trio, and the 2,160 square metre main arena fits three volleyball courts.",
            "名稱結合「工作、地域、運動」三緣的「緣（En）」與三重奏「Trio」，主競技場2,160平方公尺、可容3面排球場。",
        ),
        (
            "It was a handball venue for the 2026 Aichi-Nagoya Asian Games and staged the men's final.",
            "2026年愛知名古屋亞運以此作為手球場館，男子決賽也在此舉行。",
        ),
        (
            "The Wolfdogs began as a nine-a-side club at Nagoya Gosei in 1961, reached the top league in 1998 and took their current name in August 2019.",
            "Wolfdogs名古屋源自1961年名古屋橡膠公司的9人制球隊，1998年升上V聯賽，2019年8月改用現名。",
        ),
        (
            "It stands right by the east exit of JR Inazawa station on the Tokaido line.",
            "球館就在JR東海道線稻澤站東口旁。",
        ),
        (
            _JA + "豊田合成記念体育館",
            _JA + "ウルフドッグス名古屋",
            _sv("wdnagoya"),
        ),
    ),
    "vb-std-panasonic": _e(
        (
            "Matsushita Electric built the gymnasium for employee welfare in a corner of its training centre, and it later hosted the company's 50th anniversary ceremony.",
            "松下電器在員工研修所一隅建造這座福利體育館，1968年公司創業50週年典禮也在此舉行。",
        ),
        (
            "The hall is Panasonic's own company arena, with a large portrait of founder Konosuke Matsushita beside the stage.",
            "這是Panasonic自有的企業體育館，舞台右側掛著創辦人松下幸之助的大幅照片。",
        ),
        (
            "Konosuke Matsushita's company funeral was held here on 25 May 1989.",
            "1989年5月25日，松下幸之助的公司葬也在此舉行。",
        ),
        (
            "Bluteon began inside Matsushita in 1951, won its first national title in 1956 and its first Japan League crown in 1971. The former Panasonic Panthers now play as Osaka Bluteon.",
            "大阪Bluteon始於1951年松下電器社內球隊，1956年首奪全國冠軍、1971年首度稱霸日本聯賽，前身即Panasonic Panthers。",
        ),
        (
            "There is no public car park, so take the Keihan line to Hirakata-koen and a bus to the Satsukigaoka stop.",
            "場內沒有一般停車場，請搭京阪線到枚方公園站再轉巴士至「Satsukigaoka」站。",
        ),
        (
            _JA + "パナソニックアリーナ",
            _JA + "大阪ブルテオン",
            _sv("osakab"),
        ),
    ),
    "vb-std-asue-osaka": _e(
        (
            "Osaka's first central gymnasium stood near Osaka Castle from 1959. It moved to Yahataya Park for the 1997 National Sports Festival, with the new building completed in April of the previous year.",
            "初代大阪市中央體育館1959年建於大阪城附近；為迎接1997年國民體育大會遷到八幡屋公園，新館於1996年4月竣工。",
        ),
        (
            "Naming rights made it Asue Arena Osaka in July 2023. The main hall has 5,932 fixed seats plus 1,390 movable ones and can be reconfigured for each event.",
            "2023年7月起冠名Asue Arena大阪；主館固定席5,932席、可動席1,390席，能依活動調整配置。",
        ),
        (
            "Osaka's indoor showpiece shares Yahataya Park with the city pool, which moved to the same area at the time.",
            "館與同期遷來的大阪市立游泳池同在八幡屋公園，是港區的運動重心。",
        ),
        (
            "Suntory's Sunbirds were formed in 1973 and reached the top league two years later. Osaka Marvelous began in 1956 as a salt-and-tobacco monopoly team and now shares this arena.",
            "三得利Sunbirds成立於1973年、1975年首度升上日本聯賽；大阪Marvelous源自1956年日本專賣公社茨木工廠球隊，兩隊共用此館。",
        ),
        (
            "Use Exit 2-A of Asashiobashi station on the Chuo subway line, a three-minute walk west, and check which club is playing before buying.",
            "搭地鐵中央線到朝潮橋站、2-A出口往西步行約3分鐘；購票前請確認當天是男子或女子場次。",
        ),
        (
            _JA + "大阪市中央体育館",
            _JA + "サントリーサンバーズ大阪",
            _JA + "大阪マーヴェラス",
            _sv("suntory"),
            _sv("osaka"),
        ),
    ),
    "vb-std-ohama": _e(
        (
            "Sakai rebuilt the 1971 Ohama gymnasium through a private finance initiative, reopening it in April and adding the Daishin name a year later.",
            "堺市以PFI方式重建1971年開館的大濱體育館，4月重新啟用，翌年起冠名「大濱Daishin Arena」。",
        ),
        (
            "The arena holds about 2,600 in 1,620 fixed and 980 movable seats.",
            "館內約2,600席，其中固定席1,620、活動席980。",
        ),
        (
            "The park around it dates from 1879, drew visitors with seaside inns and an aquarium, and was the second site of the 1903 National Industrial Exhibition.",
            "周邊的大濱公園自1879年開園，昔日以臨海料理旅館與堺水族館聞名，1903年還是第五屆內國勸業博覽會的第二會場。",
        ),
        (
            "The Blazers descend from a Yahata Steel team founded in 1939 that won the first Japan League title. They moved to Sakai in 1969.",
            "堺Blazers源自1939年成立的八幡製鐵排球部，曾奪下首屆日本聯賽冠軍，1969年遷至堺市。",
        ),
        (
            "The address is 5-7-1 Ohama Kitamachi in Sakai ward, inside Ohama Park.",
            "地址為堺市堺區大濱北町5丁7番1號，位於大濱公園內。",
        ),
        (
            "https://www.city.sakai.lg.jp/kurashi/sports/sports_shisetsu/seibi/ohama/index.html",
            "https://ohama-arena-budokan.com/facility/arena/",
            _JA + "%E5%A4%A7%E6%B5%9C%E5%85%AC%E5%9C%92_(%E5%A0%BA%E5%B8%82)",
            _JA + "日本製鉄堺ブレイザーズ",
            _sv("sakai"),
        ),
    ),
    "vb-std-hiroshima": _e(
        (
            "The Hiroshima prefectural gymnasium first opened in 1962 and was rebuilt in Central Park for the city's Asian Games.",
            "廣島縣立體育館1962年開館，其後配合廣島亞運在中央公園原地改建。",
        ),
        (
            "Green Arena is the nickname of the main hall, about 4,750 of its roughly 10,000 seats fixed, in Hiroshima Prefecture's largest gymnasium complex.",
            "「Green Arena」是大競技場的暱稱，約1萬席中固定席約4,750席；館內另有小競技場、武道場與弓道場，是廣島縣最大的體育館。",
        ),
        (
            "It staged men's volleyball and gymnastics at the Asian Games and volleyball again at the 1996 Hiroshima National Sports Festival.",
            "亞運期間舉行男子排球與體操賽事，1996年廣島國體排球賽也在此進行。",
        ),
        (
            "The Thunders date back to about 1931 as a government monopoly bureau team, later played as the JT Thunders and dropped the company name in 2024.",
            "廣島Thunders約1931年由大藏省廣島專賣局創隊，後為JT Thunders，2024年聯賽改組時拿掉企業名。",
        ),
        (
            "It is at Motomachi in Naka ward, just north of the old municipal ballpark site.",
            "地址在中區基町，就在舊市民球場北側。",
        ),
        (
            _JA + "広島県立総合体育館",
            "https://h-jigyoudan.or.jp/sports-center/center-overview/",
            "https://www.pref.hiroshima.lg.jp/soshiki_file/monjokan/kiyo/kiyo18_niihara.pdf",
            _JA + "広島サンダーズ",
            _sv("hiroshima"),
        ),
    ),
    "vb-std-ichikikushikino": _e(
        (
            "The Ichikikushikino city gymnasium opened on 20 October as a municipal hall, and it took the F Arena name in October 2024.",
            "市來串木野市綜合體育館10月20日啟用，2024年10月起改稱F Arena。",
        ),
        (
            "The two-storey reinforced-concrete building has about 5,800 square metres of floor area and roughly 900 fixed seats.",
            "地上2層鋼筋混凝土建築、樓地板約5,824平方公尺，固定觀眾席約900席。",
        ),
        (
            "The gym completed the city's sports park, which already had a multi-purpose ground, tennis courts and a park golf course.",
            "體育館落成後，原有多功能運動場、網球場與公園高爾夫球場的市綜合運動公園就此完工。",
        ),
        (
            "Fragolad began in 2012 as Kagoshima Cherry Blossoms, formed by old boys of Kagoshima Commercial High School, and relaunched under its current name in April 2021.",
            "Fragolad鹿兒島前身是2012年鹿兒島商業高校OB成立的Kagoshima Cherry Blossoms，2021年4月以現名重新出發。",
        ),
        (
            "The address is 5298-3 Ikufuku, Ichikikushikino, west of Kagoshima city.",
            "地址為市來串木野市生福5298番地3，位於鹿兒島市以西。",
        ),
        (
            "https://www.city.ichikikushikino.lg.jp/sport1/kyoiku/sports/shisetsu/taiikukan.html",
            "https://www.city.ichikikushikino.lg.jp/seisaku3/shise/koho/koho/documents/20131021.pdf",
            "http://www.city.ichikikushikino.lg.jp/sport1/namingrights_kettei.html",
            _JA + "フラーゴラッド鹿児島",
            _sv("fkagoshima"),
        ),
    ),
    "vb-std-cna-akita": _e(
        (
            "Akita's municipal gymnasium was completed beside the city's sewerage offices and carries the CNA Arena Akita name under naming rights.",
            "秋田市立體育館落成於市下水道部門旁，現依命名權稱「CNA Arena★秋田」。",
        ),
        (
            "The arena is used for the Kanto lantern festival's back-up venue as well as volleyball, basketball and boxing.",
            "平時舉辦排球、籃球與拳擊，也是夏季竿燈妙技大會的備用場地。",
        ),
        (
            "It staged dance sport and gymnastics at the 2001 World Games and drew 4,572 fans to the 2014 bj-league All-Star game.",
            "2001年世界運動會在此舉行運動舞蹈與體操，2014年bj聯賽明星賽吸引4,572人。",
        ),
        (
            "Aranmare was set up by Prestige International in Sakata, Yamagata, in April 2015 and now trains in Akita. For 2026-27 about eight of its 18 home games are listed here.",
            "Aranmare秋田庄內2015年4月由Prestige International在山形酒田成立，如今以秋田為據點；2026-27球季18場主場中約8場排在此館。",
        ),
        (
            "The league team page lists the prefectural gym as the base, but that building is being rebuilt, so follow the fixture list.",
            "聯賽球隊頁面列的是秋田縣立體育館，但該館正在改建，請以賽程表公告的場地為準。",
        ),
        (
            _JA + "秋田市立体育館",
            _JA + "アランマーレ秋田庄内",
            "https://www.sportslive-navi.com/event/volleyball-women/aranmare-y/",
            _sv("aranmare"),
        ),
    ),
    "vb-std-bonz-arena": _e(
        (
            "Koriyama's general gymnasium opened in 1974, and since April 2025 it has been called Horaiya Bonz Arena.",
            "郡山綜合體育館啟用後服務地方數十年，2025年4月起冠名「寶來屋Bonz Arena」。",
        ),
        (
            "After its renewal the arena holds about 5,013 and is also the home of basketball's Fukushima Firebonds.",
            "改名整修後可容5,013人，同時是B聯賽福島Firebonds籃球隊主場。",
        ),
        (
            "Boxer Shoji Oguma's 1978 WBC flyweight title fight was held here, and the building has hosted concerts by ABBA and Stevie Wonder.",
            "1978年郡山出身拳王小熊正二的WBC蠅量級世界挑戰賽在此舉行，ABBA與Stevie Wonder也曾在此開唱。",
        ),
        (
            "Denso's volleyball side began as a company hobby group in 1953 and was formalised in 1972. It moved from Aichi to Koriyama for the first SV League season.",
            "電裝Airybees源自1953年的社內同好會，1972年正式成立；配合SV聯賽開季從愛知遷到郡山。",
        ),
        (
            "On spring-to-autumn Sunday mornings a farmers' market fills the car park outside.",
            "4月至12月每週日早上，停車場會舉辦郡山早市，提早到場可順道逛逛。",
        ),
        (
            _JA + "郡山総合体育館",
            _JA + "デンソーエアリービーズ",
            _sv("denso"),
        ),
    ),
    "vb-std-hitachinaka": _e(
        (
            "The gymnasium opened in October inside Hitachinaka's general sports park and closed for repairs after the March 2011 earthquake.",
            "總合體育館10月啟用於市總合運動公園，2011年3月東日本大震災後一度閉館修復。",
        ),
        (
            "The main arena seats 2,536, mixing 1,496 fixed and 1,024 movable places with 16 wheelchair spaces, beside a sub arena and martial-arts halls.",
            "主競技場2,536席：固定1,496、活動1,024、輪椅席16個；另有1,060平方公尺的副競技場、武道場與弓道場。",
        ),
        (
            "Women's basketball and B.League games also come to this hall, giving the town a steady indoor calendar.",
            "WJBL與B聯賽賽事也在此舉行，是當地室內運動的重鎮。",
        ),
        (
            "Rivale started in November 1980 at Hitachi's Sawa works, lost all five games in its first regional season and now plays under the Astemo name.",
            "Astemo Rivale始於1980年11月日立佐和工廠，首個地區聯賽球季五戰全敗，如今以Astemo之名出賽。",
        ),
        (
            "The park is at 49 Shinko-cho, with the athletics stadium and ballpark next door.",
            "地址為常陸那珂市新光町49番地，旁邊就是田徑場與棒球場。",
        ),
        (
            _JA + "ひたちなか市総合運動公園総合体育館",
            _JA + "Astemoリヴァーレ茨城",
            _sv("astemo"),
        ),
    ),
    "vb-std-yamato-maebashi": _e(
        (
            "Maebashi's civic gymnasium opened in 1980 and reopened in April 2016 after seismic reinforcement and a large renovation.",
            "前橋市民體育館落成後，2016年4月完成耐震補強與大規模改修重新開放。",
        ),
        (
            "The air-conditioned main court covers about 2,014 square metres and holds 2,205, with a 1,051 square metre second court beside it.",
            "有空調的主競技場面積約2,014平方公尺、可容2,205人，旁邊另有約1,051平方公尺的副競技場。",
        ),
        (
            "Local company Yamato has held the naming rights since the renovation reopening.",
            "改修重開時，在地企業Yamato取得命名權，球館改稱「YAMATO市民體育館前橋」。",
        ),
        (
            "Green Wings began in 1975 as Gunma Bank's nine-a-side team and won 44 national nine-a-side titles, a record.",
            "群馬Green Wings前身是1975年成立的群馬銀行9人制排球部，累積44座全國9人制冠軍，紀錄空前。",
        ),
        (
            "It is about 2½ km from Maebashi station, around seven minutes by taxi, and Nagai buses stop at Maebashi Institute of Technology.",
            "距前橋站約2.5公里，搭計程車約7分鐘，也可搭永井運輸巴士到前橋工科大學前下車。",
        ),
        (
            _JA + "前橋市民体育館",
            _JA + "群馬グリーンウイングス",
            _sv("gunma"),
        ),
    ),
    "vb-std-lipro-budokan": _e(
        (
            "Saitama's first prefectural budokan opened in Urawa in 1968. The current hall was rebuilt in Ageo for the judo events of the 2004 National Sports Festival, designed by Matsuda Hirata.",
            "初代埼玉縣立武道館1968年建於浦和；為2004年國體柔道賽遷建至上尾市，由松田平田設計事務所操刀，2003年啟用。",
        ),
        (
            "It earned a Good Design Award in 2008 and reopened in August 2025 after major works under the Lipro naming.",
            "2008年獲日本Good Design獎，大規模整修後2025年8月重開，冠名Lipro。",
        ),
        (
            "Judo, sumo and naginata championships share the floor with volleyball.",
            "除排球外，柔道、相撲與薙刀等全國大賽也在此舉行。",
        ),
        (
            "Medics grew from a club at Ageo Central General Hospital in 1978, became a company team in 2001 and first reached the top flight in 2014.",
            "埼玉上尾Medics源自1978年上尾中央總合病院排球部，2001年改制實業團，2014年首度升上最高級聯賽。",
        ),
        (
            "The hall is at 4-1877 Hinode in Ageo, near the prefectural water park.",
            "地址為上尾市日之出4丁目1877番地，鄰近埼玉水上公園。",
        ),
        (
            _JA + "埼玉県立武道館",
            _JA + "埼玉上尾メディックス",
            _sv("ageo"),
        ),
    ),
    "vb-std-todoroki": _e(
        (
            "Kawasaki opened the arena in Todoroki park to promote lifelong sport, with a main hall and a sub arena.",
            "川崎市為推廣終身運動，在等等力綠地興建這座分為主副場的多功能體育館，1995年啟用。",
        ),
        (
            "The main hall covers about 2,872 square metres under a 20 metre ceiling, and it has been the Tokyu Dresser Todoroki Arena since June 2025.",
            "主競技場約2,872平方公尺、天花板高20公尺，可鋪4面排球場；2025年6月起冠名「東急Dresser等等力Arena」。",
        ),
        (
            "After the 2011 earthquake it sheltered up to 112 evacuees from March to July, and the sub arena doubles as Nakahara ward's sports centre.",
            "2011年東日本大震災後，3至7月間收容最多112名避難者；副場同時作為中原區的運動中心。",
        ),
        (
            "NEC set up the women's team in 1978 and reached the Japan League the next year; the Red Rockets long avoided relegation.",
            "NEC女排1978年成立、翌年即打進日本聯賽，長年穩坐頂級行列。",
        ),
        (
            "It is in Nakahara ward, about 15 minutes on foot from Musashi-Nakahara or Shin-Maruko stations.",
            "球館在中原區，從武藏中原站或新丸子站步行約15分鐘。",
        ),
        (
            _JA + "川崎市とどろきアリーナ",
            _JA + "NECレッドロケッツ川崎",
            _sv("nec"),
        ),
    ),
    "vb-std-kurobe": _e(
        (
            "The centre was completed in May and opened in June ahead of the 2000 National Sports Festival in Toyama.",
            "中心5月竣工、6月啟用，為2000年富山國體預作準備。",
        ),
        (
            "The two-storey gymnasium covers about 8,040 square metres, with 2,444 fixed and 1,872 movable seats, in a park with a heated pool and art museum.",
            "體育館為2層鋼筋混凝土建築、建築面積約8,040平方公尺；主競技場固定2,444席、活動1,872席，園區另有溫水游泳池與黑部市美術館。",
        ),
        (
            "Basketball's Toyama Grouses have also staged games here since the bj-league days.",
            "籃球隊富山Grouses自bj聯賽時代起也在此舉辦主場。",
        ),
        (
            "AquaFairies were formed in March 1998 to strengthen the host prefecture for the festival, where they finished runners-up.",
            "AquaFairies於1998年3月為富山國體組隊，2000年在地主賽事獲得亞軍。",
        ),
        (
            "The centre is at 1142 Horikiri in Kurobe's general park; it is normally closed on Wednesdays outside events.",
            "地址為黑部市堀切1142番地，位於總合公園內；平日開放時週三休館，觀賽請以賽程為準。",
        ),
        (
            _JA + "黒部市総合体育センター",
            _JA + "KUROBEアクアフェアリーズ富山",
            _sv("toyama"),
        ),
    ),
    "vb-std-bluecats": _e(
        (
            "Construction began in August 2022, and twenty months later, on 1 April, the arena opened as the Toriyasai Miso BLUECATS ARENA under a ten-year naming deal.",
            "かほく市新體育館2022年8月動工，約20個月後的4月1日啟用，冠名「Toriyasai Miso BLUECATS ARENA」，命名權為期10年。",
        ),
        (
            "The two-storey steel building has about 8,835 square metres, 1,871 seats, three volleyball courts and halls for judo, kendo and archery.",
            "鋼骨2層建築、總樓地板約8,835平方公尺、1,871席，可鋪3面排球場，另設柔劍道場與弓道場。",
        ),
        (
            "About 75 city and prefectural guests attended the completion ceremony on 30 March.",
            "落成式於3月30日舉行，約75名市府與縣府相關人士出席。",
        ),
        (
            "The BlueCats began in 1979 as a hobby team at Usac Electronic Industry in Unoke, now part of Kahoku. They reached the top league in 2016.",
            "PFU BlueCats始於1979年宇之氣町（今かほく市）的企業同好隊，2016年首度升上最高級聯賽。",
        ),
        (
            "The address is I-19-1 Hamakita in Kahoku, north of Kanazawa.",
            "地址為かほく市濱北イ19-1，位於金澤以北。",
        ),
        (
            "https://www.chunichi.co.jp/article/876884?rct=k_ishikawa",
            "https://prtimes.jp/main/html/rd/p/000000012.000127995.html",
            "https://kahokusports.com/about/",
            _JA + "PFUブルーキャッツ石川かほく",
            _sv("pfu"),
        ),
    ),
    "vb-std-kariya": _e(
        (
            "Kariya's city arena was completed in the municipal sports park, and its opening event was a JBL Challenge Cup basketball game on 22 September.",
            "刈谷市立體育館位於市總合運動公園，2007年竣工，9月22日以JBL挑戰盃籃球賽揭幕。",
        ),
        (
            "The 2,000 square metre main arena has 1,576 seats upstairs and 800 movable seats at floor level, plus a pool and sub arena.",
            "主館2,000平方公尺，二樓1,576席、一樓活動800席，另有副館與游泳池。",
        ),
        (
            "It won the first Arena of the Year award in 2014 and staged Japan futsal internationals in 2016.",
            "2014年榮獲首屆「年度最佳體育館」獎，2016年舉辦日本五人制足球代表隊的國際友誼賽。",
        ),
        (
            "Aleeza began in 1951 as Kariya Auto Body's nine-a-side team, played for years as the Queenseis and took the Aleeza Aichi name for 2026-27.",
            "Aleeza愛知源自1951年刈谷車體的9人制球隊，長年以Queenseis之名出賽，2026-27球季改名Aleeza愛知。",
        ),
        (
            "Basketball and handball also use the arena, so check the calendar before travelling from Nagoya.",
            "籃球與手球也使用本館，從名古屋出發前請先確認當日賽事。",
        ),
        (
            _JA + "ウィングアリーナ刈谷",
            _JA + "アリーザ愛知",
            _sv("aaichi"),
        ),
    ),
    "vb-std-shiga-daihatsu": _e(
        (
            "Shiga built the arena to replace its ageing prefectural gym, with construction from 2019 and an opening about three years later, on 1 December.",
            "滋賀縣為取代老舊的縣立體育館，2019年起整地興建，歷時約三年後於12月1日開館。",
        ),
        (
            "It stands in Biwako Culture Park City and is run under the Shiga Daihatsu Arena naming from day one.",
            "坐落在琵琶湖文化公園都市，開館即冠名「滋賀大發Arena」。",
        ),
        (
            "It was a main venue for the 2025 National Sports Festival and the 2026 inter-high championships, and the Shiga Lakes first played here on 10 December.",
            "是2025年國民體育大會與2026年全國高中綜合體育大會的主要會場；開館後的12月10日，滋賀Lakes籃球隊在此打首場比賽。",
        ),
        (
            "Toray took over the Unitika Phoenix team in 2000 and won its first title at the 2003 Kurowashi-ki tournament.",
            "東麗於2000年承接名門Unitika Phoenix，翌年起屢有斬獲，首冠是黑鷲旗全日本大賽。",
        ),
        (
            "The arena is in Kamitakaminaka-cho, south of central Otsu; Lake Biwa sightseeing pairs well with a match.",
            "地址在大津市上田上中野町，可搭配琵琶湖觀光一同安排。",
        ),
        (
            _JA + "滋賀アリーナ",
            _JA + "東レアローズ滋賀",
            _sv("torayshiga"),
        ),
    ),
    "vb-std-himeji": _e(
        (
            "Himeji built the arena beside Tegarayama Heiwa Koen station on the site of the old city pool, replacing an ageing sports hall.",
            "姬路市在手柄山平和公園站旁、舊市民游泳池原址興建新館，取代老舊的綜合運動會館。",
        ),
        (
            "Yamato Kogyo Arena has about 3,200 fixed and 1,800 movable seats plus western Hyogo's only certified indoor 50-metre pool, with a movable floor.",
            "大和工業Arena主館固定約3,200席、活動約1,800席，另有可動池底的50公尺泳池，是兵庫縣西部唯一的室內50公尺認證泳池。",
        ),
        (
            "A completion ceremony was held on 31 July, a deck to the station opened the next day and the doors opened on 1 October.",
            "7月31日舉行竣工式，隔天連通車站的天橋啟用，10月1日正式開業。",
        ),
        (
            "Victorina was founded in 2016 and won the second division twice, the latest with a perfect 19-0 run.",
            "Victorina姬路2016年成立，兩度拿下二級聯賽冠軍，最近一次是19戰全勝完全封王。",
        ),
        (
            "Ride the train to Tegarayama Heiwa Koen station and follow the connecting deck to the arena.",
            "搭電車到手柄山平和公園站，沿連通天橋即可步行入館。",
        ),
        (
            _JA + "ひめじスーパーアリーナ",
            _JA + "ヴィクトリーナ姫路",
            _sv("himeji"),
        ),
    ),
    "vb-std-okayama": _e(
        (
            "The gym in Okayama's prefectural sports park was completed in May as the Momotaro Arena, became Zip Arena in 2015 and Shigeto Arena in October 2025.",
            "岡山縣綜合運動公園體育館5月落成時稱「桃太郎Arena」，2015年起為ZIP Arena，2025年10月改稱Shigeto Arena。",
        ),
        (
            "It seats 5,084, split into 2,528 fixed and 2,556 movable places.",
            "共5,084席，固定2,528、活動2,556。",
        ),
        (
            "It staged gymnastics at the Okayama National Sports Festival in its first year, then women's World Grand Prix volleyball in 2006 and World Cup rounds in 2007 and 2011.",
            "落成當年舉辦岡山國體體操賽事，2006年女排世界大獎賽、2007年與2011年女排世界盃也在此舉行。",
        ),
        (
            "The Seagulls grew from Toshiba's women's team in Yokohama, moved to Okayama after 1999 and became a club backed by many local companies.",
            "岡山Seagulls源自橫濱的東芝女排，1999年企業停辦後由多家企業出資改制，落戶岡山成為俱樂部球隊。",
        ),
        (
            "It is at 2-1-3 Izumi-cho in Kita ward, within the sports park.",
            "地址為岡山市北區泉町2-1-3，位於運動公園內。",
        ),
        (
            _JA + "岡山県総合グラウンド体育館",
            "https://www.okayama-momo.jp/userguide/03/",
            "https://www.pref.okayama.lg.jp/uploaded/life/1061602_10288959_misc.pdf",
            _JA + "岡山シーガルズ",
            _sv("okayama"),
        ),
    ),
    "vb-std-saga": _e(
        (
            "Saga planned the arena because its old prefectural gym held fewer than 2,000 and could not meet professional-sport standards, and it opened on 13 May.",
            "舊縣立體育館不到2,000人、達不到職業賽事標準，佐賀縣因此興建新館，5月13日開業。",
        ),
        (
            "SAGA Sunrise Park's arena holds up to 8,400, including 6,300 fixed seats, and calls itself one of Kyushu's largest.",
            "位於SAGA Sunrise Park，最多容納8,400人（固定6,300席），號稱九州最大級。",
        ),
        (
            "The Sports Agency chose it in 2021 as a model stadium and arena hub, ahead of the 2024 National Sports Games.",
            "2021年入選日本體育廳「多世代交流據點」球場，也為2024年國民運動大會而備。",
        ),
        (
            "Hisamitsu's volleyball club dates from 1948 in Tosu, and the Springs took shape around 2000 when it also took over the Orange Attackers.",
            "久光排球部1948年創於鳥栖，2000年接手承襲大榮女排的Orange Attackers後發展為今日的Springs。",
        ),
        (
            "The address is 2-1-10 Hinode in Saga city, beside the prefectural sports ground.",
            "地址為佐賀市日之出2丁目1番10號，鄰接縣綜合運動場。",
        ),
        (
            _JA + "SAGAアリーナ",
            _JA + "SAGA久光スプリングス",
            _sv("sagahm"),
        ),
    ),
}
