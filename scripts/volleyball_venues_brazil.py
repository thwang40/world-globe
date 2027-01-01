#!/usr/bin/env python3
"""Brazilian Superliga venue stories (men and women)."""
# ruff: noqa: E501

from urllib.parse import quote

from _volleyball_venue_compact import _e


def _pt(title):
    return "https://pt.wikipedia.org/wiki/" + quote(title.replace(" ", "_"), safe="_()'")


_SUPERLIGA_M = _pt("Superliga Brasileira de Voleibol Masculino de 2026–27 - Série A")
_SUPERLIGA_W = _pt("Superliga Brasileira de Voleibol Feminino de 2026–27 - Série A")

DETAILS = {
    "vb-std-raul-belem": _e(
        (
            "The Monte Carmelo side grew out of the Academia do Vôlei, a project coach Manoel Honorato conceived in 1996 and moved to the Triângulo Mineiro in 1999.",
            "蒙特卡梅洛球隊源自排球學院計畫，由教練Manoel Honorato於1996年構想、1999年移到米納斯三角地區。",
        ),
        (
            "Raul Belém is a modest multi-sport gym, formerly called the Vila Nova gym.",
            "Raul Belém是規模不大的多功能體育館，舊稱Vila Nova球館。",
        ),
        (
            "The team won the 2025 Superliga B title and earned a place in the 2025-26 top flight.",
            "球隊2025年奪得Superliga B冠軍，躋身2025-26頂級聯賽。",
        ),
        (
            "Known commercially as Azulim/Sicoob Aracoop/Monte Carmelo, the side is still tied to the Uberlândia volleyball academy.",
            "球隊冠名Azulim/Sicoob Aracoop/Monte Carmelo，與烏貝蘭迪亞排球學院仍有合作關係。",
        ),
        (
            "Seats are limited in a small-town gym, so arrive early for the big Minas Gerais rivals.",
            "小鎮球館座位有限，遇到米納斯州內強敵時建議提早到場。",
        ),
        (
            "https://volleybox.net/pt/ginasio-poliesportivo-raul-belem-a3885",
            _pt("Monte Carmelo - Academia do Vôlei Uberlândia"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-arena-puc-minas": _e(
        (
            "Minas shut its 1952 Juscelino Kubitschek gym in 1998 and opened the new training complex that houses the arena on 9 November three years later. PUC Minas took the naming rights on 24 November 2026, replacing the UniBH name used since March 2022.",
            "米納斯俱樂部1998年停用1952年的Juscelino Kubitschek舊館，容納現球場的新訓練中心於三年後的11月9日啟用；2026年11月24日PUC Minas取得冠名權，取代2022年3月起使用的UniBH名稱。",
        ),
        (
            "The indoor arena at Rua da Bahia 2244 in Lourdes seats spectators on three levels with six boxes, inside a complex of 15,600 square metres.",
            "位於Lourdes區Bahia街2244號的室內場館，設三層看台與6間包廂，所在的訓練中心面積15,600平方公尺。",
        ),
        (
            "Volleyball has been played at Minas since the 1930s, and the women took their first Minas Gerais state title in 1940.",
            "米納斯自1930年代建會就打排球，女隊1940年首度拿下米納斯吉拉斯州冠軍。",
        ),
        (
            "Itambé Minas and Gerdau Minas both play their Superliga home matches here.",
            "Itambé Minas男排與Gerdau Minas女排的超級聯賽主場都在這裡。",
        ),
        (
            "It sits in central Belo Horizonte, so check whether the men's or women's side is playing before you go.",
            "球館位於貝洛奧里藏特市中心，出發前請確認是男子或女子場次。",
        ),
        (
            "https://minastenisclube.com.br/noticias/minas-tenis-clube-85-anos-parabens/",
            "https://minastenisclube.com.br/noticias/puc-minas-e-minas-tenis-clube-assinam-parceria-para-o-trienio-2027-2029/",
            "https://minastenisclube.com.br/noticias/institucional-seja-bem-vindo-unibh/",
            "https://minastenisclube.com.br/espaco/arena-unibh/",
            _pt("Voleibol Feminino do Minas Tênis Clube"),
        ),
    ),
    "vb-std-tancredo-neves": _e(
        (
            "Built under mayor Luiz Tadeu Leite, the gym was long under-used until a refit of about 2 million reais let it reopen on 19 September 2009.",
            "球館在市長Luiz Tadeu Leite任內興建，長年使用率低，經約200萬雷亞爾整修後於2009年9月19日重新啟用。",
        ),
        (
            "Seating cut capacity from 12,000 to 8,500, current safety permits put it around 6,000, and a 2026 tender covers waterproofing the roof.",
            "加裝座椅後容量由12,000人降為8,500人，現行安全許可約6,000人；2026年市府招標整修屋頂防水。",
        ),
        (
            "The reopening night featured a friendly between the new Montes Claros team and Minas.",
            "重啟當晚由新成軍的蒙蒂斯克拉魯斯隊與米納斯踢館友誼賽。",
        ),
        (
            "Montes Claros Vôlei was founded in Goiânia in 1988 by Zacarias Nascente Netto and moved here after the city offered support.",
            "Montes Claros男排1988年由Zacarias Nascente Netto在戈亞尼亞創立，後獲市府支持遷至本市。",
        ),
        (
            "Montes Claros is about 420 km from Belo Horizonte, so plan the journey if you come from the state capital.",
            "蒙蒂斯克拉魯斯距州府貝洛奧里藏特約420公里，遠道觀賽請先安排交通。",
        ),
        (
            "https://onorte.net/montesclaros/reforma-do-poliesportivo-custou-r-2-milh-es-1.513263",
            "https://onorte.net/esporte/jogo-de-volei-marca-reinaugurac-o-do-ginasio-poliesportivo-1.513258",
            "https://portal.montesclaros.mg.gov.br/noticia/esporte-lazer-e-juventude/novo-teto-prefeitura-abre-licitacao-para-a-reforma-da-cobertura-do-ginasio-tancredo-neves",
            _pt("Montes Claros Vôlei"),
            _pt("Montes Claros"),
        ),
    ),
    "vb-std-paulo-sarasate": _e(
        (
            "Work began on 5 May 1963 under mayor Murilo Borges, with federal money secured by deputy Paulo Sarasate, whose name the gym carries. It was inaugurated on 24 September with a futsal match between Sumov and Palmeiras.",
            "1963年5月5日在市長Murilo Borges任內動工，聯邦經費由眾議員Paulo Sarasate爭取，場館以他命名；9月24日以Sumov對Palmeiras的室內足球賽揭幕。",
        ),
        (
            "The 8,822 places include 7,308 in the upper stand, 1,474 chairs and 40 spaces for people with disabilities.",
            "8,822個席位包括上層看台7,308、座椅1,474及無障礙40席。",
        ),
        (
            "The dome gave way in the early hours of 25 March 1980, with no serious injuries, and the gym reopened that December.",
            "1980年3月25日凌晨穹頂塌陷，所幸無人重傷，同年12月重新開放。",
        ),
        (
            "Norde Vôlei, nicknamed Carcará, was founded in 2024 by Olympic champion Marcelo Negrão and is the only Northeast or North club in the 2026-27 top flight.",
            "Norde男排（暱稱Carcará）2024年由奧運冠軍Marcelo Negrão創立，是2026-27頂級聯賽唯一的東北部與北部球隊。",
        ),
        (
            "The gym also houses Fortaleza's municipal sports and leisure department, which runs it.",
            "球館內設有福塔雷薩市體育休閒局，也由該局管理。",
        ),
        (
            _pt("Ginásio Paulo Sarasate"),
            _pt("Norde Vôlei"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-utc-uberlandia": _e(
        (
            "The Uberlândia Tênis Clube gym opened on 21 August as the Palácio dos Esportes, and it carries the name of deputy Homero Santos, who helped get it built.",
            "烏貝蘭迪亞網球俱樂部球館8月21日以「運動宮」之名啟用，後以協助興建的議員Homero Santos命名。",
        ),
        (
            "The downtown hall is managed by the city through its sports foundation Futel and recently had its floating wood floor renovated.",
            "位於市中心，由市府體育基金會Futel管理，近年翻修了浮動式木地板。",
        ),
        (
            "Opening night had futsal, volleyball and basketball, and the 2025 South American men's club final was decided here.",
            "啟用當晚接連舉行室內足球、排球與籃球賽；2025年南美男排俱樂部決賽也在此舉行。",
        ),
        (
            "Praia Clube was born on 10 July 1935 through twelve founders, and both its volleyball teams play here in 2026-27 while the club plans a new 2,099-seat arena.",
            "普拉亞俱樂部1935年7月10日由12位發起人創立；俱樂部籌建2,099席新球館期間，男女排2026-27球季都在此出賽。",
        ),
        (
            "Praia's old arena was damaged by a storm in September 2024 and demolished, so older maps may point you to the wrong place. Praia sells tickets at the UTC box office on match days.",
            "普拉亞原球館2024年9月遭風災損毀後拆除，舊資料可能指向錯誤地點。普拉亞比賽日在UTC票口現場售票。",
        ),
        (
            "https://repositorio.ufu.br/bitstream/123456789/18340/1/BolaLaranjaTriangulo.pdf",
            "https://www.uberlandia.mg.gov.br/2025/03/16/em-espaco-administrado-pela-prefeitura-cruzeiro-vence-o-praia-clube-e-conquista-o-11o-titulo-do-campeonato-sul-americano-volei-masculino/",
            "https://praiaclube.org.br/atual-campeao-dentil-praia-clube-comeca-trajetoria-na-superliga-feminina-2026-2027-diante-do-pinheiros/",
            "https://ge.globo.com/mg/triangulo-mineiro/volei/noticia/2025/04/04/praia-clube-projeta-nova-arena-com-mais-de-2-mil-lugares-e-custo-de-ate-r-30-milhoes-veja-imagens.ghtml",
            _pt("Praia Clube"),
        ),
    ),
    "vb-std-riacho": _e(
        (
            "Closed by the fire brigade and abandoned for about twenty years, the Riacho gym was completely rebuilt and reopened on 24 September 2008.",
            "球館遭消防單位勒令停用、荒廢約20年，全面改建後於2008年9月24日重新啟用。",
        ),
        (
            "The refit added a floating wood floor, four changing rooms, television-grade lighting, a lift for wheelchair users and two electronic scoreboards.",
            "改建鋪設浮動式木地板、4間更衣室、轉播級照明、無障礙電梯與兩面電子記分板。",
        ),
        (
            "It reopened with a futsal friendly between V & M Minas and China, then staged women's world championship qualifiers in 2009 with Brazil, Argentina, Venezuela and Peru.",
            "重啟首戰是V & M Minas五人制足球隊與中國隊的友誼賽；2009年又舉行女排世錦賽資格賽，巴西、阿根廷、委內瑞拉與祕魯參賽。",
        ),
        (
            "Sada Cruzeiro, a five-time men's world club champion, plays its home matches here although the club is based in Belo Horizonte.",
            "薩達克魯塞羅是5屆男排世界俱樂部冠軍，球隊隸屬貝洛奧里藏特，主場設在這裡。",
        ),
        (
            "Contagem is next door to Belo Horizonte, and the gym sits in the Riacho district.",
            "孔塔任緊鄰貝洛奧里藏特，球館位於Riacho區。",
        ),
        (
            _pt("Ginásio Poliesportivo do Riacho"),
            _pt("Sada Cruzeiro Vôlei"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-goiania-arena": _e(
        (
            "The state opened the Goiânia Arena, officially the Valério Luiz de Oliveira gymnasium, to take over from the Rio Vermelho gym of 1978 as Goiás's main indoor venue.",
            "州政府興建的戈亞尼亞Arena（正式名稱Valério Luiz de Oliveira體育館），取代1978年的Rio Vermelho體育館成為州內主要室內場館。",
        ),
        (
            "A reinforced-concrete structure under a metal space-frame roof covers 22,273 square metres, with 33 entrances and parking for 740 vehicles.",
            "鋼筋混凝土結構搭配立體網架金屬屋頂，建築面積22,273平方公尺，設33個出入口與740個停車位。",
        ),
        (
            "Besides sport it hosts concerts, trade fairs, conventions and graduation ceremonies.",
            "除體育賽事外，也舉行演唱會、展覽、研討會與畢業典禮。",
        ),
        (
            "Saneago Goiás finished eighth in the men's top flight last season and plays its home matches here.",
            "Saneago Goiás上季名列男排超級聯賽第8，以此為主場。",
        ),
        (
            "It belongs to the Serra Dourada complex beside the football stadium, near the BR-153 highway.",
            "屬於Serra Dourada運動園區，緊鄰足球場與BR-153公路。",
        ),
        (
            _pt("Goiânia Arena"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-paulo-skaf": _e(
        (
            "A Bauru arena first announced in 2014 stalled without federal funding and moved to the Sesi Horto school. It opened seven years after that announcement, on 3 December, named for Paulo Skaf, then president of Sesi-SP, and Sesi's teams started hosting there in 2022.",
            "包魯新館2014年首度宣佈，因聯邦經費未到位改建於Sesi Horto學校；七年後的12月3日啟用並以時任Sesi-SP會長Paulo Skaf命名，Sesi球隊2022年起遷入主場。",
        ),
        (
            "The gym covers about 9,000 square metres, holds up to 5,000 and cost about 33 million reais.",
            "球館面積約9,000平方公尺，最多可容5,000人，造價約3,300萬雷亞爾。",
        ),
        (
            "It was built to host volleyball, basketball, futsal and handball at official level.",
            "設計可舉辦排球、籃球、室內足球與手球的正式賽事。",
        ),
        (
            "Vôlei Bauru turned professional in 2009 and plays in the top flight under the Sesi name.",
            "Bauru排球協會2009年轉職業，以Sesi之名角逐超級聯賽。",
        ),
        (
            "The campus is in Bauru's Vila Triagem area, and the arena has public parking for 260 vehicles.",
            "位於包魯Vila Triagem區的Sesi校園，場館設有260個公共停車位。",
        ),
        (
            _pt("Ginásio Paulo Skaf"),
            "https://www.sesisp.org.br/noticia/novo-ginasio-do-sesi-sp-em-bauru-e-inaugurado-ampla-instalacao-podera-receber-jogos-oficiais-de-4-modalidades-esportivas",
            "https://ge.globo.com/sp/tem-esporte/volei/noticia/com-capacidade-para-ate-cinco-mil-pessoas-novo-ginasio-do-sesi-bauru-e-inaugurado.ghtml",
            _pt("Associação Vôlei Bauru"),
        ),
    ),
    "vb-std-farma-conde": _e(
        (
            "The city announced a multi-use gym in late 2010 and started work in 2011, but the project was abandoned in 2013 and resumed only in May 2019. It finally opened on 19 March, more than eleven years after the announcement.",
            "市府2010年底宣佈興建、2011年動工，2013年一度停工棄置，2019年5月才復工；距宣佈超過11年後，終於在3月19日啟用。",
        ),
        (
            "The Dr. Carlos Alberto Cury Faustino municipal arena holds about 5,000 and is run by the Farma Conde group under a 20-year concession.",
            "全名Dr. Carlos Alberto Cury Faustino市立運動館，約可容5,000人，由Farma Conde集團特許經營20年。",
        ),
        (
            "The opening day featured a state futsal match between São José and Corinthians.",
            "開幕日最受矚目的是São José對Corinthians的聖保羅州室內足球賽。",
        ),
        (
            "Vôlei São José began in Itapetininga in 2017 before moving its project to this city.",
            "聖若澤男排2017年起步於Itapetininga，後來把球隊計畫遷到本市。",
        ),
        (
            "It is in the Jardim das Indústrias district and also stages basketball, futsal and concerts.",
            "球館位於Jardim das Indústrias區，也舉辦籃球、室內足球與演唱會。",
        ),
        (
            _pt("Farma Conde Arena"),
            _pt("Vôlei São José"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-arena-suzano": _e(
        (
            "Work on the hall started in the 1990s and stalled until the city signed a 3.5 million reais state loan in November 2017; it finally opened on 5 July the following year.",
            "工程1990年代開工後長期停擺，市府2017年11月向州政府機構貸款350萬雷亞爾後復工，終於在次年7月5日啟用。",
        ),
        (
            "The 10,000-square-metre arena in Max Feffer park has a floating wooden floor, LED lighting and a prestressed steel roof.",
            "位於Max Feffer公園、面積1萬平方公尺，設浮動木地板、LED照明與預力鋼結構屋頂。",
        ),
        (
            "In its first season it staged the men's Superliga final between Taubaté and Sesi-SP.",
            "啟用後首個球季就舉辦男排超級聯賽決賽，由Taubaté對Sesi-SP。",
        ),
        (
            "Suzano Vôlei was founded in 1994 in Mogi das Cruzes as the ADEP association and won the 2000 Paulista first division.",
            "蘇扎諾排球隊1994年在Mogi das Cruzes以ADEP之名成立，2000年贏得聖保羅州甲級聯賽。",
        ),
        (
            "The arena is at Avenida Senador Roberto Simonsen 90, and Suzano has a station on Line 11-Coral from São Paulo.",
            "地址為Senador Roberto Simonsen大道90號；蘇扎諾有聖保羅通勤鐵路11號線車站。",
        ),
        (
            "https://suzano.sp.gov.br/gabinete-do-prefeito/parque-max-feffer/arena-suzano/",
            _pt("Suzano"),
            _pt("Suzano Vôlei"),
        ),
    ),
    "vb-std-ponte-grande": _e(
        (
            "Guarulhos built the Arnaldo José Celeste municipal sports complex in the Ponte Grande district in the 1970s to a plan by architect Lucio Grinover.",
            "瓜魯柳斯1970年代依建築師Lucio Grinover的規劃，在Ponte Grande區興建Arnaldo José Celeste市立運動園區。",
        ),
        (
            "The complex combines the indoor gym, two outdoor courts, a football pitch and an athletics track.",
            "園區包含室內體育館、2座戶外球場、足球場與田徑場。",
        ),
        (
            "World-record triple jumper João do Pulo trained on its track, and Brazil's men's volleyball team practised in the gym in 2017.",
            "三級跳遠世界紀錄保持人João do Pulo曾在此田徑場練習，巴西男排國家隊2017年也在館內集訓。",
        ),
        (
            "Vôlei Guarulhos was founded in 2018 and won the Superliga C in 2019 on its climb to the elite.",
            "瓜魯柳斯男排2018年成立，2019年拿下Superliga C冠軍後一路晉級。",
        ),
        (
            "A January 2026 storm flooded the court and postponed a match, so watch weather notices; the gym is on Avenida Domingos Fanganielo.",
            "2026年1月暴雨讓球場淹水、比賽延期，雨季請留意公告；球館位於Domingos Fanganielo大道。",
        ),
        (
            "https://aapah.org.br/estadio-da-ponte-grande/",
            "https://artesgru.com/placa-de-inauguracao-do-estadio-arnaldo-jose-celeste/",
            "https://www.clickguarulhos.com.br/2017/09/15/aqui-ja-existiu-uma-escola-de-craques/",
            "https://guarulhosweb.com.br/um-mes-apos-entrega-de-reformas-arena-ponte-grande-alaga-e-volei-guarulhos-adia-jogo-pela-superliga/",
            "https://www.guarulhos.sp.gov.br/equipamentos-esportivos",
            _pt("Vôlei Guarulhos"),
        ),
    ),
    "vb-std-taquaral": _e(
        (
            "Work on Campinas' gym in the Taquaral district began in 1956, and it is officially named for engineer Alberto Jordano Pereira Ribeiro.",
            "坎皮納斯Taquaral區的球館1956年動工，正式名稱是Alberto Jordano Pereira Ribeiro工程師體育館。",
        ),
        (
            "It received new chairs in 2023 and a new court floor in 2024, finished in time for the new season.",
            "2023年更換座椅、2024年整修地板，趕在新球季前完工。",
        ),
        (
            "It staged the men's Copa Brasil volleyball finals in 2015, 2016 and 2017, and even the 1974 Miss São Paulo pageant.",
            "2015至2017年連續舉辦男排巴西盃決賽，1974年的聖保羅小姐選美也在此舉行。",
        ),
        (
            "Vôlei Renata grew from the former Banespa club's volleyball programme and has been based in Campinas since 2010.",
            "Vôlei Renata源自Banespa俱樂部的排球體系，2010年起落腳坎皮納斯。",
        ),
        (
            "Taquaral is a district of Campinas, and the gym also houses gymnastics and judo rooms.",
            "球館位於坎皮納斯Taquaral區，館內也有體操與柔道教室。",
        ),
        (
            _pt("Ginásio de Esportes Engenheiro Alberto Jordano Pereira Ribeiro"),
            "https://sampi.net.br/campinas/noticias/2847271/campinas/2024/07/ginasio-do-taquaral-finaliza-reforma-para-a-temporada",
            _pt("Brasil Vôlei Clube"),
            _SUPERLIGA_M,
        ),
    ),
    "vb-std-arena-brusque": _e(
        (
            "Brusque's Antônio Neco Heil multi-use arena is the town's main indoor venue and the declared home of Abel's women.",
            "布魯斯基的Antônio Neco Heil多功能體育館是當地最主要的室內場館，也是Abel女排登記的主場。",
        ),
        (
            "The hall holds about 4,250 spectators, and city-funded roof works began in September 2026.",
            "約可容4,250人，市府出資的屋頂工程於2026年9月展開。",
        ),
        (
            "Abel beat Pinheiros in a tie-break here before about 3,500 fans on 29 March 2026 for the Superliga B title. While the roof is repaired, some home games have moved to the town's Sesi gym until around February or March 2027.",
            "2026年3月29日，Abel在此五局擊敗Pinheiros，約3,500人見證球隊奪下B級冠軍。屋頂施工期間，部分主場移師當地Sesi體育館，預計到2027年2、3月。",
        ),
        (
            "The Abel project started in 2012 and has introduced about 5,000 children to volleyball for free, and its women bounced straight back to the elite as 2025-26 Superliga B champions.",
            "Abel排球計畫2012年啟動，免費培育約5,000名孩童；女排降級後隨即拿下2025-26球季B級冠軍重返頂級。",
        ),
        (
            "Check the venue for each date this season, as tickets may be for either hall.",
            "本季購票前請逐場確認場地，門票可能屬於兩座不同球館。",
        ),
        (
            "https://www.ogol.com.br/estadio.php?id=26595",
            "https://cbv.com.br/noticias/volei-de-quadra/2026-03-30/abel-moda-volei-conta-com-apoio-da-torcida-e-e-campeao-da-superliga-b-feminina",
            "https://ge.globo.com/sc/volei/noticia/2026/03/29/no-tie-break-brusque-vence-pinheiros-e-e-campeao-da-superliga-b.ghtml",
            "https://omunicipio.com.br/infraestrutura/abel-disputara-jogos-da-superliga-de-volei-no-ginasio-do-sesi-por-falta-de-condicoes-da-arena-brusque/",
            "https://brusquediscover.com.br/noticia/com-recursos-proprios-prefeitura-de-brusque-autoriza-ordem-de-servico-para-reforma-do-telhado-da-arena",
            _pt("Associação Brusquense de Esporte e Lazer"),
        ),
    ),
    "vb-std-jose-correa": _e(
        (
            "Architects Mario Biselli and Paola Biselli Sauaia designed the gym in 1999, and construction was completed in 2003 on reclaimed land near the Tietê river.",
            "1999年由建築師Mario Biselli與Paola Biselli Sauaia設計，2003年在Tietê河畔填土地上完工。",
        ),
        (
            "The Biselli and Katchborian building seats 5,000, houses Barueri's sports department and has parking for about 480 cars.",
            "由Biselli & Katchborian事務所設計，5,000席，內設巴魯埃里市體育局，停車位約480個。",
        ),
        (
            "It has hosted world-level basketball, handball, volleyball and mixed martial arts events.",
            "辦過籃球、手球、排球與綜合格鬥的世界級賽事。",
        ),
        (
            "Brazil women's coach José Roberto Guimarães, who lives in Barueri, launched the city's current volleyball project.",
            "住在巴魯埃里的女排國家隊總教練José Roberto Guimarães推動了現在這支女排計畫。",
        ),
        (
            "It is at Avenida Guilherme Perereca Guglielmo 1000, close to Barueri train station.",
            "地址為Guilherme Perereca Guglielmo大道1000號，鄰近Barueri火車站。",
        ),
        (
            _pt("Ginásio Poliesportivo José Corrêa"),
            _pt("Barueri Volleyball Club"),
            _SUPERLIGA_W,
        ),
    ),
    "vb-std-mackenzie": _e(
        (
            "Mackenzie Esporte Clube was founded on 1 September 1943 in Savassi and moved to Santo Antônio in 1961, later adding its indoor gym.",
            "Mackenzie體育會1943年9月1日在Savassi區成立，1961年遷到Santo Antônio區，之後興建室內球館。",
        ),
        (
            "The gym on Rua Congonhas 420 is part of a club that also has heated pools and outdoor courts.",
            "球館位於Congonhas街420號，所屬俱樂部另有溫水泳池與戶外球場。",
        ),
        (
            "The club helped develop two-time Olympic champion Sheilla and Olympic medallists such as Gabi.",
            "俱樂部培育出兩屆奧運冠軍Sheilla與奧運獎牌得主Gabi等名將。",
        ),
        (
            "Batavo Mackenzie won the 2024 Superliga B and climbed back to the elite, where it later returned to the play-offs after fourteen years.",
            "Batavo Mackenzie拿下2024年Superliga B冠軍重返頂級，之後時隔14年重回季後賽。",
        ),
        (
            "The gym is in the Santo Antônio district, south of central Belo Horizonte.",
            "球館位於貝洛奧里藏特市中心南側的Santo Antônio區。",
        ),
        (
            _pt("Mackenzie Esporte Clube"),
            "https://mackenziebh.com.br/superliga-a-26-27/",
            "https://www.lance.com.br/volei/celeiro-de-craques-do-volei-brasileiro-mackenzie-volta-aos-playoffs-da-superliga-apos-14-anos.html",
            _pt("Batavo Mackenzie"),
        ),
    ),
    "vb-std-sesi-taguatinga": _e(
        (
            "The hall is part of Sesi's Taguatinga complex, the industry social service's largest unit in the Federal District, opened in 1968 on 163,800 square metres.",
            "球館屬於工業社會服務機構Sesi在聯邦區最大的Taguatinga園區，園區1968年啟用、佔地163,800平方公尺。",
        ),
        (
            "The campus also has covered courts, Olympic and diving pools and an athletics track.",
            "園區另設室內球場、奧運泳池與跳水池、田徑跑道。",
        ),
        (
            "When crowds returned in October 2021, the club sold limited tickets for Superliga matches here under pandemic capacity rules.",
            "2021年10月疫情限制下重開觀眾席，球隊在此限量售票打超級聯賽。",
        ),
        (
            "Brasília Vôlei was founded on 24 August 2006 by Olympic medallists Leila Barros and Ricarda Lima, who began with volleyball nurseries.",
            "巴西利亞排球會2006年8月24日由奧運獎牌得主Leila Barros與Ricarda Lima創立，從基層排球班做起。",
        ),
        (
            "The address is QNF 24 in Taguatinga, a district served by the metro.",
            "地址在Taguatinga的QNF 24，當地有地鐵。",
        ),
        (
            "https://www.sistemafibra.org.br/sesi/index.php?Itemid=117&id=91&option=com_content&view=article",
            "https://distritodoesporte.com/jogos-do-brasilia-volei-na-superliga-contarao-com-a-presenca-do-publico/",
            _pt("Brasília Vôlei Esporte Clube"),
            _pt("Taguatinga (Distrito Federal)"),
            "https://volleybox.net/pt/ginasio-sesi-taguatinga-a53",
        ),
    ),
    "vb-std-hebraica": _e(
        (
            "Fluminense has partnered with the Hebraica Rio club since 2019 and renewed the deal in September 2025.",
            "弗魯米嫩塞自2019年與里約Hebraica俱樂部合作，2025年9月續約。",
        ),
        (
            "The Laranjeiras hall had its floor renovated at the club's request, and Hebraica has long hosted Bernardinho's volleyball school.",
            "球館應弗魯米嫩塞要求翻修地板，Hebraica也長期承辦Bernardinho排球學校。",
        ),
        (
            "Fluminense returned for a state derby with Flamengo in October 2025, after reaching the 2024-25 Superliga quarter-finals, then the club's best run.",
            "2025年10月弗魯米嫩塞重返此館，迎戰弗拉門戈的州錦標賽德比；2024-25球季他們打進超級聯賽八強，是當時隊史最佳。",
        ),
        (
            "Fluminense was founded on 21 July 1902 in Laranjeiras and remains one of Rio's great multi-sport clubs.",
            "弗魯米嫩塞1902年7月21日於Laranjeiras創立，是里約知名的綜合體育會。",
        ),
        (
            "The address is Rua das Laranjeiras 346, near the club's headquarters.",
            "地址為Laranjeiras街346號，鄰近弗魯米嫩塞會所。",
        ),
        (
            "https://fluminense.com.br/noticia/superliga-26-27-informacoes-de-ingressos-para-fluminense-x-brasilia-volei",
            "https://www.hebraicario.com.br/contato/",
            "https://www.uol.com.br/esporte/ultimas-noticias/2025/10/08/fluminense-volta-ao-hebraica-em-duelo-com-o-flamengo-pelo-carioca-de-volei.htm",
            _pt("Fluminense Football Club"),
            _SUPERLIGA_W,
        ),
    ),
    "vb-std-liberatti": _e(
        (
            "Osasco's main municipal gym honours José Liberatti, a teacher and school director for 17 years who was mayor from 1970 to 1973.",
            "奧薩斯庫主要的市立體育館紀念José Liberatti，他任教師與校長17年，1970至1973年擔任市長。",
        ),
        (
            "The city-owned hall stands at Rua Jubair Celestino 150 in Presidente Altino.",
            "市有球館位於Presidente Altino區Jubair Celestino街150號。",
        ),
        (
            "Its paint has changed with the team's sponsors, from navy blue and even orange to the sky blue described in 2017.",
            "外牆配色常隨球隊贊助商更換，曾漆成深藍甚至橘色，2017年時則是天藍色。",
        ),
        (
            "Osasco Voleibol Clube was created in 2009 when Finasa closed its adult team, which had represented the city in the Superliga since 1996.",
            "奧薩斯庫排球會2009年成立，接續自1996年起代表該市角逐超級聯賽、後解散的Finasa成年隊。",
        ),
        (
            "Arrive early on big match days and check the club's ticket notices before travelling from São Paulo.",
            "重要場次建議提早到場，從聖保羅出發前請先查看球隊票務公告。",
        ),
        (
            "https://culturaosasco.com.br/ginasio-de-esportes-prof-jose-liberatti/",
            _pt("Ginásio Professor José Liberatti"),
            _pt("Osasco Voleibol Clube"),
            _SUPERLIGA_W,
        ),
    ),
    "vb-std-villaboim": _e(
        (
            "Esporte Clube Pinheiros was founded in 1899 as Sport Club Germania and took its present name during the Second World War.",
            "皮涅羅斯體育會1899年以Sport Club Germania之名成立，二戰期間改用現名。",
        ),
        (
            "The Henrique Villaboim gym, remodelled several times over the years, holds about 850 and hosts the club's indoor sports.",
            "Henrique Villaboim球館歷經多次翻修，約850席，是俱樂部的室內運動場地。",
        ),
        (
            "Pinheiros women won the 1970 South American club championship and state titles in 1999 and 2009.",
            "皮涅羅斯女排曾奪下1970年南美俱樂部冠軍，以及1999、2009年聖保羅州冠軍。",
        ),
        (
            "The women had played every Superliga until a first relegation, and came straight back as 2025-26 Superliga B runners-up.",
            "女排原本從未缺席超級聯賽，首度降級後隨即以2025-26球季B級亞軍重返頂級。",
        ),
        (
            "The gym is inside the Pinheiros club grounds in São Paulo, so check ticket rules for non-members.",
            "球館位於聖保羅皮涅羅斯俱樂部園區內，非會員請先確認購票與入園規定。",
        ),
        (
            _pt("Ginásio Poliesportivo Henrique Villaboim"),
            _pt("Esporte Clube Pinheiros"),
            _SUPERLIGA_W,
            "https://www.itatiaia.com.br/esportes/volei/superliga-feminina-de-volei/superliga-feminina-de-volei-26-27-pinheiros-retorna-a-elite-do-volei-no-brasil/",
            "https://cbv.com.br/noticias/volei-de-quadra/2026-03-29/pinheiros-e-vice-campeao-da-superliga-b-2025-26",
        ),
    ),
    "vb-std-tijuca": _e(
        (
            "The Álvaro Vieira Lima gym opened on 23 September and became one of Rio's most traditional indoor arenas.",
            "Álvaro Vieira Lima球館9月23日啟用，是里約最有傳統的室內場館之一。",
        ),
        (
            "Inside the Tijuca Tênis Clube, it is shared by basketball, futsal, volleyball and handball and seats 2,000 for volleyball.",
            "位於Tijuca網球俱樂部內，由籃球、五人制足球、排球與手球共用，排球賽約2,000席。",
        ),
        (
            "Brazil's national basketball team and the American Harlem Globetrotters have played here.",
            "巴西男籃國家隊與美國哈林籃球隊都曾在此出賽。",
        ),
        (
            "Sesc RJ Flamengo's club won many Superliga titles under the Rexona and Unilever names before joining forces with Flamengo in 2020-21.",
            "里約Sesc弗拉門戈前身以Rexona、Unilever之名多次奪得超級聯賽冠軍，2020-21球季起與弗拉門戈聯手。",
        ),
        (
            "The club is in the Tijuca district, with its main entrance on Rua Conde de Bonfim 451.",
            "俱樂部位於Tijuca區，正門在Conde de Bonfim街451號。",
        ),
        (
            _pt("Ginásio do Tijuca Tênis Clube"),
            _pt("Rio de Janeiro Vôlei Clube"),
            "https://www.tijucatenis.com.br/",
        ),
    ),
    "vb-std-moringao": _e(
        (
            "Londrina built the Professor Darcy Cortez gym under mayor Dalton Fonseca Paranaguá, opened it on 1 October and renovated it in 1994-95.",
            "隆德里納在市長Dalton Fonseca Paranaguá任內興建Darcy Cortez教授體育館，10月1日啟用，1994-95年大修。",
        ),
        (
            "The nickname Moringão comes from the mayor's favourite phrase about a cool water jug, and the hall holds about 7,500.",
            "暱稱Moringão源自市長愛說的「清涼水壺」口頭禪，可容約7,500人。",
        ),
        (
            "On 26 October 2026 about 1,500 fans watched the city's first home match in the women's top flight, against Sesi Bauru.",
            "2026年10月26日約1,500名球迷見證本市首場女排頂級聯賽主場賽事，對手是Sesi Bauru。",
        ),
        (
            "Sancor Londrina began in 2000 as the Maringá volleyball association and moved from Maringá to Londrina for 2026-27.",
            "Sancor Londrina前身是2000年成立的馬林加排球協會，2026-27球季遷來隆德里納。",
        ),
        (
            "The arena also stages futsal, basketball, handball, concerts and graduations, so check the schedule.",
            "球館也舉辦室內足球、籃球、手球、演唱會與畢業典禮，請先查看行程。",
        ),
        (
            _pt("Ginásio de Esportes Professor Darcy Cortez"),
            _pt("Associação Maringaense de Voleibol"),
            "https://jornaluniao.com.br/noticias/outros-esportes/londrina-estreia-no-moringao-pela-superliga-feminina-com-derrota-diante-do-sesi-bauru/",
        ),
    ),
}
