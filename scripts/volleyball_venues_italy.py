#!/usr/bin/env python3
"""Italian SuperLega and Serie A1 venue stories."""
# ruff: noqa: E501

from urllib.parse import quote

from _volleyball_venue_compact import _e

_SUPERLEGA = "https://www.legavolley.it/service/impianti.php"


def _it(title):
    return "https://it.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe="_()'")


def _lvf(slug):
    return f"https://www.legavolleyfemminile.it/club/{slug}/gamehall/"


DETAILS = {
    "vb-std-cuneo": _e(
        (
            "Piemonte Volley president Ezio Barroero asked for a purpose-built hall in the Cuneo district of San Rocco Castagnaretta, and construction ended in the summer before it opened.",
            "庫內奧聖洛可卡斯塔尼亞雷塔區的球館，是應當時Piemonte Volley主席Ezio Barroero的要求興建，開館前的夏天完工。",
        ),
        (
            "It was first planned for 4,000 spectators and then enlarged to 4,700 because volleyball crowds kept overflowing.",
            "原規劃容納4,000人，因排球觀眾踴躍，後來擴增到4,700人。",
        ),
        (
            "Volleyball is the main business here, with the occasional concert or show.",
            "這裡以排球為主，偶爾舉辦演唱會與表演活動。",
        ),
        (
            "Cuneo Volley was formed in 2015 to bring top-level volleyball back after Piemonte stopped. The women's side is now the new Granda Volley, which took over Cuneo Granda's A1 place in 2026.",
            "Cuneo Volley於2015年成立，要在Piemonte停運後重振當地頂級排球；女隊則是2026年接手Cuneo Granda A1席位的新球會Granda Volley。",
        ),
        (
            "Check whether the fixture is a men's or women's match, because both clubs play here.",
            "男女兩隊共用球館，購票前請確認是哪一支球隊的比賽。",
        ),
        (
            _it("Palasport di San Rocco Castagnaretta"),
            _SUPERLEGA,
            _it("Cuneo Volley"),
            "https://grandavolley.it/news/granda-volley-ai-nastri-di-partenza-della-prossima-lvf-serie-a1-fineco",
        ),
    ),
    "vb-std-allianz-cloud": _e(
        (
            "The Palalido was designed in 1956 by engineers Giovanni Manfredi and Gaetano Ciocca with architect Aldo Paladini, and it opened on 25 October four years later. It reopened as Allianz Cloud in June 2019 after an 18 million euro rebuild.",
            "老Palalido由工程師Giovanni Manfredi、Gaetano Ciocca與建築師Aldo Paladini於1956年設計，四年後的10月25日啟用；耗資1,800萬歐元改建後，2019年6月以Allianz Cloud之名重開。",
        ),
        (
            "The original reinforced-concrete building held about 5,500 people on two rings, and today's arena offers about 5,300.",
            "原建築為鋼筋混凝土雙層看台、約可容5,500人，改建後約5,300人。",
        ),
        (
            "Basketball made its debut here on 8 December in front of more than 5,000 fans, and Olimpia Milano played here for years.",
            "12月8日的籃球首秀吸引超過5,000人，米蘭Olimpia籃球隊多年以此為家。",
        ),
        (
            "Allianz Milano grew from Powervolley, founded in 2010 and promoted in its first season. Numia Vero Volley's women, who trace back to a Monza parish club of 1981, play most home games here and at least two at the Unipol Forum in 2026-27.",
            "米蘭Allianz前身是2010年成立、首季即升級的Powervolley；Numia Vero Volley女隊源自1981年蒙扎教區球會，2026-27球季多數主場在此，另有至少2場移師Unipol Forum。",
        ),
        (
            "It is on Piazza Stuparich in western Milan; Vero Volley fans should confirm the venue for each date.",
            "球館位於米蘭西側的Piazza Stuparich；Vero Volley的場次請逐場確認場地。",
        ),
        (
            _it("Palalido (Milano)"),
            "https://www2.comune.milano.it/-/ecco-allianz-cloud-il-nuovo-palalido-di-milano",
            "https://www.verovolley.com/opiquad-arena-allianz-cloud-unipol-forum-le-case-2026-27-di-numia-vero-volley-milano-e-vero-volley-monza/",
            _it("Powervolley Milano"),
            _it("Pro Victoria Pallavolo"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-cisterna": _e(
        (
            "Cisterna's municipal sports hall has hosted volleyball, basketball and visiting clubs such as Eurobasket Roma in 2019-20.",
            "奇斯泰爾納體育館啟用以來接待排球與籃球，2019-20球季羅馬的Eurobasket也在此比賽。",
        ),
        (
            "Before the 2026-27 SuperLega season the concrete stands were modernised with multicoloured seats.",
            "為迎接2026-27 SuperLega球季，水泥看台在2026年9月換裝彩色座椅。",
        ),
        (
            "Local volleyball, basketball and the Plus Volleyball programme all share the court.",
            "Cisterna Volley之外，Plus Volleyball與Basket Latina也使用這座球館。",
        ),
        (
            "Cisterna Volley was founded in 2023 on Top Volley Latina's title, and in 2024-25 it reached the Italian Cup and play-offs for the first time.",
            "Cisterna Volley於2023年承接Top Volley Latina的參賽權成立，2024-25球季首度闖進義大利盃與季後賽。",
        ),
        (
            "It is barely 50 metres from Cisterna di Latina station, and the station underpass leads almost to the door.",
            "距Cisterna di Latina火車站僅約50公尺，走車站地下道幾步就到入口。",
        ),
        (
            _it("Palazzetto dello Sport (Cisterna di Latina)"),
            "https://www.legavolley.it/2026/cisterna-parte-la-campagna-abbonamenti-new-look-per-il-palasport/",
            "https://corbogroup.it/portfolio/palazzetto-di-cisterna-di-latina/",
            _it("Cisterna Volley"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-eurosuole": _e(
        (
            "Civitanova had talked about an arena since the early 1980s, but work began only in September 2014 and finished in four months. The inauguration came 135 days after the first stone.",
            "奇維塔諾瓦自1980年代初就想蓋體育館，直到2014年9月才動工、4個月完工；奠基135天後即舉行啟用典禮。",
        ),
        (
            "Thirty-one firms and 153 workers built it for about 7,500,000 euros, with 150,000 euros contributed by local residents.",
            "31家廠商、153名工人參與，造價約750萬歐元，其中15萬歐元由市民捐助。",
        ),
        (
            "Lube's Champions League match against Fenerbahçe opened the arena.",
            "啟用首秀是盧貝在歐洲冠軍聯賽迎戰Fenerbahçe。",
        ),
        (
            "Cucine Lube grew from a club founded at Treia in 1990 around the Lube kitchen brand, later tied to Macerata.",
            "Cucine Lube源自1990年在Treia成立、以Lube廚具品牌命名的球會，後來與馬切拉塔結緣。",
        ),
        (
            "The arena is marketed as Eurosuole Forum in Civitanova Marche, on the Macerata province coast.",
            "球館以Eurosuole Forum之名營運，位於馬切拉塔省海濱城市奇維塔諾瓦。",
        ),
        (
            _it("PalaCivitanova"),
            _it("Associazione Sportiva Volley Lube"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-palabanca": _e(
        (
            "Piacenza built the arena on city land in 2004 so its volleyball club could leave the smaller PalaFranzanti, and it opened the following February with a Champions Cup tie against Tours.",
            "皮亞琴察在市有地上興建新館，讓排球隊告別較小的PalaFranzanti；2005年2月以歐冠盃對Tours之戰揭幕。",
        ),
        (
            "The geodesic structure by builder Divier Togni fits the court, stands and services under one dome.",
            "由Divier Togni建造的網格穹頂結構，球場、看台與服務設施都在同一屋頂下。",
        ),
        (
            "The estimated construction cost was about 4,700,000 euros, with the city paying an annual contribution to the club that built it.",
            "造價估約470萬歐元，市府以每年補助的方式支持興建的球會。",
        ),
        (
            "Gas Sales Bluenergy's club was founded in 2018 as You Energy Volley on Aversa's A2 title and won the A2 Italian Cup in its first season.",
            "Gas Sales Bluenergy的母會You Energy Volley於2018年承接Aversa的A2資格成立，首季就拿下A2義大利盃。",
        ),
        (
            "Piacenza fans still call it PalaBanca, after the local Banca di Piacenza.",
            "當地人沿用PalaBanca舊稱，名稱來自皮亞琴察銀行。",
        ),
        (
            _it("PalaBancaSport"),
            _it("You Energy Volley"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-bts-trento": _e(
        (
            "Architect Renato Rizzi from Rovereto designed the arena, which staged its first game on 22 October with Trentino Volley at home. It was known as PalaGhiaie and later PalaTrento before sponsor names arrived.",
            "由羅韋雷托建築師Renato Rizzi設計，10月22日以特倫蒂諾排球隊主場賽揭幕；原名PalaGhiaie，後稱PalaTrento，再陸續冠名。",
        ),
        (
            "In summer 2011 two open spaces along the long sides were enclosed to add seats, and the city lists 3,882 seats plus 118 standing places for sport.",
            "2011年夏天封閉兩側長邊的開放空間以擴增座位；市府標示運動賽事為3,882席加118個站位。",
        ),
        (
            "Italy's men's national volleyball team has used it for summer training, and the Aquila Trento basketball club shares it.",
            "義大利男排國家隊夏季也在此集訓，職籃Aquila Trento同樣以這裡為主場。",
        ),
        (
            "Trentino has never left the top flight since the season the arena opened, collecting six Italian titles and four Champions Leagues.",
            "特倫蒂諾自建館那年起從未離開頂級聯賽，累積6座義大利聯賽冠軍與4座歐冠。",
        ),
        (
            "The city's arena page lists it as BTS Arena, so look for that name on tickets.",
            "市府場館頁面現以BTS Arena稱呼，購票時可認此名。",
        ),
        (
            "https://www.comune.trento.it/Vivere-il-Comune/Luoghi/Bts-Arena-palazzetto",
            _it("PalaTrento"),
            _it("Trentino Volley"),
        ),
    ),
    "vb-std-kioene": _e(
        (
            "Padua's sports hall opened on 24 February with a basketball game against Torino, replacing a small hall at Arcella after delays from the planned summer of 1977. It was renovated from May 2009.",
            "帕多瓦體育館2月24日以對都靈的籃球賽啟用，取代Arcella區的小館，原訂1977年夏天落成卻屢遭延宕；2009年5月起翻修。",
        ),
        (
            "It originally had 6,000 seats, now holds fewer than 4,000, and was formerly known as PalaBernhardsson, PalaNet and PalaFabris.",
            "原有6,000個座位，翻修後降到3,000多席；曾先後稱PalaBernhardsson、PalaNet與PalaFabris。",
        ),
        (
            "Volleyball, basketball, handball, boxing and fencing share it, and a Francesco Guccini concert followed the reopening on 22 January 2010.",
            "除排球、籃球、手球、拳擊與擊劍外，2010年1月22日整修重開後隨即舉行Francesco Guccini演唱會。",
        ),
        (
            "Pallavolo Padova has played all its seasons here since 1987, and grew out of the Petrarca sports foundation.",
            "帕多瓦男排自1987年起都在此出賽，球會源自Petrarca體育基金會的排球部。",
        ),
        (
            "The hall is in the San Lazzaro district on the eastern edge of the city, which gave it its original name.",
            "球館位於城東的San Lazzaro區，最早即以此區命名。",
        ),
        (
            _it("Palasport San Lazzaro"),
            _it("Pallavolo Padova"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-pala-magis": _e(
        (
            "Verona needed a bigger hall after its basketball club had to play a season in Padua in 1983-84, and the new arena was opened on 21 June.",
            "1983-84球季維洛納籃球隊被迫借用帕多瓦主場，催生新球館，新館6月21日落成。",
        ),
        (
            "The multi-purpose hall has been branded AGSM Forum and Pala AGSM AIM and took the Pala Magis name in 2026.",
            "這座多功能球館曾冠名AGSM Forum與Pala AGSM AIM，2026年改稱Pala Magis。",
        ),
        (
            "Scaligera Basket won the Italian Cup in 1991 and the Korać Cup in 1997-98 while based here.",
            "Scaligera籃球隊以此為主場時奪下1991年義大利盃與1997-98年Korać盃。",
        ),
        (
            "Rana Verona's club was founded on 27 May 2021 after buying the NBV title, carrying on the city's volleyball tradition.",
            "Rana維洛納的母會2021年5月27日成立、承接NBV參賽權，延續城市排球傳統。",
        ),
        (
            "It stands by the Bentegodi stadium, about ten minutes on foot from Verona's railway station.",
            "球館在Bentegodi足球場旁，從火車站步行約10分鐘。",
        ),
        (
            _it("PalaOlimpia"),
            "https://www.veronavolley.it/it-it/pala-agsm-aim.aspx",
            "https://www.comune.verona.it/Vivere-il-comune/Luoghi/Pala-Magis",
            _it("Verona Volley"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-pala-barton": _e(
        (
            "PalaEvangelisti opened in October at Pian di Massiano and honours Giuseppe Evangelisti, a Perugian anti-fascist and cycling pioneer.",
            "PalaEvangelisti 10月落成於Pian di Massiano，紀念反法西斯人士、自行車先驅Giuseppe Evangelisti。",
        ),
        (
            "Seating grew over the years, with a north stand added in 2014 and corner sections before the 2023 European Championship, reaching 4,986 seats.",
            "歷年多次擴建：2014年增建北看台，2023年歐錦賽前加上角落看台，增至4,986席。",
        ),
        (
            "It was built for basketball but became a volleyball stronghold through Sirio Perugia's women, whose trophies are displayed here.",
            "原為籃球而建，後因Sirio佩魯賈女排成為排球重鎮，該隊獎盃如今在館內永久展出。",
        ),
        (
            "Sir Safety Perugia was founded in Bastia Umbra in 2001 around the Sir Safety System company, and its president Gino Sirci paid for the north stand.",
            "Sir佩魯賈2001年由Sir Safety System公司在Bastia Umbra創立，主席Gino Sirci出資興建北看台。",
        ),
        (
            "The roof has carried solar panels since 2012, and sponsorship names it PalaBarton Energy.",
            "屋頂自2012年起鋪設太陽能板，現冠名PalaBarton Energy。",
        ),
        (
            _it("PalaEvangelisti"),
            _it("Sir Safety Umbria Volley Perugia"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-crisafulli": _e(
        (
            "Construction on the Pordenone hall began in August 1969, and the first winter passed without working heating. Architect Silvano Varnier designed the enlargement that followed the city's basketball promotion.",
            "波代諾內體育館1969年8月動工，啟用首年冬天暖氣尚未啟用；其後因籃球隊升級，由建築師Silvano Varnier設計擴建。",
        ),
        (
            "It first held about 1,400 spectators, and a 2026 upgrade takes capacity to 3,003 to meet SuperLega rules.",
            "最初僅約1,400人，2026年改善工程後達3,003席，符合SuperLega門檻。",
        ),
        (
            "Italy played Slovenia in a national-team qualifier here on 23 January 2003.",
            "2003年1月23日義大利與斯洛維尼亞的國家隊資格賽在此舉行。",
        ),
        (
            "The hall was named on 13 October 2014 for Maurizio Crisafulli, who had played for Simmenthal Milano and Postalmobili and died in 2012. Tinet Prata now bring SuperLega volleyball to it.",
            "2014年10月13日以前Simmenthal Milano與Postalmobili球員Maurizio Crisafulli命名，他2012年辭世；如今Tinet Prata在此出戰SuperLega。",
        ),
        (
            "Tinet come from Prata di Pordenone, so check the venue in Pordenone itself rather than Prata.",
            "Tinet出身普拉塔市，但SuperLega主場在波代諾內市區，別跑錯城鎮。",
        ),
        (
            "https://www.messaggeroveneto.it/cronaca/costruzione-cominciata-nellagosto-di-50-anni-fa-ampliamento-nel-1983-h7c3p02i",
            "https://www.pordenonetoday.it/sport/volley/tinet-prata-superlega-interventi-palacrisafulli.html",
            _SUPERLEGA,
        ),
    ),
    "vb-std-palapanini": _e(
        (
            "Architect Vinicio Vecchi designed the city sports hall, which has carried Giuseppe Panini's name since 1996. Panini co-founded the Panini sports group in 1966 and led it until 1993.",
            "由建築師Vinicio Vecchi設計，1996年起以Giuseppe Panini命名；Panini在1966年與兄弟共創Panini體育會，並領導至1993年。",
        ),
        (
            "Built mainly for volleyball, it has retractable stands beside the court and fixed tiers upstairs, and houses the club offices and sports medicine clinic.",
            "以排球為主要用途，場邊有伸縮看台、上層為固定看台，館內還有球團辦公室與運動醫學門診。",
        ),
        (
            "Fans call it the temple of volleyball, and it hosted matches at the 2010 men's and 2014 women's world championships.",
            "球迷稱它「排球聖殿」，2010年男排與2014年女排世界錦標賽都在此出賽。",
        ),
        (
            "Modena Volley carries on the city's great club tradition, in a town that won every Italian title from 1953 to 1963.",
            "摩德納排球隊延續城市傳統，當地球會曾在1953至1963年間包辦全部義大利冠軍。",
        ),
        (
            "The hall sits on Via Divisione Acqui and also stages concerts and shows, so buy early for the big fixtures.",
            "球館位於Via Divisione Acqui，也舉行演唱會與表演，強檔賽事建議提早購票。",
        ),
        (
            _it("PalaPanini"),
            _it("Modena Volley"),
            _SUPERLEGA,
        ),
    ),
    "vb-std-opiquad-monza": _e(
        (
            "In 1996 Monza asked neighbouring Desio for the plans of PalaDesio and built a smaller replica a few kilometres away. It has carried the names PalaCandy, PalaIper and Candy Arena, and Opiquad since October 2023.",
            "1996年蒙扎向鄰市Desio取得PalaDesio的設計圖，在數公里外蓋出較小版本；歷經PalaCandy、PalaIper、Candy Arena等名稱，2023年10月起冠名Opiquad。",
        ),
        (
            "Vero Volley describes it as a multi-purpose arena with room for up to 4,000 fans.",
            "Vero Volley稱之為可容約4,000人的多功能球館。",
        ),
        (
            "It hosted the 2006 European rink hockey championships and was one of four venues of the 2011 women's European volleyball championship.",
            "2006年歐洲輪滑曲棍球錦標賽在此舉行，2011年女排歐錦賽也是4座主場之一。",
        ),
        (
            "Vero Volley's men call Monza home; they played the Scudetto final here in 2023-24 and reached the play-offs again in 2025-26.",
            "Vero Volley男隊以蒙扎為家，2023-24球季曾在此打總冠軍賽，2025-26球季再進季後賽。",
        ),
        (
            "Check the sponsor name on your ticket, as older maps may still show Candy Arena.",
            "舊地圖仍可能標示Candy Arena，請以票面名稱為準。",
        ),
        (
            _it("Arena di Monza"),
            "https://www.verovolley.com/opiquad-arena-allianz-cloud-unipol-forum-le-case-2026-27-di-numia-vero-volley-milano-e-vero-volley-monza/",
            _SUPERLEGA,
        ),
    ),
    "vb-std-palageorge": _e(
        (
            "Montichiari built the hall to replace a trade-fair pavilion that had become too small, and dedicated it to Jimmy George.",
            "蒙蒂基亞里興建球館取代容量不足的展覽館，並以Jimmy George為名。",
        ),
        (
            "George was an Indian volleyball player who died in a road accident on 30 November 1987.",
            "George是印度排球名將，1987年11月30日車禍身亡。",
        ),
        (
            "The Gabeca men's team played here until 2009, and in 2016 the women's Champions League finals were held here, won by Casalmaggiore.",
            "Gabeca男排在此出賽到2009年，2016年女排歐冠決賽週也在此舉行，由Casalmaggiore封后。",
        ),
        (
            "Millenium Brescia was founded in 1999 and grew from local leagues under president Roberto Catania from 2006.",
            "Millenium Brescia於1999年成立，2006年Roberto Catania接任主席後從地區聯賽一路晉級。",
        ),
        (
            "The hall is in Montichiari, outside Brescia, so plan transport before a weekday game.",
            "球館在布雷西亞市外的蒙蒂基亞里，平日賽事請先安排交通。",
        ),
        (
            _it("PalaGeorge"),
            _it("Volley Millenium Brescia"),
            _lvf("banca-valsabbina-millenium-brescia/710972"),
        ),
    ),
    "vb-std-fontescodella": _e(
        (
            "The Fontescodella palasport is Macerata's most important indoor arena and was for years the home of Lube.",
            "Fontescodella體育館是馬切拉塔最重要的室內球館，多年是盧貝的主場。",
        ),
        (
            "It holds about 2,200 and has traded as Marpel Arena and, from 2020, Banca Macerata Forum.",
            "可容約2,200人，曾冠名Marpel Arena，2020年起稱Banca Macerata Forum。",
        ),
        (
            "Lube's men played their home games here until January 2015 before moving to Treia and then Civitanova.",
            "盧貝男隊在此打到2015年1月，之後先後遷往Treia與奇維塔諾瓦。",
        ),
        (
            "Helvia Recina's women began in Serie B2 in 2012-13 and reached Serie A1, playing here in 2025-26.",
            "Helvia Recina女排2012-13球季從B2起步、一路升上A1，2025-26球季在此出賽。",
        ),
        (
            "Macerata's women play in the city itself, while Lube's men now play on the coast at Civitanova.",
            "女排在馬切拉塔市內出賽，盧貝男隊如今則在海濱的奇維塔諾瓦。",
        ),
        (
            _it("Palasport Fontescodella"),
            _it("Helvia Recina Volley Macerata"),
            "https://www.cronachemaceratesi.it/2020/10/20/il-palazzetto-di-fontescodella-diventa-banca-macerata-forum/1458974/",
            _lvf("cbf-balducci-hr-macerata/710945"),
        ),
    ),
    "vb-std-latisana": _e(
        (
            "The Latisana sports hall was built at the end of the 1990s for the town's then second-division volleyball team, and was renovated in 2021 with a new roof, parquet and LED lights.",
            "拉蒂薩納體育館建於1990年代末，服務當時角逐A2的在地排球隊；2021年翻修屋頂、木地板並換裝LED照明。",
        ),
        (
            "A 2024 upgrade funded by the region added telescopic stands and screens, lifting capacity to 1,860 seats for Serie A1.",
            "2024年獲大區補助擴建伸縮看台與大螢幕，容量提升到1,860席以符合A1標準。",
        ),
        (
            "After the 2024 upgrade, the hall was readied for a Serie A1 home debut against reigning champions Imoco Conegliano.",
            "2024年整修後，球館為迎戰衛冕軍Imoco科內利亞諾的A1主場首戰做好準備。",
        ),
        (
            "CDA Talmassons was founded in 1991 and climbed from Serie B2 to Serie A2 in 2018-19; the club chose to stay in Latisana.",
            "CDA塔爾馬松斯1991年成立，從B2一路爬到2018-19球季升上A2，球團也選擇留在拉蒂薩納。",
        ),
        (
            "The hall is on Via Bottari in Latisana, south of Udine.",
            "球館在拉蒂薩納的Bottari路，位於烏迪內以南。",
        ),
        (
            "https://www.nordest24.it/riconsegnato-il-palazzetto-dello-sport-alla-citta-di-latisana-dopo-i-lavori",
            "https://www.udinetoday.it/sport/volley/polemica-finita-palazzetto-latisana-agibilita.html",
            _it("Volley Talmassons"),
            _lvf("cda-volley-talmassons-fvg/710971"),
        ),
    ),
    "vb-std-facchetti": _e(
        (
            "Treviglio's sports hall was officially opened on 6 October and named for Giacinto Facchetti, the Inter captain born in the town, on 28 February 2007.",
            "特雷維廖體育館10月6日正式啟用，2007年2月28日以出身本地、曾任國際米蘭隊長的Giacinto Facchetti命名。",
        ),
        (
            "Since 2025 it has carried the BCC Carate e Treviglio Arena sponsor name, with sport and concert configurations.",
            "2025年起加上BCC Carate e Treviglio Arena冠名，可依賽事與演唱會調整配置。",
        ),
        (
            "Blu Basket played its home basketball here until 2024, and Volley Bergamo occasionally borrowed it for Champions League nights.",
            "Blu Basket籃球隊在此打到2024年，Volley Bergamo也曾借用此館出戰歐冠。",
        ),
        (
            "Volley Bergamo 1991 was founded in 2021 by about twenty members to keep top women's volleyball in Bergamo, and has played here since 2023-24.",
            "Volley Bergamo 1991於2021年由約20名成員創立，為貝加莫保住頂級女排，2023-24球季起以此為主場。",
        ),
        (
            "The arena is in Treviglio, not Bergamo city, so allow time for the trip.",
            "球館位於特雷維廖而非貝加莫市區，請預留交通時間。",
        ),
        (
            _it("PalaFacchetti"),
            _it("Volley Bergamo 1991"),
            _lvf("choruslife-volley-bergamo/710944"),
        ),
    ),
    "vb-std-pala-igor": _e(
        (
            "The arena was part of Novara's Terdoppio sports village and was first called Sporting Palace; it took the PalaIgor name in October 2015.",
            "球館屬於諾瓦拉Terdoppio運動園區，原稱Sporting Palace，2015年10月改名PalaIgor。",
        ),
        (
            "Beside it stands an aquatics centre with an Olympic pool and a 1,000-seat stand.",
            "旁邊的水上運動中心設有奧運規格泳池與1,000席看台。",
        ),
        (
            "On 26 March 2023 stand 9 was dedicated to Sara Anzanello, a long-time Novara player.",
            "2023年3月26日，9號看台以長年效力諾瓦拉的名將Sara Anzanello命名。",
        ),
        (
            "AGIL Volley was founded in 1984 in Trecate by Sister Giovanna Saporiti; its letters stand for friendship, joy, commitment and loyalty in Italian.",
            "AGIL女排1984年由修女Giovanna Saporiti在Trecate創立，名稱取自義大利文的友誼、喜悅、投入與忠誠。",
        ),
        (
            "Concerts and national-team volleyball also use the hall, so check the calendar.",
            "演唱會與國家隊賽事也會使用本館，購票前請查看行事曆。",
        ),
        (
            _it("PalaTerdoppio"),
            _it("AGIL Volley"),
            _lvf("igor-gorgonzola-novara/710948"),
        ),
    ),
    "vb-std-pala-wanny": _e(
        (
            "Azzurra Volley Firenze patron Wanny Di Filippo promoted and financed the project in the San Bartolo a Cintoia district, which opened to the public on 5 February.",
            "由Azzurra Volley Firenze老闆Wanny Di Filippo推動並出資，位於San Bartolo a Cintoia區，2月5日對外開放。",
        ),
        (
            "The complex pairs the main arena with a second building for training, wellness and physiotherapy.",
            "除主球館外，另有訓練館、健身與物理治療空間的附屬建築。",
        ),
        (
            "It hosted an ATP 250 tennis tournament that October.",
            "同年10月在此舉行ATP 250網球賽。",
        ),
        (
            "Il Bisonte descends from Volleyball Arci San Casciano, founded in 1975. Scandicci was born in 2012 from a merger of two local clubs.",
            "Il Bisonte女排源自1975年創立的San Casciano球會；Savino Del Bene斯坎迪奇則在2012年由當地兩球會合併而生。",
        ),
        (
            "Two clubs share the arena, so check which side is at home.",
            "兩支球隊共用球館，購票時請分清主隊。",
        ),
        (
            _it("Palazzo Wanny"),
            _it("Azzurra Volley Firenze"),
            _it("Pallavolo Scandicci Savino Del Bene"),
            _lvf("il-bisonte-firenze/710949"),
        ),
    ),
    "vb-std-biella-forum": _e(
        (
            "Nova Coop built the arena from July 2007, finished it two years later in February and opened it on 25 February with a basketball friendly against Pavia.",
            "比耶拉Forum由Nova Coop興建，2007年7月動工、約兩年後的2月完工，2月25日以比耶拉對帕維亞的籃球友誼賽啟用。",
        ),
        (
            "It seats 5,007 for sport and up to 7,000 for concerts, keeps away fans fully apart and carries solar and thermal systems on its roof.",
            "運動賽事5,007席、演唱會可達7,000人，客隊看台與主場球迷完全分隔，屋頂裝有太陽能光電與熱能系統。",
        ),
        (
            "About 1,700 people watched UYBA's first home match here on 4 October 2026, a five-set derby with Novara.",
            "2026年10月4日UYBA在此的首場主場賽，約1,700名觀眾見證與諾瓦拉的五局大戰。",
        ),
        (
            "Part of the foyer roof at the E-Work Arena collapsed on 10 September 2026, so UYBA moved the whole season to Biella while aiming to return to Busto.",
            "布斯托的E-Work Arena前廳屋頂在2026年9月10日部分坍塌，UYBA整季改以比耶拉為家，目標仍是重返布斯托。",
        ),
        (
            "Season-ticket holders get free coaches to home games, and UYBA matches are billed as e-work Biella Forum.",
            "季票球迷可搭球團的免費接駁巴士；UYBA賽事期間球館冠名e-work Biella Forum。",
        ),
        (
            "https://www.legavolleyfemminile.it/il-biella-forum-diventa-e-work-forum-sara-la-casa-della-uyba-per-la-stagione-2026-27/",
            "https://it.wikipedia.org/wiki/Biella_Forum",
            "https://www.ilbiellese.it/stories/sport/volley/uyba-sfiora-limpresa-davanti-a-1700-tifosi-o_147085_80/",
            "https://www.ilbustese.it/2026/10/16/leggi-notizia/argomenti/busto-1/articolo/uyba-e-busto-vertice-a-palazzo-gilardoni-tra-societa-e-amministrazione-comunale.html",
        ),
    ),
    "vb-std-megabox": _e(
        (
            "The Campanara pavilion in Pesaro's trade-fair district replaced PalaDionigi, which had served the city's women's volleyball until 2008-09.",
            "Campanara展館位於佩薩羅會展區，取代使用到2008-09球季的女排舊主場PalaDionigi。",
        ),
        (
            "It is a compact hall with 2,001 seats, also called PalaCampanara, PalaFiera and Pala Nino Pizza.",
            "是2,001席的小型球館，又稱PalaCampanara、PalaFiera或Pala Nino Pizza。",
        ),
        (
            "Italservice's futsal team also uses it, and Pesaro's big Adriatic Arena is nearby.",
            "Italservice五人制足球隊也使用本館，鄰近就是佩薩羅的大型Adriatic Arena。",
        ),
        (
            "Megavolley was founded in 2019 and has played its A1 home games here since 2023-24, with the owner sponsoring the hall's name.",
            "Megavolley於2019年創立，2023-24球季起在此打A1主場，球團老闆企業同時冠名球館。",
        ),
        (
            "The club represents Vallefoglia, but its top-flight home is in Pesaro's Campanara district.",
            "球隊代表瓦萊福利亞鎮，但頂級聯賽主場在佩薩羅的Campanara區。",
        ),
        (
            _it("Padiglione D Campanara"),
            _it("Megavolley"),
            _lvf("megabox-ond-savio-vallefoglia/710950"),
        ),
    ),
    "vb-std-cervia": _e(
        (
            "When San Giovanni in Marignano, whose home hall holds about 600, reached Serie A1 in 2025, Cervia offered its sports palace with regional backing.",
            "聖喬瓦尼原主場僅約600席，2025年升上A1後，切爾維亞敞開體育館，艾米利亞-羅馬涅大區也出面支持。",
        ),
        (
            "The hall at Via Pinarella 66 has 1,714 seats.",
            "位於Via Pinarella 66號的體育館建於1987年，共1,714席。",
        ),
        (
            "This season Omag opened here with a 3-0 win over Macerata on 18 October, then edged Scandicci 3-2 on 11 November and Talmassons 3-2 on 5 December.",
            "本季10月18日首場主場以3比0勝馬切拉塔，11月11日與12月5日又分別以3比2擊敗斯坎迪奇與塔爾馬松斯。",
        ),
        (
            "Consolini Volley was founded in 1970 and won the Serie A2 Italian Cup twice before reaching A1.",
            "Consolini排球隊1970年成立，升上A1之前兩度拿下A2義大利盃。",
        ),
        (
            "It is a long way from San Giovanni in Marignano, so check where the team is playing this season.",
            "這裡離聖喬瓦尼市區有段距離，出發前請確認本季比賽場地。",
        ),
        (
            "https://www.comune.cervia.ra.it/it/news/1857514",
            "https://www.legavolleyfemminile.it/club/omag-consolini-volley-1907/710952/risultati/",
            _lvf("omag-consolini-volley-1907/710952"),
            _it("Polisportiva Adolfo Consolini"),
        ),
    ),
    "vb-std-palaverde": _e(
        (
            "The Benetton group built Palaverde in Villorba as one of Italy's first privately owned arenas, naming it for the green of its logo.",
            "Benetton集團在Villorba興建Palaverde，是義大利最早的民營球館之一，名稱取自商標的綠色。",
        ),
        (
            "The building is sunk into the ground to half its height and holds 5,344 seats in three tiers, with parking for more than 3,000 cars.",
            "建築一半沒入地下，三層看台共5,344席，停車場可停超過3,000輛車。",
        ),
        (
            "Benetton Treviso basketball and Sisley Treviso volleyball made it a trophy factory, and Sisley won nine league titles and four Champions Leagues there.",
            "Benetton籃球與Sisley排球在此屢奪冠軍，Sisley更拿下9次聯賽冠軍與4座歐冠。",
        ),
        (
            "Imoco Volley was founded on 15 March 2012, two months after the collapse of Conegliano's previous club.",
            "Imoco排球隊2012年3月15日成立，就在科內利亞諾舊球會倒閉兩個月之後。",
        ),
        (
            "It is about 3 km from the Treviso Nord motorway exit and is shared with Treviso's basketball side.",
            "距A27高速公路Treviso Nord交流道約3公里，與特雷維索籃球隊共用。",
        ),
        (
            _it("PalaVerde"),
            _it("Imoco Volley"),
            _lvf("prosecco-doc-a-carraro-imoco-conegliano/710953"),
        ),
    ),
    "vb-std-palafenera": _e(
        (
            "Chieri's PalaMaddalene is better known by the Fenera sponsorship name and has served both sport and concerts.",
            "基耶里的PalaMaddalene多以贊助名PalaFenera稱呼，兼作體育與音樂活動場地。",
        ),
        (
            "It is a compact arena of 1,506 seats used as a gym and volleyball court.",
            "是1,506席的小型球館，平日兼作訓練體育館。",
        ),
        (
            "An earlier Chieri volleyball club played in both Serie A1 and A2 here and in European competition.",
            "基耶里早期的排球隊也在此角逐A1、A2與歐洲賽事。",
        ),
        (
            "Chieri '76 was born on 14 May 2009, recalling the older Chieri Torino club, and won the Challenge Cup in 2022-23 and the CEV Cup in 2023-24.",
            "Chieri '76於2009年5月14日誕生，名稱紀念更早的Chieri Torino排球會；2022-23奪歐洲挑戰盃、2023-24奪CEV盃。",
        ),
        (
            "Two of the 13 home games are listed at Pala Gianni Asti in Turin, so check the venue before going.",
            "13場主場中有2場排在都靈的Pala Gianni Asti，出發前請確認場地。",
        ),
        (
            _it("PalaMaddalene"),
            _it("Chieri '76 Volleyball"),
            _lvf("reale-mutua-fenera-chieri-76/710954"),
        ),
    ),
}
