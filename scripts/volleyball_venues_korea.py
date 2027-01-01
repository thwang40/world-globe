#!/usr/bin/env python3
"""Korean V-League venue stories (men and women)."""
# ruff: noqa: E501

from urllib.parse import quote

from _volleyball_venue_compact import _e


def _ko(title):
    return "https://ko.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe="_()'")


DETAILS = {
    "vb-std-gyeyang": _e(
        (
            "Ground was broken in June 2011 and the gym opened on 7 October more than two years later, in time to serve Incheon's Asian Games.",
            "2011年6月動工，兩年多後的10月7日啟用，並成為仁川亞運的比賽場館。",
        ),
        (
            "The indoor arena stands in Seoun-dong, Gyeyang district, in the north of the city, at Bongo-daero 855.",
            "球館位於仁川北部桂陽區的西雲洞，地址為Bongo-daero 855號。",
        ),
        (
            "It staged badminton and karate at the 2014 Asian Games, and Korean Air clinched its sixth title here in game five on 10 April 2026.",
            "2014年亞運羽球與空手道在此舉行；2026年4月10日大韓航空在此贏下冠軍賽第5戰，拿下隊史第6冠。",
        ),
        (
            "Re-founded in 1986, the Jumbos won their first V-League crown in 2017-18, then four straight doubles from 2020-21.",
            "大韓航空男排1986年重組，2017-18球季首奪V聯賽冠軍，2020-21起連續4季包辦例行賽與冠軍賽。",
        ),
        (
            "Heungkuk Life moved to Samsan World Gymnasium before 2021-22, leaving the hall to the Jumbos; check their schedule before heading north.",
            "興國生命2021-22球季起移往三山世界體育館，此館由大韓航空單獨使用，出發前請查看賽程。",
        ),
        (
            "https://namu.wiki/w/%EA%B3%84%EC%96%91%EC%B2%B4%EC%9C%A1%EA%B4%80",
            "https://www.yna.co.kr/view/AKR20110613047600065",
            "https://www.incheontoday.com/news/articleView.html?idxno=301972",
            "https://www.yna.co.kr/view/AKR20260409131602007",
            _ko("계양체육관"),
            _ko("인천 대한항공 점보스"),
            _ko("인천 흥국생명 핑크스파이더스"),
        ),
    ),
    "vb-std-yugwansun": _e(
        (
            "Construction began on 31 July 1999 ahead of the National Sports Festival, and the gym honours independence activist Yu Gwan-sun.",
            "1999年7月31日動工，趕在全國體育大會前完成，以紀念獨立運動家柳寬順。",
        ),
        (
            "A 1,997-square-metre main floor sits above an auxiliary gym. Besides its 5,482 seats the hall can take up to about 6,000 people, with lifts for disabled and older fans.",
            "主球場面積1,997平方公尺，地下另有副球館；場內設5,482個座位，最多可容約6,000人，並設有無障礙電梯。",
        ),
        (
            "Tenants have included the KB Kookmin Bank women's basketball team and Heungkuk Life's volleyball side, but Hyundai Capital's men are now the only team here.",
            "KB國民銀行女籃與興國生命女排也曾以此為家，如今只剩現代資本男排一隊在此主場出賽。",
        ),
        (
            "Founded in 1983, the Skywalkers completed the club's first treble in 2024-25, winning the cup, the regular season and the finals.",
            "現代資本1983年創隊，2024-25球季完成隊史首次三冠王：盃賽、例行賽與冠軍賽。",
        ),
        (
            "The arena is inside the Cheonan sports complex at Beonyeong-ro 208 and is run by the Cheonan Urban Corporation.",
            "位於天安綜合運動場內，地址Beonyeong-ro 208號，由天安都市公社營運。",
        ),
        (
            _ko("유관순체육관"),
            "https://www.yna.co.kr/view/AKR20250405037500007",
            _ko("천안 현대캐피탈 스카이워커스"),
        ),
    ),
    "vb-std-jangchung": _e(
        (
            "It began in June 1955 as a roofless army gym, came under Seoul city management in August 1959 and opened on 1 February, three and a half years later, as Korea's first indoor arena.",
            "前身是1955年6月啟用、沒有屋頂的陸軍體育館，1959年8月起由首爾市管理並改建，約三年半後的2月1日以韓國第一座室內體育館開幕。",
        ),
        (
            "Kim Jung-soo was the architect and Choi Jong-wan handled the structure of the 80-metre steel truss dome, a feat for Korean engineering at the time.",
            "建築師Kim Jung-soo設計，Choi Jong-wan負責直徑80公尺鋼桁架圓頂的結構，在當時的韓國是工程壯舉。",
        ),
        (
            "It staged the 1966 world title fight between Kim Ki-soo and Nino Benvenuti, and GS Caltex clinched the 2025-26 title here on 5 April 2026.",
            "1966年金基洙對Nino Benvenuti的世界拳王爭霸戰在此舉行；2026年4月5日GS加德士在此封王。",
        ),
        (
            "Woori Card, founded in 2008, won its first KOVO Cup in 2015, while GS Caltex, founded in 1970, won nine straight titles in the 1990s under the Honam Oil name.",
            "友利卡2008年創隊、2015年首奪KOVO盃；GS加德士1970年創隊，1990年代以湖南精油之名達成九連霸。",
        ),
        (
            "It reopened on 17 January 2015 after remodelling, with a direct passage from Dongguk University station.",
            "翻修後於2015年1月17日重新開放，並與東大入口站直接連通。",
        ),
        (
            _ko("장충체육관"),
            "https://www.yna.co.kr/view/AKR20260405033851007",
            _ko("서울 GS칼텍스 KIXX"),
            _ko("서울 우리카드 우리WON"),
        ),
    ),
    "vb-std-icheung": _e(
        (
            "The Icheung culture and sports centre gym in Pyeongtaek opened on 22 October, laid out for one volleyball court, one basketball court or twelve badminton courts.",
            "平澤二忠文化體育中心體育館10月22日啟用，可設1面排球場、1面籃球場或12面羽球場。",
        ),
        (
            "Stands on floors one to three hold 1,757, including 10 accessible seats, above a basement pool and gym at Jangan-utgil 149.",
            "看台分佈於1至3樓，1,757席中含10個身障席，地下一樓為游泳池與健身房，地址Jangan-utgil 149號。",
        ),
        (
            "GS Caltex used it as a temporary home in 2014-15 while Jangchung Arena was being remodelled.",
            "2014至2015年獎忠體育館整修期間，GS加德士曾以此為臨時主場。",
        ),
        (
            "KB Insurance, founded in 1976 as the Geumseong Telecom team, won its first KOVO Cup in 2012 and came here because of safety problems with Uijeongbu's gym.",
            "KB損害保險前身是1976年創立的金星通信隊，2012年首奪KOVO盃；因議政府體育館安全問題遷來此地。",
        ),
        (
            "It is a small hall, so secure tickets early and allow time to travel from Seoul.",
            "球館不大，建議及早購票，從首爾出發請預留交通時間。",
        ),
        (
            "https://www.pyeongtaek.go.kr/depart/contents.do?mid=0604010000",
            "https://www.thesportstimes.co.kr/news/articleView.html?idxno=375179",
            "https://www.hani.co.kr/arti/sports/volleyball/1274529.html",
            _ko("KB손해보험 스타즈 배구단"),
        ),
    ),
    "vb-std-suwon": _e(
        (
            "Opened in October inside the Suwon sports complex, the gym staged handball at the Seoul Olympics.",
            "10月啟用，位於水原綜合運動場內，首爾奧運期間舉辦手球賽。",
        ),
        (
            "The hall sits in Jowon-dong in Jangan district, at Gyeongsu-daero 893; KEPCO's venue page counts 4,317 seats.",
            "球館位於長安區Jowon洞，地址為Gyeongsu-daero 893號；韓國電力球團的球館介紹列出座位4,317席。",
        ),
        (
            "It hosted the KOVO Cup from 2010 to 2012, and earlier was home to the Samsung Thunders men's basketball team (1997-2001) and Samsung Life's women's side.",
            "2010至2012年舉辦KOVO盃；更早是職籃水原三星（1997至2001年）與三星生命女籃的主場。",
        ),
        (
            "KEPCO's side traces back to 1945 and turned professional in 2008; Hyundai E&C, founded in 1977, won V-League titles in 2010-11, 2015-16 and 2023-24.",
            "韓國電力排球隊可追溯至1945年、2008年轉職業；現代建設1977年創隊，2010-11、2015-16與2023-24球季封王。",
        ),
        (
            "Men's and women's matches share the floor, so check the KOVO calendar before you travel.",
            "男女排賽事共用球場，出發前請先查看KOVO賽程。",
        ),
        (
            "https://www.suwon.go.kr/sw-www/deptHome/dep_tour/culture03/culture03_05.jsp",
            "https://namu.wiki/w/%EC%88%98%EC%9B%90%EC%B2%B4%EC%9C%A1%EA%B4%80",
            _ko("수원체육관"),
            "https://vixtorm.kovo.co.kr/about/stadium",
            _ko("수원 현대건설 힐스테이트"),
            _ko("수원 한국전력 빅스톰"),
        ),
    ),
    "vb-std-busan-gangseo": _e(
        (
            "Ground was broken in May 1999 and the gym was completed three years later, in June, for the Busan Asian Games, where it staged fencing and badminton.",
            "1999年5月動工、約三年後的6月落成，是為釜山亞運的擊劍與羽球賽事而建。",
        ),
        (
            "The main floor covers 3,424 square metres with two scoreboards and 97 support rooms, inside the Gangseo sports park at Cheyukgongwon-ro 43.",
            "主場地面積3,424平方公尺，設2面電子記分板與97間附屬房室，位於Cheyukgongwon-ro 43號的江西體育公園內。",
        ),
        (
            "OK Savings Bank played its first Busan home match here on 9 November 2025.",
            "OK儲蓄銀行遷至釜山後，2025年11月9日在此打首場主場賽。",
        ),
        (
            "Founded in 2013, OK won back-to-back V-League titles in 2014-15 and 2015-16 and left Ansan for 2025-26, when the men's league had no club south of Daejeon.",
            "OK儲蓄銀行2013年創隊，2014-15與2015-16球季二連霸；2025-26球季告別安山遷往釜山，此前大田以南沒有男子職排隊。",
        ),
        (
            "The park is on Busan's western side, so plan extra time from the city centre.",
            "體育公園位於釜山西側，從市中心出發請多預留時間。",
        ),
        (
            "https://www.busan.go.kr/stadium/sfstadiumgsindoor",
            "http://www.grandculture.net/busan/toc/GC04215755",
            "https://www.okfinancialsports.com/volleyball/story/news_content.asp?num=4303&page=13",
            _ko("부산 OK저축은행 읏맨"),
        ),
    ),
    "vb-std-chungmu": _e(
        (
            "Daejeon's Chungmu gym opened on 8 February, and when Korean pro basketball began in 1997 the Hyundai team played here until it moved to Jeonju in 2001.",
            "大田忠武體育館2月8日啟用；韓國職籃1997年起步後，大田現代隊在此打主場，直到2001年遷往全州。",
        ),
        (
            "The round domed hall in Busa-dong has 4,475 seats, can take about 6,000 people and stages volleyball, basketball and badminton as well as corporate and cultural events.",
            "位於大田中區的圓形穹頂球館設4,475個座位、最多約可容6,000人，除排球、籃球、羽球賽事外，也舉辦企業與文化活動。",
        ),
        (
            "Samsung Fire has won more V-League championships than any other men's club, and this is its home court.",
            "大田三星火災是V聯賽冠軍決定戰奪冠最多次的男排球隊，主場就在這裡。",
        ),
        (
            "Since the V-League began in 2005, the hall has been shared with JungKwanJang, founded in 1988 and the champion of the first women's season.",
            "自2005年V聯賽開打起，這裡也是正官庄的主場；正官庄1988年創隊，是首屆女子組冠軍。",
        ),
        (
            "Religious gatherings and taekwondo grading exams also use the hall now and then, so check dates for both clubs.",
            "館內偶爾舉行宗教活動與跆拳道升段考試，出發前請分別確認兩隊賽程。",
        ),
        (
            _ko("충무체육관"),
            _ko("대전 삼성화재 블루팡스"),
            _ko("대전 정관장 레드스파크스"),
        ),
    ),
    "vb-std-gimcheon": _e(
        (
            "Gimcheon's indoor gym opened on 6 May as the city prepared to stage the 2006 National Sports Festival.",
            "金泉室內體育館5月6日啟用，為籌辦2006年全國體育大會而建。",
        ),
        (
            "It is part of the Gimcheon sports town in Samnak-dong, at 1 Stadium Road, reached by car past the city's culture and arts centre.",
            "球館屬於三樂洞的金泉綜合體育園區，地址為運動場路1號，開車經文化藝術會館右轉即達。",
        ),
        (
            "In the 2017-18 finals the home side swept IBK 3-0 for its first V-League title.",
            "2017-18球季冠軍賽主隊3比0橫掃IBK，奪下隊史首座V聯賽冠軍。",
        ),
        (
            "Founded in 1970 by the Korea Expressway Corporation, Hi-pass won the 2022-23 finals after losing the first two games, a first in V-League history.",
            "韓國道路公社女排1970年創隊，2022-23球季冠軍賽在先輸2場後連贏3場，是V聯賽首次逆轉封王。",
        ),
        (
            "Take the train from Seoul or Busan to Gimcheon Station, then bus 15 or a 15 to 20 minute taxi ride, and check the KOVO calendar first.",
            "可從首爾或釜山搭火車到金泉站，再轉15號公車或搭約15至20分鐘的計程車；出發前請查看KOVO賽程。",
        ),
        (
            "https://hipass.kovo.co.kr/about/stadium",
            "https://gimcheon.grandculture.net/gimcheon/toc/GC03201326",
            _ko("김천 한국도로공사 하이패스"),
        ),
    ),
    "vb-std-samsan": _e(
        (
            "Work started on 29 October 2004 and finished on 13 October two years later, and the ET Land basketball team played here until 2021.",
            "2004年10月29日動工、兩年後10月13日完工，ET Land籃球隊在此打到2021年。",
        ),
        (
            "Incheon's largest indoor arena shares its site with a pool, an auxiliary gym and a convention centre.",
            "仁川最大的室內體育館，園區另有游泳池、副館與會議中心。",
        ),
        (
            "It held Asian Games basketball in 2014, and on 8 April 2025 Heungkuk won game five of the finals here in Kim Yeon-koung's farewell before a sellout 6,082.",
            "2014年亞運籃球在此舉行；2025年4月8日興國生命在此贏下冠軍賽第5戰，6,082名滿場觀眾見證金軟景告別戰。",
        ),
        (
            "Heungkuk, formed in 1971 when Taekwang took over the Dongil Textile team, won both the 2024-25 regular season and finals, its fifth championship.",
            "興國生命源自1971年泰光集團接手的東一紡織隊，2024-25球季包辦例行賽與冠軍賽，是隊史第5冠。",
        ),
        (
            "Ride Seoul Subway line 7 to Samsan Gymnasium station, named after the arena.",
            "搭首爾地鐵7號線到三山體育館站下車，站名就取自本館。",
        ),
        (
            _ko("인천삼산월드체육관"),
            "https://www.yna.co.kr/view/AKR20250408148551007",
            _ko("인천 흥국생명 핑크스파이더스"),
        ),
    ),
    "vb-std-hwaseong": _e(
        (
            "When Hwaseong and Osan split in 1993 the sports facilities went to Osan, so ground was broken for a new sports town in 2009; the gym was finished on 10 June two years later and opened on 1 October.",
            "1993年與烏山分治後體育設施劃歸烏山，華城遂於2009年動工興建綜合競技園區；球館於兩年多後的6月10日完工、10月1日啟用。",
        ),
        (
            "It stands at Hyangnam-ro 470 in Doi-ri, Manse district.",
            "位於萬歲區鄉南邑Doi里，地址為Hyangnam-ro 470號。",
        ),
        (
            "IBK played its first home match here on 30 October that autumn, the sports town hosted men's World League volleyball in 2013 and the LG Sakers staged a pro basketball game here in 2015.",
            "IBK同年10月30日在此打首場主場賽；園區2013年承辦世界男排聯賽，2015年職籃LG隊也移師這裡出賽。",
        ),
        (
            "The Industrial Bank of Korea's Altos won the V-League championship in 2012-13, 2014-15 and 2016-17.",
            "IBK企業銀行Altos女排在2012-13、2014-15與2016-17球季奪下V聯賽冠軍。",
        ),
        (
            "The complex is in the Hyangnam area, so allow travel time from Seoul or Suwon.",
            "園區位在鄉南地區，從首爾或水原出發請預留交通時間。",
        ),
        (
            "https://hssports.hscity.go.kr/join/center/",
            "https://hwaseong.grandculture.net/hwaseong/toc/GC08601004",
            "https://www.incheonilbo.com/news/articleView.html?idxno=436921",
            _ko("화성실내체육관"),
            _ko("화성 IBK기업은행 알토스"),
        ),
    ),
    "vb-std-yeomju": _e(
        (
            "Yeomju once served as Gwangju's professional basketball home for men's and women's clubs, and V-League volleyball arrived in 2021.",
            "念珠體育館曾是光州男女職業籃球隊主場，2021年起舉辦V聯賽排球。",
        ),
        (
            "The five-storey building has 22,441 square metres of floor space, including a 1,814-square-metre court area and 6,707 of seating, and is run by the Gwangju Sports Council.",
            "地上5層，樓地板面積22,441平方公尺，其中比賽場地1,814平方公尺、觀眾席區6,707平方公尺，由光州市體育會營運。",
        ),
        (
            "It staged artistic swimming at the 2019 World Aquatics Championships and several esports league finals.",
            "2019年世界游泳錦標賽的水上芭蕾在此舉行，也辦過多場電競聯賽決賽。",
        ),
        (
            "SOOP SOOPers were founded in 2026 when the streaming company SOOP took over and relaunched the Pepper Savings Bank AI Peppers.",
            "SOOP SOOPers是直播平台SOOP於2026年接手Pepper儲蓄銀行AI Peppers後重組的新球隊。",
        ),
        (
            "The gym is in Pungam-dong, near Gwangju World Cup Stadium.",
            "球館位於Pungam-dong，鄰近光州世界盃足球場。",
        ),
        (
            _ko("염주종합체육관"),
            _ko("광주 SOOP 수퍼스"),
        ),
    ),
}
