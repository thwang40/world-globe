"""Sourced venue stories for the golf courses in golf_seed.STADIUMS.

Every claim must be backed by one of that entry's ``sources``. The validator
splits sentences on any period, so avoid decimals and abbreviations such as
"U.S." or "St." in the text.
"""

DETAILS = {
    "golf-crs-augusta-national": {
        "historyEn": (
            "Bobby Jones and Clifford Roberts founded the club on a 365-acre former plant nursery called Fruitland, "
            "and Jones designed the course with architect Alister MacKenzie. "
            "Members were few and money was short during the Great Depression, and MacKenzie died without ever seeing the completed course. "
            "Horton Smith won the first Augusta National Invitation Tournament in 1934, and Masters became the official name in 1939. "
            "No Masters was played from 1943 to 1945, when cattle and turkeys were raised on the grounds for the war effort."
        ),
        "historyZh": (
            "鮑比·瓊斯與克利福德·羅伯茲在佔地 365 英畝的舊苗圃 Fruitland 上創立俱樂部，球場由瓊斯與設計師阿利斯特·麥肯齊合作規劃。"
            "大蕭條時期會員稀少、財務吃緊，麥肯齊直到辭世都沒能親眼看到完成的球場。"
            "1934 年首屆賽事以「奧古斯塔國家邀請賽」之名舉行，霍頓·史密斯奪冠，1939 年正式定名名人賽。"
            "1943 至 1945 年因二戰停辦，球場一度用來飼養牛隻與火雞支援戰事。"
        ),
        "architectureEn": (
            "The course plays to par 72 at 7,565 yards after the 17th was stretched to 450 yards in 2026, "
            "and every hole is named for a tree or shrub, from Camellia at the 10th to Azalea at the 13th. "
            "Amen Corner is the second shot at the 11th, all of the 12th and the first two shots at the 13th, "
            "a nickname Herbert Warren Wind first put in print in Sports Illustrated in 1958. "
            "Rae's Creek guards the front of the 155-yard 12th green, and players cross it on the Hogan Bridge. "
            "SubAir pipes under the greens move air and drain water, while the bunkers hold quartz sand from the Spruce Pine mines of North Carolina."
        ),
        "architectureZh": (
            "全場標準桿 72，2026 年第 17 洞加長到 450 碼後總長 7,565 碼，每一洞都以樹木或花卉命名，例如第 10 洞「山茶」、第 13 洞「杜鵑」。"
            "第 11 洞第二桿、整個第 12 洞與第 13 洞前兩桿合稱「阿門角」，這個名稱最早見諸文字是 1958 年赫伯特·沃倫·溫德在《運動畫刊》的報導。"
            "155 碼的第 12 洞果嶺前橫著雷氏溪，球員要走霍根橋過溪。"
            "果嶺下方埋有 SubAir 通風排水系統，沙坑填的則是北卡羅來納州 Spruce Pine 礦區的石英砂。"
        ),
        "momentsEn": (
            "In 1935 Gene Sarazen holed a shot from the fairway at the par-5 15th for an albatross, tied Craig Wood and won a 36-hole playoff by five shots. "
            "Jack Nicklaus took his sixth green jacket at 46 in 1986, and a 21-year-old Tiger Woods won in 1997 by 12 shots at 18 under par. "
            "Woods collected his fifth title in 2019. "
            "Rory McIlroy beat Justin Rose in a playoff in 2025 to complete the career Grand Slam, then defended the title in 2026."
        ),
        "momentsZh": (
            "1935 年吉恩·薩拉森在第 15 洞從球道直接把球打進洞，打出雙鷹追平克雷格·伍德，再於 36 洞延長賽以 5 桿勝出。"
            "1986 年 46 歲的傑克·尼克勞斯第六度穿上綠夾克，1997 年 21 歲的老虎·伍茲以低於標準桿 18 桿、領先 12 桿奪冠。"
            "伍茲 2019 年第五度封王。"
            "2025 年羅伊·麥克羅伊在延長賽擊敗賈斯汀·羅斯完成生涯大滿貫，2026 年又成功衛冕。"
        ),
        "teamEn": (
            "The winner has received a green jacket since Sam Snead in 1949, and Ben Hogan hosted the first Champions Dinner in 1952. "
            "The Par 3 Contest has filled Wednesday since 1960, and honorary starters have opened the first round since 1963. "
            "Lee Elder became the first Black player in the Masters in 1975, the club admitted its first Black member in 1990, "
            "and Condoleezza Rice and Darla Moore became its first women members in 2012. "
            "Membership of about 300 is by invitation only, and pimento cheese sandwiches sold since the 1940s "
            "and the Augusta National Women's Amateur, added in 2019, are signatures of their own."
        ),
        "teamZh": (
            "冠軍綠夾克自 1949 年山姆·史尼德起頒發，冠軍晚宴則由班·霍根在 1952 年首次作東。"
            "週三的三桿洞賽自 1960 年開打，1963 年起首輪清晨由名宿開榮譽球。"
            "李·艾爾德 1975 年成為首位出賽名人賽的非裔球員，俱樂部在 1990 年接納首位非裔會員，"
            "2012 年迎來首批女性會員康朵麗莎·萊斯與達拉·摩爾。"
            "約 300 名會員全靠邀請入會，1940 年代起販售的甜椒起司三明治與 2019 年開辦的女子業餘賽，也是這裡的招牌。"
        ),
        "visitEn": (
            "This is a private club, so most fans get in through the online Masters ticket lottery, "
            "limited to one application per household from adults 21 and over, with no more than one day won. "
            "For 2027 practice rounds cost 125 dollars on Monday and Tuesday and 150 dollars on Wednesday and tournament days 160 dollars, "
            "while applications for 2028 run from 1 to 20 June through the only authorized seller, with resale banned. "
            "Phones, electronics and running are off limits, cameras are allowed only on the Monday to Wednesday practice days, "
            "and chairs must fold and have no arms. "
            "Enter by the South Gate for the shorter walk to Amen Corner and the 15th and 16th."
        ),
        "visitZh": (
            "這裡是私人俱樂部，一般球迷主要靠名人賽門票抽籤入場，每戶限申請一次、須年滿 21 歲，最多抽中一天。"
            "2027 年練習日票價週一、週二 125 美元，週三 150 美元，正賽日 160 美元；"
            "2028 年門票 6 月 1 日至 20 日開放申請，官方是唯一授權售票方，禁止轉售。"
            "場內禁帶手機與電子產品，也不可奔跑，相機只能在週一至週三練習日攜入，座椅須可折疊且無扶手。"
            "想看阿門角與第 15、16 洞，走南門較近。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Augusta_National_Golf_Club",
            "https://en.wikipedia.org/wiki/Masters_Tournament",
            "https://www.masters.com/en_US/course/index.html",
            "https://www.masters.com/patron",
            "https://tickets.masters.com/en_US/ticketsInfo",
            "https://www.masters.com/en_US/tickets/index.html",
            "https://www.golfchannel.com/pga-tour/news/masters-change-augusta-nationals-17th-hole-lengthened-10-yards",
        ],
    },
    "golf-crs-pga-frisco": {
        "historyEn": (
            "Fields Ranch East is part of a 660-acre development that also became the new home of the PGA of America after 50 years in South Florida. "
            "Gil Hanse and Jim Wagner shaped former farmland about 45 minutes north of downtown Dallas into a championship course open to the public. "
            "The resort has 26 championships scheduled through 2034."
        ),
        "historyZh": (
            "菲爾茲牧場東場蓋在達拉斯市中心以北約 45 分鐘車程的舊農地上，屬於 660 英畝的度假園區。"
            "美國 PGA 協會（PGA of America）在南佛羅里達待了 50 年後，把總部遷到這裡。"
            "吉爾·漢斯與吉姆·華格納把這片土地塑造成對公眾開放的冠軍球場。"
            "園區到 2034 年已排定 26 項錦標賽。"
        ),
        "architectureEn": (
            "The routing works with rolling ground, dry washes and the winding Panther Creek, with smallish greens guarded by false edges. "
            "Rough-hewn bunkers blend into the prairie grasses, and ribbon tees let officials vary the daily setup. "
            "It plays to par 72 and stretches to about 7,863 yards."
        ),
        "architectureZh": (
            "球道順著起伏地勢、乾溝與蜿蜒的 Panther Creek 鋪陳，果嶺偏小，邊緣常有會讓球滾下果嶺的假邊。"
            "沙坑刻意保留粗獷輪廓、融入草原植被，緞帶式長發球臺讓大會能逐日調整設定。"
            "全場標準桿 72，最長約 7,863 碼。"
        ),
        "momentsEn": (
            "Weeks after opening, the course staged the Senior PGA Championship, where Steve Stricker beat Padraig Harrington in a playoff. "
            "In 2025 Minjee Lee won the KPMG Women's PGA Championship here by three shots."
        ),
        "momentsZh": (
            "球場啟用才幾週就迎來長春 PGA 錦標賽，史蒂夫·史崔克在延長賽擊敗哈靈頓。"
            "2025 年 KPMG 女子 PGA 錦標賽，李旻智以 3 桿之差奪冠。"
        ),
        "teamEn": (
            "The 2027 PGA Championship will be the first men's major in Texas since the 1969 US Open. "
            "It also marks 100 years since Walter Hagen won the 1927 PGA Championship at Cedar Crest in Dallas. "
            "The championship is due back in Frisco in 2034."
        ),
        "teamZh": (
            "2027 年 PGA 錦標賽是德州自 1969 年美國公開賽以來首場男子大賽。"
            "這一年也是華特·哈根 1927 年在達拉斯 Cedar Crest 球場贏得 PGA 錦標賽的百週年。"
            "PGA 錦標賽預定 2034 年再度回到弗里斯科。"
        ),
        "visitEn": (
            "Anyone can book a tee time up to seven days ahead, walking players need a caddie, push carts are not allowed and denim is not permitted. "
            "The East course is closed in January and February 2027 to prepare for the championship."
        ),
        "visitZh": (
            "球場開放公眾預約，可提前 7 天訂開球時間；步行打球須配桿弟，不得使用手推車，也禁穿丹寧服飾。"
            "為籌備賽事，東場 2027 年 1 至 2 月關閉。"
        ),
        "sources": [
            "https://fieldsranch.com/golf",
            "https://en.wikipedia.org/wiki/Omni_PGA_Frisco_Resort_%26_Spa",
            "https://www.golfdigest.com/courses/tx/fields-ranch-pga-of-america-frisco-east-course",
            "https://www.si.com/golf/2025-kpmg-womens-pga-latest-major-frisco-fields-ranch-east",
            "https://en.wikipedia.org/wiki/2025_Women%27s_PGA_Championship",
            "https://www.golfcompendium.com/2024/05/2027-pga-championship.html",
            "https://www.pgachampionship.com/news-media/articles/limited-corporate-hospitality-offerings-remain-for-2027-pga-championship-at-fields-ranch-east-at-pga-frisco",
        ],
    },
    "golf-crs-pebble-beach": {
        "historyEn": (
            "Pebble Beach began as part of the Hotel del Monte resort, with Jack Neville and Douglas Grant routing a figure eight "
            "to put as many holes as possible on the rocky coastline. "
            "Alister MacKenzie and Robert Hunter worked on it in 1927, and Chandler Egan revised it extensively in 1928. "
            "Jack Nicklaus created a new 5th hole in 1998, and Arnold Palmer and Thad Layton renovated the course in 2016. "
            "Marion Hollins won the first women's championship here in 1923, and the 1929 US Amateur was its first major event."
        ),
        "historyZh": (
            "圓石灘高爾夫球場原本是蒙特雷 Hotel del Monte 度假飯店的一部分，傑克·內維爾與道格拉斯·格蘭特以「8」字形路線，盡量讓更多球洞沿著海岸。"
            "阿利斯特·麥肯齊與羅伯特·杭特在 1927 年參與調整，錢德勒·伊根則在 1928 年大幅改造。"
            "傑克·尼克勞斯 1998 年打造新的第 5 洞，阿諾·帕瑪與泰德·雷頓 2016 年再度整修。"
            "1923 年瑪麗安·霍林斯拿下首屆圓石灘女子錦標賽，1929 年美國業餘賽則是這裡第一場大型賽事。"
        ),
        "architectureEn": (
            "The links hug a rugged coastline with views across Carmel Bay to the Pacific. "
            "The par-3 7th measures only 109 yards, while the 209-yard 17th and the 543-yard par-5 18th beside the water have decided championships. "
            "Regular play is par 72, and the 2027 US Open setup is par 71 at 7,124 yards, subject to change."
        ),
        "architectureZh": (
            "球場沿著崎嶇海岸展開，一路可望向卡梅爾灣與太平洋。"
            "第 7 洞三桿洞只有 109 碼，209 碼的第 17 洞與沿海、543 碼的第 18 洞五桿洞，屢次決定冠軍歸屬。"
            "一般打球標準桿 72，2027 年美國公開賽設定為標準桿 71、7,124 碼（仍可能調整）。"
        ),
        "momentsEn": (
            "In the first US Open here in 1972, Jack Nicklaus hit a 1-iron that struck the flagstick at the 17th and set up a birdie. "
            "Tom Watson chipped in at the same hole in 1982 and beat Nicklaus by two shots. "
            "Tiger Woods won the 2000 US Open by 15 shots at 12 under par, the largest winning margin ever in a major. "
            "Graeme McDowell in 2010 became the first European US Open champion in 40 years, and Gary Woodland held off Brooks Koepka by three in 2019."
        ),
        "momentsZh": (
            "1972 年球場首度舉辦美國公開賽，傑克·尼克勞斯在第 17 洞用 1 號鐵桿打中旗桿、抓下博蒂。"
            "1982 年湯姆·華森同樣在第 17 洞切球進洞，以 2 桿擊敗尼克勞斯。"
            "2000 年老虎·伍茲以低於標準桿 12 桿、領先 15 桿奪冠，寫下大賽史上最大勝差。"
            "2010 年格雷姆·麥道威爾成為 40 年來首位拿下美國公開賽的歐洲球員，2019 年蓋瑞·伍德蘭則以 3 桿擋下布魯克斯·柯普卡。"
        ),
        "teamEn": (
            "Pebble Beach joined Bing Crosby's pro-am in 1947, which lives on each February as the AT&T Pebble Beach Pro-Am. "
            "In 2001 it became the first public course Golf Digest ranked number 1 in America. "
            "Allisen Corpuz won the first US Women's Open held here in 2023. "
            "The 2027 US Open is the seventh at Pebble Beach, with more scheduled for 2032, 2037 and 2044."
        ),
        "teamZh": (
            "1947 年起球場成為賓·克羅斯比職業業餘配對賽的舞台之一，如今就是每年 2 月的 AT&T 圓石灘配對賽。"
            "2001 年它成為首座被《Golf Digest》評為全美第一的公眾球場。"
            "2023 年艾莉森·柯普茲贏得球場首次舉辦的美國女子公開賽。"
            "2027 年是圓石灘第 7 次舉辦美國公開賽，2032、2037 與 2044 年也已排定。"
        ),
        "visitEn": (
            "It is a public course: resort guests can book tee times up to 18 months ahead with a minimum stay, "
            "while other players can book only 24 hours in advance. "
            "The green fee is 695 dollars through 31 March 2027, plus a cart fee for non-resort players, "
            "and caddies cost 175 dollars for one bag or 250 dollars for two, best requested 72 hours ahead. "
            "The 17-Mile Drive charges a gate fee per vehicle and is open from sunrise to sunset."
        ),
        "visitZh": (
            "圓石灘是公眾球場，度假村房客符合最低住宿天數即可提前 18 個月訂開球時間，其他人只能提前 24 小時。"
            "2027 年 3 月 31 日前果嶺費 695 美元，非房客另加球車費；桿弟單袋 175 美元、雙袋 250 美元，建議提前 72 小時預約。"
            "著名的 17 哩路（17-Mile Drive）按車收取入園費，開放時間為日出到日落。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Pebble_Beach_Golf_Links",
            "https://www.usopen.com/2027/articles/fast-facts-2027-us-open-pebble-beach-california.html",
            "https://www.pebblebeach.com/plan-my-trip/frequently-asked-questions/",
            "https://www.pebblebeach.com/golf/caddie-services/",
            "https://www.pebblebeach.com/ratesajax/rate_table/pb_links/",
        ],
    },
    "golf-crs-st-andrews": {
        "historyEn": (
            "Golf has been played on these links since the early 15th century, and James II banned the game in 1457 "
            "because young men were neglecting their archery, a ban lifted in 1502 by James IV. "
            "In 1754 a group of 22 noblemen, professors and landowners founded the Society of St Andrews Golfers, the forerunner of the R&A. "
            "The course was cut from 22 holes to 18 in 1764, which set the pattern for the modern round."
        ),
        "historyZh": (
            "聖安德魯斯的林克斯地早在 15 世紀初就有人打球，常被稱為「高爾夫故鄉」。"
            "蘇格蘭國王詹姆士二世嫌年輕人打球荒廢射箭練習，1457 年下令禁打高爾夫，禁令到 1502 年由詹姆士四世解除。"
            "1754 年 22 位貴族、教授與地主成立聖安德魯斯高爾夫球會，也就是 R&A 的前身。"
            "1764 年球場由 22 洞整併成 18 洞，奠定今日一輪 18 洞的標準。"
        ),
        "architectureEn": (
            "This is a public course run by the St Andrews Links Trust and normally closed on Sundays. "
            "It has seven shared double greens, four single greens and 112 bunkers, many with their own names. "
            "The Swilcan Burn and its stone bridge, the Road Hole bunker at the 17th, Hell bunker at the 14th "
            "and the Valley of Sin before the 18th green are landmarks golfers everywhere know. "
            "Work planned for 2027 lengthens the 5th, 6th, 7th, 10th, 11th and 16th and shortens the 12th, "
            "taking the championship course to 7,445 yards."
        ),
        "architectureZh": (
            "這是由 St Andrews Links Trust 管理的公共球場，週日通常休場。"
            "全場有 7 座兩洞共用的雙果嶺、4 座單果嶺和 112 座沙坑，許多沙坑都有自己的名字。"
            "Swilcan 小溪與石橋、17 號「道路洞」沙坑、14 號「地獄沙坑」和 18 號果嶺前的「罪惡之谷」，都是全球球迷熟悉的地標。"
            "為迎接 2027 年公開賽，整修計畫加長第 5、6、7、10、11、16 洞並略縮第 12 洞，冠軍賽長度定為 7,445 碼。"
        ),
        "momentsEn": (
            "Tom Kidd won the first Open held here in 1873. "
            "Bobby Jones became the first amateur to win The Open in back-to-back years here in 1927, "
            "won the Amateur in 1930 and was given the key to the town in 1958. "
            "Jack Nicklaus won in a playoff in 1970 and again in 1978, and Tiger Woods completed the career Grand Slam "
            "in 2000 at 19 under par with an eight-shot margin. "
            "Cameron Smith closed with 64 to take the 150th Open in 2022 at 20 under par."
        ),
        "momentsZh": (
            "1873 年湯姆·基德贏得球場首度承辦的英國公開賽。"
            "鮑比·瓊斯 1927 年在此衛冕，成為首位連兩年拿下英國公開賽的業餘球員，1930 年又贏得英國業餘賽，1958 年獲贈市鑰。"
            "傑克·尼克勞斯 1970 年延長賽勝出、1978 年再度封王，老虎·伍茲 2000 年以低於標準桿 19 桿、領先 8 桿完成生涯大滿貫。"
            "2022 年第 150 屆公開賽，卡麥隆·史密斯末輪打出 64 桿，以低於標準桿 20 桿奪冠。"
        ),
        "teamEn": (
            "The 155th Open returns to the Old Course in 2027, 100 years after Jones won here. "
            "No venue has staged The Open more often, with 30 before 2027. "
            "Lydia Ko won the AIG Women's Open here in 2024. "
            "The R&A clubhouse stands by the 1st tee, while several clubs and the public share the right to play."
        ),
        "teamZh": (
            "2027 年第 155 屆英國公開賽重返老球場，距瓊斯 1927 年在此奪冠正好一百年。"
            "在此之前公開賽已在老球場舉行 30 次，是所有球場之最。"
            "2024 年 AIG 女子公開賽也在此舉行，紐西蘭的高寶璟奪冠。"
            "R&A 會所就在第 1 洞發球臺旁，老球場的使用權則由多個球會與一般民眾共享。"
        ),
        "visitEn": (
            "To play, enter the ballot drawn two days ahead with at least two players and a maximum handicap of 36 before it closes at 2pm. "
            "Sundays are closed, so there is no Friday ballot, and single players can enter a separate draw the day before. "
            "On some Sundays the course turns into a park where townspeople stroll and picnic."
        ),
        "visitZh": (
            "想下場可以參加提前兩天抽籤的 Ballot，至少兩人一組、差點上限 36，下場前兩天下午 2 點截止報名。"
            "週日不開放打球，所以沒有週五的抽籤；落單球員可在前一天另外參加單人抽籤。"
            "有些週日球場會變成鎮民散步野餐的公園，是不打球也能走進老球場的機會。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Old_Course_at_St_Andrews",
            "https://www.theopen.com/latest/st-andrews-old-course-enhancement-restoration-works",
            "https://www.randa.org/en/articles/the-open-returns-to-the-home-of-golf-in-2027",
            "https://www.standrews.com/golf/book-a-tee-time/old-course-ballot",
        ],
    },
    "golf-crs-memorial-park": {
        "historyEn": (
            "The course began as nine holes with sand greens beside the Camp Logan military hospital for convalescing soldiers. "
            "Brothers Will and Mike Hogg bought the former camp land and sold it to Houston at cost, "
            "and the park honours soldiers who died in the First World War. "
            "John Bredemus then redesigned the course, and legend has it he called it his greatest. "
            "A 1995 renovation restored the municipal layout and added a new clubhouse."
        ),
        "historyZh": (
            "球場前身是 Camp Logan 軍醫院旁、供療養官兵打球的 9 洞沙果嶺球場。"
            "霍格兄弟（Will 與 Mike Hogg）買下舊軍營土地後以成本價轉售給休士頓市，公園用來紀念一次大戰陣亡官兵。"
            "約翰·布雷迪馬斯之後重新設計球場，傳說他稱這是自己最好的作品。"
            "1995 年整修讓這座市立球場恢復風貌，並增建新會館。"
        ),
        "architectureEn": (
            "Tom Doak led the 2019 renovation with Brooks Koepka as player consultant, after the Astros Golf Foundation brought him in. "
            "It lengthened some holes, shortened others, reworked bunkers, removed trees in key areas "
            "and added a stormwater system designed to capture 80 million gallons for irrigation. "
            "The 2026 Chevron Championship setup played to par 72 at 6,811 yards."
        ),
        "architectureZh": (
            "2019 年太空人高爾夫基金會請來湯姆·多克主持改造，由布魯克斯·柯普卡擔任球員顧問。"
            "工程加長部分球洞、縮短部分球洞，重整沙坑、移除關鍵位置的樹木，並設置可蓄存 8,000 萬加侖雨水供灌溉的系統。"
            "2026 年雪佛龍錦標賽設定為標準桿 72、6,811 碼。"
        ),
        "momentsEn": (
            "Memorial Park hosted the Houston Open in 1947 and from 1951 to 1963, and the PGA Tour event returned in 2020. "
            "In 2026 Nelly Korda won the first Chevron Championship here at 18 under par, five shots clear."
        ),
        "momentsZh": (
            "紀念公園在 1947 年及 1951 至 1963 年舉辦休士頓公開賽，PGA Tour 賽事 2020 年重返。"
            "2026 年妮莉·柯達以低於標準桿 18 桿、領先 5 桿，拿下球場首屆雪佛龍錦標賽。"
        ),
        "teamEn": (
            "The Chevron Championship began in 1972 as Dinah Shore's tournament, became a major in 1983 and moved to Memorial Park in 2026. "
            "Amy Alcott started the champion's leap into the water in 1988. "
            "A temporary pool stood beside the 18th green in 2026, with a man-made pond due for 2027."
        ),
        "teamZh": (
            "雪佛龍錦標賽 1972 年由黛娜·蕭爾創辦，1983 年升格大賽，2026 年移師紀念公園。"
            "艾美·奧爾科特 1988 年開啟冠軍跳水的傳統。"
            "2026 年第 18 洞果嶺旁臨時搭了跳水池，2027 年預計改為專用人工池塘。"
        ),
        "visitEn": (
            "This is a city-owned public course, and tee times can be booked online or by phone on 832-968-7486. "
            "Monday to Thursday green fees are 30 dollars for residents and 120 dollars for non-residents, with higher weekend rates."
        ),
        "visitZh": (
            "這是休士頓市立公眾球場，可線上或撥 (832) 968-7486 預約開球時間。"
            "週一至週四果嶺費市民 30 美元、非市民 120 美元，週末費率較高。"
        ),
        "sources": [
            "https://www.memorialparkgolf.com/memorial-park-golf-course",
            "https://en.wikipedia.org/wiki/Memorial_Park_Golf_Course",
            "https://www.pga.com/story/memorial-park-golf-course-why-houstons-historic-muni-still-defines-big-time",
            "https://en.wikipedia.org/wiki/Chevron_Championship",
            "https://www.golfmonthly.com/news/chevron-championship-2026-preview-new-venue-new-pond-and-big-names-to-watch",
            "https://media.lpga.com/docs/librariesprovider3/2026-chevron-championship/this-week-on-the-lpga-tour---2026-chevron-championship.pdf?sfvrsn=5ac9ce61_3",
        ],
    },
    "golf-crs-inverness": {
        "historyEn": (
            "Inverness began in Toledo with nine holes and later grew to eighteen. "
            "In 1916 the club hired Donald Ross to build a championship course, which was unveiled in 1919. "
            "Andrew Green studied Ross's original drawings and old photographs and completed a restoration in 2018."
        ),
        "historyZh": (
            "因弗內斯俱樂部位於俄亥俄州，最初只有 9 洞，後來擴充為 18 洞。"
            "1916 年俱樂部聘請唐納德·羅斯打造冠軍級球場，成果在 1919 年亮相。"
            "安德魯·格林參考羅斯的原始圖紙與老照片，於 2018 年完成修復。"
        ),
        "architectureEn": (
            "Green modernised tees and bunkering while restoring Ross's original design features, and the course now stretches past 7,700 yards. "
            "Rolling terrain, demanding approaches and Ross's subtle greens are the test. "
            "The 2027 US Women's Open setup is par 71 at 6,916 yards, subject to change."
        ),
        "architectureZh": (
            "格林在修復羅斯設計元素的同時更新發球臺與沙坑配置，球場如今可拉長到 7,700 碼以上。"
            "起伏地形、難度十足的攻果嶺球與羅斯細膩的果嶺是主要考驗。"
            "2027 年美國女子公開賽設定為標準桿 71、6,916 碼（仍可能調整）。"
        ),
        "momentsEn": (
            "Ted Ray won the 1920 US Open here, the first US Open for Bob Jones, and Billy Burke came through a marathon playoff in 1931. "
            "Dick Mayer won in 1957 and Hale Irwin in 1979. "
            "Bob Tway holed a bunker shot on the 72nd hole to beat Greg Norman in the 1986 PGA Championship, and Paul Azinger won the 1993 edition. "
            "Europe won the Solheim Cup here in 2021."
        ),
        "momentsZh": (
            "1920 年泰德·雷在此贏得美國公開賽，那也是鮑比·瓊斯第一次出戰美國公開賽；1931 年比利·伯克熬過漫長延長賽勝出。"
            "1957 年迪克·梅爾、1979 年海爾·厄文先後奪得美國公開賽。"
            "1986 年 PGA 錦標賽，鮑伯·特威在第 72 洞從沙坑直接切球進洞擊敗葛瑞格·諾曼，1993 年則由保羅·艾辛格封王。"
            "2021 年歐洲隊在此贏得索海姆盃。"
        ),
        "teamEn": (
            "In 1920 Inverness became the first American club to let professionals into the clubhouse, "
            "and when the US Open came back in 1931 Walter Hagen and fellow pros gave it a grandfather clock that still stands inside. "
            "Byron Nelson was head professional from 1940 to 1944 and considered it his home course. "
            "The 2027 US Women's Open is its first, and the 2029 US Amateur and 2045 US Open are already booked."
        ),
        "teamZh": (
            "1920 年因弗內斯成為美國第一家讓職業球員進入會館的俱樂部，1931 年公開賽重返時，華特·哈根等職業球員合贈一座落地鐘，至今仍擺在會館裡。"
            "拜倫·尼爾森 1940 至 1944 年擔任首席職業球員，把這裡視為自己的「主場」。"
            "2027 年是球場首次舉辦美國女子公開賽，2029 年美國業餘賽與 2045 年美國公開賽也已排定。"
        ),
        "visitEn": (
            "Inverness is a private club, so the best way in is the 2027 US Women's Open, with tickets sold through the championship website. "
            "A field of 156 plays over four days, and the low 60 and ties make the cut."
        ),
        "visitZh": (
            "因弗內斯是私人俱樂部，想親臨現場，2027 年美國女子公開賽是最好的機會，門票可透過賽事官網購買。"
            "賽事共 156 人參賽、分四天進行，36 洞後前 60 名（含並列）晉級。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Inverness_Club",
            "https://www.uswomensopen.com/2027/articles/fast-facts-2027-us-womens-open-inverness.html",
            "https://www.uswomensopen.com/future-site-locations.html",
            "https://usgaexperiences.com/blog/experience-inverness-club-access",
            "https://en.wikipedia.org/wiki/1986_PGA_Championship",
        ],
    },
    "golf-crs-congressional": {
        "historyEn": (
            "Two Indiana congressmen, Oscar Bland and OR Luhring, conceived the club in 1921, Herbert Hoover became its first president "
            "and President Calvin Coolidge attended the opening ceremony on 23 May. "
            "It went to a foreclosure auction in 1940 and was bought back by members. "
            "In 1943 the Office of Strategic Services took it over to train agents, and its rent and repair payments helped clear the club's debts."
        ),
        "historyZh": (
            "國會鄉村俱樂部由兩位印第安納州國會議員 Oscar Bland 與 OR Luhring 在 1921 年發起，胡佛出任首任會長，5 月 23 日啟用典禮時柯立芝總統親自出席。"
            "1940 年俱樂部因債務遭拍賣，由會員重組後標回。"
            "1943 年二戰期間被戰略情報局（OSS）徵用訓練特工，租金與修復款幫助俱樂部還清債務。"
        ),
        "architectureEn": (
            "Devereux Emmet designed the Blue Course, and Robert Trent Jones in 1957 and Rees Jones in 1989 and 2006 reshaped it. "
            "Andrew Green's 2019 to 2021 rebuild widened fairways from about 25 to 46 acres, raised the bunker count from 98 to 138 and rebuilt every green. "
            "It plays to par 72 and 7,820 yards, with a 275-yard Redan par 3 at the 2nd, a 660-yard 9th and a new par-3 10th into the pond."
        ),
        "architectureZh": (
            "藍球場原由德弗羅·埃米特設計，之後歷經羅伯特·特倫特·瓊斯（1957 年）與里斯·瓊斯（1989、2006 年）改造。"
            "2019 至 2021 年安德魯·格林大改，球道由約 25 英畝放寬到 46 英畝、沙坑由 98 座增至 138 座，果嶺全部重建。"
            "全場標準桿 72、7,820 碼，第 2 洞是 275 碼的 Redan 式三桿洞，第 9 洞長達 660 碼，全新第 10 洞果嶺伸入池塘。"
        ),
        "momentsEn": (
            "Ken Venturi won the 1964 US Open here in oppressive heat, and Dave Stockton took the 1976 PGA Championship. "
            "Ernie Els won the 1997 US Open, and Rory McIlroy ran away with the 2011 edition at 16 under par, then a record, by eight shots. "
            "Chun In-gee won the KPMG Women's PGA Championship here in 2022 at five under par."
        ),
        "momentsZh": (
            "1964 年肯·凡圖里在酷暑中贏得美國公開賽，1976 年戴夫·史塔克頓拿下 PGA 錦標賽。"
            "1997 年厄尼·艾爾斯封王，2011 年羅伊·麥克羅伊以低於標準桿 16 桿的當時紀錄、領先 8 桿奪冠。"
            "2022 年 KPMG 女子 PGA 錦標賽，田仁智以低於標準桿 5 桿奪冠。"
        ),
        "teamEn": (
            "The 2027 KPMG Women's PGA Championship offers a record 12 million dollar purse, tied for the highest in women's golf. "
            "Tom Weiskopf won the 1995 US Senior Open here and Angel Cabrera the 2025 Senior PGA Championship. "
            "The club is also scheduled to host the 2030 PGA Championship and the 2037 Ryder Cup."
        ),
        "teamZh": (
            "2027 年 KPMG 女子 PGA 錦標賽總獎金達創紀錄的 1,200 萬美元，並列女子高球最高。"
            "這裡也舉辦過 1995 年美國長春公開賽（湯姆·威斯科夫奪冠）與 2025 年長春 PGA 錦標賽（卡布雷拉奪冠）。"
            "俱樂部預定 2030 年舉辦 PGA 錦標賽、2037 年舉辦萊德盃。"
        ),
        "visitEn": (
            "Congressional is a private club in Bethesda, so the championship is the way in for spectators. "
            "Daily hospitality tickets are on sale, and general admission is due on SeatGeek in early 2027."
        ),
        "visitZh": (
            "國會鄉村俱樂部是私人俱樂部，一般球迷要靠觀賽入場。"
            "每日款待套票已經開賣，一般門票預計 2027 年初在 SeatGeek 發售。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Congressional_Country_Club",
            "https://www.greensvisited.com/courses/congressional-country-club-blue",
            "https://en.wikipedia.org/wiki/2022_Women%27s_PGA_Championship",
            "https://www.kpmgwomenspgachampionship.com/2027",
            "https://www.kpmgwomenspgachampionship.com/2027/tickets",
            "https://www.pgamediacenter.com/events/2027-kpmg-womens-pga-championship",
        ],
    },
    "golf-crs-evian": {
        "historyEn": (
            "The Evian water company bought the Berthet family farm and had Willie Park Jr lay out nine holes overlooking Lake Geneva, "
            "inaugurated together with the Hôtel Royal. "
            "The course grew to 18 holes in 1922, and Cabell Robinson completely redesigned it between 1988 and 1990."
        ),
        "historyZh": (
            "愛維養礦泉水公司買下 Berthet 家族的農場，請小威利·帕克規劃俯瞰日內瓦湖的 9 洞球場，與 Hôtel Royal 飯店一同亮相。"
            "球場 1922 年擴建為 18 洞，1988 至 1990 年由卡貝爾·羅賓森全面重新設計。"
        ),
        "architectureEn": (
            "The hilly Champions Course looks out over Lake Geneva and the Alps, and uphill approaches often leave the ball below the player's feet. "
            "Water guards the front and right of the green at the par-3 5th. "
            "The course was renovated again in 2013, and the 2026 championship setup was par 71 at 6,479 yards."
        ),
        "architectureZh": (
            "冠軍球場依山而建，可眺望日內瓦湖與阿爾卑斯山，上坡攻果嶺時球常低於雙腳。"
            "第 5 洞三桿洞的果嶺前方與右側都有水塘守衛。"
            "2013 年球場再度整修，2026 年賽事設定為標準桿 71、6,479 碼。"
        ),
        "momentsEn": (
            "Chun In-gee set the tournament record of 263, 21 under par, in 2016. "
            "Céline Boutier won by six shots in 2023. "
            "In 2026 Ryu Hae-ran shot 60 in the third round, the lowest round in LPGA major history, "
            "and then beat Brooke Henderson on the first playoff hole."
        ),
        "momentsZh": (
            "2016 年田仁智以 263 桿、低於標準桿 21 桿寫下賽事紀錄。"
            "2023 年席琳·布蒂耶以 6 桿之差奪冠。"
            "2026 年柳海蘭第三輪打出 60 桿，是 LPGA 大賽史上最低單輪，之後在延長賽第一洞擊敗布魯克·韓德森。"
        ),
        "teamEn": (
            "Antoine and Franck Riboud launched the Evian Masters here in 1994, and Helen Alfredsson was the first champion. "
            "The LPGA co-sanctioned it from 2000, and it became a major in 2013. "
            "It is the only major in continental Europe and the only women's major played on the same course every year."
        ),
        "teamZh": (
            "里布家族的 Antoine 與 Franck Riboud 在 1994 年創辦愛維養大師賽，瑞典的海倫·阿爾弗雷德森是首屆冠軍。"
            "賽事自 2000 年起由 LPGA 共同認證，2013 年升格為大賽。"
            "它是歐陸唯一的大賽，也是唯一年年在同一座球場舉行的女子大賽。"
        ),
        "visitEn": (
            "Amateurs can play year round with a handicap index of 35 or better, and guests of the resort hotels get preferential green fees. "
            "The Lake Course, six par 3s over 885 metres, is an easy warm-up."
        ),
        "visitZh": (
            "愛維養度假村高爾夫俱樂部全年開放業餘球員下場，差點指數須在 35 以內；入住度假村飯店可享果嶺費優惠。"
            "旁邊的 Lake Course 有 6 個三桿洞、全長 885 公尺，很適合暖身。"
        ),
        "sources": [
            "https://golf-club.evianresort.com/en/golf-courses/the-champions-course",
            "https://golf-club.evianresort.com/en/news/news/evian-resort-golf-club-a-place-to-be",
            "https://golf-club.evianresort.com/en/the-golf-club/discover",
            "https://golf-club.evianresort.com/en/the-amundi-evian-championship",
            "https://www.evianresort.com/en/evian-resort-golf-club",
            "https://en.wikipedia.org/wiki/The_Evian_Championship",
            "https://www.top100golfcourses.com/golf-course/evian",
            "https://media.lpga.com/docs/librariesprovider3/2026-evian/this-week-on-the-lpga-tour---2026-amundi-evian-championship.pdf",
            "https://en.yna.co.kr/view/AEN20260712002551315",
        ],
    },
    "golf-crs-royal-st-georges": {
        "historyEn": (
            "Scottish surgeon Laidlaw Purves surveyed the wild dunes from the tower of St Clement's Church in Sandwich, "
            "then founded the club and designed the course. "
            "It received its royal title in 1902. "
            "In 1894 it became the first club outside Scotland to host The Open, which JH Taylor won."
        ),
        "historyZh": (
            "蘇格蘭外科醫師雷德洛·珀維斯從桑威奇聖克萊門特教堂的塔上眺望荒野沙丘，之後在此創立俱樂部並親自設計球場。"
            "俱樂部在 1902 年獲得皇家頭銜。"
            "1894 年它成為蘇格蘭以外第一個舉辦英國公開賽的球場，由約翰·亨利·泰勒奪冠。"
        ),
        "architectureEn": (
            "This is a duneland links where blind and partly blind shots still matter despite changes in the last century. "
            "A towering bunker cut into a dune guards the 4th, the par-3 6th is called the Maiden and the 14th the Suez Canal. "
            "Thatched shelters and flags with the red cross of St George complete the look, and the 2027 AIG setup is par 70 at 6,630 yards."
        ),
        "architectureZh": (
            "這是起伏沙丘上的林克斯球場，盲洞與半盲洞雖經 20 世紀修改仍是特色。"
            "第 4 洞有切進沙丘的巨大沙坑，第 6 洞三桿洞別名「少女」，第 14 洞則叫「蘇伊士運河」。"
            "茅草涼亭與聖喬治紅十字旗是招牌景觀，2027 年 AIG 賽事設定為標準桿 70、6,630 碼。"
        ),
        "momentsEn": (
            "The Open has been held here 15 times, with winners including Harry Vardon, Walter Hagen, Henry Cotton, Bobby Locke and Greg Norman. "
            "After Locke's win in 1949, traffic and course concerns kept The Open away for more than 30 years, until 1981. "
            "Collin Morikawa won the most recent edition in 2021 at 15 under par."
        ),
        "momentsZh": (
            "英國公開賽在此舉辦過 15 次，冠軍包括哈利·瓦爾登、華特·哈根、亨利·柯頓、鮑比·洛克與葛瑞格·諾曼。"
            "1949 年洛克奪冠後，因交通與球場條件的疑慮，公開賽睽違 30 多年、直到 1981 年才重返。"
            "最近一次是 2021 年，柯林·森川以低於標準桿 15 桿封王。"
        ),
        "teamEn": (
            "The 2027 AIG Women's Open, from 29 July to 1 August, is the championship's first visit to Royal St George's. "
            "Ian Fleming, who turned the course into Royal St Marks in Goldfinger, was elected club captain in 1964. "
            "Founder Purves was also an important figure in setting up the Ladies Golf Union in 1893."
        ),
        "teamZh": (
            "2027 年 7 月 29 日至 8 月 1 日，AIG 女子公開賽首度造訪皇家聖喬治。"
            "《金手指》作者伊恩·佛萊明把這裡寫成「Royal St Marks」，1964 年獲選為球會隊長。"
            "創辦人珀維斯也是 1893 年女子高爾夫聯盟成立的重要推手。"
        ),
        "visitEn": (
            "Visitors may play on Tuesdays and Wednesdays, Tuesdays only in August, with handicap verification. "
            "The 2027 green fee including lunch is 235 pounds in March, 430 from April to September and 290 in October and November. "
            "Men are expected to wear a jacket and tie in the clubhouse after 11am. "
            "AIG Women's Open tickets cost 40 pounds for adults and 20 pounds for ages 16 to 24, and under-16s go free."
        ),
        "visitZh": (
            "訪客可在週二、週三下場（8 月僅週二），需查驗差點。"
            "2027 年含午餐的果嶺費 3 月 235 英鎊、4 至 9 月 430 英鎊、10 至 11 月 290 英鎊。"
            "男士上午 11 點後在會館需著西裝外套並打領帶。"
            "AIG 女子公開賽門票成人 40 英鎊、16 至 24 歲 20 英鎊，未滿 16 歲免費。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Royal_St_George%27s_Golf_Club",
            "https://www.aigwomensopen.com/news/2025/07/royal-st-georges-host-venue-2027",
            "https://www.aigwomensopen.com/news/2026/10/key-info-royal-st-georges-sandwich-2027",
            "https://www.royalstgeorges.com/green-fees/",
            "https://www.top100golfcourses.com/golf-course/royal-st-georges",
            "https://www.lpga.com/tournaments/aigwomensopen/overview",
        ],
    },
    "golf-crs-tpc-sawgrass": {
        "historyEn": (
            "PGA Tour commissioner Deane Beman wanted a course built for spectators, "
            "and brothers Jerome and Paul Fletcher made 415 acres of wetland available for one dollar. "
            "Pete and Alice Dye shaped the flat swamp into the first true stadium course, with viewing mounds up to 30 feet high. "
            "It is also home to the PGA Tour headquarters."
        ),
        "historyZh": (
            "美巡賽會長迪恩·畢曼想要一座專為觀眾打造的球場，傑羅姆與保羅·弗萊徹兄弟以 1 美元讓出 415 英畝溼地。"
            "皮特·戴與愛麗絲·戴夫婦把平坦沼澤塑造成第一座真正的「體育場球場」，觀賽土丘最高達 30 英尺。"
            "這裡也是 PGA Tour 總部所在地。"
        ),
        "architectureEn": (
            "The signature 17th is a par-3 island green of only 137 yards, born when digging for sand left a crater "
            "and Alice Dye suggested keeping the green in the water. "
            "More than 100,000 balls are retrieved from around it every year. "
            "The course plays to par 72, and the 2027 Players setup measures 7,352 yards."
        ),
        "architectureZh": (
            "招牌第 17 洞是僅 137 碼的島果嶺三桿洞，起因是挖沙造地留下大坑，愛麗絲建議乾脆把果嶺留在水中央。"
            "每年從果嶺周圍撈起超過 10 萬顆球。"
            "全場標準桿 72，2027 年球員錦標賽設定為 7,352 碼。"
        ),
        "momentsEn": (
            "When The Players moved here in 1982, winner Jerry Pate tossed Dye and Beman into the lake by the 18th and jumped in after them. "
            "Ben Crenshaw famously called it Star Wars golf, designed by Darth Vader. "
            "Tiger Woods won the 1994 US Amateur here at 18, and later The Players in 2001 and 2013."
        ),
        "momentsZh": (
            "1982 年球員錦標賽移師此地，冠軍傑瑞·佩特把戴與畢曼推進第 18 洞旁的湖裡，自己也跟著跳下去。"
            "班·克倫蕭留下名言，說這是「黑武士設計的星際大戰高爾夫」。"
            "老虎·伍茲 18 歲時在此贏得 1994 年美國業餘賽，2001 與 2013 年又拿下球員錦標賽。"
        ),
        "teamEn": (
            "The Players Championship began in 1974, when Jack Nicklaus won at Atlanta Country Club, "
            "and it has been played on the Stadium Course since 1982. "
            "Cameron Young won the 2026 edition."
        ),
        "teamZh": (
            "球員錦標賽 1974 年創辦，首屆由尼克勞斯在亞特蘭大鄉村俱樂部奪冠，1982 年起固定在 Stadium 球場舉行。"
            "2026 年冠軍是卡麥隆·楊。"
        ),
        "visitEn": (
            "The public can play: resort guests book up to 12 months ahead through TPC Vacations and others 14 days ahead, "
            "with Stadium Course rates from 825 dollars from September to May and 575 dollars from June to August. "
            "The course is closed from 15 February to 16 March, 31 May to 28 June, 9 to 13 August and 11 to 31 October in 2027. "
            "Free hourly tours of the clubhouse and the 17th run from 9am to 4pm, except during the February to March and October closures."
        ),
        "visitZh": (
            "TPC鋸齒草球場開放公眾打球：度假村住客可透過 TPC Vacations 提前 12 個月預約，其他人可提前 14 天，Stadium 球場 9 至 5 月每人 825 美元起、6 至 8 月 575 美元起。"
            "2027 年 2 月 15 日至 3 月 16 日、5 月 31 日至 6 月 28 日、8 月 9 日至 13 日及 10 月 11 日至 31 日關閉。"
            "不打球也可參加每小時一場的免費會館與第 17 洞導覽（上午 9 時至下午 4 時），但 2 至 3 月與 10 月封場期間暫停。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/TPC_at_Sawgrass",
            "https://en.wikipedia.org/wiki/The_Players_Championship",
            "https://tpc.com/sawgrass/history/",
            "https://tpc.com/sawgrass/faq/",
            "https://pgatourmedia.pgatourhq.com/tours/2027/pgatour/theplayerschampionship",
        ],
    },
    "golf-crs-adare-manor": {
        "historyEn": (
            "The neo-Gothic manor on the River Maigue was begun in 1832 for the Earls of Dunraven, with 365 windows and 52 chimneys, "
            "and it anchors an 842-acre estate. "
            "Robert Trent Jones designed the original golf course, and businessman JP McManus bought the property in 2015. "
            "Tom Fazio then rebuilt the course from the ground up between 2016 and 2018."
        ),
        "historyZh": (
            "梅格河畔的新哥德式莊園自 1832 年起為鄧雷文伯爵家族興建，有 365 扇窗、52 座煙囪，坐擁 842 英畝土地。"
            "原始球場由老羅伯特·特倫特·瓊斯設計，企業家 JP 麥克馬納斯在 2015 年買下莊園。"
            "湯姆·法齊奧隨後在 2016 至 2018 年把球場徹底重建。"
        ),
        "architectureEn": (
            "Fazio used about 220,000 tonnes of sand, kept just 41 bunkers and removed long rough, leaving 170 acres of closely mown turf. "
            "SubAir systems sit under every green, and 12 stone bridges cross the property. "
            "It plays to par 72 and 7,509 yards."
        ),
        "architectureZh": (
            "法齊奧用了約 22 萬公噸沙，全場只留 41 座沙坑、取消長草區，鋪出 170 英畝短修草皮。"
            "每座果嶺下方都有 SubAir 系統，園區內有 12 座石橋。"
            "球場標準桿 72、全長 7,509 碼。"
        ),
        "momentsEn": (
            "Adare hosted the Irish Open in 2007 and 2008. "
            "Europe arrives as holder after winning 15 to 13 at Bethpage Black in 2025."
        ),
        "momentsZh": (
            "阿代爾莊園在 2007、2008 年舉辦過愛爾蘭公開賽。"
            "歐洲隊 2025 年在貝斯佩奇黑球場以 15 比 13 獲勝，將以衛冕者身分出戰。"
        ),
        "teamEn": (
            "The 2027 Ryder Cup marks the centenary of the first official match at Worcester Country Club in 1927, "
            "played for the trophy donated by Samuel Ryder. "
            "It is the first Ryder Cup in Ireland since 2006. "
            "Luke Donald captains Europe and Jim Furyk the United States, with matches from 17 to 19 September."
        ),
        "teamZh": (
            "2027 年是萊德盃百週年，首屆正式比賽於 1927 年在美國伍斯特鄉村俱樂部舉行，獎盃由山繆·萊德捐贈。"
            "這是萊德盃自 2006 年以來首度重返愛爾蘭。"
            "歐洲隊由盧克·唐納領軍、美國隊由吉姆·富瑞克率領，9 月 17 至 19 日開戰。"
        ),
        "visitEn": (
            "From 5 May to 8 August 2027 golf comes only with a stay at the resort, "
            "and the estate is closed to leisure guests from 9 August to 26 September. "
            "From 27 September to 29 November hotel residents can play for 750 euros plus a 150 euro caddie fee, "
            "and the course closes on Tuesdays."
        ),
        "visitZh": (
            "2027 年 5 月 5 日至 8 月 8 日打球僅限住宿專案，8 月 9 日至 9 月 26 日度假村不對一般遊客開放。"
            "9 月 27 日至 11 月 29 日住客可下場，果嶺費 750 歐元另加桿弟費 150 歐元，球場每週二休場。"
        ),
        "sources": [
            "https://en.wikipedia.org/wiki/Adare_Manor",
            "https://en.wikipedia.org/wiki/2027_Ryder_Cup",
            "https://en.wikipedia.org/wiki/Ryder_Cup",
            "https://www.adaremanor.com/golf/our-course/tom-fazio-design/",
            "https://www.adaremanor.com/golf/our-course/green-fees/",
            "https://www.adaremanor.com/adare-manor-in-2027/",
            "https://www.adaremanor.com/wp-content/uploads/pdf/The-Golf-Course-at-Adare-Manor-Information-Pack-2026.pdf",
            "https://www.rydercup.com/news-media/europe-win-2025-ryder-cup-bethpage-black",
        ],
    },
}
