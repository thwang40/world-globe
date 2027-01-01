"""Seed constants for the 2026–27 club volleyball season (home arenas)."""
# ruff: noqa: E501

SEASON = "2026–27"

SOURCES = [
    "https://tpvl.tw/",
    "https://www.svleague.jp/news/detail/100091/",
    "https://www.legavolley.it/service/impianti.php",
    "https://www.legavolleyfemminile.it/",
    "https://efeler.volleystation.com/tr/results/",
    "https://sultanlar.volleystation.com/tr/results/",
    "https://pl.wikipedia.org/wiki/Tauron_Liga_(mężczyzn)",
    "https://websites.volleystation.com/website/23/en/phase-6036-tlk-2627-fz/teams/",
    "https://cbv.com.br/volei-de-quadra/superliga-a-masculina/",
    "https://kovo.co.kr/games/v-leagues/schedules",
]

_WIKI_HOSTS = {code: f"{code}.wikipedia.org" for code in ("zh", "ja", "it", "tr", "pl", "pt", "ko", "en")}


def _st(name, name_zh, city, city_zh, country, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, source_url=None):
    rec = {
        "name": name,
        "nameZh": name_zh,
        "city": city,
        "cityZh": city_zh,
        "country": country,
        "lat": lat,
        "lng": lng,
        "opened": opened,
        "capacity": capacity,
        "surface": "indoor",
        "roof": "indoor",
        "introEn": intro_en,
        "introZh": intro_zh,
    }
    if opened is None:
        rec["openedUnknown"] = True
    if capacity is None:
        rec["capacityUnknown"] = True
    if wiki:
        lang, title = wiki
        rec["wiki"] = title
        rec["wikiHost"] = _WIKI_HOSTS[lang]
    if source_url:
        rec["sourceUrl"] = source_url
    return rec


def _t(league, slug, name, name_zh, stadium, conference="", secondary=()):
    team = {
        "id": f"vb-{slug}",
        "league": league,
        "name": name,
        "nameZh": name_zh,
        "stadiumId": f"vb-std-{stadium}",
    }
    if conference:
        team["conference"] = conference
    if secondary:
        team["secondaryIds"] = [f"vb-std-{s}" for s in secondary]
    return team


_TPVL = [
    _t("TPVL", "tpvl-taipei-east", "Taipei East Power", "臺北伊斯特", "ntu"),
    _t("TPVL", "tpvl-taoyuan-leopards", "Taoyuan Leopards", "桃園獵光雲豹", "cycu"),
    _t("TPVL", "tpvl-hsinchu-collie", "Hsinchu Collie Engineers", "新竹可利工程師", "hsinchu"),
    _t("TPVL", "tpvl-taichung-winstreak", "Taichung Winstreak", "臺中連莊", "ntus"),
    _t("TPVL", "tpvl-tsg-skyhawks", "TSG SkyHawks", "台鋼天鷹", "fengshan", secondary=("ncku",)),
]


def _sv(group, slug, name, name_zh, stadium):
    return _t("SV.League", f"sv-{slug}", name, name_zh, stadium, conference=group)


_SV = [
    _sv("SV.Men", "voreas", "Voreas Hokkaido", "Voreas北海道", "asahikawa"),
    _sv("SV.Men", "hokkaido-yellow-stars", "Hokkaido Yellow Stars", "北海道Yellow Stars", "sapporo46"),
    _sv("SV.Men", "tokyo-great-bears", "Tokyo Great Bears", "東京Great Bears", "yoyogi-2"),
    _sv("SV.Men", "matsumoto-tridents", "Shinshu Matsumoto Tridents", "信州松本Tridents", "matsumoto"),
    _sv("SV.Men", "toray-shizuoka", "Toray Arrows Shizuoka", "東麗Arrows靜岡", "koryo"),
    _sv("SV.Men", "jtekt-stings", "JTEKT Stings Aichi", "JTEKT Stings愛知", "okazaki"),
    _sv("SV.Men", "wolfdogs-nagoya", "Wolfdogs Nagoya", "Wolfdogs名古屋", "entrio"),
    _sv("SV.Men", "osaka-bluteon", "Osaka Bluteon", "大阪Bluteon", "panasonic"),
    _sv("SV.Men", "suntory-sunbirds", "Suntory Sunbirds Osaka", "三得利Sunbirds大阪", "asue-osaka"),
    _sv("SV.Men", "sakai-blazers", "Nippon Steel Sakai Blazers", "日本製鐵堺Blazers", "ohama"),
    _sv("SV.Men", "hiroshima-thunders", "Hiroshima Thunders", "廣島Thunders", "hiroshima"),
    _sv("SV.Men", "fragolad-kagoshima", "Fragolad Kagoshima", "Fragolad鹿兒島", "ichikikushikino"),
    _sv("SV.Women", "aranmare", "Aranmare Akita Shonai", "Aranmare秋田庄內", "cna-akita"),
    _sv("SV.Women", "denso-airybees", "Denso Airybees", "電裝Airybees", "bonz-arena"),
    _sv("SV.Women", "astemo-rivale", "Astemo Rivale Ibaraki", "Astemo Rivale茨城", "hitachinaka"),
    _sv("SV.Women", "gunma-green-wings", "Gunma Green Wings", "群馬Green Wings", "yamato-maebashi"),
    _sv("SV.Women", "ageo-medics", "Saitama Ageo Medics", "埼玉上尾Medics", "lipro-budokan"),
    _sv("SV.Women", "nec-red-rockets", "NEC Red Rockets Kawasaki", "NEC紅火箭川崎", "todoroki"),
    _sv("SV.Women", "kurobe-aquafairies", "Kurobe AquaFairies Toyama", "KUROBE AquaFairies富山", "kurobe"),
    _sv("SV.Women", "pfu-bluecats", "PFU BlueCats Ishikawa Kahoku", "PFU BlueCats石川Kahoku", "bluecats"),
    _sv("SV.Women", "aleeza-aichi", "Aleeza Aichi", "Aleeza愛知", "kariya"),
    _sv("SV.Women", "toray-shiga", "Toray Arrows Shiga", "東麗Arrows滋賀", "shiga-daihatsu"),
    _sv("SV.Women", "osaka-marvelous", "Osaka Marvelous", "大阪Marvelous", "asue-osaka"),
    _sv("SV.Women", "victorina-himeji", "Victorina Himeji", "Victorina姬路", "himeji"),
    _sv("SV.Women", "okayama-seagulls", "Okayama Seagulls", "岡山Seagulls", "okayama"),
    _sv("SV.Women", "saga-springs", "SAGA Hisamitsu Springs", "SAGA久光Springs", "saga"),
]

_SUPERLEGA = [
    _t("SuperLega", f"superlega-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("cuneo", "Acqua S.Anna Cuneo", "庫內奧", "cuneo"),
        ("milano", "Allianz Milano", "米蘭Allianz", "allianz-cloud"),
        ("cisterna", "Cisterna Volley", "奇斯泰爾納", "cisterna"),
        ("lube", "Cucine Lube Civitanova", "盧貝奇維塔諾瓦", "eurosuole"),
        ("piacenza", "Gas Sales Bluenergy Piacenza", "皮亞琴察", "palabanca"),
        ("trentino", "Itas Trentino", "特倫蒂諾", "bts-trento"),
        ("padova", "Pallavolo Padova", "帕多瓦", "kioene"),
        ("verona", "Rana Verona", "維洛納", "pala-magis"),
        ("perugia", "Sir Susa Scai Perugia", "佩魯賈", "pala-barton"),
        ("prata", "Tinet Prata di Pordenone", "普拉塔波代諾內", "crisafulli"),
        ("modena", "Valsa Group Modena", "摩德納", "palapanini"),
        ("monza", "Vero Volley Monza", "蒙扎", "opiquad-monza"),
    )
]

_A1 = [
    _t("SerieA1", f"a1-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("brescia", "Millenium Brescia", "布雷西亞", "palageorge"),
        ("macerata", "CBF Balducci HR Macerata", "馬切拉塔", "fontescodella"),
        ("talmassons", "CDA Volley Talmassons FVG", "塔爾馬松斯", "latisana"),
        ("bergamo", "ChorusLife Volley Bergamo", "貝加莫", "facchetti"),
        ("cuneo", "Granda Volley Cuneo", "庫內奧Granda", "cuneo"),
        ("novara", "Igor Gorgonzola Novara", "諾瓦拉", "pala-igor"),
        ("firenze", "Il Bisonte Firenze", "佛羅倫斯", "pala-wanny"),
        ("busto", "UYBA Volley Busto Arsizio", "布斯托阿爾西齊奧", "biella-forum"),
        ("vallefoglia", "Megabox Vallefoglia", "瓦萊福利亞", "megabox"),
        ("milano", "Numia Vero Volley Milano", "米蘭Vero Volley", "allianz-cloud"),
        ("san-giovanni", "Omag-MT San Giovanni in Marignano", "聖喬瓦尼", "cervia"),
        ("conegliano", "Imoco Volley Conegliano", "科內利亞諾Imoco", "palaverde"),
        ("chieri", "Reale Mutua Fenera Chieri", "基耶里", "palafenera"),
        ("scandicci", "Savino Del Bene Scandicci", "斯坎迪奇", "pala-wanny"),
    )
]

_EFELER = [
    _t("Efeler", f"efeler-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("akedas", "AKEDAŞ Onikişubat", "卡赫拉曼馬拉什AKEDAŞ", "merkez-1"),
        ("altekma", "Altekma", "伊茲密爾Altekma", "tvf-ataturk-izmir"),
        ("fenerbahce", "Fenerbahçe Medicana", "費內巴切男排", "burhan-felek"),
        ("galatasaray", "Galatasaray Madeş Mobilya", "加拉塔薩雷男排", "burhan-felek"),
        ("gaziantep", "Gaziantep Gençlik Spor", "加濟安泰普青年", "sahinbey"),
        ("gebze", "Gebze Belediyespor", "蓋布澤市政", "gebze"),
        ("halkbank", "Halkbank", "安卡拉人民銀行", "tvf-ziraat"),
        ("alanya", "ON Hotels Alanya Belediyespor", "阿蘭亞市政", "alanya-100-yil"),
        ("spor-toto", "Spor Toto", "安卡拉Spor Toto", "tvf-ziraat"),
        ("sultanbeyli", "Sultanbeyli Belediye Spor", "蘇丹貝利市政", "sultanbeyli"),
        ("sungurlu", "Sungurlu Belediyespor", "松古爾盧市政", "mahmut-atalay"),
        ("ziraat", "Ziraat Bankkart", "齊拉特銀行", "tvf-ziraat"),
        ("ibb", "İBB Spor Kulübü", "伊斯坦堡市政", "cebeci"),
        ("istanbul-genclik", "İstanbul Gençlik", "伊斯坦堡青年", "mustafa-ozel"),
    )
]

_SULTANLAR = [
    _t("Sultanlar", f"sultanlar-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("vakifbank", "VakıfBank", "瓦基弗銀行", "vakifbank-spor-sarayi"),
        ("nilufer", "Nilüfer Belediyespor Eker", "布爾薩Nilüfer市政", "cengiz-gollu"),
        ("fenerbahce", "Fenerbahçe Medicana", "費內巴切女排", "burhan-felek"),
        ("galatasaray", "Galatasaray Daikin", "加拉塔薩雷女排", "burhan-felek"),
        ("thy", "Türk Hava Yolları", "土耳其航空", "burhan-felek"),
        ("besiktas", "Beşiktaş", "貝西克塔斯", "burhan-felek"),
        ("kuzeyboru", "Kuzeyboru", "阿克薩賴Kuzeyboru", "aksaray"),
        ("ilbank", "İlbank", "安卡拉İlbank", "tvf-ziraat"),
        ("zeren", "Zeren Spor", "安卡拉Zeren", "tvf-ziraat"),
        ("aras-kargo", "Aras Kargo", "伊茲密爾Aras Kargo", "tvf-ataturk-izmir"),
        ("goztepe", "Göztepe", "伊茲密爾Göztepe", "tvf-ataturk-izmir"),
        ("afyon", "Afyon Belediye Yüntaş", "阿菲永市政", "veysel-eroglu"),
        ("manisa", "Manisa Büyükşehir Belediyespor", "馬尼薩市政", "muradiye"),
        ("eczacibasi", "Eczacıbaşı Peron İstanbul", "埃扎奇巴希", "eczacibasi-hdi"),
    )
]

_PLUSLIGA = [
    _t("PlusLiga", f"plusliga-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("warta", "Warta Zawiercie", "扎維爾切Warta", "osir-zawiercie"),
        ("lublin", "LUK Lublin", "盧布林LUK", "globus"),
        ("projekt", "Projekt Warszawa", "華沙Projekt", "torwar"),
        ("resovia", "Resovia Rzeszów", "熱舒夫Resovia", "podpromie"),
        ("skra", "Skra Bełchatów", "貝烏哈圖夫Skra", "energia-belchatow"),
        ("olsztyn", "AZS Olsztyn", "奧爾什丁AZS", "urania"),
        ("zaksa", "ZAKSA Kędzierzyn-Koźle", "ZAKSA", "azoty"),
        ("trefl", "Trefl Gdańsk", "格但斯克Trefl", "ergo-arena"),
        ("slepsk", "Ślepsk Malow Suwałki", "蘇瓦烏基Ślepsk", "suwalki-arena"),
        ("barkom", "Barkom Każany Lwów", "利沃夫Barkom", "jastrzebie"),
        ("gorzow", "Stilon Gorzów", "戈茹夫Stilon", "arena-gorzow"),
        ("chelm", "ChKS Chełm", "海烏姆ChKS", "chelm-mosir"),
        ("norwid", "Norwid Częstochowa", "琴斯托霍瓦Norwid", "hala-czestochowa"),
        ("katowice", "GKS Katowice", "卡托維茲GKS", "arena-katowice-hala"),
    )
]

_TAURON_WOMEN = [
    _t("TauronKobiet", f"tauron-{slug}", name, name_zh, stadium)
    for slug, name, name_zh, stadium in (
        ("bks", "BKS Bielsko-Biała", "別爾斯科-比亞瓦BKS", "bielsko-hala"),
        ("mielec", "Stal Mielec", "梅萊茨Stal", "mielec-mosir"),
        ("developres", "DevelopRes Rzeszów", "熱舒夫DevelopRes", "podpromie"),
        ("lks", "ŁKS Commercecon Łódź", "羅茲ŁKS", "sport-arena-lodz"),
        ("budowlani", "Budowlani Łódź", "羅茲Budowlani", "sport-arena-lodz"),
        ("chemik", "Chemik Police", "波利采Chemik", "enea-arena-szczecin"),
        ("palac", "Pałac Bydgoszcz", "彼得哥什Pałac", "luczniczka"),
        ("radomka", "Radomka Radom", "拉多姆Radomka", "radom-rcs"),
        ("kalisz", "MKS Kalisz", "卡利什MKS", "arena-kalisz"),
        ("mogilno", "Sokół Mogilno", "莫吉爾諾Sokół", "mogilno-hala"),
        ("opole", "UNI Opole", "奧波萊UNI", "stegu-arena"),
        ("wroclaw", "VolleyWrocław", "弗羅茨瓦夫VolleyWrocław", "hala-orbita"),
    )
]


def _br(group, slug, name, name_zh, stadium):
    return _t("Superliga", f"br-{slug}", name, name_zh, stadium, conference=group)


_BRAZIL = [
    _br("BR.Men", "monte-carmelo", "Monte Carmelo", "蒙特卡梅洛", "raul-belem"),
    _br("BR.Men", "minas-m", "Itambé Minas", "米納斯男排", "arena-puc-minas"),
    _br("BR.Men", "montes-claros", "Montes Claros", "蒙蒂斯克拉魯斯", "tancredo-neves"),
    _br("BR.Men", "norde", "Norde Vôlei", "福塔雷薩Norde", "paulo-sarasate"),
    _br("BR.Men", "praia-m", "Praia Clube (men)", "普拉亞男排", "utc-uberlandia"),
    _br("BR.Men", "cruzeiro", "Sada Cruzeiro", "薩達克魯塞羅", "riacho"),
    _br("BR.Men", "goias", "Saneago Goiás", "戈亞斯", "goiania-arena"),
    _br("BR.Men", "bauru-m", "Sesi Bauru (men)", "包魯Sesi男排", "paulo-skaf"),
    _br("BR.Men", "sao-jose", "São José", "聖若澤", "farma-conde"),
    _br("BR.Men", "suzano", "Suzano Vôlei", "蘇扎諾", "arena-suzano"),
    _br("BR.Men", "guarulhos", "Vôlei Guarulhos", "瓜魯柳斯", "ponte-grande"),
    _br("BR.Men", "renata", "Vôlei Renata", "坎皮納斯Renata", "taquaral"),
    _br("BR.Women", "brusque", "Abel Brusque", "布魯斯基Abel", "arena-brusque"),
    _br("BR.Women", "barueri", "Paulistano Barueri", "巴魯埃里Paulistano", "jose-correa"),
    _br("BR.Women", "mackenzie", "Batavo Mackenzie", "貝洛奧里藏特Mackenzie", "mackenzie"),
    _br("BR.Women", "brasilia", "Brasília Vôlei", "巴西利亞", "sesi-taguatinga"),
    _br("BR.Women", "praia-w", "Dentil Praia Clube", "普拉亞女排", "utc-uberlandia"),
    _br("BR.Women", "fluminense", "Fluminense", "弗魯米嫩塞", "hebraica"),
    _br("BR.Women", "minas-w", "Gerdau Minas", "米納斯女排", "arena-puc-minas"),
    _br("BR.Women", "osasco", "Osasco Voleibol", "奧薩斯庫", "liberatti"),
    _br("BR.Women", "pinheiros", "Pinheiros", "皮涅羅斯", "villaboim"),
    _br("BR.Women", "flamengo", "Sesc RJ Flamengo", "里約Sesc弗拉門戈", "tijuca"),
    _br("BR.Women", "bauru-w", "Sesi Vôlei Bauru", "包魯Sesi女排", "paulo-skaf"),
    _br("BR.Women", "londrina", "Sancor Londrina", "隆德里納", "moringao"),
]


def _kr(group, slug, name, name_zh, stadium):
    return _t("V-League", f"kr-{slug}", name, name_zh, stadium, conference=group)


_KOREA = [
    _kr("KR.Men", "korean-air", "Incheon Korean Air Jumbos", "仁川大韓航空Jumbos", "gyeyang"),
    _kr("KR.Men", "hyundai-capital", "Cheonan Hyundai Capital Skywalkers", "天安現代資本Skywalkers", "yugwansun"),
    _kr("KR.Men", "woori-card", "Seoul Woori Card", "首爾友利卡", "jangchung"),
    _kr("KR.Men", "kb-insurance", "KB Insurance Stars", "KB損害保險Stars", "icheung"),
    _kr("KR.Men", "kepco", "Suwon KEPCO Vixtorm", "水原韓國電力Vixtorm", "suwon"),
    _kr("KR.Men", "ok", "Busan OK Savings Bank", "釜山OK儲蓄銀行", "busan-gangseo"),
    _kr("KR.Men", "samsung-fire", "Daejeon Samsung Fire Bluefangs", "大田三星火災Bluefangs", "chungmu"),
    _kr("KR.Women", "gs-caltex", "Seoul GS Caltex Kixx", "首爾GS加德士Kixx", "jangchung"),
    _kr("KR.Women", "hipass", "Gimcheon Hi-pass", "金泉韓國道路公社Hi-pass", "gimcheon"),
    _kr("KR.Women", "hyundai-ec", "Suwon Hyundai E&C Hillstate", "水原現代建設Hillstate", "suwon"),
    _kr("KR.Women", "heungkuk", "Incheon Heungkuk Life Pink Spiders", "仁川興國生命Pink Spiders", "samsan"),
    _kr("KR.Women", "ibk", "Hwaseong IBK Altos", "華城IBK企業銀行Altos", "hwaseong"),
    _kr("KR.Women", "jungkwanjang", "Daejeon JungKwanJang Red Sparks", "大田正官庄Red Sparks", "chungmu"),
    _kr("KR.Women", "soop", "Gwangju SOOP SOOPers", "光州SOOP SOOPers", "yeomju"),
]

TEAMS = _TPVL + _SV + _SUPERLEGA + _A1 + _EFELER + _SULTANLAR + _PLUSLIGA + _TAURON_WOMEN + _BRAZIL + _KOREA


def _tw(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "TW", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _jp(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "JP", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _it(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "IT", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _tr(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "TR", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _pl(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "PL", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _brz(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "BR", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


def _kor(name, name_zh, city, city_zh, lat, lng, opened, capacity, intro_en, intro_zh, wiki=None, **kw):
    return _st(name, name_zh, city, city_zh, "KR", lat, lng, opened, capacity, intro_en, intro_zh, wiki, **kw)


_TAIWAN_VENUES = {
    "vb-std-ntu": _tw(
        "NTU Comprehensive Gymnasium", "國立臺灣大學綜合體育館", "Taipei", "臺北", 25.0215, 121.5341, 2001, None,
        "The comprehensive gym on National Taiwan University's main campus is home to Taipei East Power. It was completed in 2001 with a third-floor main court under a 23-metre ceiling.",
        "臺大綜合體育館位於校總區辛亥路與新生南路口，是臺北伊斯特的主場，2001年完工、主球場挑高23公尺。",
        ("zh", "國立臺灣大學綜合體育館"),
    ),
    "vb-std-cycu": _tw(
        "Chung Yuan University Gymnasium", "中原大學體育館", "Taoyuan", "桃園", 24.9600, 121.2424, 1989, 3000,
        "Chung Yuan Christian University's gym in Zhongli is the home court of the Taoyuan Leopards. Completed in 1989, it holds up to 3,000 fans on a compact campus site.",
        "中原大學體育館位於桃園中壢校園內，是桃園獵光雲豹的主場，1989年落成、最多可容3,000人。",
    ),
    "vb-std-hsinchu": _tw(
        "Hsinchu Municipal Gymnasium", "新竹市立體育館", "Hsinchu", "新竹", 24.7995, 120.9791, 1997, 4600,
        "Hsinchu's municipal gymnasium hosts the Hsinchu Collie Engineers, who joined the TPVL for its second season. It opened in 1997 and seats about 4,600.",
        "新竹市立體育館是新竹可利工程師加入TPVL後的主場，1997年啟用、約可容4,600人。",
        ("zh", "新竹市立體育館"),
    ),
    "vb-std-ntus": _tw(
        "NTUS Gymnasium", "國立臺灣體育運動大學體育館", "Taichung", "臺中", 24.1493, 120.6880, 1961, 5500,
        "The National Taiwan University of Sport gymnasium is the Taichung Winstreak home floor. Opened in 1961, it is one of Taiwan's classic indoor arenas with room for 5,500.",
        "臺體大體育館是臺中連莊的主場，1961年啟用、可容5,500人，是臺灣老字號的室內球館。",
        ("zh", "國立臺灣體育運動大學體育館"),
    ),
    "vb-std-fengshan": _tw(
        "Fengshan Arena", "高雄市鳳山體育館", "Kaohsiung", "高雄", 22.6229, 120.3556, 1977, 5317,
        "Fengshan Arena is a round two-storey hall where TSG SkyHawks play most of their home matches. Opened in 1977, it seats 5,317 beside the Fengshan sports park.",
        "鳳山體育館是兩層樓的圓形場館，台鋼天鷹大部分主場在此舉行，1977年啟用、可容5,317人。",
        ("zh", "高雄市鳳山體育館"),
    ),
    "vb-std-ncku": _tw(
        "NCKU Chung Cheng Hall", "國立成功大學中正堂", "Tainan", "臺南", 22.9988, 120.2172, 1975, 4000,
        "Chung Cheng Hall on National Cheng Kung University's campus takes a share of the TSG SkyHawks schedule into Tainan. The gymnasium was completed in 1975 and holds about 4,000 after a recent refit.",
        "成大中正堂讓台鋼天鷹部分主場走進臺南校園，這座綜合體育館1975年完工，整修後約可容4,000人。",
    ),
}


_JAPAN_VENUES = {
    "vb-std-asahikawa": _jp(
        "Rick and Sue Asahikawa Gymnasium", "旭川市綜合體育館", "Asahikawa", "旭川", 43.7931, 142.3764, 1979, 1500,
        "The Asahikawa city gymnasium, branded Recruit Staffing Rick and Sue, is where Voreas Hokkaido play. It opened in 1979 in Hanasaki Sports Park with about 1,500 seats.",
        "旭川市綜合體育館（冠名Rick & Sue）位於花咲運動公園，是Voreas北海道的主場，1979年啟用、約1,500席。",
        ("ja", "旭川市総合体育館"),
    ),
    "vb-std-sapporo46": _jp(
        "Hokkaido Gas Arena Sapporo 46", "北海道瓦斯札幌46體育館", "Sapporo", "札幌", 43.0678, 141.3636, 2019, 2504,
        "Hokkaido Gas Arena Sapporo 46 is the city-centre home of the Hokkaido Yellow Stars. The new Chuo gymnasium opened in 2019 with 2,504 seats.",
        "北瓦斯Arena札幌46是北海道Yellow Stars的市中心主場，新建的中央體育館2019年啟用、2,504席。",
        ("ja", "札幌市中央体育館"),
    ),
    "vb-std-yoyogi-2": _jp(
        "Yoyogi Second Gymnasium", "國立代代木競技場第二體育館", "Tokyo", "東京", 35.6676, 139.7001, 1964, 2803,
        "Kenzo Tange's smaller Yoyogi hall is where Tokyo Great Bears play in Shibuya. It was completed in 1964 for the Tokyo Olympics and seats about 2,800.",
        "丹下健三設計的代代木第二體育館是東京Great Bears在澀谷的主場，1964年配合東京奧運落成、約2,800席。",
        ("ja", "国立代々木競技場"),
    ),
    "vb-std-matsumoto": _jp(
        "Air Water Arena Matsumoto", "Air Water Arena松本", "Matsumoto", "松本", 36.2568, 137.9806, 1991, 5132,
        "The Matsumoto city gymnasium carries the Air Water Arena name and hosts Shinshu Matsumoto Tridents. It opened in 1991 with a capacity of 5,132.",
        "松本市綜合體育館冠名Air Water Arena，是信州松本Tridents的主場，1991年啟用、可容5,132人。",
        ("ja", "松本市総合体育館"),
    ),
    "vb-std-koryo": _jp(
        "Koryo Arena", "沼津香陵Arena", "Numazu", "沼津", 35.0956, 138.8650, 2023, 2030,
        "Koryo Arena, Numazu's new general gymnasium, hosts Toray Arrows Shizuoka. It opened in 2023 near the station with about 2,000 seats.",
        "香陵Arena是沼津市新建的綜合體育館、東麗Arrows靜岡的主場，2023年啟用、約2,000席。",
    ),
    "vb-std-okazaki": _jp(
        "Okazaki Central Park Gymnasium", "岡崎中央綜合公園體育館", "Okazaki", "岡崎", 34.9473, 137.2121, 1992, 4673,
        "The gymnasium in Okazaki Central General Park is the home court of JTEKT Stings Aichi. It opened in 1992 and holds 4,673.",
        "岡崎中央綜合公園體育館是JTEKT Stings愛知的主場，1992年啟用、可容4,673人。",
        ("ja", "岡崎中央総合公園総合体育館"),
    ),
    "vb-std-entrio": _jp(
        "Entrio", "豐田合成紀念體育館Entrio", "Inazawa", "稻澤", 35.2545, 136.8217, 2020, 3500,
        "Entrio, the Toyoda Gosei memorial arena in Inazawa, is Wolfdogs Nagoya's own home. It opened in 2020 with room for about 3,500.",
        "豐田合成紀念體育館「Entrio」位於稻澤市，是Wolfdogs名古屋的自家球館，2020年啟用、約3,500人。",
        ("ja", "豊田合成記念体育館"),
    ),
    "vb-std-panasonic": _jp(
        "Panasonic Arena", "Panasonic Arena枚方", "Hirakata", "枚方", 34.8003, 135.6443, 1965, None,
        "Panasonic Arena in Hirakata is the long-time base of Osaka Bluteon. The company gymnasium opened in 1965 and now serves as the club's home floor.",
        "枚方市的Panasonic Arena是大阪Bluteon的老根據地，這座企業體育館1965年啟用。",
        ("ja", "パナソニックアリーナ"),
    ),
    "vb-std-asue-osaka": _jp(
        "Asue Arena Osaka", "Asue Arena大阪", "Osaka", "大阪", 34.6594, 135.4448, 1996, 5932,
        "Asue Arena, Osaka's central municipal gymnasium in Minato ward, is shared by Suntory Sunbirds and Osaka Marvelous. It opened in 1996 with 5,932 fixed seats.",
        "Asue Arena（大阪市中央體育館）位於港區，由三得利Sunbirds與大阪Marvelous共用，1996年啟用、固定席5,932席。",
        ("ja", "大阪市中央体育館"),
    ),
    "vb-std-ohama": _jp(
        "Ohama Daishin Arena", "大濱Daishin Arena", "Sakai", "堺", 34.5807, 135.4618, 2021, 2600,
        "Ohama Daishin Arena in Sakai's Ohama Park is home to Nippon Steel Sakai Blazers. The rebuilt gymnasium opened in 2021 and holds about 2,600.",
        "堺市大濱公園內的大濱Daishin Arena是日本製鐵堺Blazers的主場，重建的體育館2021年啟用、約2,600人。",
    ),
    "vb-std-hiroshima": _jp(
        "Hiroshima Green Arena", "廣島Green Arena", "Hiroshima", "廣島", 34.3994, 132.4551, 1994, 10000,
        "Hiroshima Green Arena, the prefectural gymnasium beside the castle district, hosts Hiroshima Thunders. The current building opened in 1994 and holds about 10,000.",
        "廣島Green Arena（縣立綜合體育館）位於城址一帶，是廣島Thunders的主場，現館1994年啟用、約可容1萬人。",
        ("ja", "広島県立総合体育館"),
    ),
    "vb-std-ichikikushikino": _jp(
        "F Arena Ichikikushikino", "市來串木野F Arena", "Ichikikushikino", "市來串木野", 31.7182, 130.2956, 2013, 900,
        "F Arena Ichikikushikino in Kagoshima Prefecture is the home of Fragolad Kagoshima. The city gymnasium opened in 2013 with about 900 fixed seats.",
        "鹿兒島縣市來串木野市的F Arena是Fragolad鹿兒島的主場，市立體育館2013年啟用、固定席約900個。",
    ),
    "vb-std-cna-akita": _jp(
        "CNA Arena Akita", "CNA Arena秋田", "Akita", "秋田", 39.7189, 140.1048, 1994, 4556,
        "CNA Arena Akita, the city gymnasium, stages much of Aranmare Akita Shonai's home schedule. It opened in 1994 and holds 4,556.",
        "CNA Arena秋田（秋田市立體育館）承辦Aranmare秋田庄內多場主場，1994年啟用、可容4,556人。",
        ("ja", "秋田市立体育館"),
    ),
    "vb-std-bonz-arena": _jp(
        "Horaiya Bonz Arena", "寶來屋Bonz Arena", "Koriyama", "郡山", 37.3974, 140.3639, 1974, 5013,
        "Horaiya Bonz Arena, the Koriyama city gymnasium, is home to Denso Airybees. It opened in 1974 and seats 5,013 since its latest renovation.",
        "寶來屋Bonz Arena（郡山綜合體育館）是電裝Airybees的主場，1974年啟用、整修後可容5,013人。",
        ("ja", "郡山総合体育館"),
    ),
    "vb-std-hitachinaka": _jp(
        "Hitachinaka City Gymnasium", "常陸那珂市綜合運動公園體育館", "Hitachinaka", "常陸那珂", 36.3935, 140.5846, 1997, 2536,
        "The gymnasium in Hitachinaka's sports park hosts Astemo Rivale Ibaraki. It opened in 1997 with 2,536 seats.",
        "常陸那珂市綜合運動公園體育館是Astemo Rivale茨城的主場，1997年啟用、2,536席。",
        ("ja", "ひたちなか市総合運動公園総合体育館"),
    ),
    "vb-std-yamato-maebashi": _jp(
        "Yamato Civic Gymnasium Maebashi", "YAMATO前橋市民體育館", "Maebashi", "前橋", 36.3650, 139.0797, 1980, 2205,
        "The Maebashi civic gymnasium, sponsored by Yamato, is where Gunma Green Wings play. It opened in 1980 and holds 2,205.",
        "前橋市民體育館冠名YAMATO，是群馬Green Wings的主場，1980年啟用、可容2,205人。",
        ("ja", "前橋市民体育館"),
    ),
    "vb-std-lipro-budokan": _jp(
        "Lipro Budokan", "Lipro埼玉縣立武道館", "Ageo", "上尾", 35.9703, 139.6091, 2003, None,
        "Lipro Budokan, the Saitama prefectural budo hall in Ageo, hosts Saitama Ageo Medics. Its current building opened in 2003 and doubles as a martial-arts centre.",
        "Lipro武道館（埼玉縣立武道館）是埼玉上尾Medics的主場，現有館舍2003年啟用、兼作武道中心。",
        ("ja", "埼玉県立武道館"),
    ),
    "vb-std-todoroki": _jp(
        "Todoroki Arena", "川崎等等力Arena", "Kawasaki", "川崎", 35.5873, 139.6474, 1995, 6500,
        "Todoroki Arena, branded Tokyu Dresser, is the Kawasaki home of the NEC Red Rockets. It opened in 1995 and seats about 6,500.",
        "等等力Arena（冠名東急Dresser）是NEC紅火箭川崎的主場，1995年啟用、約6,500席。",
        ("ja", "川崎市とどろきアリーナ"),
    ),
    "vb-std-kurobe": _jp(
        "Kurobe General Sports Center", "黑部市綜合體育中心", "Kurobe", "黑部", 36.8820, 137.4284, 1996, 4316,
        "The Kurobe general sports centre is home to Kurobe AquaFairies Toyama. It opened in 1996 and holds 4,316.",
        "黑部市綜合體育中心是KUROBE AquaFairies富山的主場，1996年啟用、可容4,316人。",
        ("ja", "黒部市総合体育センター"),
    ),
    "vb-std-bluecats": _jp(
        "BLUECATS ARENA", "BLUECATS ARENA河北", "Kahoku", "河北市", 36.7324, 136.6958, 2024, 1871,
        "Toriyasai Miso BLUECATS ARENA in Kahoku is PFU BlueCats Ishikawa Kahoku's own court. It opened in 2024 with 1,871 seats.",
        "石川縣かほく市的BLUECATS ARENA是PFU BlueCats石川Kahoku的專屬球場，2024年啟用、1,871席。",
    ),
    "vb-std-kariya": _jp(
        "Wing Arena Kariya", "刈谷Wing Arena", "Kariya", "刈谷", 35.0196, 137.0104, 2007, 2376,
        "Wing Arena Kariya is the home of Aleeza Aichi. The city gymnasium opened in 2007 and seats 2,376.",
        "刈谷市的Wing Arena是Aleeza愛知的主場，2007年啟用、2,376席。",
        ("ja", "ウィングアリーナ刈谷"),
    ),
    "vb-std-shiga-daihatsu": _jp(
        "Shiga Daihatsu Arena", "滋賀大發Arena", "Otsu", "大津", 34.9706, 135.9508, 2022, 5000,
        "Shiga Daihatsu Arena, the prefecture's new main arena in Otsu, hosts Toray Arrows Shiga. It opened in 2022 with room for 5,000.",
        "滋賀大發Arena是大津市的縣立新主場館、東麗Arrows滋賀的主場，2022年啟用、可容5,000人。",
        ("ja", "滋賀アリーナ"),
    ),
    "vb-std-himeji": _jp(
        "Yamato Kogyo Arena Himeji", "大和工業Arena姬路", "Himeji", "姬路", 34.8217, 134.6756, 2026, 5000,
        "Yamato Kogyo Arena Himeji in Tegarayama Park is the new home of Victorina Himeji. It opened in 2026 with about 5,000 seats.",
        "手柄山公園內的大和工業Arena姬路是Victorina姬路的新主場，2026年啟用、約5,000席。",
        ("ja", "ひめじスーパーアリーナ"),
    ),
    "vb-std-okayama": _jp(
        "Shigeto Arena Okayama", "Shigeto Arena岡山", "Okayama", "岡山", 34.6775, 133.9197, 2005, 5084,
        "Shigeto Arena, the prefectural gymnasium in Okayama's sports park, is the home of Okayama Seagulls. It was completed in 2005 with 5,084 seats.",
        "岡山縣綜合運動公園體育館（冠名Shigeto Arena）是岡山Seagulls的主場，2005年完工、5,084席。",
        ("ja", "岡山県総合グラウンド体育館"),
    ),
    "vb-std-saga": _jp(
        "SAGA Arena", "SAGA Arena佐賀", "Saga", "佐賀", 33.2747, 130.2928, 2023, 8400,
        "SAGA Arena, the big new hall in Saga's sports park, is home to SAGA Hisamitsu Springs. It opened in 2023 and holds up to 8,400.",
        "SAGA Arena是佐賀運動公園的大型新館、SAGA久光Springs的主場，2023年啟用、最多8,400人。",
        ("ja", "SAGAアリーナ"),
    ),
}


_ITALY_VENUES = {
    "vb-std-cuneo": _it(
        "Palasport di Cuneo", "庫內奧體育館", "Cuneo", "庫內奧", 44.3614, 7.5127, 1992, 4700,
        "The Cuneo palasport in San Rocco Castagnaretta is shared by both top-flight Cuneo sides. It opened in 1992 and holds 4,700.",
        "位於San Rocco Castagnaretta的庫內奧體育館由男女兩支頂級球隊共用，1992年啟用、可容4,700人。",
        ("it", "Palasport di San Rocco Castagnaretta"),
    ),
    "vb-std-allianz-cloud": _it(
        "Allianz Cloud", "米蘭Allianz Cloud體育館", "Milan", "米蘭", 45.4826, 9.1423, 1960, 5296,
        "Allianz Cloud, the rebuilt Palalido in western Milan, hosts Allianz Milano and Numia Vero Volley. The original hall was inaugurated in 1960 and now seats 5,296.",
        "Allianz Cloud由老Palalido改建而成，是米蘭Allianz與米蘭Vero Volley的主場，原館1960年啟用、現可容5,296人。",
        ("it", "Palalido (Milano)"),
    ),
    "vb-std-cisterna": _it(
        "Palasport di Cisterna", "奇斯泰爾納體育館", "Cisterna di Latina", "奇斯泰爾納", 41.5852, 12.8288, 2018, 3044,
        "Cisterna's palasport sits about 50 metres from the railway station in the province of Latina. It opened in 2018 and holds 3,044 for Cisterna Volley.",
        "奇斯泰爾納體育館距火車站約50公尺，是Cisterna Volley的主場，2018年啟用、可容3,044人。",
        ("it", "Palazzetto dello Sport (Cisterna di Latina)"),
    ),
    "vb-std-eurosuole": _it(
        "Eurosuole Forum", "Eurosuole Forum體育館", "Civitanova Marche", "奇維塔諾瓦", 43.2951, 13.7001, 2015, 4060,
        "Eurosuole Forum in Civitanova Marche is the fortress of Cucine Lube. It opened in 2015 and holds 4,060.",
        "奇維塔諾瓦的Eurosuole Forum是盧貝的大本營，2015年啟用、可容4,060人。",
        ("it", "PalaCivitanova"),
    ),
    "vb-std-palabanca": _it(
        "PalabancaSport", "PalabancaSport體育館", "Piacenza", "皮亞琴察", 45.0401, 9.7577, 2005, 3459,
        "PalabancaSport is the Piacenza home of Gas Sales Bluenergy. The hall was inaugurated in 2005 and seats 3,459.",
        "PalabancaSport是Gas Sales Bluenergy皮亞琴察的主場，2005年啟用、3,459席。",
        ("it", "PalaBancaSport"),
    ),
    "vb-std-bts-trento": _it(
        "BTS Arena", "特倫托BTS Arena", "Trento", "特倫托", 46.0410, 11.1227, 2000, 4000,
        "BTS Arena, long known as PalaTrento, is where Itas Trentino play. Renato Rizzi's building opened in 2000 and holds about 4,000.",
        "BTS Arena（舊稱PalaTrento）是Itas特倫蒂諾的主場，由建築師Renato Rizzi設計，2000年啟用、約4,000人。",
        ("it", "PalaTrento"),
    ),
    "vb-std-kioene": _it(
        "Kioene Arena", "帕多瓦Kioene Arena", "Padua", "帕多瓦", 45.4180, 11.9226, 1980, 3916,
        "Kioene Arena in the San Lazzaro area is the home of Pallavolo Padova. It opened in 1980 and seats 3,916.",
        "San Lazzaro區的Kioene Arena是帕多瓦男排主場，1980年啟用、3,916席。",
        ("it", "Palasport San Lazzaro"),
    ),
    "vb-std-pala-magis": _it(
        "Pala Magis", "維洛納Pala Magis", "Verona", "維洛納", 45.4374, 10.9649, 1986, 5200,
        "Pala Magis, Verona's long-serving arena formerly called PalaOlimpia, hosts Rana Verona. It opened in 1986 and holds about 5,200.",
        "Pala Magis（舊稱PalaOlimpia）是Rana維洛納的主場，1986年啟用、約5,200人。",
        ("it", "PalaOlimpia"),
    ),
    "vb-std-pala-barton": _it(
        "PalaBarton Energy", "佩魯賈PalaBarton Energy", "Perugia", "佩魯賈", 43.1106, 12.3578, 1984, 4986,
        "PalaBarton Energy, the former PalaEvangelisti, is Sir Susa Scai Perugia's home. The hall opened in 1984 and seats 4,986.",
        "PalaBarton Energy（舊PalaEvangelisti）是Sir Susa佩魯賈的主場，1984年啟用、4,986席。",
        ("it", "PalaEvangelisti"),
    ),
    "vb-std-crisafulli": _it(
        "PalaCrisafulli", "波代諾內PalaCrisafulli", "Pordenone", "波代諾內", 45.9708, 12.6601, 1983, 3003,
        "PalaCrisafulli in Pordenone hosts Tinet Prata's SuperLega matches. Its current form opened in 1983 and holds 3,003.",
        "波代諾內的PalaCrisafulli承辦普拉塔Tinet的SuperLega賽事，現有規模1983年啟用、可容3,003人。",
    ),
    "vb-std-palapanini": _it(
        "PalaPanini", "摩德納帕尼尼體育館", "Modena", "摩德納", 44.6448, 10.9540, 1985, 4884,
        "PalaPanini, named for the sticker family that built Modena's volleyball dynasty, is the Valsa Group home. It opened in 1985 and seats 4,884.",
        "帕尼尼體育館以打造摩德納排球王朝的貼紙家族命名，是Valsa Group摩德納主場，1985年啟用、4,884席。",
        ("it", "PalaPanini"),
    ),
    "vb-std-opiquad-monza": _it(
        "Opiquad Arena", "蒙扎Opiquad Arena", "Monza", "蒙扎", 45.5854, 9.3092, 2003, 3983,
        "Opiquad Arena is the Monza home of Vero Volley's men. The arena opened in 2003 and holds 3,983.",
        "Opiquad Arena是Vero Volley蒙扎男排的主場，2003年啟用、可容3,983人。",
        ("it", "Arena di Monza"),
    ),
    "vb-std-palageorge": _it(
        "PalaGeorge", "蒙蒂基亞里PalaGeorge", "Montichiari", "蒙蒂基亞里", 45.4128, 10.4078, 1993, 4000,
        "PalaGeorge in Montichiari is where Brescia's Millenium women play. The hall opened in 1993 and holds about 4,000.",
        "蒙蒂基亞里的PalaGeorge是布雷西亞Millenium女排主場，1993年啟用、約4,000人。",
        ("it", "PalaGeorge"),
    ),
    "vb-std-fontescodella": _it(
        "Palasport Fontescodella", "馬切拉塔Fontescodella體育館", "Macerata", "馬切拉塔", 43.2945, 13.4417, 1989, 2200,
        "The Fontescodella palasport, also marketed as Banca Macerata Forum, is the main indoor arena in Macerata. It opened in 1989 and holds 2,200.",
        "Fontescodella體育館（冠名Banca Macerata Forum）是馬切拉塔最主要的室內場館，1989年啟用、可容2,200人。",
        ("it", "Palasport Fontescodella"),
    ),
    "vb-std-latisana": _it(
        "Palazzetto dello Sport di Latisana", "拉蒂薩納體育館", "Latisana", "拉蒂薩納", 45.7855, 12.9958, None, 1860,
        "The Latisana sports hall on Via Bottari hosts CDA Talmassons. It dates from the end of the 1990s and was enlarged to 1,860 seats for Serie A1.",
        "拉蒂薩納Bottari路的體育館是CDA塔爾馬松斯的主場，建於1990年代末，為A1聯賽擴建至1,860席。",
    ),
    "vb-std-facchetti": _it(
        "PalaFacchetti", "特雷維廖PalaFacchetti", "Treviglio", "特雷維廖", 45.5193, 9.5807, 1996, 2844,
        "PalaFacchetti in Treviglio is the home of ChorusLife Bergamo. The hall opened in 1996 and holds 2,844.",
        "特雷維廖的PalaFacchetti是ChorusLife貝加莫的主場，1996年啟用、可容2,844人。",
        ("it", "PalaFacchetti"),
    ),
    "vb-std-pala-igor": _it(
        "Pala Igor", "諾瓦拉Pala Igor", "Novara", "諾瓦拉", 45.4509, 8.6506, 2007, 3768,
        "Pala Igor, formerly PalaTerdoppio, is the home of Igor Gorgonzola Novara. It opened in 2007 and holds 3,768.",
        "Pala Igor（舊稱PalaTerdoppio）是Igor Gorgonzola諾瓦拉的主場，2007年啟用、3,768人。",
        ("it", "PalaTerdoppio"),
    ),
    "vb-std-pala-wanny": _it(
        "Palazzo Wanny", "佛羅倫斯Palazzo Wanny", "Florence", "佛羅倫斯", 43.7747, 11.1904, 2022, 3562,
        "Palazzo Wanny, also called Pala BigMat, is shared by Il Bisonte Firenze and Savino Del Bene Scandicci. It opened in 2022 with 3,562 seats.",
        "Palazzo Wanny（冠名Pala BigMat）由Il Bisonte佛羅倫斯與Savino Del Bene斯坎迪奇共用，2022年啟用、3,562席。",
        ("it", "Palazzo Wanny"),
    ),
    "vb-std-biella-forum": _it(
        "Biella Forum", "比耶拉Forum體育館", "Biella", "比耶拉", 45.5467, 8.0792, 2009, 5007,
        "Biella Forum is UYBA Busto Arsizio's home this season after part of the foyer roof at their own arena collapsed. The Biella hall opened in 2009 and seats 5,007.",
        "比耶拉Forum是UYBA布斯托本季的主場，因原主場前廳屋頂部分坍塌而移師。球館2009年啟用、5,007席。",
        ("it", "Biella Forum"),
    ),
    "vb-std-megabox": _it(
        "Pala Megabox", "佩薩羅Pala Megabox", "Pesaro", "佩薩羅", 43.9022, 12.8479, None, 2001,
        "Pala Megabox in the Campanara district of Pesaro is the home court of Megabox Vallefoglia. The compact hall holds 2,001.",
        "佩薩羅Campanara區的Pala Megabox是Megabox瓦萊福利亞的主場，小巧館內可容2,001人。",
        ("it", "Padiglione D Campanara"),
    ),
    "vb-std-cervia": _it(
        "Palasport di Cervia", "切爾維亞體育館", "Cervia", "切爾維亞", 44.2505, 12.3566, 1987, 1714,
        "The Cervia palasport at Pinarella now hosts Omag San Giovanni in Marignano. The hall opened in 1987 and seats 1,714 on the Adriatic coast.",
        "位於Pinarella的切爾維亞體育館是Omag聖喬瓦尼的主場，1987年啟用、1,714席，就在亞得里亞海濱。",
    ),
    "vb-std-palaverde": _it(
        "Palaverde", "維洛爾巴Palaverde", "Villorba", "維洛爾巴", 45.7242, 12.2626, 1983, 5344,
        "Palaverde in Villorba near Treviso is where Imoco Conegliano have built their dynasty. It opened in 1983 and holds 5,344.",
        "特雷維索近郊維洛爾巴的Palaverde是Imoco科內利亞諾王朝的主場，1983年啟用、可容5,344人。",
        ("it", "PalaVerde"),
    ),
    "vb-std-palafenera": _it(
        "PalaFenera", "基耶里PalaFenera", "Chieri", "基耶里", 44.9978, 7.8070, 2004, 1506,
        "PalaFenera in Chieri, outside Turin, is the home of Reale Mutua Fenera. It opened in 2004 and seats 1,506.",
        "都靈近郊基耶里的PalaFenera是Reale Mutua Fenera的主場，2004年啟用、1,506席。",
        ("it", "PalaMaddalene"),
    ),
}


_TURKEY_VENUES = {
    "vb-std-vakifbank-spor-sarayi": _tr(
        "VakıfBank Spor Sarayı", "瓦基弗銀行體育宮", "Istanbul", "伊斯坦堡", 41.0253, 29.0347, 2016, 2900,
        "VakıfBank Sports Palace in Üsküdar is the champions' own home court. It opened in 2016 with a 2,900-seat main arena.",
        "于斯屈達爾的瓦基弗銀行體育宮是這支豪門的專屬主場，2016年啟用、主球場2,900席。",
        ("tr", "VakıfBank Spor Sarayı"),
    ),
    "vb-std-burhan-felek": _tr(
        "TVF Burhan Felek Volleyball Hall", "布爾汗費萊克排球館", "Istanbul", "伊斯坦堡", 41.0147, 29.0294, 2010, 5500,
        "TVF Burhan Felek Vestel Volleyball Hall in Üsküdar is Istanbul's great shared volleyball house. The rebuilt hall opened in 2010 and seats 5,500.",
        "于斯屈達爾的Burhan Felek排球館是伊斯坦堡多支豪門共用的排球聖地，重建新館2010年啟用、5,500席。",
        ("tr", "TVF Burhan Felek Voleybol Salonu"),
    ),
    "vb-std-tvf-ziraat": _tr(
        "Başkent Volleyball Hall", "安卡拉首都排球館", "Ankara", "安卡拉", 39.9358, 32.8206, 2010, 7623,
        "The Başkent hall, sponsored as TVF Ziraat Bankkart, is Ankara's volleyball hub in Beştepe. It opened in 2010 and seats 7,623.",
        "首都排球館（冠名TVF Ziraat Bankkart）是安卡拉Beştepe的排球重鎮，2010年啟用、7,623席。",
        ("tr", "Başkent Voleybol Salonu"),
    ),
    "vb-std-tvf-ataturk-izmir": _tr(
        "TVF Atatürk Volleyball Complex", "伊茲密爾阿塔圖克排球館", "Izmir", "伊茲密爾", 38.4339, 27.1481, 1971, 5500,
        "İzmir's Atatürk hall in Konak, now the federation's volleyball complex, serves three city clubs. It opened in 1971 and holds 5,500.",
        "伊茲密爾Konak區的阿塔圖克體育館現為排協園區、三支當地球隊的主場，1971年啟用、可容5,500人。",
        ("tr", "İzmir Atatürk Spor Salonu"),
    ),
    "vb-std-cengiz-gollu": _tr(
        "TVF Cengiz Göllü Volleyball Hall", "布爾薩Cengiz Göllü排球館", "Bursa", "布爾薩", 40.2139, 28.9828, 2013, 4440,
        "The Cengiz Göllü hall in Nilüfer is the home of Bursa's Nilüfer women. It opened in 2013 with 4,440 seats.",
        "Nilüfer區的Cengiz Göllü排球館是布爾薩Nilüfer女排的主場，2013年啟用、4,440席。",
        ("tr", "TVF Cengiz Göllü Voleybol Salonu"),
    ),
    "vb-std-veysel-eroglu": _tr(
        "Veysel Eroğlu Sports Hall", "阿菲永Veysel Eroğlu體育館", "Afyonkarahisar", "阿菲永", 38.7508, 30.5511, 2018, 2833,
        "The Veysel Eroğlu hall in Afyonkarahisar brings Sultanlar League volleyball to inner western Anatolia. It opened in 2018 with 2,833 seats.",
        "阿菲永的Veysel Eroğlu體育館把蘇丹聯賽帶到安納托利亞西部內陸，2018年啟用、2,833席。",
        ("tr", "Prof. Dr. Veysel Eroğlu Spor Salonu"),
    ),
    "vb-std-muradiye": _tr(
        "Muradiye Sports Hall", "馬尼薩Muradiye體育館", "Manisa", "馬尼薩", 38.6592, 27.3375, None, 3500,
        "The Muradiye hall in Yunusemre is the new top-flight address of Manisa's women. It holds about 3,500.",
        "Yunusemre區的Muradiye體育館是馬尼薩女排角逐頂級聯賽的新據點，約可容3,500人。",
    ),
    "vb-std-eczacibasi-hdi": _tr(
        "Eczacıbaşı HDI Sigorta Sports Hall", "埃扎奇巴希HDI Sigorta體育館", "Istanbul", "伊斯坦堡", 40.8883, 29.2133, 2025, 4000,
        "Eczacıbaşı's own HDI Sigorta hall in Kartal is the club's home floor on the Asian side. It opened in 2025 with 4,000 seats.",
        "Kartal區的HDI Sigorta體育館是埃扎奇巴希自建的主場，2025年啟用、4,000席。",
        ("tr", "Eczacıbaşı Spor Salonu"),
    ),
    "vb-std-aksaray": _tr(
        "Aksaray Sports Hall", "阿克薩賴體育館", "Aksaray", "阿克薩賴", 38.3761, 34.0360, 2016, 2176,
        "Aksaray Sports Hall is the home of Kuzeyboru in central Anatolia. It opened in 2016 and holds 2,176.",
        "阿克薩賴體育館是安納托利亞中部Kuzeyboru女排的主場，2016年啟用、可容2,176人。",
    ),
    "vb-std-merkez-1": _tr(
        "Kahramanmaraş Merkez Sports Hall", "卡赫拉曼馬拉什中央體育館", "Kahramanmaraş", "卡赫拉曼馬拉什", 37.5508, 36.9147, 2018, 3000,
        "Kahramanmaraş's Merkez hall hosts the newly promoted AKEDAŞ Onikişubat men. It opened in 2018 and seats 3,000.",
        "卡赫拉曼馬拉什中央體育館迎來升班的AKEDAŞ男排，2018年啟用、3,000席。",
        ("tr", "Kahramanmaraş Merkez Spor Salonu"),
    ),
    "vb-std-sahinbey": _tr(
        "Karataş Şahinbey Sports Hall", "加濟安泰普Şahinbey體育館", "Gaziantep", "加濟安泰普", 37.0208, 37.3456, 2009, 6400,
        "The Karataş Şahinbey hall is the Efeler League base of Gaziantep Gençlik. It opened in 2009 with room for 6,400.",
        "Karataş的Şahinbey體育館是加濟安泰普青年男排的主場，2009年啟用、可容6,400人。",
        ("tr", "Karataş Şahinbey Spor Salonu"),
    ),
    "vb-std-gebze": _tr(
        "Gebze Sports Hall", "蓋布澤體育館", "Gebze", "蓋布澤", 40.8051, 29.4375, None, 2000,
        "Gebze Sports Hall on the edge of Greater Istanbul hosts Gebze Belediyespor. The renovated hall holds about 2,000.",
        "大伊斯坦堡東緣的蓋布澤體育館是蓋布澤市政男排主場，整修後約可容2,000人。",
    ),
    "vb-std-alanya-100-yil": _tr(
        "Alanya Recep Hacıfazlıoğlu Sports Hall", "阿蘭亞百年紀念體育館", "Alanya", "阿蘭亞", 36.5363, 32.0436, 2024, 1120,
        "Alanya's Centenary hall in Oba is the Mediterranean home of ON Hotels Alanya. It opened in 2024 with 1,120 seats.",
        "Oba里的百年紀念體育館是阿蘭亞男排在地中海濱的主場，2024年啟用、1,120席。",
    ),
    "vb-std-sultanbeyli": _tr(
        "Sultanbeyli Municipal Sports Hall", "蘇丹貝利市政體育館", "Istanbul", "伊斯坦堡", 40.9839, 29.2689, 2007, 1500,
        "Sultanbeyli's municipal hall brings the district club's top-flight games to the Asian side of Istanbul. It was built in 2007 and holds about 1,500.",
        "蘇丹貝利市政體育館讓社區球隊的頂級聯賽在伊斯坦堡亞洲側舉行，2007年建成、約1,500人。",
    ),
    "vb-std-mahmut-atalay": _tr(
        "Mahmut Atalay Sports Hall", "Sungurlu的Mahmut Atalay體育館", "Sungurlu", "松古爾盧", 40.1612, 34.3769, None, 1000,
        "The Mahmut Atalay hall in Sungurlu, Çorum, is a tight small-town arena for Sungurlu Belediyespor. It holds roughly 1,000.",
        "喬魯姆省Sungurlu鎮的Mahmut Atalay體育館是松古爾盧市政男排的小型主場，約可容1,000人。",
    ),
    "vb-std-cebeci": _tr(
        "Cebeci Sports Hall", "Cebeci體育館", "Istanbul", "伊斯坦堡", 41.1078, 28.8758, 2012, 1250,
        "Cebeci Sports Hall in Sultangazi is the home of the Istanbul Metropolitan Municipality men. It was completed in 2012 with 1,250 seats.",
        "Sultangazi區的Cebeci體育館是伊斯坦堡市政男排主場，2012年完工、1,250席。",
        ("tr", "Cebeci Spor Salonu"),
    ),
    "vb-std-mustafa-ozel": _tr(
        "Şehit Mustafa Özel Sports Complex", "Mustafa Özel烈士體育館", "Istanbul", "伊斯坦堡", 40.9969, 28.8333, 2019, 2100,
        "The Şehit Mustafa Özel complex in Bahçelievler hosts İstanbul Gençlik. It opened in 2019 and seats 2,100.",
        "Bahçelievler區的Mustafa Özel烈士體育館是伊斯坦堡青年男排主場，2019年啟用、2,100席。",
        ("tr", "Şehit Mustafa Özel Spor Kompleksi"),
    ),
}


_POLAND_VENUES = {
    "vb-std-osir-zawiercie": _pl(
        "OSiR II Hall Zawiercie", "扎維爾切OSiR II體育館", "Zawiercie", "扎維爾切", 50.4941, 19.4269, 2001, 1500,
        "The OSiR II hall on Blanowska Street is the tiny fortress of Warta Zawiercie. It opened in 2001 and now holds 1,500.",
        "Blanowska街的OSiR II體育館是扎維爾切Warta的小型堡壘，2001年啟用、現可容1,500人。",
        ("pl", "Hala widowiskowo-sportowa OSiR II w Zawierciu"),
    ),
    "vb-std-globus": _pl(
        "Globus Hall", "盧布林Globus體育館", "Lublin", "盧布林", 51.2386, 22.5334, 2006, 5821,
        "Globus in Lublin is the arena where LUK Lublin became a title force. It opened in 2006 and seats up to 5,821.",
        "盧布林的Globus是LUK晉身爭冠勁旅的舞台，2006年啟用、最多5,821席。",
        ("pl", "Hala Sportowo-Widowiskowa „Globus”"),
    ),
    "vb-std-torwar": _pl(
        "Torwar Hall", "華沙Torwar體育館", "Warsaw", "華沙", 52.2225, 21.0422, 1953, 4806,
        "Torwar, Warsaw's historic rink hall near Legia's grounds, is the home of Projekt Warszawa. It opened in 1953 and holds about 4,800.",
        "鄰近Legia運動園區的Torwar是華沙歷史悠久的冰場館、Projekt的主場，1953年啟用、約4,800人。",
        ("pl", "Hala Torwar"),
    ),
    "vb-std-podpromie": _pl(
        "Podpromie Hall", "熱舒夫Podpromie體育館", "Rzeszów", "熱舒夫", 50.0294, 22.0011, 2002, 4304,
        "Podpromie in central Rzeszów is shared by Resovia's men and DevelopRes's women. It opened in 2002 with 4,304 seats.",
        "熱舒夫市中心的Podpromie由Resovia男排與DevelopRes女排共用，2002年啟用、4,304席。",
        ("pl", "Hala Podpromie w Rzeszowie"),
    ),
    "vb-std-energia-belchatow": _pl(
        "Energia Hall", "貝烏哈圖夫Energia體育館", "Bełchatów", "貝烏哈圖夫", 51.3637, 19.3773, 2006, 2277,
        "The Energia hall in Bełchatów is the home of nine-time champions Skra. It opened in 2006 with 2,277 seats.",
        "貝烏哈圖夫的Energia館是九屆冠軍Skra的主場，2006年啟用、2,277席。",
        ("pl", "Hala „Energia”"),
    ),
    "vb-std-urania": _pl(
        "Urania Hall", "奧爾什丁Urania體育館", "Olsztyn", "奧爾什丁", 53.7733, 20.4950, 1978, 4046,
        "The domed Urania in central Olsztyn is the home of AZS Olsztyn. It first opened in 1978 and today seats 4,046.",
        "奧爾什丁市中心的圓頂Urania是AZS的主場，1978年首度啟用、現可容4,046人。",
        ("pl", "Hala Urania"),
    ),
    "vb-std-azoty": _pl(
        "Azoty Hall", "Azoty體育館", "Kędzierzyn-Koźle", "肯傑日恩-科茲萊", 50.3157, 18.2451, 2005, 3000,
        "Azoty Hall is the home of three-time European champions ZAKSA. It opened in 2005 with 3,000 permanent seats.",
        "Azoty體育館是三屆歐冠ZAKSA的主場，2005年啟用、固定座位3,000席。",
        ("pl", "Hala Widowiskowo-Sportowa Azoty"),
    ),
    "vb-std-ergo-arena": _pl(
        "Ergo Arena", "Ergo Arena", "Gdańsk", "格但斯克", 54.4264, 18.5806, 2010, 11409,
        "Ergo Arena straddles the Gdańsk–Sopot border and hosts Trefl Gdańsk. It opened in 2010 with 11,409 seats.",
        "橫跨格但斯克與索波特市界的Ergo Arena是Trefl的主場，2010年啟用、11,409席。",
        ("pl", "Ergo Arena"),
    ),
    "vb-std-suwalki-arena": _pl(
        "Suwałki Arena", "Suwałki Arena", "Suwałki", "蘇瓦烏基", 54.0939, 22.9176, 2019, 2165,
        "Suwałki Arena beside the municipal stadium is the home of Ślepsk Malow. It opened in 2019 with 2,165 seats.",
        "緊鄰市立體育場的Suwałki Arena是Ślepsk的主場，2019年啟用、2,165席。",
        ("pl", "Suwałki Arena"),
    ),
    "vb-std-jastrzebie": _pl(
        "Jastrzębie-Zdrój Sports Hall", "Jastrzębie-Zdrój體育館", "Jastrzębie-Zdrój", "亞斯琴別", 49.9458, 18.5783, 2011, 3000,
        "The hall in Jastrzębie-Zdrój is where Lviv's Barkom play their Polish league games. The rebuilt arena opened in 2011 and seats 3,000.",
        "Jastrzębie-Zdrój體育館是利沃夫Barkom出戰波蘭聯賽的主場，改建新館2011年啟用、3,000席。",
        ("pl", "Hala Widowiskowo-Sportowa w Jastrzębiu-Zdroju"),
    ),
    "vb-std-arena-gorzow": _pl(
        "Arena Gorzów", "Arena Gorzów", "Gorzów Wielkopolski", "戈茹夫", 52.7444, 15.2167, 2023, 5050,
        "Arena Gorzów in Słowiański Park hosts the city's top-flight men. It opened in 2023 with 5,050 seats.",
        "Słowiański公園的Arena Gorzów是當地頂級男排主場，2023年啟用、5,050席。",
        ("pl", "Arena Gorzów"),
    ),
    "vb-std-chelm-mosir": _pl(
        "Chełm Municipal Sports Hall", "海烏姆市立體育館", "Chełm", "海烏姆", 51.1293, 23.4872, 2002, 1500,
        "Chełm's municipal hall in eastern Poland is the home of ChKS. It opened in 2002 with about 1,500 seats.",
        "波蘭東部的海烏姆市立體育館是ChKS的主場，2002年啟用、約1,500席。",
    ),
    "vb-std-hala-czestochowa": _pl(
        "DMD Arena Częstochowa", "琴斯托霍瓦DMD Arena", "Częstochowa", "琴斯托霍瓦", 50.8044, 19.1519, 2012, 7100,
        "Częstochowa's city arena, now DMD Arena, is the home of Norwid. It opened in 2012 and holds 7,100.",
        "現名DMD Arena的琴斯托霍瓦市立球館是Norwid的主場，2012年啟用、可容7,100人。",
        ("pl", "Hala Sportowa Częstochowa"),
    ),
    "vb-std-arena-katowice-hala": _pl(
        "Arena Katowice Sports Hall", "卡托維茲Arena Katowice體育館", "Katowice", "卡托維茲", 50.2517, 18.9765, 2025, 3002,
        "The sports hall of Arena Katowice is the new home of GKS Katowice's volleyball team. It opened in 2025 with 3,002 seats.",
        "Arena Katowice體育館是GKS卡托維茲排球隊的新主場，2025年啟用、3,002席。",
    ),
    "vb-std-bielsko-hala": _pl(
        "Bielsko-Biała Sports Hall", "別爾斯科-比亞瓦體育館", "Bielsko-Biała", "別爾斯科-比亞瓦", 49.7836, 19.0228, 2010, 3000,
        "The hall on Karbowa Street is the home of the BKS women. It opened in 2010 with 3,000 fixed seats.",
        "Karbowa街的球館是BKS女排的主場，2010年啟用、固定座位3,000席。",
        ("pl", "Hala Widowiskowo-Sportowa w Bielsku-Białej"),
    ),
    "vb-std-mielec-mosir": _pl(
        "MOSiR Hall Mielec", "梅萊茨市立體育館", "Mielec", "梅萊茨", 50.2998, 21.4346, 2023, 3000,
        "Mielec's new MOSiR hall on Solskiego Street is the home of the Stal women. It opened in 2023 with more than 3,000 seats.",
        "Solskiego街的梅萊茨新市立體育館是Stal女排主場，2023年啟用、逾3,000席。",
    ),
    "vb-std-sport-arena-lodz": _pl(
        "Sport Arena Łódź", "羅茲Sport Arena", "Łódź", "羅茲", 51.7586, 19.4242, 2018, 3017,
        "Łódź Sport Arena is shared by the city's two women's powers, ŁKS and Budowlani. It opened in 2018 and holds 3,017.",
        "羅茲Sport Arena由ŁKS與Budowlani兩支女排勁旅共用，2018年啟用、3,017席。",
        ("pl", "Sport Arena Łódź im. Józefa Żylińskiego"),
    ),
    "vb-std-enea-arena-szczecin": _pl(
        "Enea Arena Szczecin", "什切青Enea Arena", "Szczecin", "什切青", 53.4576, 14.4949, 2014, 5055,
        "Enea Arena in Szczecin is where Chemik Police play their home matches. It opened in 2014 with 5,055 seats.",
        "什切青的Enea Arena是Chemik Police的主場，2014年啟用、5,055席。",
        ("pl", "Enea Arena"),
    ),
    "vb-std-luczniczka": _pl(
        "Łuczniczka Hall", "彼得哥什Łuczniczka體育館", "Bydgoszcz", "彼得哥什", 53.1194, 18.0258, 2002, 6878,
        "Łuczniczka, named for the city's archer statue, is the home of Pałac Bydgoszcz. It opened in 2002 and holds about 6,878.",
        "以城市女弓箭手雕像命名的Łuczniczka是Pałac的主場，2002年啟用、約6,878人。",
        ("pl", "Hala Sportowo-Widowiskowa Immobile Łuczniczka"),
    ),
    "vb-std-radom-rcs": _pl(
        "Enea Radom Sports Centre", "拉多姆Enea體育中心", "Radom", "拉多姆", 51.4091, 21.1715, 2021, 5029,
        "The Radom Sports Centre arena on Struga Street is the home of Radomka. It opened in 2021 and holds 5,029.",
        "Struga街的拉多姆體育中心是Radomka的主場，2021年啟用、可容5,029人。",
        ("en", "Radomskie Centrum Sportu"),
    ),
    "vb-std-arena-kalisz": _pl(
        "Arena Kalisz", "Arena Kalisz", "Kalisz", "卡利什", 51.7488, 18.0511, 2006, 3164,
        "Arena Kalisz is the home of the MKS Kalisz women. It opened in 2006 with 3,164 seats.",
        "Arena Kalisz是MKS卡利什女排主場，2006年啟用、3,164席。",
        ("pl", "Arena Kalisz"),
    ),
    "vb-std-mogilno-hala": _pl(
        "Mogilno Sports Hall", "莫吉爾諾體育館", "Mogilno", "莫吉爾諾", 52.6631, 17.9654, 2012, 920,
        "Mogilno's 920-seat town hall is the home of Sokół in the top women's league. It opened in 2012.",
        "920席的莫吉爾諾鎮立球館是Sokół角逐頂級女排的主場，2012年啟用。",
    ),
    "vb-std-stegu-arena": _pl(
        "Stegu Arena", "奧波萊Stegu Arena", "Opole", "奧波萊", 50.6778, 17.9383, 1968, 4000,
        "Stegu Arena, Opole's round hall once called Okrąglak, hosts UNI Opole. It opened in 1968 and holds up to 4,000.",
        "圓形的Stegu Arena（舊稱Okrąglak）是UNI奧波萊的主場，1968年啟用、最多4,000人。",
        ("pl", "Stegu Arena"),
    ),
    "vb-std-hala-orbita": _pl(
        "Orbita Hall", "弗羅茨瓦夫Orbita體育館", "Wrocław", "弗羅茨瓦夫", 51.1325, 16.9869, 2004, 3000,
        "Orbita in Wrocław is the home of #VolleyWrocław. The large hall opened in 2004 and seats about 3,000.",
        "弗羅茨瓦夫的Orbita是VolleyWrocław的主場，大館2004年啟用、約3,000席。",
        ("pl", "Hala „Orbita”"),
    ),
}


_BRAZIL_VENUES = {
    "vb-std-raul-belem": _brz(
        "Ginásio Raul Belém", "Raul Belém體育館", "Monte Carmelo", "蒙特卡梅洛", -18.7411, -47.4938, None, 900,
        "The Raul Belém gym, formerly the Vila Nova gym, is home to Monte Carmelo's Superliga side. It is a small hall of about 900 seats.",
        "Raul Belém體育館（舊稱Vila Nova球館）是蒙特卡梅洛超級聯賽球隊主場，約900席的小型球館。",
    ),
    "vb-std-arena-puc-minas": _brz(
        "Arena PUC Minas", "Arena PUC Minas", "Belo Horizonte", "貝洛奧里藏特", -19.9352, -43.9410, 2001, 3400,
        "Arena PUC Minas at Minas Tênis Clube, formerly Arena UniBH, hosts both the Itambé and Gerdau Minas volleyball teams. It opened in 2001 and holds about 3,400.",
        "米納斯網球俱樂部的Arena PUC Minas（舊稱Arena UniBH）是米納斯男女排共同主場，2001年啟用、約3,400席。",
    ),
    "vb-std-tancredo-neves": _brz(
        "Ginásio Tancredo Neves", "Tancredo Neves體育館", "Montes Claros", "蒙蒂斯克拉魯斯", -16.7255, -43.8426, None, 6000,
        "The Tancredo Neves gym is the home of Montes Claros volleyball in northern Minas Gerais. It holds about 6,000.",
        "Tancredo Neves體育館是米納斯吉拉斯北部蒙蒂斯克拉魯斯男排的主場，約可容6,000人。",
    ),
    "vb-std-paulo-sarasate": _brz(
        "Ginásio Paulo Sarasate", "Paulo Sarasate體育館", "Fortaleza", "福塔雷薩", -3.7375, -38.5153, 1971, 8822,
        "Paulo Sarasate gymnasium in Fortaleza is the home of Norde Vôlei. It opened in 1971 and holds 8,822.",
        "福塔雷薩的Paulo Sarasate體育館是Norde男排主場，1971年啟用、可容8,822人。",
        ("pt", "Ginásio Paulo Sarasate"),
    ),
    "vb-std-utc-uberlandia": _brz(
        "Ginásio UTC Homero Santos", "UTC Homero Santos體育館", "Uberlândia", "烏貝蘭迪亞", -18.9175, -48.2815, 1970, 2200,
        "The UTC Homero Santos gym in central Uberlândia hosts both Praia Clube teams. It opened in 1970 and seats 2,200.",
        "烏貝蘭迪亞市中心的UTC體育館是普拉亞男女排的主場，1970年啟用、2,200席。",
    ),
    "vb-std-riacho": _brz(
        "Ginásio do Riacho", "Riacho體育館", "Contagem", "孔塔任", -19.9499, -44.0618, None, 2000,
        "The Riacho gym in Contagem, next to Belo Horizonte, is the home of Sada Cruzeiro. It holds about 2,000.",
        "緊鄰貝洛奧里藏特的孔塔任Riacho體育館是薩達克魯塞羅的主場，約2,000席。",
        ("pt", "Ginásio Poliesportivo do Riacho"),
    ),
    "vb-std-goiania-arena": _brz(
        "Goiânia Arena", "戈亞尼亞Arena", "Goiânia", "戈亞尼亞", -16.6978, -49.2322, 2002, 11333,
        "Goiânia Arena is the home of Saneago Goiás. The state arena opened in 2002 and holds 11,333.",
        "戈亞尼亞Arena是戈亞斯男排主場，州立大型球館2002年啟用、可容11,333人。",
        ("pt", "Goiânia Arena"),
    ),
    "vb-std-paulo-skaf": _brz(
        "Ginásio Paulo Skaf", "Paulo Skaf體育館", "Bauru", "包魯", -22.3147, -49.0438, 2021, 5000,
        "Ginásio Paulo Skaf at the Sesi Horto school serves both Sesi Bauru teams. It opened in 2021 with room for 5,000.",
        "Sesi Horto校園內的Paulo Skaf體育館是包魯Sesi男女排的主場，2021年啟用、可容5,000人。",
        ("pt", "Ginásio Paulo Skaf"),
    ),
    "vb-std-farma-conde": _brz(
        "Farma Conde Arena", "Farma Conde Arena", "São José dos Campos", "聖若澤杜斯坎普斯", -23.2178, -45.9181, 2022, 5000,
        "Farma Conde Arena is the home of the São José men in the Paraíba valley. It opened in 2022 and holds 5,000.",
        "Farma Conde Arena是聖若澤男排主場，2022年啟用、可容5,000人。",
        ("pt", "Farma Conde Arena"),
    ),
    "vb-std-arena-suzano": _brz(
        "Arena Suzano", "Arena Suzano", "Suzano", "蘇扎諾", -23.5324, -46.3239, 2018, 4000,
        "Arena Suzano in the Max Feffer park is the home of Suzano Vôlei. It opened in 2018 with 4,000 seats.",
        "Max Feffer公園內的Arena Suzano是蘇扎諾男排主場，2018年啟用、4,000席。",
    ),
    "vb-std-ponte-grande": _brz(
        "Ginásio Ponte Grande", "Ponte Grande體育館", "Guarulhos", "瓜魯柳斯", -23.5032, -46.5488, None, None,
        "The Ponte Grande gym, officially Arnaldo José Celeste, is the home of Vôlei Guarulhos. It belongs to a municipal sports complex on Avenida Fanganielo.",
        "Ponte Grande體育館（正式名稱Arnaldo José Celeste）屬市立運動園區，是瓜魯柳斯男排主場。",
    ),
    "vb-std-taquaral": _brz(
        "Ginásio do Taquaral", "Taquaral體育館", "Campinas", "坎皮納斯", -22.8769, -47.0570, 1957, 2600,
        "The Taquaral gym in Campinas is the home of Vôlei Renata. It was inaugurated in 1957 and seats about 2,600.",
        "坎皮納斯的Taquaral體育館是Vôlei Renata主場，1957年啟用、約2,600席。",
        ("pt", "Ginásio de Esportes Engenheiro Alberto Jordano Pereira Ribeiro"),
    ),
    "vb-std-arena-brusque": _brz(
        "Arena Brusque", "Arena Brusque", "Brusque", "布魯斯基", -27.0974, -48.9068, 2005, 4250,
        "Arena Brusque is the home arena of Abel in Santa Catarina. It opened in 2005 and holds 4,250.",
        "Arena Brusque是聖卡塔琳娜州布魯斯基Abel女排的主場，2005年啟用、可容4,250人。",
    ),
    "vb-std-jose-correa": _brz(
        "Ginásio José Corrêa", "José Corrêa體育館", "Barueri", "巴魯埃里", -23.5069, -46.8683, 2004, 5000,
        "José Corrêa gymnasium is the home of Paulistano Barueri. It opened in 2004 with about 5,000 seats.",
        "José Corrêa體育館是Paulistano巴魯埃里女排主場，2004年啟用、約5,000席。",
        ("pt", "Ginásio Poliesportivo José Corrêa"),
    ),
    "vb-std-mackenzie": _brz(
        "Ginásio do Mackenzie", "Mackenzie俱樂部球館", "Belo Horizonte", "貝洛奧里藏特", -19.9435, -43.9391, 1970, 900,
        "The Mackenzie club gym in Santo Antônio is home to Batavo Mackenzie. It opened in 1970 and holds about 900.",
        "Santo Antônio區的Mackenzie俱樂部球館是Batavo Mackenzie主場，1970年啟用、約900席。",
    ),
    "vb-std-sesi-taguatinga": _brz(
        "Ginásio do Sesi Taguatinga", "Sesi Taguatinga體育館", "Brasília", "巴西利亞", -15.8137, -48.0740, 1976, 1280,
        "The Sesi gym in Taguatinga is the home of Brasília Vôlei. It opened in 1976 with 1,280 seats.",
        "Taguatinga的Sesi體育館是巴西利亞女排主場，1976年啟用、1,280席。",
    ),
    "vb-std-hebraica": _brz(
        "Hebraica Rio Gymnasium", "里約Hebraica體育館", "Rio de Janeiro", "里約熱內盧", -22.9358, -43.1898, None, 1000,
        "The Hebraica club gym in Laranjeiras is Fluminense's volleyball home. It holds about 1,000.",
        "Laranjeiras區的Hebraica俱樂部球館是弗魯米嫩塞排球主場，約1,000席。",
    ),
    "vb-std-liberatti": _brz(
        "Ginásio José Liberatti", "José Liberatti體育館", "Osasco", "奧薩斯庫", -23.5237, -46.7718, None, 4500,
        "José Liberatti gymnasium in Presidente Altino is the home of Osasco's women. It holds about 4,500.",
        "Presidente Altino區的José Liberatti體育館是奧薩斯庫女排主場，約可容4,500人。",
        ("pt", "Ginásio Professor José Liberatti"),
    ),
    "vb-std-villaboim": _brz(
        "Ginásio Henrique Villaboim", "Henrique Villaboim體育館", "São Paulo", "聖保羅", -23.5821, -46.6912, None, 850,
        "Henrique Villaboim gym at Esporte Clube Pinheiros is the home of the Pinheiros women. It seats about 850.",
        "皮涅羅斯體育會內的Henrique Villaboim球館是皮涅羅斯女排主場，約850席。",
        ("pt", "Ginásio Poliesportivo Henrique Villaboim"),
    ),
    "vb-std-tijuca": _brz(
        "Ginásio do Tijuca Tênis Clube", "Tijuca網球俱樂部球館", "Rio de Janeiro", "里約熱內盧", -22.9276, -43.2343, 1956, 2000,
        "The Tijuca Tênis Clube gym is the Rio home of Sesc RJ Flamengo. It opened in 1956 and holds about 2,000.",
        "Tijuca網球俱樂部球館是里約Sesc弗拉門戈的主場，1956年啟用、約2,000席。",
        ("pt", "Ginásio do Tijuca Tênis Clube"),
    ),
    "vb-std-moringao": _brz(
        "Ginásio Moringão", "Moringão體育館", "Londrina", "隆德里納", -23.3211, -51.1639, 1972, 7500,
        "Moringão, officially the Professor Darcy Cortez gymnasium, is the home of Sancor Londrina. It opened in 1972 and holds about 7,500.",
        "Moringão（正式名稱Darcy Cortez教授體育館）是隆德里納女排主場，1972年啟用、約7,500人。",
        ("pt", "Ginásio de Esportes Professor Darcy Cortez"),
    ),
}


_KOREA_VENUES = {
    "vb-std-gyeyang": _kor(
        "Gyeyang Gymnasium", "桂陽體育館", "Incheon", "仁川", 37.5325, 126.7496, 2013, 4270,
        "Gyeyang Gymnasium in northern Incheon is the home of the Korean Air Jumbos. It opened in 2013 with 4,270 seats.",
        "仁川北部的桂陽體育館是大韓航空Jumbos的主場，2013年啟用、4,270席。",
        ("ko", "계양체육관"),
    ),
    "vb-std-yugwansun": _kor(
        "Yu Gwan-sun Gymnasium", "柳寬順體育館", "Cheonan", "天安", 36.8209, 127.1142, 2001, 5482,
        "Cheonan's Yu Gwan-sun Gymnasium, named for the independence activist, is the home of Hyundai Capital. It opened in 2001 and seats 5,482.",
        "以獨立運動家柳寬順命名的天安柳寬順體育館是現代資本的主場，2001年啟用、5,482席。",
        ("ko", "유관순체육관"),
    ),
    "vb-std-jangchung": _kor(
        "Jangchung Arena", "首爾獎忠體育館", "Seoul", "首爾", 37.5581, 127.0067, 1963, 4507,
        "Jangchung Arena, Korea's first indoor arena, is shared by Woori Card and GS Caltex. It opened in 1963 and seats 4,507.",
        "韓國第一座室內體育館獎忠體育館由友利卡與GS加德士共用，1963年啟用、4,507席。",
        ("ko", "장충체육관"),
    ),
    "vb-std-icheung": _kor(
        "Icheung Sports Center Gym", "平澤二忠文化體育中心體育館", "Pyeongtaek", "平澤", 37.0668, 127.0731, 2003, 1757,
        "The Icheung gym in Pyeongtaek is the temporary home of KB Insurance Stars. It opened in 2003 with 1,757 seats.",
        "平澤二忠文化體育中心體育館是KB損害保險Stars的臨時主場，2003年啟用、1,757席。",
        ("ko", "이충문화체육센터 실내체육관"),
    ),
    "vb-std-suwon": _kor(
        "Suwon Gymnasium", "水原體育館", "Suwon", "水原", 37.2984, 127.0091, 1984, 5145,
        "Suwon Gymnasium is shared by the KEPCO men and Hyundai E&C women. It opened in 1984 and holds 5,145.",
        "水原體育館由韓國電力男排與現代建設女排共用，1984年啟用、可容5,145人。",
        ("ko", "수원체육관"),
    ),
    "vb-std-busan-gangseo": _kor(
        "Busan Gangseo Gymnasium", "釜山江西體育館", "Busan", "釜山", 35.2094, 128.9716, 2002, 4338,
        "Gangseo Gymnasium is the new Busan home of OK Savings Bank. It was completed in 2002 with 4,338 seats.",
        "江西體育館是OK儲蓄銀行遷至釜山後的主場，2002年落成、4,338席。",
    ),
    "vb-std-chungmu": _kor(
        "Chungmu Gymnasium", "大田忠武體育館", "Daejeon", "大田", 36.3180, 127.4305, 1971, 4475,
        "Chungmu Gymnasium in Daejeon hosts Samsung Fire and JungKwanJang. The domed hall opened in 1971 and holds 4,475 seats.",
        "大田忠武體育館是三星火災與正官庄的共同主場，圓頂球館1971年啟用、4,475席。",
        ("ko", "충무체육관"),
    ),
    "vb-std-gimcheon": _kor(
        "Gimcheon Indoor Gymnasium", "金泉室內體育館", "Gimcheon", "金泉", 36.1434, 128.0868, 2005, 4717,
        "Gimcheon Indoor Gymnasium is the home of the Hi-pass women. It opened in 2005 and seats 4,717.",
        "金泉室內體育館是韓國道路公社Hi-pass的主場，2005年啟用、4,717席。",
        ("ko", "김천실내체육관"),
    ),
    "vb-std-samsan": _kor(
        "Samsan World Gymnasium", "仁川三山世界體育館", "Incheon", "仁川", 37.5077, 126.7376, 2006, 7140,
        "Samsan World Gymnasium in Bupyeong is the home of Heungkuk Life Pink Spiders. It opened in 2006 and seats 7,140.",
        "富平區的三山世界體育館是興國生命Pink Spiders的主場，2006年啟用、7,140席。",
        ("ko", "인천삼산월드체육관"),
    ),
    "vb-std-hwaseong": _kor(
        "Hwaseong Indoor Gymnasium", "華城室內體育館", "Hwaseong", "華城", 37.1376, 126.9248, 2011, 5152,
        "Hwaseong Indoor Gymnasium is the home of the IBK Altos. It opened in 2011 and holds 5,152.",
        "華城室內體育館是IBK企業銀行Altos的主場，2011年啟用、可容5,152人。",
        ("ko", "화성실내체육관"),
    ),
    "vb-std-yeomju": _kor(
        "Yeomju Gymnasium", "光州念珠綜合體育館", "Gwangju", "光州", 35.1353, 126.8788, 1987, 9100,
        "Yeomju Gymnasium is the Gwangju home of SOOP SOOPers. It opened in 1987 and holds 9,100.",
        "念珠綜合體育館是光州SOOP SOOPers的主場，1987年啟用、可容9,100人。",
        ("ko", "염주종합체육관"),
    ),
}


STADIUMS = {
    **_TAIWAN_VENUES,
    **_JAPAN_VENUES,
    **_ITALY_VENUES,
    **_TURKEY_VENUES,
    **_POLAND_VENUES,
    **_BRAZIL_VENUES,
    **_KOREA_VENUES,
}
