#!/usr/bin/env python3
"""Turkish volleyball venue stories (Efeler and Sultanlar leagues)."""
# ruff: noqa: E501

from _volleyball_venue_compact import _e

_TR = "https://tr.wikipedia.org/wiki/"
_W = "https://sultanlar.volleystation.com/tr/results/"
_M = "https://efeler.volleystation.com/tr/results/"

DETAILS = {
    "vb-std-vakifbank-spor-sarayi": _e(
        (
            "VakıfBank and Üsküdar municipality agreed in 2014 to build a volleyball complex in Bağlarbaşı, giving the bank a 25-year right of use. Ground was broken in June 2015 and the hall was finished in about 15 months.",
            "2014年，VakıfBank與于斯屈達爾（Üsküdar）區政府簽約，在Bağlarbaşı興建排球綜合館，銀行取得25年使用權。2015年6月動工，約15個月完工。",
        ),
        (
            "The main arena seats 2,900 and sits inside a complex of about 30,000 square metres with practice halls, meeting rooms, a cafeteria and parking.",
            "主球場可容2,900人，整個園區總樓地板面積約3萬平方公尺，另有練習場、會議室、咖啡廳與停車場。",
        ),
        (
            "The hall stages Sultanlar League, Turkish Cup and CEV Champions League matches for the VakıfBank women.",
            "館內舉行瓦基夫銀行女排的蘇丹聯賽、土耳其盃與歐洲冠軍聯賽賽事。",
        ),
        (
            "VakıfBank's current club took shape in 2000 when Güneş Sigorta of Istanbul merged with VakıfBank of Ankara. Giovanni Guidetti became head coach in 2008, and in 2011 it was the first Turkish team to win the CEV Champions League. It went unbeaten through the 2012-13 season.",
            "現在的俱樂部於2000年由伊斯坦堡的Güneş Sigorta與安卡拉的VakıfBank合併而成。義大利教頭Guidetti自2008年接掌，球隊2011年成為第一支贏得歐洲冠軍聯賽的土耳其隊伍，2012-13球季更全季不敗。",
        ),
        (
            "The complex is in the Bağlarbaşı area of Üsküdar on the Asian side of Istanbul, and it is also used by the club's youth teams and sports schools.",
            "球館位於伊斯坦堡亞洲側于斯屈達爾的Bağlarbaşı一帶，俱樂部梯隊與體育學校也在此訓練，看球前請先確認官方賽程。",
        ),
        (
            _TR + "VakıfBank_Spor_Sarayı",
            _TR + "VakıfBank_SK",
            _W,
        ),
    ),
    "vb-std-burhan-felek": _e(
        (
            "The first hall in the Burhan Felek sports complex served Istanbul from 1972 and was demolished after about 38 years. The Turkish Volleyball Federation broke ground on its replacement two months later, in March.",
            "Burhan Felek體育園區的舊館1972年啟用，服務伊斯坦堡約38年後於2010年1月拆除，同年3月土耳其排球協會在原地動工新館。",
        ),
        (
            "The rebuilt hall holds 5,500 and is named after journalist and former Turkish Olympic Committee president Burhan Felek.",
            "新館可容5,500人，館名紀念記者出身、曾任土耳其奧會主席的Burhan Felek。",
        ),
        (
            "It staged the women's CEV Champions League Final Four in 2011 and 2013, the 2014 women's CEV Cup and men's Challenge Cup finals, and a 2026 women's CEV Cup final.",
            "這裡辦過2011與2013年女子歐洲冠軍聯賽四強賽、2014年女子CEV盃與男子挑戰盃決賽，以及2026年女子CEV盃決賽。",
        ),
        (
            "Fenerbahçe, Galatasaray, Beşiktaş and Turkish Airlines share it in the Sultanlar League, while Fenerbahçe and Galatasaray men play here in the Efeler League. Fenerbahçe's women, nicknamed the Yellow Angels, have won seven league titles since returning in 2004, and Galatasaray's women lifted the CEV Cup unbeaten in 2025-26.",
            "蘇丹聯賽的費內巴切、加拉塔薩雷、貝西克塔斯與土耳其航空，加上男子聯賽的費內巴切與加拉塔薩雷都以此為家。暱稱「黃色天使」的費內巴切女排自2004年重返頂級聯賽後奪下7座聯賽冠軍，加拉塔薩雷女排則在2025-26球季全勝贏得CEV盃。",
        ),
        (
            "The hall is in the Barbaros neighbourhood of Üsküdar. Several clubs share it, so check which teams are listed for your date on the league results pages.",
            "球館在于斯屈達爾區的Barbaros街區。多支球隊共用場地，購票前請先到聯賽官網確認當天出賽隊伍。",
        ),
        (
            _TR + "TVF_Burhan_Felek_Voleybol_Salonu",
            _TR + "Fenerbahçe_(kadın_voleybol_takımı)",
            _TR + "Galatasaray_(kadın_voleybol_takımı)",
            _W,
            _M,
        ),
    ),
    "vb-std-tvf-ziraat": _e(
        (
            "The federation planned a volleyball campus in Beştepe so its offices and competition halls would sit together. Work began in April 2009 and took about ten months.",
            "土耳其排協為了讓行政單位與比賽場館集中一處，在安卡拉Beştepe規畫排球園區，2009年4月動工，約十個月完工。",
        ),
        (
            "Known as the Başkent Volleyball Hall, it seats 7,623 inside about 18,000 square metres of floor space and was Ankara's first volleyball hall built to international standards.",
            "本名首都排球館（Başkent），可容7,623人，樓地板約1萬8,000平方公尺，是安卡拉第一座依國際標準興建的排球館。",
        ),
        (
            "Turkey's girls won their first world title here in 2011, and the hall also staged European Olympic qualifiers in 2012 and 2016 and the 2014 men's Champions League Final Four.",
            "2011年土耳其少女隊在此拿下首座世界冠軍，這裡也辦過2012與2016年奧運歐洲資格賽，以及2014年男子歐洲冠軍聯賽四強賽。",
        ),
        (
            "Halkbank, Spor Toto and Ziraat Bankkart play here in the men's league, İlbank and Zeren Spor in the women's. Halkbank was the first Turkish men's side to win the CEV Cup, in 2013. Ziraat swept all three domestic competitions in 2025-26 and finished third in the Champions League.",
            "男子的Halkbank、Spor Toto、Ziraat與女子的İlbank、Zeren Spor都以這裡為主場。Halkbank在2013年成為首支贏得CEV盃的土耳其男排，Ziraat則在2025-26球季包辦國內三大賽冠軍並獲歐冠季軍。",
        ),
        (
            "The hall is in Beştepe in the Yenimahalle district of Ankara. Five clubs share it, so check the league listings for the tip-off of the match you want.",
            "球館位於安卡拉Yenimahalle區的Beştepe。五支球隊共用，排定看球日期前請先查聯賽官網。",
        ),
        (
            _TR + "Başkent_Voleybol_Salonu",
            _TR + "Halkbank_(erkek_voleybol_takımı)",
            _TR + "Ziraat_Bankası_(erkek_voleybol_takımı)",
            _W,
            _M,
        ),
    ),
    "vb-std-tvf-ataturk-izmir": _e(
        (
            "Architect Harbi Hotan designed the hall for the Mediterranean Games held in İzmir. The federation renovated it into a volleyball complex and reopened it in June 2012.",
            "建築師Harbi Hotan為伊茲密爾主辦的地中海運動會設計本館；土耳其排協將其改建為排球園區，2012年6月重新啟用。",
        ),
        (
            "The 5,500-seat arena stands in the Mimar Sinan neighbourhood of Konak, and after the renovation it carries the name TVF Atatürk Volleyball Sports Complex.",
            "可容5,500人的球場位於Konak區的Mimar Sinan里，整修後改名為TVF Atatürk排球運動園區。",
        ),
        (
            "Its opening event was the basketball tournament of the Mediterranean Games in October 1971.",
            "啟用後的首項大事，是同年10月地中海運動會的籃球賽事。",
        ),
        (
            "Aras Kargo and Göztepe in the Sultanlar League and Altekma in the Efeler League share the floor. Altekma began in 1999 as the Tevfik Fikret high school sports club, and Aras Kargo plays in red and white.",
            "蘇丹聯賽的Aras Kargo、Göztepe與男子聯賽的Altekma共用這裡。Altekma前身是1999年成立的Tevfik Fikret高中體育社，Aras Kargo以紅白為代表色。",
        ),
        (
            "The hall is near the Alsancak area of Konak. Three İzmir clubs use it, so a single weekend can offer both men's and women's fixtures.",
            "球館鄰近Konak區的Alsancak一帶，三支伊茲密爾球隊輪流使用，安排得宜可能同週看到男女兩場比賽。",
        ),
        (
            _TR + "İzmir_Atatürk_Spor_Salonu",
            _TR + "Altekma_SK",
            _TR + "Aras_Kargo_(kadın_voleybol_takımı)",
            _W,
            _M,
        ),
    ),
    "vb-std-cengiz-gollu": _e(
        (
            "The federation and Nilüfer municipality signed a protocol in December 2010 and broke ground in September 2011 on a complex in İhsaniye that also includes a pool and beach volleyball courts.",
            "排協與Nilüfer區公所於2010年12月簽約，2011年9月在İhsaniye里動工，園區規畫還包括游泳池與沙灘排球場。",
        ),
        (
            "The hall seats 4,440 and is named for former national player and national-team coach Cengiz Göllü. A 2024 refit replaced the playing surface and fixed the retractable stands in place.",
            "可容4,440人，館名紀念前國手暨國家隊教練Cengiz Göllü。2024年的整修更換了比賽地板，並把活動看台固定下來。",
        ),
        (
            "It hosted the 2014 women's European League final, the CEV Challenge Cup finals of 2015, 2017 and 2018, and the 2024 men's Turkish Cup final four.",
            "這裡舉辦過2014年女子歐洲聯賽決賽、2015、2017、2018年的CEV挑戰盃決賽，以及2024年男子土耳其盃四強賽。",
        ),
        (
            "Nilüfer Belediyespor's women play here, competing under the sponsor name Nilüfer Belediyespor Eker.",
            "Nilüfer區公所女排以此為主場，因贊助冠名也稱Nilüfer Belediyespor Eker。",
        ),
        (
            "Find it in the İhsaniye neighbourhood of Nilüfer, a district of Bursa.",
            "球館在布爾薩（Bursa）Nilüfer區的İhsaniye里，出發前建議先在聯賽官網確認開賽時間。",
        ),
        (
            _TR + "TVF_Cengiz_Göllü_Voleybol_Salonu",
            _TR + "Nilüfer_Belediyespor_(kadın_voleybol_takımı)",
            _W,
        ),
    ),
    "vb-std-veysel-eroglu": _e(
        (
            "Afyonkarahisar municipality and the youth and sports ministry agreed to build the hall and a youth centre on the former social-insurance hospital site. The foundation was laid in May 2016.",
            "阿菲永市政府與青年體育部合作，在舊社會保險醫院原址興建體育館與青年中心，2016年5月奠基。",
        ),
        (
            "It seats 2,833 and has a practice court, plus separate rooms for fitness, fencing and gymnastics. The name honours a former minister of forestry and water affairs, Veysel Eroğlu.",
            "可容2,833人，另有練習球場與健身、擊劍、體操專用空間。館名紀念前森林與水利部長Veysel Eroğlu。",
        ),
        (
            "Before volleyball became its headline tenant, the hall also served Afyon Belediyespor's men's basketball team.",
            "在排球成為主角之前，Afyon市政府男籃也曾以這裡作主場。",
        ),
        (
            "The Afyon women's side, listed by the league as Sinnada Hotels Afyon Belediyesi Yüntaş, plays its Sultanlar League home matches here.",
            "聯賽登錄名稱為Sinnada Hotels Afyon Bld. Yüntaş的阿菲永女排，本季蘇丹聯賽主場就設在這裡。",
        ),
        (
            "The hall is in the central district of Afyonkarahisar, a city in inner western Turkey.",
            "球館位於土耳其內陸西部的阿菲永卡拉希薩爾市中心區。前往觀賽前請先確認聯賽官網賽程。",
        ),
        (
            _TR + "Prof._Dr._Veysel_Eroğlu_Spor_Salonu",
            _W,
        ),
    ),
    "vb-std-muradiye": _e(
        (
            "Muradiye hall serves Manisa's Yunusemre district. It became a Sultanlar League address when Manisa Büyükşehir Belediyespor won promotion for 2026-27 and moved its home matches here.",
            "Muradiye體育館位於馬尼薩Yunusemre區。Manisa市政府女排升上2026-27蘇丹聯賽並把主場搬到這裡，球館就此登上頂級聯賽舞台。",
        ),
        (
            "The indoor court holds about 3,500 spectators.",
            "室內球場約可容納3,500名觀眾。",
        ),
        (
            "Local newspapers reported the team's move as the Sultans of Manisa reaching their new home.",
            "當地媒體以「馬尼薩蘇丹們抵達新家」報導球隊遷入。",
        ),
        (
            "The club wears green and white and plays under the sponsor name Vestel Manisa Büyükşehir Belediyespor.",
            "球隊以綠白為代表色，贊助冠名為Vestel Manisa Büyükşehir Belediyespor。",
        ),
        (
            "The hall is on Gençlik Caddesi in the Fevzi Çakmak neighbourhood of Muradiye.",
            "地址在Muradiye的Fevzi Çakmak里Gençlik大街。購票與入場方式請洽俱樂部公告。",
        ),
        (
            "https://manisa.gsb.gov.tr/HaberDetaylari/3/102932/spor-tesislerimiz.aspx",
            "https://volleybox.net/manisa-celal-bayar-universitesi-a6233",
            "https://www.manisameydangazetesi.com.tr/manisanin-sultanlari-yeni-yuvasina-kavustu/103869",
            _TR + "Manisa_Büyükşehir_Belediyespor_(kadın_voleybol_takımı)",
            _W,
        ),
    ),
    "vb-std-eczacibasi-hdi": _e(
        (
            "Eczacıbaşı laid the foundation of its own hall in Kartal in February 2024 and opened it to the club with a ceremony the following year.",
            "Eczacıbaşı於2024年2月在Kartal區為自家球館奠基，翌年舉行啟用典禮。",
        ),
        (
            "Yazgan Design Architecture designed the roughly 25,000 square metre building, which holds 4,000 spectators and carries the HDI Sigorta sponsor name.",
            "由Yazgan Tasarım建築事務所設計，總面積約2萬5,000平方公尺，可容4,000人，冠名HDI Sigorta。",
        ),
        (
            "The first competitive match was a Sultanlar League opening-week game against Kuzeyboru on 12 October.",
            "首場正式比賽是蘇丹聯賽開幕週、10月12日迎戰Kuzeyboru。",
        ),
        (
            "Founded in 1966, Eczacıbaşı has won 16 Sultanlar League titles, three Club World Championships and a CEV Champions League. In 1999 it became the first Turkish volleyball team to win a European cup.",
            "Eczacıbaşı女排成立於1966年，擁有16座蘇丹聯賽冠軍、3座世界俱樂部冠軍與1座歐冠，1999年更是首支贏得歐洲賽事冠軍的土耳其排球隊。",
        ),
        (
            "The address is Ulunay Caddesi 11 in the Yunus neighbourhood of Kartal, on the Asian side of Istanbul.",
            "地址為伊斯坦堡亞洲側Kartal區Yunus里Ulunay大街11號。",
        ),
        (
            "https://www.eczacibasi.com.tr/press-room/eczacibasi-spor-kulubunun-yeni-salonu-kartalda-acildi",
            "https://www.eczacibasisporkulubu.org.tr/salon",
            _TR + "Eczacıbaşı_Spor_Salonu",
            _TR + "Eczacıbaşı_(kadın_voleybol_takımı)",
        ),
    ),
    "vb-std-aksaray": _e(
        (
            "Construction of the Aksaray hall started in 2014, and it has since become the base of the city's top-flight women's volleyball club.",
            "阿克薩賴體育館於2014年開工，如今是當地頂級女排的大本營。",
        ),
        (
            "The hall holds 2,176 spectators and is also listed locally for handball, basketball, futsal, judo and gymnastics.",
            "室內球館可容2,176名觀眾；當地大學的運動設施清冊另列手球、籃球、室內足球、柔道與體操等用途。",
        ),
        (
            "Kuzeyboru's home matches bring Sultanlar League volleyball to Aksaray, a city in central Anatolia.",
            "Kuzeyboru的主場賽事，把蘇丹聯賽帶進安納托利亞中部的阿克薩賴。",
        ),
        (
            "Founded in 2017, Kuzeyboru won two lower-league titles in its first two seasons, joined the Sultanlar League in 2020-21 and finished fifth in 2023-24.",
            "Kuzeyboru女排2017年成立，前兩季連奪兩座下級聯賽冠軍，2020-21起躋身蘇丹聯賽，2023-24球季排名第5。",
        ),
        (
            "The hall is in the Coğlaki area of the city, and the club publishes venue details on its website.",
            "球館位於市區Coğlaki一帶，俱樂部官網提供場館資訊。",
        ),
        (
            "https://kuzeyboruspor.com/salonumuz/",
            "https://sporenvanteri.aksaray.edu.tr/aksaray-spor-salonu",
            "https://aksaray.gsb.gov.tr/HaberDetaylari/1/74349/yeni-spor-salonumuz-hizmet-icin-gun-sayiyor.aspx",
            _TR + "Kuzeyboru_GSK",
        ),
    ),
    "vb-std-merkez-1": _e(
        (
            "Kahramanmaraş's youth and sports directorate built the hall as part of the Merkez sports complex. After the February 2023 earthquakes it was opened as shelter for affected residents.",
            "卡赫拉曼馬拉什省青年體育局興建的Merkez運動園區於2018年完工。2023年2月大地震後，體育館一度開放安置受災民眾。",
        ),
        (
            "The main hall seats 3,000, with three practice halls, indoor tennis courts and an athletics area around it.",
            "主館可容3,000人，周邊另有三座練習館、室內網球場與田徑場。",
        ),
        (
            "One of its first national events was a school basketball championship semifinal stage that April.",
            "啟用後最早的全國性賽事之一，是當年4月的全國學校籃球錦標賽準決賽階段。",
        ),
        (
            "AKEDAŞ Onikişubat, founded by the district municipality on 1 July 2025, plays its first Efeler League season here in 2026-27.",
            "Onikişubat區公所於2025年7月1日成立的AKEDAŞ Onikişubat男排，2026-27球季首度出戰男子聯賽，主場即設於此。",
        ),
        (
            "The complex sits behind the intercity bus terminal in the Malik Ejder neighbourhood.",
            "園區位於Malik Ejder里，就在長途巴士總站後方。",
        ),
        (
            _TR + "Kahramanmaraş_Merkez_Spor_Salonu",
            _TR + "Onikişubat_Belediyespor",
            "https://onikisubatbelediyespor.com/mac-takvimi/",
            _M,
        ),
    ),
    "vb-std-sahinbey": _e(
        (
            "Built with support from the sports directorate, the provincial administration and Şahinbey municipality, the hall had its foundation laid in October 2007 and cost about 10 million lira.",
            "本館由體育總局、省政府與Şahinbey區公所協力興建，2007年10月奠基，造價約1,000萬里拉。",
        ),
        (
            "The Karataş arena holds 6,400 on a 17,000 square metre site, with a 550-person multipurpose hall and training rooms.",
            "位於Karataş的球場可容6,400人，基地1萬7,000平方公尺，另有550人多功能廳與訓練室。",
        ),
        (
            "It previously hosted Gaziantep's professional basketball side and has staged national wrestling, karate and taekwondo events.",
            "這裡曾是Gaziantep職業男籃主場，也辦過角力、空手道與跆拳道全國賽事。",
        ),
        (
            "Gaziantep Gençlik Spor plays Efeler League matches here, with a couple of games this season moved to Kamil Ocak Sports Hall.",
            "Gaziantep Gençlik Spor男排在此出戰男子聯賽，本季另有兩場移師Kamil Ocak體育館。",
        ),
        (
            "The hall is in the Karataş neighbourhood of Şahinbey; double-check the venue on the league site because of the split schedule.",
            "球館在Şahinbey區的Karataş里。由於部分場次另在他館舉行，出發前務必到聯賽官網確認地點。",
        ),
        (
            _TR + "Karataş_Şahinbey_Spor_Salonu",
            _M,
        ),
    ),
    "vb-std-gebze": _e(
        (
            "The Gebze sports hall, in the Güzeller neighbourhood, reopened in May 2022 after a major overhaul.",
            "位於Güzeller里的Gebze體育館歷經大型整修，於2022年5月重新開放。",
        ),
        (
            "The works renewed the roof, floor, ventilation, fire safety and heating, and the hall holds about 2,000.",
            "工程更新了屋頂、地板、通風、消防與暖氣系統，館內約可容納2,000名觀眾。",
        ),
        (
            "Gebze Belediyespor played its first home match of the Efeler League season here on 24 October 2026 against Sungurlu.",
            "2026年10月24日，Gebze男排在此迎戰Sungurlu，打出本季男子聯賽首場主場賽事。",
        ),
        (
            "The district municipality's men's team was founded in 2021, won the second tier with 18 straight wins in 2024-25 and finished ninth in its first Efeler season.",
            "區公所男排2021年成立，2024-25球季以18連勝拿下次級聯賽冠軍首度升級，首個男子聯賽球季排第9。",
        ),
        (
            "The hall is on Şehit Mevlüt Duru Caddesi in Gebze, east of Istanbul.",
            "地址在伊斯坦堡以東的Gebze市區Şehit Mevlüt Duru大街。",
        ),
        (
            "https://gebzegundem.com/kaymakam-guler-incelemelerde-bulundu-2/",
            "https://kocaeli.gsb.gov.tr/Sayfalar/1997/359/Tesis%20%C4%B0leti%C5%9Fim%20Bilgileri.aspx",
            "https://www.voleybolgundem.com/gebze-belediyespor-ilk-ic-saha-macina-cikiyor/22745/",
            _TR + "Gebze_Belediyespor",
        ),
    ),
    "vb-std-alanya-100-yil": _e(
        (
            "The Centenary hall in Oba, named for Recep Hacıfazlıoğlu, became the new home of Alanya's top-flight matches.",
            "位於Oba里、以Recep Hacıfazlıoğlu命名的百年紀念體育館，成為阿蘭亞頂級賽事的新家。",
        ),
        (
            "The complex holds 1,120 and also has two wrestling halls, four multi-purpose studios, a semi-Olympic pool and twenty guest rooms.",
            "球場可容1,120人，園區另有2間角力訓練館、4間多功能訓練室、半奧運標準泳池與20間住宿客房。",
        ),
        (
            "It was meant to open midway through the previous season but ran late, so Efeler League volleyball launched it the following autumn.",
            "原訂上個球季中途啟用，因工程延宕，改由新球季的男子聯賽打頭陣。",
        ),
        (
            "Alanya Belediyespor's men play here under the sponsor name ON Hotels Alanya Belediyespor.",
            "Alanya市政府男排以ON Hotels Alanya Belediyespor之名在此出賽。",
        ),
        (
            "The venue is in the Oba neighbourhood of Alanya on the Mediterranean coast.",
            "球館位於地中海度假城市阿蘭亞的Oba里，旅遊季節安排行程時別忘了查看賽程。",
        ),
        (
            "https://www.sportsinalanya.com/tesisler/100-yl-recep-hacfazloglu-spor-salonu/80",
            "https://www.alanyapostasi.com.tr/efelerin-lig-maclari-yeni-salonda",
            _TR + "Alanya_Belediyespor_(erkek_voleybol_takımı)",
        ),
    ),
    "vb-std-sultanbeyli": _e(
        (
            "The district municipality's sports hall in Sultanbeyli is where its own volleyball club plays top-flight men's matches.",
            "Sultanbeyli區公所的體育館，是區屬球隊出戰頂級男子聯賽的主場。",
        ),
        (
            "It is a compact hall with room for about 1,500 spectators.",
            "屬於小巧型球館，約可容納1,500名觀眾。",
        ),
        (
            "This season the home side lost a five-setter to Spor Toto on 7 November, then beat Akedaş Onikişubat 3-2 on 21 November and İstanbul Gençlik 3-0 on 12 December.",
            "本季11月7日主隊五局惜敗Spor Toto，11月21日以3比2擊敗Akedaş Onikişubat，12月12日又以3比0勝伊斯坦堡青年隊。",
        ),
        (
            "By the end of 2026 Sultanbeyli Belediye Spor had won four of its 13 Efeler League matches.",
            "截至2026年底，Sultanbeyli男排在男子聯賽13場拿下4勝。",
        ),
        (
            "The address is Kubbe Caddesi 5 in the Battalgazi neighbourhood of Sultanbeyli, on the Asian side of Istanbul.",
            "地址在伊斯坦堡亞洲側Sultanbeyli區Battalgazi里Kubbe大街5號。",
        ),
        (
            "https://sporenvanteri.ibb.istanbul/public/en/facility/sultanbeyli-sports-hall",
            "https://sultanbeylivoleybol.com/maclar/sonuclar",
            "https://tvf.org.tr/lig/efeler-ligi",
            "https://sultanbeylibelediyevoleybol.com/iletisim-and-salon",
        ),
    ),
    "vb-std-mahmut-atalay": _e(
        (
            "Sungurlu's Mahmut Atalay hall had its floor fully replaced and its stands brought up to Efeler League standard before the 2026-27 season.",
            "為迎接2026-27球季，Sungurlu的Mahmut Atalay體育館全面換新地板，看台與設備也依男子聯賽標準整備。",
        ),
        (
            "It is a small hall holding roughly 1,000 spectators.",
            "這是一座約可容1,000人的小型球館。",
        ),
        (
            "A crowd of 1,100 watched Sungurlu take a set off Galatasaray here on 27 October 2026 before losing 3-1.",
            "2026年10月27日迎戰加拉塔薩雷，1,100名觀眾見證主隊拿下一局後以1比3落敗。",
        ),
        (
            "Founded in 1990 in this district of Çorum province, Sungurlu won two straight promotions to reach the Efeler League for the first time.",
            "Sungurlu體育俱樂部1990年成立於喬魯姆省的這個小鎮，連續兩季升級後首度躋身男子聯賽。",
        ),
        (
            "Sungurlu is a district town in Çorum province; plan transport in advance if you are coming from Ankara or Çorum city.",
            "Sungurlu是喬魯姆省的鄉鎮，若從安卡拉或喬魯姆市區前往，建議事先安排交通。",
        ),
        (
            "https://www.voleybolaktuel.com/sungurlu-belediyespor-efeler-liginde-ilk-sekizi-hedefliyor",
            "https://websites.volleystation.com/website2/488/tr/matches/2590470/",
            _TR + "Sungurlu_Belediyespor",
            _TR + "Efeler_Ligi",
        ),
    ),
    "vb-std-cebeci": _e(
        (
            "Istanbul's metropolitan municipality built the Cebeci sports complex in Sultangazi as part of the city's European Capital of Sport programme.",
            "伊斯坦堡市政府在Sultangazi區興建Cebeci運動園區，2012年完工，是該市「歐洲體育之都」計畫的一環。",
        ),
        (
            "The volleyball hall has 1,250 seats inside an 85,000 square metre complex with a 50-metre pool and a football stadium.",
            "排球館設有1,250個座位，所在園區約8萬5,000平方公尺，另有50公尺泳池與足球場。",
        ),
        (
            "Eczacıbaşı's women used it for home matches in 2024-25, it was a main venue of the 2025 European Youth Para Games, and judo and wrestling are planned here for the 2027 European Games.",
            "Eczacıbaşı女排2024-25球季曾借用此館打主場，2025年歐洲青年帕運也以此為主要場地，2027年歐洲運動會柔道與角力預定在此舉行。",
        ),
        (
            "The Istanbul Metropolitan Municipality club's men play here in navy, orange and white, wearing red and blue kits in 2026-27.",
            "伊斯坦堡市政府體育俱樂部男排以深藍、橘、白為隊色，2026-27球季改穿紅藍球衣出賽。",
        ),
        (
            "The hall is in the Uğur Mumcu neighbourhood of Sultangazi, in the European side of Istanbul.",
            "球館位於伊斯坦堡歐洲側Sultangazi區的Uğur Mumcu里。",
        ),
        (
            _TR + "Cebeci_Spor_Salonu",
            _TR + "İstanbul_Büyükşehir_Belediyespor_(erkek_voleybol_takımı)",
            _M,
        ),
    ),
    "vb-std-mustafa-ozel": _e(
        (
            "The Şehit Mustafa Özel complex opened under Istanbul's youth and sports directorate and hosts national league and European cup matches.",
            "Şehit Mustafa Özel運動中心由伊斯坦堡青年體育局管理，常年舉辦全國聯賽與歐洲盃賽事。",
        ),
        (
            "The parquet-floored hall seats 2,100 and also houses the Bahçelievler district sports office.",
            "木地板球館可容2,100人，Bahçelievler區青年體育辦公室也設在館內。",
        ),
        (
            "In October 2021 Galatasaray and Fenerbahçe met here in a women's EuroLeague basketball derby that Fenerbahçe won 89-69.",
            "2021年10月，女子歐洲籃球聯賽的加拉塔薩雷對費內巴切德比在此舉行，費內巴切以89比69勝出。",
        ),
        (
            "İstanbul Gençlik's men have played here since 2024-25, and after winning the 2026 Balkan Cup they entered the CEV Challenge Cup for the first time.",
            "İstanbul Gençlik男排自2024-25球季進駐，2026年贏得巴爾幹盃後首度闖進CEV挑戰盃。",
        ),
        (
            "Find it in the Fevzi Çakmak neighbourhood of Bahçelievler on Istanbul's European side.",
            "球館在伊斯坦堡歐洲側Bahçelievler區的Fevzi Çakmak里。",
        ),
        (
            _TR + "Şehit_Mustafa_Özel_Spor_Kompleksi",
            _TR + "İstanbul_GSK_(erkek_voleybol_takımı)",
            _M,
        ),
    ),
}
