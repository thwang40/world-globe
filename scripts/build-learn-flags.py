#!/usr/bin/env python3
"""Write local flag origin and symbolism for all Learn countries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# origin, originZh, symbols, symbolsZh
FLAGS = {}

def add(cid, origin, origin_zh, symbols, symbols_zh):
    FLAGS[cid] = {
        "origin": origin,
        "originZh": origin_zh,
        "symbols": symbols,
        "symbolsZh": symbols_zh,
    }

add("JP", "Japan’s white flag with a red disc is the Hinomaru. A sun banner was used for centuries, and the modern national flag was formally adopted in 1999, confirming a design long treated as the national emblem.",
    "日本的白底紅日旗稱為日之丸。太陽旗幟使用了數百年，現行國旗在 1999 年正式立法確認，把早已作為國家象徵的設計寫進法律。",
    "The red circle is the sun, a core image in Japanese myth and the imperial tradition. The white field stands for honesty and purity.",
    "紅色圓形象徵太陽，是日本神話與皇室傳統的核心意象。白色旗面代表誠實與純潔。")
add("BR", "Brazil’s current flag was adopted on 19 November 1889, four days after the republic replaced the empire. The imperial arms were removed and the starry sky was added.",
    "巴西現行國旗在 1889 年 11 月 19 日採用，就在共和取代帝制四天後。帝國徽章被拿掉，並加上星空圖案。",
    "Green recalls the forests, yellow the mineral wealth, and the blue globe shows the sky over Rio on the night of the republic, with stars for the states and the motto Ordem e Progresso.",
    "綠色象徵森林，黃色象徵礦產財富；藍色天球描繪共和之夜裡約上空，星星代表各州，並寫著「秩序與進步」。")
add("ID", "Indonesia’s red-and-white flag, Sang Saka Merah Putih, was raised on 17 August 1945 when independence was proclaimed. The bicolor draws on older Nusantara banners.",
    "印尼紅白旗「聖紅白旗」在 1945 年 8 月 17 日宣布獨立時升起。這組雙色承襲更早的努山塔拉旗幟。",
    "Red stands for courage and the white for purity. The simple pair is treated as a sacred national emblem.",
    "紅色代表勇氣，白色代表純潔。這組簡潔雙色被視為神聖的國家象徵。")
add("TW", "The flag of the Republic of China, commonly called Blue Sky, White Sun, and a Wholly Red Earth in Taiwan, was designed by Lu Haodong and adopted in its current form in 1928.",
    "中華民國國旗在台灣通稱青天白日滿地紅，由陸皓東設計，現行樣式於 1928 年採用。",
    "The red field stands for the people and the sacrifices of revolution, the blue canton for liberty and nationalism, and the white sun with twelve rays for progress and the twelve traditional hours.",
    "紅地代表人民與革命犧牲，青天代表自由與民族，十二道光芒的白日代表進步與傳統十二時辰。")
add("US", "The Stars and Stripes grew from the 1777 Flag Resolution. The current 50-star flag was adopted on 4 July 1960 after Hawaii became a state.",
    "星條旗源自 1777 年的旗幟決議。現行 50 星旗在夏威夷成為一州後，於 1960 年 7 月 4 日採用。",
    "Thirteen stripes recall the original colonies. Fifty stars stand for the states. Red is often read as valor, white as purity, and blue as vigilance and justice.",
    "十三道條紋紀念最初十三州，五十顆星代表各州。紅色常被理解為勇氣，白色為純潔，藍色為警醒與正義。")
add("GB", "The Union Flag combines the crosses of England, Scotland, and Ireland. The present design dates from 1801, after the union with Ireland.",
    "英國國旗結合英格蘭、蘇格蘭與愛爾蘭的十字。現行圖案定於 1801 年，也就是與愛爾蘭合併之後。",
    "The red upright cross is Saint George for England, the white saltire Saint Andrew for Scotland, and the red saltire Saint Patrick for Ireland.",
    "紅色正十字是英格蘭的聖喬治十字，白色斜十字是蘇格蘭的聖安德魯十字，紅色斜十字是愛爾蘭的聖派翠克十字。")
add("FR", "The French tricolour took shape in the Revolution and became the lasting national flag after 1794, later restored in 1830.",
    "法國三色旗在大革命期間成形，1794 年後成為穩定的國旗，1830 年再度恢復使用。",
    "Blue and red are traditional Paris colours, and white was linked with the monarchy and later with the nation. Together they are read as liberty, equality, and civic unity.",
    "藍與紅是巴黎傳統色，白色曾連結王室，後來也代表國家。三色合在一起，常被理解為自由、平等與公民團結。")
add("DE", "Germany’s black-red-gold tricolour comes from the 19th-century liberal and unification movements. It was restored as the federal flag in 1949.",
    "德國黑紅金三色旗來自 19 世紀的自由與統一運動，1949 年恢復為聯邦國旗。",
    "The three bands are read as unity and freedom. Black, red, and gold became the democratic colours of modern Germany.",
    "三道色帶常被理解為統一與自由。黑、紅、金成為現代德國的民主色彩。")
add("IT", "Italy’s green-white-red flag was inspired by the French tricolour and adopted by Cisalpine and later national governments. The republic confirmed it in 1946–48.",
    "義大利綠白紅旗受法國三色旗啟發，先由奇薩爾皮尼等政權使用，共和國在 1946 至 1948 年間確認為國旗。",
    "A popular reading links green with hills and plains, white with snowy peaks, and red with the blood of independence struggles.",
    "常見說法把綠色連到丘陵與平原，白色連到雪峰，紅色連到獨立鬥爭中的犧牲。")
add("ES", "Spain’s red-yellow-red flag was adopted for the navy in 1785 and later became the national flag. The constitutional monarchy restored this design after earlier republican variants.",
    "西班牙紅黃紅旗在 1785 年先用於海軍，後來成為國旗。君主立憲恢復後，沿用這組設計，而非較早的共和變體。",
    "Red and gold come from the arms of Castile and Aragon. The central stripe is twice as wide as the outer bands.",
    "紅與金來自卡斯提亞與阿拉貢紋章。中央色帶寬度是上下兩道的兩倍。")
add("CN", "The five-star red flag of the People’s Republic of China was adopted on 1 October 1949.",
    "中華人民共和國的五星紅旗於 1949 年 10 月 1 日採用。",
    "The red field stands for revolution. The large star represents the Communist Party, and the four smaller stars the people united around it.",
    "紅色旗面代表革命。大星象徵中國共產黨，四顆小星象徵團結在其周圍的人民。")
add("KR", "South Korea’s Taegeukgi was used by reformers in the late 19th century and confirmed as the national flag of the republic.",
    "南韓太極旗在 19 世紀末由改革派使用，後來確認為共和國國旗。",
    "The white field stands for peace. The red-and-blue taegeuk is cosmic balance, and the four black trigrams mark heaven, earth, water, and fire.",
    "白色旗面代表和平。紅藍太極象徵宇宙平衡，四組黑色卦象分別代表天、地、水、火。")
add("KP", "North Korea adopted its red flag with a blue-white-blue frame and a red star in a white disc in 1948.",
    "北韓在 1948 年採用紅旗，上下為藍白藍邊，中央白圓內有紅星。",
    "Red stands for revolutionary patriotism, the star for communist ideals, and the blue stripes for sovereignty and peace.",
    "紅色代表革命愛國，紅星代表共產理想，藍色條紋代表主權與和平。")
add("IN", "India’s saffron-white-green flag with the navy Ashoka Chakra was adopted on 22 July 1947, just before independence.",
    "印度橘白綠三色旗加上海軍藍阿育王法輪，於 1947 年 7 月 22 日、獨立前夕採用。",
    "Saffron is courage and sacrifice, white peace and truth, and green faith and fertility. The 24-spoke wheel is dharma and forward motion.",
    "橘紅代表勇氣與犧牲，白色代表和平與真理，綠色代表信念與豐饒。二十四輻法輪象徵正法與前進。")
add("TH", "Thailand’s Trairanga, the red-white-blue-white-red flag, was adopted in 1917 under King Vajiravudh.",
    "泰國紅白藍白紅的三色旗，於 1917 年拉瑪六世時期採用。",
    "Red stands for the nation and the people’s blood, white for religion, and the wider blue band for the monarchy.",
    "紅色代表國家與人民，白色代表宗教，較寬的藍色代表王室。")
add("VN", "Vietnam’s red flag with a yellow star was used by revolutionary forces and adopted as the national flag of the reunified country in 1976.",
    "越南紅底黃星旗先由革命力量使用，1976 年統一後成為全國國旗。",
    "The red field stands for revolution and the five-pointed star for the unity of workers, peasants, soldiers, intellectuals, and youth.",
    "紅色旗面代表革命，五角星代表工人、農民、軍人、知識分子與青年的團結。")
add("MY", "Malaysia’s Jalur Gemilang, with 14 stripes and a star-and-crescent canton, was adopted in 1963 when the federation took its present form, adapting the 1950 Malayan flag.",
    "馬來西亞「輝煌條紋旗」有十四道條紋與星月旗角，1963 年聯邦成形時採用，並沿用 1950 年馬來亞旗的基礎。",
    "Fourteen stripes and the 14-point star stand for the states and federal territories. The crescent is Islam, blue is unity, yellow is royal sovereignty, and red and white are courage and purity.",
    "十四道條紋與十四角星代表各州與聯邦直轄區。新月代表伊斯蘭，藍色代表團結，黃色代表王室主權，紅白代表勇氣與純潔。")
add("SG", "Singapore’s red-and-white flag with a crescent and five stars was adopted on 3 December 1959, before full independence.",
    "新加坡紅白旗加上新月與五星，於 1959 年 12 月 3 日採用，早於完全獨立。",
    "Red is universal brotherhood, white is purity. The crescent marks a young nation, and the five stars stand for democracy, peace, progress, justice, and equality.",
    "紅色代表四海一家，白色代表純潔。新月象徵年輕國家，五星代表民主、和平、進步、公正與平等。")
add("PH", "The Philippine flag was first raised in 1898. The current design, with an eight-ray sun and three stars, was reaffirmed after independence.",
    "菲律賓國旗最早在 1898 年升起。現行有八道光芒太陽與三顆星的設計，在獨立後再次確認。",
    "Blue and red can swap places in war. The sun’s eight rays recall provinces that first rose in revolt, and the three stars mark Luzon, Visayas, and Mindanao.",
    "戰時可把藍紅位置對調。太陽的八道光芒紀念最早起事的省份，三顆星代表呂宋、米沙鄢與民答那峨。")
add("AU", "Australia’s blue ensign with the Union Jack, Commonwealth Star, and Southern Cross was chosen after federation and formally proclaimed in 1903.",
    "澳洲藍船旗包含英國國旗、聯邦星與南十字，聯邦成立後選定，並於 1903 年正式公布。",
    "The Union Jack recalls British heritage, the seven-point star the states and territories, and the Southern Cross Australia’s place in the southern sky.",
    "英國國旗紀念不列顛淵源，七角星代表各州與領地，南十字象徵澳洲在南天的位置。")
add("NZ", "New Zealand’s flag keeps the Union Jack and four red stars of the Southern Cross. It was confirmed by law in 1902.",
    "紐西蘭國旗保留英國國旗與南十字的四顆紅星，1902 年以法律確認。",
    "The Union Jack marks historic ties, the blue field the Pacific, and the stars New Zealand’s southern location.",
    "英國國旗標示歷史連結，藍色旗面代表太平洋，星星代表紐西蘭位於南半球。")
add("CA", "Canada’s maple-leaf flag replaced the Red Ensign on 15 February 1965 after a national debate.",
    "加拿大楓葉旗在全國辯論後，於 1965 年 2 月 15 日取代舊的紅船旗。",
    "The red maple leaf is a long-standing Canadian emblem. Red and white became national colours in the 1920s.",
    "紅色楓葉是加拿大長久以來的象徵。紅與白在 1920 年代成為國家代表色。")
add("MX", "Mexico’s green-white-red flag with the eagle, snake, and cactus comes from the independence era and was standardized in its modern form in 1968.",
    "墨西哥綠白紅旗加上鷹、蛇與仙人掌，源自獨立時期，現代標準樣式於 1968 年定型。",
    "The coat of arms recalls the founding of Tenochtitlan. Green is hope, white unity, and red the blood of national heroes.",
    "國徽紀念特諾奇提特蘭的建立。綠色代表希望，白色代表團結，紅色代表民族英雄的鮮血。")
add("EG", "Egypt’s red-white-black flag with the golden Eagle of Saladin was adopted in 1984, continuing the Arab Liberation colours used since the 1950s.",
    "埃及紅白黑旗加上金色薩拉丁之鷹，於 1984 年採用，延續 1950 年代以來的阿拉伯解放色。",
    "Red recalls the struggle against occupation, white the peaceful 1952 revolution, and black the end of oppression. The eagle is strength.",
    "紅色紀念反佔領鬥爭，白色代表 1952 年的和平革命，黑色代表壓迫結束。老鷹象徵力量。")
add("MA", "Morocco’s red flag with a green pentagram was adopted in 1915 under the protectorate and kept after independence.",
    "摩洛哥紅旗加上綠色五角星，於 1915 年保護國時期採用，獨立後繼續使用。",
    "Red is linked to the Alaouite dynasty. The green seal of Solomon is a traditional protective emblem.",
    "紅色連結阿拉維王朝。綠色所羅門封印是傳統的護佑象徵。")
add("ZA", "South Africa’s six-colour flag was adopted on 27 April 1994, the day of the first democratic election.",
    "南非六色旗於 1994 年 4 月 27 日、首次民主選舉當天採用。",
    "The Y-shape is often read as convergence. Black, gold, green, red, white, and blue draw on earlier South African flags and a new shared identity.",
    "Y 字形常被理解為匯合。黑、金、綠、紅、白、藍取自南非舊旗，也代表新的共同認同。")
add("NG", "Nigeria’s green-white-green flag was adopted at independence in 1960, from a design by student Michael Taiwo Akinkunmi.",
    "奈及利亞綠白綠旗在 1960 年獨立時採用，設計者是學生 Michael Taiwo Akinkunmi。",
    "Green stands for agriculture and natural wealth, and white for peace and unity.",
    "綠色代表農業與自然財富，白色代表和平與團結。")
add("KE", "Kenya’s black-red-green flag with a Maasai shield and spears was adopted at independence on 12 December 1963.",
    "肯亞黑紅綠旗加上馬賽盾牌與長矛，於 1963 年 12 月 12 日獨立時採用。",
    "Black is the people, red the struggle for freedom, green the land, and white the fimbriations peace. The shield and spears stand for defence of freedom.",
    "黑色代表人民，紅色代表自由鬥爭，綠色代表土地，白色細邊代表和平。盾與矛象徵保衛自由。")
add("SA", "Saudi Arabia’s green flag with the shahada and sword took its modern form in the 1930s and was standardized later in the 20th century.",
    "沙烏地阿拉伯綠旗寫有清真言與寶劍，現代形式在 1930 年代形成，20 世紀後期再標準化。",
    "Green is a traditional Islamic colour. The inscription is the Islamic declaration of faith, and the sword stands for justice and strength.",
    "綠色是傳統伊斯蘭色彩。文字是伊斯蘭信仰宣言，寶劍代表公正與力量。")
add("TR", "Türkiye’s red flag with a white crescent and star was standardized in 1936, continuing an Ottoman design.",
    "土耳其紅旗加上白色新月與星，於 1936 年標準化，延續鄂圖曼時期的設計。",
    "The crescent and star are long-standing emblems in the region. Red is linked with the republic and national struggle.",
    "新月與星是這個區域長久的象徵。紅色連結共和國與民族奮鬥。")
add("GR", "Greece’s blue-and-white striped flag with a white cross was adopted during the War of Independence and confirmed in 1978.",
    "希臘藍白條紋旗加上白色十字，在獨立戰爭期間採用，並於 1978 年確認。",
    "Nine stripes are often linked to the syllables of Eleftheria, freedom. The cross marks Greek Orthodoxy, and blue and white the sea and sky.",
    "九道條紋常被連到「自由」一詞的音節。十字代表希臘東正教，藍白代表海與天。")
add("PT", "Portugal’s green-and-red flag with the armillary sphere and shield was adopted in 1911 after the monarchy ended.",
    "葡萄牙綠紅旗加上渾天儀與盾徽，於 1911 年君主制結束後採用。",
    "Green was a republican colour and red the older national colour. The armillary sphere recalls the Age of Discovery, and the shield the historic arms.",
    "綠色是共和色彩，紅色是更早的國家色。渾天儀紀念大航海時代，盾徽則是歷史紋章。")
add("NL", "The Dutch red-white-blue flag evolved from the Prince’s Flag of the revolt against Spain. The modern order of stripes was settled in the 17th to 20th centuries.",
    "荷蘭紅白藍旗從反抗西班牙的親王旗演變而來。現行條紋順序在 17 到 20 世紀間定型。",
    "The horizontal tricolour became a model for many later flags. Orange remains a royal colour used beside the national flag.",
    "這組橫條三色旗成為許多後來旗幟的範本。橙色仍是王室色，常與國旗一起出現。")
add("BE", "Belgium’s vertical black-yellow-red flag dates from the 1830 revolution and was fixed by decree in 1831.",
    "比利時垂直黑黃紅旗源自 1830 年革命，並於 1831 年以法令確定。",
    "The colours come from the arms of Brabant: black, gold, and red.",
    "顏色來自布拉邦紋章：黑、金與紅。")
add("CH", "Switzerland’s square red flag with a white cross grew from medieval banners and was confirmed as the federal flag in 1848 and by law in 1889.",
    "瑞士紅底白十字方旗源自中世紀旗幟，1848 年確認為聯邦旗，1889 年再以法律確定。",
    "The white cross on red is a historic Swiss emblem. The square shape is shared with the Vatican flag.",
    "紅底白十字是瑞士歷史象徵。正方形旗面與梵蒂岡國旗相同。")
add("AT", "Austria’s red-white-red flag is one of Europe’s oldest designs, linked to the Babenberg dukes, and was restored as the state flag in 1918 and 1945.",
    "奧地利紅白紅旗是歐洲最古老的設計之一，與巴本堡公爵有關，並在 1918 與 1945 年恢復為國旗。",
    "A legend ties the white band to a duke’s surcoat stained with blood, leaving a white stripe. The simple bands remain the national colours.",
    "傳說把白色橫帶連到公爵被血染紅的戰袍，留下一道白痕。這組簡潔色帶仍是國家代表色。")
add("SE", "Sweden’s blue flag with a yellow Nordic cross was used for centuries and legally defined in 1906.",
    "瑞典藍底黃色北歐十字旗使用了數百年，並於 1906 年以法律界定。",
    "Blue and yellow come from the national arms. The Nordic cross marks Sweden’s place among the Nordic countries.",
    "藍與黃來自國家紋章。北歐十字標示瑞典屬於北歐國家。")
add("NO", "Norway’s red flag with a blue Nordic cross outlined in white was adopted in 1821, during the union with Sweden, and kept after independence.",
    "挪威紅旗加上白邊藍十字，於 1821 年、仍與瑞典聯合時採用，獨立後繼續使用。",
    "The Nordic cross shows regional kinship. Red, white, and blue also echo ideals of liberty used in other European flags.",
    "北歐十字顯示區域親緣。紅白藍也呼應其他歐洲旗幟上的自由理想。")

# Remaining countries: concise origin + symbolism.
MORE = {
"AF": ("Afghanistan’s current black-red-green flag with a white emblem was adopted in 2013, restoring the 2004 design after earlier changes.", "阿富汗現行黑紅綠旗加上白色國徽，於 2013 年採用，恢復 2004 年的設計。", "Black recalls the past, red the struggle, and green prosperity and Islam. The mosque emblem names the shahada and the date of independence.", "黑色紀念過去，紅色代表奮鬥，綠色代表繁榮與伊斯蘭。清真寺國徽寫有清真言與獨立紀年。"),
"AL": ("Albania’s red flag with a black double-headed eagle comes from Skanderbeg’s banner and was restored as the national flag in 1992 and later standardized.", "阿爾巴尼亞紅底黑色雙頭鷹旗源自斯坎德培的旗幟，1992 年恢復為國旗，其後再標準化。", "The eagle is an ancient emblem of the Albanian lands. Red is the field of that historic banner.", "雙頭鷹是阿爾巴尼亞土地的古老象徵。紅色則是這面歷史旗幟的底色。"),
"DZ": ("Algeria’s green-and-white flag with a red crescent and star was used by the independence movement and adopted in 1962.", "阿爾及利亞綠白旗加上紅色新月與星，由獨立運動使用，並於 1962 年採用。", "Green is Islam and the land, white peace, and the crescent and star Islamic identity and the five pillars.", "綠色代表伊斯蘭與土地，白色代表和平，新月與星代表伊斯蘭認同與五功。"),
"AD": ("Andorra’s blue-yellow-red flag with the coat of arms was adopted in 1866 and later refined.", "安道爾藍黃紅旗加上國徽，於 1866 年採用，其後再修飾。", "The colours mix French and Spanish influences. The arms show the bishop of Urgell, the count of Foix, Catalonia, and Béarn.", "顏色混合法國與西班牙影響。國徽呈現烏赫爾主教、富瓦伯爵、加泰隆尼亞與貝阿恩。"),
"AO": ("Angola’s red-and-black flag with a yellow emblem was adopted at independence in 1975.", "安哥拉紅黑旗加上黃色國徽，於 1975 年獨立時採用。", "Red recalls the independence struggle, black Africa, and the emblem’s star, machete, and gear industry, farming, and armed struggle.", "紅色紀念獨立鬥爭，黑色代表非洲；國徽上的星、砍刀與齒輪代表工業、農業與武裝鬥爭。"),
"AG": ("Antigua and Barbuda’s flag with a rising sun was adopted at independence in 1981, designed by Sir Reginald Samuel.", "安地卡及巴布達帶有旭日的國旗，於 1981 年獨立時採用，由雷金納德·塞繆爾設計。", "The sun is a new beginning, blue hope, red the people’s energy, black African heritage, and white sand beaches.", "旭日代表新開始，藍色代表希望，紅色代表人民活力，黑色代表非洲淵源，白色代表沙灘。"),
"AR": ("Argentina’s light-blue and white flag was created by Manuel Belgrano in 1812 and later standardized with the Sun of May.", "阿根廷淺藍白旗由曼努埃爾·貝爾格拉諾在 1812 年創制，後來加上五月太陽並標準化。", "The sky-blue and white bands recall the sky and the cockades of the independence movement. The sun is the Inca sun and the May Revolution.", "天藍與白色條紋紀念天空與獨立運動的帽徽。太陽象徵印加太陽與五月革命。"),
"AM": ("Armenia restored its red-blue-orange tricolour in 1990, a design first used by the 1918 republic.", "亞美尼亞在 1990 年恢復紅藍橙三色旗，這組設計最早用於 1918 年的共和國。", "Red is the highland struggle, blue hope and the sky, and orange courage and the land’s harvest.", "紅色代表高原奮鬥，藍色代表希望與天空，橙色代表勇氣與土地收成。"),
"AZ": ("Azerbaijan’s blue-red-green flag with a white crescent and star was first adopted in 1918 and restored in 1991.", "亞塞拜然藍紅綠旗加上白色新月與星，最早於 1918 年採用，1991 年恢復。", "Blue is Turkic heritage, red progress, and green Islam. The crescent and star mark Turkic and Islamic identity.", "藍色代表突厥淵源，紅色代表進步，綠色代表伊斯蘭。新月與星標示突厥與伊斯蘭認同。"),
"BS": ("The Bahamas flag with a black triangle and aquamarine-gold-aquamarine bands was adopted at independence in 1973.", "巴哈馬黑三角加上海藍、金、海藍三帶旗，於 1973 年獨立時採用。", "Black is the people’s strength, aquamarine the sea, and gold the beaches and sun.", "黑色代表人民力量，海藍代表海洋，金色代表沙灘與陽光。"),
"BH": ("Bahrain’s red flag with a white serrated band was standardized in 2002 with five white points.", "巴林紅旗加上白色鋸齒帶，於 2002 年標準化為五個白色尖角。", "Red is a historic Gulf colour, and the white strip separates Bahrain’s flag from neighbouring plain red banners. The five points can recall the pillars of Islam.", "紅色是海灣歷史色彩，白色條帶把巴林旗與鄰近純紅旗區分開來。五個尖角也可紀念伊斯蘭五功。"),
"BD": ("Bangladesh’s green flag with a red disc was adopted in 1972 after independence, slightly adjusting the 1971 wartime flag.", "孟加拉綠旗加上紅色圓盤，於 1972 年獨立後採用，並微調 1971 年戰時旗。", "Green is the land and youth, and the red disc the rising sun of independence and the blood of the liberation war.", "綠色代表土地與青春，紅色圓盤代表獨立旭日與解放戰爭中的犧牲。"),
"BB": ("Barbados’ blue-gold-blue flag with a broken trident was adopted at independence in 1966, designed by Grantley Prescod.", "巴貝多藍金藍旗加上斷裂三叉戟，於 1966 年獨立時採用，由格蘭特利·普雷斯科特設計。", "Blue is sea and sky, gold the sand. The broken trident marks independence from colonial rule.", "藍色代表海與天，金色代表沙灘。斷裂的三叉戟象徵脫離殖民統治。"),
"BY": ("Belarus’ current red-and-green flag with a traditional ornament hoist was adopted in 2012, revising the 1995 design.", "白俄羅斯現行紅綠旗加上傳統紋樣旗桿側，於 2012 年採用，修訂 1995 年的設計。", "Red recalls wartime sacrifice and the historic banner, green the forests and hope, and the ornament national craft.", "紅色紀念戰時犧牲與歷史旗幟，綠色代表森林與希望，紋樣代表民族工藝。"),
"BZ": ("Belize’s blue flag with red stripes and the coat of arms was adopted at independence in 1981.", "貝里斯藍旗加上紅色條紋與國徽，於 1981 年獨立時採用。", "Blue and red recall the two main parties at independence. The arms show workers, a mahogany tree, and tools of the timber trade.", "藍與紅紀念獨立時的兩個主要政黨。國徽有工人、桃花心木與木材業工具。"),
"BJ": ("Benin’s green hoist with yellow and red bands was adopted in 1990, replacing the earlier revolutionary flag.", "貝南綠色旗桿側加上黃紅橫帶，於 1990 年採用，取代先前的革命旗。", "Green is hope and revival, yellow wealth, and red courage.", "綠色代表希望與復興，黃色代表財富，紅色代表勇氣。"),
"BT": ("Bhutan’s saffron-and-orange flag with a white dragon was standardized in 1969.", "不丹橘黃旗加上白龍，於 1969 年標準化。", "Saffron is the Buddhist monarchy, orange the civil tradition, and the druk the Thunder Dragon of the country’s name.", "橘紅代表佛教王權，橙色代表世俗傳統，白龍是國名中的雷龍。"),
"BO": ("Bolivia’s red-yellow-green flag was adopted in 1851. The Wiphala is also recognized as a national symbol.", "玻利維亞紅黃綠旗於 1851 年採用。彩虹方格旗也獲承認為國家象徵。", "Red is bravery, yellow mineral wealth, and green fertility and the land.", "紅色代表勇敢，黃色代表礦產財富，綠色代表豐饒與土地。"),
"BA": ("Bosnia and Herzegovina’s blue flag with a yellow triangle and white stars was adopted in 1998.", "波士尼亞與赫塞哥維納藍旗加上黃色三角與白星，於 1998 年採用。", "Blue and the stars evoke Europe. The triangle recalls the country’s shape and its three main communities.", "藍色與星星呼應歐洲。三角形象徵國土形狀與三個主要族群。"),
"BW": ("Botswana’s light-blue flag with a black-and-white central band was adopted at independence in 1966.", "波札那淺藍旗加上黑白中央帶，於 1966 年獨立時採用。", "Blue is water and rain, precious in a dry land. Black and white stand for racial harmony and the zebra.", "藍色代表在乾燥土地上珍貴的水與雨。黑白代表種族和諧與斑馬。"),
"BN": ("Brunei’s yellow flag with a white-and-black diagonal and the national crest was adopted in 1959.", "汶萊黃旗加上白黑斜帶與國徽，於 1959 年採用。", "Yellow is the sultan. The crest includes the parasol, wings, hands, and the national motto.", "黃色代表蘇丹。國徽包含華蓋、翅膀、雙手與國家格言。"),
"BG": ("Bulgaria’s white-green-red flag was adopted in 1878 and restored without the communist emblem in 1990.", "保加利亞白綠紅旗於 1878 年採用，1990 年去除共產徽章後恢復。", "White is peace, green the land and freedom, and red courage.", "白色代表和平，綠色代表土地與自由，紅色代表勇氣。"),
"BF": ("Burkina Faso’s red-and-green flag with a yellow star was adopted in 1984 when the country took its present name.", "布吉納法索紅綠旗加上黃星，於 1984 年改用現國名時採用。", "Red is revolution, green abundance, and the star the guiding light of the revolution.", "紅色代表革命，綠色代表豐饒，星星代表革命的指路明燈。"),
"BI": ("Burundi’s flag with a white saltire, red and green panels, and three stars was adopted in 1967.", "蒲隆地白斜十字加上紅綠區塊與三星的國旗，於 1967 年採用。", "Red is the struggle, green hope, and white peace. The three stars stand for unity, work, and progress, and the three ethnic communities.", "紅色代表鬥爭，綠色代表希望，白色代表和平。三星代表團結、勤勞與進步，也代表三個族群。"),
"KH": ("Cambodia restored the blue-red flag with a white Angkor Wat in 1993.", "柬埔寨在 1993 年恢復藍紅旗加上白色吳哥窟。", "Blue is the monarchy, red the nation, and Angkor Wat the country’s historic heart.", "藍色代表王室，紅色代表國家，吳哥窟代表國家的歷史核心。"),
"CM": ("Cameroon’s green-red-yellow flag with a yellow star was adopted in 1975, simplifying the earlier two-star design.", "喀麥隆綠紅黃旗加上黃星，於 1975 年採用，簡化先前的雙星設計。", "Green is the south and hope, red unity, yellow the north and the sun, and the star unity.", "綠色代表南方與希望，紅色代表團結，黃色代表北方與太陽，星星代表統一。"),
"CV": ("Cape Verde’s blue flag with white-red-white stripes and ten stars was adopted in 1992.", "維德角藍旗加上白紅白條紋與十星，於 1992 年採用。", "Blue is the ocean, the stripes the path of nation-building, and the ten stars the islands.", "藍色代表海洋，條紋代表建國之路，十星代表各島。"),
"CF": ("The Central African Republic flag with blue, white, green, yellow, and a red central stripe plus a star was adopted in 1958.", "中非共和國藍白綠黃旗加上中央紅帶與星星，於 1958 年採用。", "The four colours recall African unity and French ties, the red stripe sacrifice, and the star independence.", "四色紀念非洲團結與法國淵源，紅色代表犧牲，星星代表獨立。"),
"TD": ("Chad’s blue-yellow-red flag was adopted in 1959, close to Romania’s colours but with a darker blue.", "查德藍黃紅旗於 1959 年採用，接近羅馬尼亞配色，但藍色更深。", "Blue is the sky and hope, yellow the sun and desert, and red progress and sacrifice.", "藍色代表天空與希望，黃色代表太陽與沙漠，紅色代表進步與犧牲。"),
"CL": ("Chile’s white-and-red flag with a blue canton and white star was adopted in 1817.", "智利白紅旗加上藍色旗角與白星，於 1817 年採用。", "White is the Andes snow, red the blood of independence, blue the sky, and the star a guide to progress and honour.", "白色代表安地斯雪峰，紅色代表獨立犧牲，藍色代表天空，星星代表進步與榮譽的指引。"),
"CO": ("Colombia’s yellow-blue-red flag comes from Francisco de Miranda’s banner and was adopted in 1861.", "哥倫比亞黃藍紅旗源自弗朗西斯科·德米蘭達的旗幟，於 1861 年採用。", "Yellow is wealth and the sun, blue the seas and rivers, and red the blood of independence.", "黃色代表財富與太陽，藍色代表海洋與河流，紅色代表獨立犧牲。"),
"KM": ("The Comoros’ current flag with four stripes, a green triangle, crescent, and four stars was adopted in 2001.", "葛摩現行四色條紋旗加上綠色三角、新月與四星，於 2001 年採用。", "The four stars and stripes stand for the islands. Green and the crescent mark Islam, and the colours also recall the islands’ identities.", "四星與四道條紋代表各島。綠色與新月代表伊斯蘭，顏色也呼應各島認同。"),
"CG": ("The Republic of the Congo’s green-yellow-red diagonal flag was restored in 1991.", "剛果共和國綠黃紅斜帶旗於 1991 年恢復。", "Green is agriculture and forests, yellow friendship and nobility, and red the people’s spirit.", "綠色代表農業與森林，黃色代表友誼與高貴，紅色代表人民精神。"),
"CR": ("Costa Rica’s blue-white-red-white-blue flag was adopted in 1848, inspired in part by the French tricolour.", "哥斯大黎加藍白紅白藍旗於 1848 年採用，部分受法國三色旗啟發。", "Blue is the sky and opportunities, white peace and wisdom, and red the warmth of the people and the blood of sacrifice.", "藍色代表天空與機會，白色代表和平與智慧，紅色代表人民熱情與犧牲。"),
"HR": ("Croatia’s red-white-blue flag with the chequy arms was adopted in 1990.", "克羅埃西亞紅白藍旗加上方格國徽，於 1990 年採用。", "The pan-Slavic colours carry the historic red-and-white checkerboard of Croatia.", "泛斯拉夫色彩承載克羅埃西亞歷史上的紅白方格。"),
"CU": ("Cuba’s flag with a red triangle, white star, and blue-and-white stripes was designed in 1849 and adopted in 1902.", "古巴紅三角、白星與藍白條紋旗在 1849 年設計，1902 年採用。", "Three blue stripes are the old military departments, white strength of purpose, the triangle liberty and equality, and the star independence.", "三道藍紋代表舊軍區，白色代表意志，三角代表自由與平等，星星代表獨立。"),
"CY": ("Cyprus’ white flag with a copper-coloured island and olive branches was adopted in 1960.", "賽普勒斯白旗加上銅色島形與橄欖枝，於 1960 年採用。", "The island silhouette marks the country, copper its ancient name, and olive branches peace.", "島嶼輪廓代表國家，銅色呼應古代名稱，橄欖枝代表和平。"),
"CZ": ("Czechia kept the white-and-red flag with a blue triangle after the 1993 split, a design used since 1920.", "捷克在 1993 年分家後沿用白紅旗加上藍色三角，這組設計自 1920 年起使用。", "White and red come from Bohemia. The blue triangle was added to distinguish the flag from Poland’s.", "白與紅來自波希米亞。藍色三角是為了與波蘭旗區分而加上。"),
"CD": ("The DR Congo’s sky-blue flag with a red diagonal and yellow star was adopted in 2006, echoing an earlier independence-era design.", "剛果民主共和國天藍旗加上紅色斜帶與黃星，於 2006 年採用，呼應較早的獨立時期設計。", "Blue is peace and hope, red the martyrs, and the star a bright future and unity.", "藍色代表和平與希望，紅色代表烈士，星星代表光明未來與團結。"),
"DK": ("Denmark’s Dannebrog, a red flag with a white Nordic cross, is one of the oldest continuously used national flags, with a legend dating it to 1219.", "丹麥國旗丹麥布是紅底白色北歐十字，是持續使用最久的國旗之一，傳說可追溯到 1219 年。", "The white cross on red became the model for other Nordic cross flags.", "紅底白十字成為其他北歐十字旗的範本。"),
"DJ": ("Djibouti’s light-blue and green flag with a white triangle and red star was adopted at independence in 1977.", "吉布地淺藍綠旗加上白色三角與紅星，於 1977 年獨立時採用。", "Blue is the sea and sky, green the earth, white peace, and the star unity.", "藍色代表海與天，綠色代表大地，白色代表和平，星星代表團結。"),
"DM": ("Dominica’s green flag with a cross of yellow, black, and white and a red disc with a Sisserou parrot was adopted in 1978 and later refined.", "多米尼克綠旗加上黃黑白十字與紅圓中的帝鸚鵡，於 1978 年採用，其後再修飾。", "Green is the forest, the cross the Trinity and the island’s faiths, and the parrot a national bird. Ten stars mark the parishes.", "綠色代表森林，十字代表三位一體與島上信仰，鸚鵡是國鳥。十星代表各堂區。"),
"DO": ("The Dominican Republic flag with a white cross dividing blue and red quarters was adopted in 1844.", "多明尼加共和國白十字分隔藍紅四格的國旗，於 1844 年採用。", "Blue is liberty, red the blood of heroes, and the white cross salvation and the people’s faith. The arms sit at the centre.", "藍色代表自由，紅色代表英雄鮮血，白色十字代表救贖與人民信仰。中央是國徽。"),
"EC": ("Ecuador’s yellow-blue-red flag with the condor arms follows Gran Colombia colours and was standardized in 1900.", "厄瓜多黃藍紅旗加上神鷹國徽，沿用大哥倫比亞色彩，並於 1900 年標準化。", "Yellow is wealth and the sun, blue the sky and sea, and red the blood of patriots. The condor watches over the Andes.", "黃色代表財富與太陽，藍色代表天與海，紅色代表愛國者鮮血。神鷹俯瞰安地斯山。"),
"SV": ("El Salvador’s blue-white-blue flag with the coat of arms was adopted in 1912, restoring an older design.", "薩爾瓦多藍白藍旗加上國徽，於 1912 年採用，恢復較早的設計。", "Blue is the Pacific and sky, white peace. The arms show five volcanoes for the former United Provinces of Central America.", "藍色代表太平洋與天空，白色代表和平。國徽上的五座火山代表昔日中美洲聯合省。"),
"GQ": ("Equatorial Guinea’s green-white-red flag with a blue triangle and the coat of arms was adopted at independence in 1968.", "赤道幾內亞綠白紅旗加上藍色三角與國徽，於 1968 年獨立時採用。", "Green is natural wealth, white peace, red the struggle, and blue the sea. The silk-cotton tree recalls a historic meeting place.", "綠色代表自然財富，白色代表和平，紅色代表鬥爭，藍色代表海洋。木棉樹紀念歷史集會地。"),
"ER": ("Eritrea’s flag with a red triangle and green and blue fields was adopted at independence in 1993.", "厄利垂亞紅三角加上綠藍區塊的國旗，於 1993 年獨立時採用。", "Red is the struggle, green agriculture, blue the sea, and the olive wreath peace.", "紅色代表鬥爭，綠色代表農業，藍色代表海洋，橄欖環代表和平。"),
"EE": ("Estonia’s blue-black-white flag was adopted in 1918 and restored in 1990.", "愛沙尼亞藍黑白旗於 1918 年採用，1990 年恢復。", "Blue is the sky and sea, black the soil and past hardship, and white snow, purity, and hope.", "藍色代表天與海，黑色代表土地與過去的艱難，白色代表雪、純潔與希望。"),
"SZ": ("Eswatini’s flag with a Nguni shield, spears, and a staff was adopted in 1968.", "史瓦帝尼帶有恩古尼盾、長矛與權杖的國旗，於 1968 年採用。", "Blue is peace, yellow resources, and red the past battles. The shield and weapons stand for protection.", "藍色代表和平，黃色代表資源，紅色代表過去的戰役。盾與武器代表守護。"),
"ET": ("Ethiopia’s green-yellow-red flag with the blue disc and star was adopted in 1996, restoring the historic tricolour with a new emblem.", "衣索比亞綠黃紅旗加上藍色圓盤與星，於 1996 年採用，恢復歷史三色並換上新國徽。", "Green is land and hope, yellow peace and justice, and red sacrifice. The star stands for unity and a bright future.", "綠色代表土地與希望，黃色代表和平與公正，紅色代表犧牲。星星代表團結與光明未來。"),
"FJ": ("Fiji’s light-blue flag with the Union Jack and arms was adopted at independence in 1970.", "斐濟淺藍旗加上英國國旗與國徽，於 1970 年獨立時採用。", "The light blue is the Pacific. The arms show a lion, sugar cane, coconut, banana, and a dove of peace.", "淺藍代表太平洋。國徽有獅子、甘蔗、椰子、香蕉與和平鴿。"),
"FI": ("Finland’s white flag with a blue Nordic cross was adopted in 1918.", "芬蘭白底藍色北歐十字旗於 1918 年採用。", "White is snow, blue the lakes and sky, and the cross the Nordic family.", "白色代表雪，藍色代表湖泊與天空，十字代表北歐大家庭。"),
"GA": ("Gabon’s green-yellow-blue flag was adopted in 1960, dropping the French tricolour canton.", "加彭綠黃藍旗於 1960 年採用，拿掉法國三色旗角。", "Green is the forest, yellow the equator and sun, and blue the sea.", "綠色代表森林，黃色代表赤道與太陽，藍色代表海洋。"),
"GM": ("The Gambia’s red-blue-green flag with white fimbriations was adopted at independence in 1965.", "甘比亞紅藍綠旗加上白色細邊，於 1965 年獨立時採用。", "Red is the sun, blue the Gambia River, green the land, and white unity and peace.", "紅色代表太陽，藍色代表甘比亞河，綠色代表土地，白色代表團結與和平。"),
"GE": ("Georgia’s white flag with a red cross and four smaller crosses, the five-cross flag, was restored in 2004.", "喬治亞白旗加上紅色大十字與四個小十字，也就是五十字旗，於 2004 年恢復。", "The five-cross design is a medieval Georgian banner associated with the Christian kingdom.", "五十字設計是中世紀喬治亞旗幟，與基督教王國相關。"),
"GH": ("Ghana’s red-gold-green flag with a black star was adopted at independence in 1957.", "迦納紅金綠旗加上黑星，於 1957 年獨立時採用。", "Red is the blood of independence, gold mineral wealth, green forests, and the Black Star African freedom.", "紅色代表獨立犧牲，金色代表礦產財富，綠色代表森林，黑星代表非洲自由。"),
"GD": ("Grenada’s red-bordered flag with green and yellow triangles, stars, and a nutmeg was adopted in 1974.", "格瑞那達紅邊旗加上綠黃三角、星星與肉豆蔻，於 1974 年採用。", "Red is courage, gold wisdom and the sun, and green agriculture. The nutmeg marks the spice trade, and the stars the parishes.", "紅色代表勇氣，金色代表智慧與太陽，綠色代表農業。肉豆蔻代表香料貿易，星星代表各堂區。"),
"GT": ("Guatemala’s blue-white-blue flag with the quetzal arms was adopted in 1871, based on the Central American federation colours.", "瓜地馬拉藍白藍旗加上格查爾鳥國徽，於 1871 年採用，以中美洲聯邦色彩為基礎。", "Blue is the two oceans, white peace. The quetzal is freedom, and the crossed rifles and swords honour the nation’s defence.", "藍色代表兩大洋，白色代表和平。格查爾鳥代表自由，交叉的步槍與劍紀念國防。"),
"GN": ("Guinea’s red-yellow-green flag was adopted at independence in 1958.", "幾內亞紅黃綠旗於 1958 年獨立時採用。", "Red is the people’s sacrifice, yellow the sun and gold, and green agriculture.", "紅色代表人民犧牲，黃色代表太陽與黃金，綠色代表農業。"),
"GW": ("Guinea-Bissau’s red hoist with a black star and yellow-green bands was adopted in 1973.", "幾內亞比索紅色旗桿側加上黑星與黃綠橫帶，於 1973 年採用。", "Red is the struggle, yellow mineral wealth, green hope, and the black star African unity.", "紅色代表鬥爭，黃色代表礦產財富，綠色代表希望，黑星代表非洲團結。"),
"GY": ("Guyana’s Golden Arrowhead was adopted at independence in 1966.", "蓋亞那「金箭頭旗」於 1966 年獨立時採用。", "Green is agriculture, white rivers, gold minerals, black endurance, and red zeal.", "綠色代表農業，白色代表河流，金色代表礦產，黑色代表堅忍，紅色代表熱忱。"),
"HT": ("Haiti’s blue-and-red flag was adopted in 1806 after independence, later adding the coat of arms on the civil flag.", "海地藍紅旗在 1806 年獨立後採用，後來在民用旗上加上國徽。", "Blue and red recall the union of Black and mixed-race citizens. The arms include a palm, flags, and the motto L’Union fait la force.", "藍與紅紀念黑人與混血公民的聯合。國徽有棕櫚、旗幟，以及「團結就是力量」。"),
"HN": ("Honduras’ blue-white-blue flag with five stars was adopted in 1866, following the Central American federation.", "宏都拉斯藍白藍旗加上五星，於 1866 年採用，沿用中美洲聯邦傳統。", "Blue is the oceans and sky, white the land and peace. The five stars recall the five former federal states.", "藍色代表海洋與天空，白色代表土地與和平。五星紀念昔日聯邦五國。"),
"HU": ("Hungary’s red-white-green flag was used in the 1848 revolution and restored as the national flag in the 20th century.", "匈牙利紅白綠旗在 1848 年革命中使用，20 世紀恢復為國旗。", "Red is strength, white faithfulness, and green hope.", "紅色代表力量，白色代表忠誠，綠色代表希望。"),
"IS": ("Iceland’s blue flag with a red Nordic cross outlined in white was adopted in 1915 and confirmed at the republic in 1944.", "冰島藍旗加上白邊紅色北歐十字，於 1915 年採用，1944 年共和國成立時確認。", "Blue is the sea and mountains, white ice and snow, and red the volcanic fire.", "藍色代表海洋與山岳，白色代表冰雪，紅色代表火山之火。"),
"IR": ("Iran’s green-white-red flag with the stylized Allah emblem and Kufic script was adopted in 1980 after the revolution.", "伊朗綠白紅旗加上風格化的安拉圖案與庫法體文字，於 1980 年革命後採用。", "Green is Islam and growth, white peace, and red courage. The repeated script along the stripes is Allahu Akbar.", "綠色代表伊斯蘭與生長，白色代表和平，紅色代表勇氣。條紋邊緣重複的文字是「真主至大」。"),
"IQ": ("Iraq’s red-white-black flag with green Kufic Allahu Akbar was adopted in 2008, simplifying earlier versions.", "伊拉克紅白黑旗加上綠色庫法體「真主至大」，於 2008 年採用，簡化較早版本。", "The pan-Arab colours carry the takbir. Red, white, black, and green are shared with several Arab flags.", "泛阿拉伯色彩承載這句讚詞。紅白黑綠也與多面阿拉伯旗幟共通。"),
"IE": ("Ireland’s green-white-orange flag was used in 1848 and became the national flag of the Irish Free State.", "愛爾蘭綠白橙旗在 1848 年使用，後來成為愛爾蘭自由邦國旗。", "Green is the Gaelic tradition, orange the followers of William of Orange, and white the hope of peace between them.", "綠色代表蓋爾傳統，橙色代表奧蘭治支持者，白色代表雙方之間的和平希望。"),
"IL": ("Israel’s white flag with two blue stripes and a blue Star of David was adopted in 1948.", "以色列白旗加上兩道藍紋與藍色大衛之星，於 1948 年採用。", "The design recalls a tallit prayer shawl. The Star of David is a Jewish emblem.", "設計呼應塔利特禱告巾。大衛之星是猶太象徵。"),
"CI": ("Côte d’Ivoire’s orange-white-green flag was adopted in 1959.", "象牙海岸橘白綠旗於 1959 年採用。", "Orange is the savanna and growth, white peace, and green hope and the southern forests.", "橙色代表莽原與成長，白色代表和平，綠色代表希望與南方森林。"),
"JM": ("Jamaica’s green-gold-black saltire flag was adopted at independence in 1962.", "牙買加綠金黑斜十字旗於 1962 年獨立時採用。", "Black is hardship overcome, gold the sun and natural wealth, and green hope and agriculture.", "黑色代表克服艱難，金色代表太陽與自然財富，綠色代表希望與農業。"),
"JO": ("Jordan’s black-white-green flag with a red triangle and white star was adopted in 1928.", "約旦黑白綠旗加上紅色三角與白星，於 1928 年採用。", "The pan-Arab colours recall the Arab Revolt. The star’s seven points can recall the first sura of the Quran.", "泛阿拉伯色彩紀念阿拉伯起義。七角星也可紀念古蘭經首章。"),
"KZ": ("Kazakhstan’s sky-blue flag with a gold sun, eagle, and ornamental hoist was adopted in 1992.", "哈薩克天藍旗加上金色太陽、雄鷹與紋樣旗桿側，於 1992 年採用。", "Blue is the sky and Turkic heritage, gold prosperity, the sun life, and the eagle freedom.", "藍色代表天空與突厥淵源，金色代表繁榮，太陽代表生命，雄鷹代表自由。"),
"KI": ("Kiribati’s red-and-blue flag with a gold frigatebird and rising sun over waves was adopted in 1979.", "吉里巴斯紅藍旗加上金色軍艦鳥與浪上升日，於 1979 年採用。", "Red is the sun, blue the Pacific, and the bird freedom. Seventeen rays can recall the islands.", "紅色代表太陽，藍色代表太平洋，鳥代表自由。十七道光芒也可紀念各島。"),
"KW": ("Kuwait’s green-white-red flag with a black trapezoid was adopted in 1961.", "科威特綠白紅旗加上黑色梯形，於 1961 年採用。", "Green is fertile land, white purity, red courage, and black the defeat of enemies.", "綠色代表肥沃土地，白色代表純潔，紅色代表勇氣，黑色代表戰勝敵人。"),
"KG": ("Kyrgyzstan’s red flag with a yellow sun and tunduk was adopted in 1992.", "吉爾吉斯紅旗加上黃色太陽與天窗圖案，於 1992 年採用。", "Red is bravery, the sun peace and wealth, and the 40 rays the tribes. The tunduk is the crown of a yurt and the home.", "紅色代表勇敢，太陽代表和平與財富，四十道光芒代表各部族。天窗圖案是蒙古包頂與家園。"),
"LA": ("Laos’ red-blue-red flag with a white disc was restored in 1975.", "寮國紅藍紅旗加上白色圓盤，於 1975 年恢復。", "Red is the blood of independence, blue the Mekong and prosperity, and the white disc the moon over the river and unity.", "紅色代表獨立犧牲，藍色代表湄公河與繁榮，白色圓盤代表河上明月與團結。"),
"LV": ("Latvia’s carmine-white-carmine flag was used in the 13th century legend and restored in 1990.", "拉脫維亞胭脂紅白胭脂紅旗見於 13 世紀傳說，1990 年恢復。", "The deep red and white bands are a historic Latvian emblem.", "深紅與白色條帶是拉脫維亞歷史象徵。"),
"LB": ("Lebanon’s red-white-red flag with a green cedar was adopted in 1943.", "黎巴嫩紅白紅旗加上綠色雪松，於 1943 年採用。", "Red is sacrifice, white peace and snow, and the cedar immortality and steadfastness.", "紅色代表犧牲，白色代表和平與雪，雪松代表不朽與堅毅。"),
"LS": ("Lesotho’s blue-white-green flag with a black mokorotlo hat was adopted in 2006.", "賴索托藍白綠旗加上黑色巴索托帽，於 2006 年採用。", "Blue is rain, white peace, and green prosperity. The hat is a national emblem.", "藍色代表雨水，白色代表和平，綠色代表繁榮。帽子是國家象徵。"),
"LR": ("Liberia’s eleven stripes and a single star in a blue canton were adopted in 1847, modelled on the United States flag.", "賴比瑞亞十一道條紋與藍色旗角單星，於 1847 年採用，仿照美國國旗。", "The star marks the first independent Black republic in Africa. Eleven stripes recall the signers of the declaration.", "星星代表非洲第一個獨立的黑人共和國。十一道條紋紀念宣言簽署人。"),
"LY": ("Libya restored the 1951 red-black-green flag with a white crescent and star in 2011.", "利比亞在 2011 年恢復 1951 年的紅黑綠旗加上白色新月與星。", "Red is the Fezzan and sacrifice, black Cyrenaica and the past, and green Tripolitania and prosperity. The crescent and star mark Islam.", "紅色代表費贊與犧牲，黑色代表昔蘭尼加與過去，綠色代表的黎波里塔尼亞與繁榮。新月與星代表伊斯蘭。"),
"LI": ("Liechtenstein’s blue-and-red flag was adopted in 1921, and the princely crown was added in 1937 after a mix-up at the Berlin Olympics.", "列支敦斯登藍紅旗於 1921 年採用，1937 年因柏林奧運上的混淆而加上親王冠冕。", "Blue is the sky and red the evening firelight. The crown marks the princely house.", "藍色代表天空，紅色代表夜晚爐火。冠冕代表親王家族。"),
"LT": ("Lithuania’s yellow-green-red flag was adopted in 1918 and restored in 1989.", "立陶宛黃綠紅旗於 1918 年採用，1989 年恢復。", "Yellow is the sun and prosperity, green nature and hope, and red courage and the land.", "黃色代表太陽與繁榮，綠色代表自然與希望，紅色代表勇氣與土地。"),
"LU": ("Luxembourg’s red-white-blue flag was adopted in its modern form in 1972, distinct from the Dutch flag by a lighter blue.", "盧森堡紅白藍旗的現代形式於 1972 年採用，以較淺的藍色與荷蘭旗區分。", "The colours come from the grand ducal arms.", "顏色來自大公紋章。"),
"MG": ("Madagascar’s white hoist with red and green bands was adopted in 1958.", "馬達加斯加白色旗桿側加上紅綠橫帶，於 1958 年採用。", "White is purity, red sovereignty, and green hope.", "白色代表純潔，紅色代表主權，綠色代表希望。"),
"MW": ("Malawi’s black-red-green flag with a red rising sun was adopted in 1964 and restored in 2012.", "馬拉威黑紅綠旗加上紅色旭日，於 1964 年採用，2012 年恢復。", "Black is the people, red the struggle, green nature, and the sun freedom’s dawn.", "黑色代表人民，紅色代表鬥爭，綠色代表自然，太陽代表自由黎明。"),
"MV": ("The Maldives’ red flag with a green panel and white crescent was adopted in 1965.", "馬爾地夫紅旗加上綠色區塊與白色新月，於 1965 年採用。", "Red is the blood of heroes, green peace and prosperity, and the crescent Islam.", "紅色代表英雄鮮血，綠色代表和平與繁榮，新月代表伊斯蘭。"),
"ML": ("Mali’s green-yellow-red flag was adopted at independence in 1961.", "馬利綠黃紅旗於 1961 年獨立時採用。", "The pan-African colours stand for agriculture, mineral wealth, and sacrifice.", "泛非色彩代表農業、礦產財富與犧牲。"),
"MT": ("Malta’s white-and-red flag with the George Cross was confirmed at independence in 1964.", "馬爾他白紅旗加上喬治十字勳章，於 1964 年獨立時確認。", "The George Cross was awarded to the island for wartime bravery.", "喬治十字勳章是因戰時英勇而授予這座島嶼。"),
"MH": ("The Marshall Islands’ blue flag with orange and white rays and a star was adopted in 1979.", "馬紹爾群島藍旗加上橙白光芒與星星，於 1979 年採用。", "Blue is the Pacific, orange courage, white peace, and the star the islands. The rays also mark the two chains of atolls.", "藍色代表太平洋，橙色代表勇氣，白色代表和平，星星代表群島。光芒也標示兩列環礁。"),
"MR": ("Mauritania’s green flag with a gold crescent and star was adopted in 1959. Red stripes were added in 2017.", "茅利塔尼亞綠旗加上金色新月與星，於 1959 年採用。2017 年再加上紅色條紋。", "Green and the crescent mark Islam, gold the Sahara, and the red bands the struggle.", "綠色與新月代表伊斯蘭，金色代表撒哈拉，紅色條帶代表奮鬥。"),
"MU": ("Mauritius’ red-blue-yellow-green flag was adopted at independence in 1968.", "模里西斯紅藍黃綠旗於 1968 年獨立時採用。", "Red is the struggle, blue the Indian Ocean, yellow the new light of independence, and green the land.", "紅色代表鬥爭，藍色代表印度洋，黃色代表獨立新光，綠色代表土地。"),
"FM": ("Micronesia’s light-blue flag with four white stars was adopted in 1978.", "密克羅尼西亞淺藍旗加上四顆白星，於 1978 年採用。", "Blue is the Pacific, and the four stars the island groups.", "藍色代表太平洋，四星代表各島群。"),
"MD": ("Moldova’s blue-yellow-red flag with the eagle arms was adopted in 1990.", "摩爾多瓦藍黃紅旗加上鷹徽，於 1990 年採用。", "The tricolour echoes Romania. The eagle holds a cross, olive branch, and sceptre.", "三色呼應羅馬尼亞。鷹握著十字、橄欖枝與權杖。"),
"MC": ("Monaco’s red-and-white flag, close to Indonesia’s but with different proportions, comes from the Grimaldi arms and was confirmed in 1881.", "摩納哥紅白旗接近印尼旗但比例不同，源自格里馬爾迪紋章，並於 1881 年確認。", "The colours are those of the princely house.", "顏色來自親王家族。"),
"MN": ("Mongolia’s red-blue-red flag with the soyombo symbol was adopted in 1992, restoring the emblem removed in the socialist period.", "蒙古紅藍紅旗加上索永布圖案，於 1992 年採用，恢復社會主義時期被拿掉的象徵。", "Blue is the eternal sky, red progress, and the soyombo freedom and the sun, moon, and fire.", "藍色代表永恆的天空，紅色代表進步，索永布代表自由以及日月與火。"),
"ME": ("Montenegro’s red flag with a gold border and the crowned lion arms was adopted in 2004.", "蒙特內哥羅紅旗加上金邊與戴冠獅子國徽，於 2004 年採用。", "The historic red banner and royal arms mark the restored state.", "歷史紅旗與王室紋章標示恢復後的國家。"),
"MZ": ("Mozambique’s flag with a book, hoe, and rifle on a red triangle was adopted in 1983.", "莫三比克紅三角上有書、鋤與步槍的國旗，於 1983 年採用。", "Green is the land, black Africa, yellow minerals, and white peace. The tools and rifle mark work, learning, and defence.", "綠色代表土地，黑色代表非洲，黃色代表礦產，白色代表和平。工具與步槍代表勞動、學習與防衛。"),
"MM": ("Myanmar’s yellow-green-red flag with a white star was adopted in 2010.", "緬甸黃綠紅旗加上白星，於 2010 年採用。", "Yellow is solidarity, green peace and nature, red courage, and the star the union.", "黃色代表團結，綠色代表和平與自然，紅色代表勇氣，星星代表聯邦。"),
"NA": ("Namibia’s blue-red-green flag with a gold sun was adopted at independence in 1990.", "納米比亞藍紅綠旗加上金色太陽，於 1990 年獨立時採用。", "Blue is the sky and Atlantic, red the people, green vegetation, and the sun energy.", "藍色代表天空與大西洋，紅色代表人民，綠色代表植被，太陽代表能量。"),
"NR": ("Nauru’s blue flag with a yellow stripe and white star was adopted at independence in 1968.", "諾魯藍旗加上黃色條紋與白星，於 1968 年獨立時採用。", "Blue is the Pacific, the stripe the equator, and the star the island just south of it. The star’s points also recall the original tribes.", "藍色代表太平洋，條紋代表赤道，星星代表赤道南方的島。星角也紀念原先的部族。"),
"NP": ("Nepal’s double-pennant crimson flag with the moon and sun was adopted in its constitutional form in 1962.", "尼泊爾深紅雙三角旗加上日月，其憲法形式於 1962 年採用。", "The unique shape recalls Himalayan peaks. Crimson is bravery, blue the border, and the moon and sun permanence.", "獨特外形呼應喜馬拉雅山峰。深紅代表勇敢，藍色鑲邊，日月代表長久。"),
"NI": ("Nicaragua’s blue-white-blue flag with the triangle arms was adopted in 1908, following the Central American federation.", "尼加拉瓜藍白藍旗加上三角國徽，於 1908 年採用，沿用中美洲聯邦傳統。", "The arms show five volcanoes, a rainbow, and a liberty cap.", "國徽有五座火山、彩虹與自由帽。"),
"NE": ("Niger’s orange-white-green flag with an orange disc was adopted in 1959.", "尼日橘白綠旗加上橙色圓盤，於 1959 年採用。", "Orange is the Sahara, white purity, green hope, and the disc the sun.", "橙色代表撒哈拉，白色代表純潔，綠色代表希望，圓盤代表太陽。"),
"MK": ("North Macedonia’s red flag with a yellow sun was adopted in 1995, replacing the earlier Vergina Sun design.", "北馬其頓紅旗加上黃色太陽，於 1995 年採用，取代先前的維吉納太陽設計。", "The sun is freedom, with eight broadening rays.", "太陽代表自由，八道光芒向外展開。"),
"OM": ("Oman’s white-red-green flag with the national emblem on the red hoist was adopted in 1995, building on the 1970 design.", "阿曼白紅綠旗加上紅色旗桿側的國徽，於 1995 年採用，延續 1970 年的設計。", "White is peace, red battles against invaders, and green the Jebel Akhdar and fertility. The emblem shows crossed swords and a khanjar.", "白色代表和平，紅色代表抗擊入侵，綠色代表綠山與豐饒。國徽有交叉刀劍與彎刀。"),
"PK": ("Pakistan’s green flag with a white hoist, crescent, and star was adopted in 1947.", "巴基斯坦綠旗加上白色旗桿側、新月與星，於 1947 年採用。", "Green and the crescent mark the Muslim majority, white the minorities, and the star light and knowledge.", "綠色與新月代表穆斯林多數，白色代表少數族群，星星代表光明與知識。"),
"PW": ("Palau’s light-blue flag with a yellow disc offset to the hoist was adopted in 1981.", "帛琉淺藍旗加上偏向旗桿側的黃色圓盤，於 1981 年採用。", "Blue is the ocean, and the moon-like disc the full moon, a time for community activity.", "藍色代表海洋，月形圓盤代表滿月，那是社群活動的時節。"),
"PS": ("Palestine’s black-white-green flag with a red triangle was adopted by the PLO in 1964 and is used by the Palestinian Authority.", "巴勒斯坦黑白綠旗加上紅色三角，由巴勒斯坦解放組織在 1964 年採用，巴勒斯坦自治政府也使用。", "The pan-Arab colours and red triangle are shared with other Arab revolt flags.", "泛阿拉伯色彩與紅色三角，和其他阿拉伯起義旗幟共通。"),
"PA": ("Panama’s quartered white-red-blue flag with two stars was adopted in 1903.", "巴拿馬白紅藍四格旗加上兩星，於 1903 年採用。", "Blue and red recall the two traditional parties, white peace, and the stars purity and strength.", "藍與紅紀念兩個傳統政黨，白色代表和平，星星代表純潔與力量。"),
"PG": ("Papua New Guinea’s red-and-black flag with a bird-of-paradise and Southern Cross was adopted in 1971.", "巴布亞紐幾內亞紅黑旗加上天堂鳥與南十字，於 1971 年採用。", "The bird is the national emblem, and the stars the southern sky.", "天堂鳥是國家象徵，星星代表南天。"),
"PY": ("Paraguay’s red-white-blue flag with different emblems on each side was adopted in 1842.", "巴拉圭紅白藍旗正反面國徽不同，於 1842 年採用。", "The front arms show a star and wreath; the reverse shows a lion and liberty cap.", "正面國徽有星與花環，背面有獅子與自由帽。"),
"PE": ("Peru’s red-white-red flag was adopted in 1825, simplifying an earlier design.", "秘魯紅白紅旗於 1825 年採用，簡化較早的設計。", "Red is the blood of independence and white peace. The state flag adds the arms.", "紅色代表獨立犧牲，白色代表和平。政府旗另加國徽。"),
"PL": ("Poland’s white-and-red flag comes from the national colours and was formally adopted in 1919.", "波蘭白紅旗來自國家代表色，於 1919 年正式採用。", "White and red come from the white eagle on a red shield.", "白與紅來自紅盾上的白鷹。"),
"QA": ("Qatar’s maroon flag with a white serrated band was adopted in its nine-point form in 1971, evolving from earlier Gulf red flags.", "卡達栗紅旗加上白色鋸齒帶，九尖形式於 1971 年採用，由較早的海灣紅旗演變而來。", "Maroon is a darker historic dye, and the white band distinguishes the flag. Nine points mark Qatar as the ninth reconciled emirate in a 19th-century British treaty.", "栗紅色是較深的歷史染料，白色條帶用來區分旗幟。九個尖角紀念卡達在 19 世紀英國條約中作為第九個和解的酋長國。"),
"RO": ("Romania’s blue-yellow-red flag was used in 1848 and restored in 1989.", "羅馬尼亞藍黃紅旗在 1848 年使用，1989 年恢復。", "The vertical tricolour became the lasting national colours after the revolutionary era.", "這組垂直三色在革命時代後成為長久的國家代表色。"),
"RU": ("Russia’s white-blue-red flag was introduced by Peter the Great and restored in 1991.", "俄羅斯白藍紅旗由彼得大帝引入，1991 年恢復。", "The tricolour is often read as white for nobility, blue for faithfulness, and red for courage, though official symbolism has varied.", "這組三色常被理解為白色代表高貴、藍色代表忠誠、紅色代表勇氣，但官方象徵說法曾有變化。"),
"RW": ("Rwanda’s blue-yellow-green flag with a yellow sun was adopted in 2001.", "盧安達藍黃綠旗加上黃色太陽，於 2001 年採用。", "Blue is happiness and peace, yellow economic development, green prosperity, and the sun enlightenment.", "藍色代表幸福與和平，黃色代表經濟發展，綠色代表繁榮，太陽代表啟蒙。"),
"KN": ("Saint Kitts and Nevis’ green-yellow-black-red flag with two stars was adopted in 1983.", "聖克里斯多福及尼維斯綠黃黑紅旗加上兩星，於 1983 年採用。", "Green is fertility, yellow sunshine, black African heritage, and red the struggle. The stars are hope and liberty.", "綠色代表豐饒，黃色代表陽光，黑色代表非洲淵源，紅色代表鬥爭。星星代表希望與自由。"),
"LC": ("Saint Lucia’s blue flag with a black-white-gold triangle was adopted in 1967 and modified in 2002.", "聖露西亞藍旗加上黑白金三角，於 1967 年採用，2002 年再修改。", "Blue is the sea and sky, the triangles the Pitons, and gold the sunshine and prosperity.", "藍色代表海與天，三角形象徵皮通山，金色代表陽光與繁榮。"),
"VC": ("Saint Vincent and the Grenadines’ blue-gold-green flag with three green diamonds was adopted in 1985.", "聖文森及格瑞那丁藍金綠旗加上三顆綠色菱形，於 1985 年採用。", "The diamonds are the Gems of the Antilles. Blue is the sky, gold the sand, and green the vegetation.", "菱形象徵安地列斯之珠。藍色代表天空，金色代表沙灘，綠色代表植被。"),
"WS": ("Samoa’s red flag with a blue canton and the Southern Cross was adopted in 1949.", "薩摩亞紅旗加上藍色旗角與南十字，於 1949 年採用。", "Red is courage, blue freedom, and white purity. The stars mark the southern sky.", "紅色代表勇氣，藍色代表自由，白色代表純潔。星星代表南天。"),
"SM": ("San Marino’s white-and-light-blue flag with the arms was adopted in its modern form in the 19th century, with colours recorded much earlier.", "聖馬利諾白與淺藍旗加上國徽，現代形式在 19 世紀採用，顏色記載則更早。", "White is peace and blue liberty. The arms show three towers.", "白色代表和平，藍色代表自由。國徽有三座塔。"),
"SN": ("Senegal’s green-yellow-red flag with a green star was adopted in 1960.", "塞內加爾綠黃紅旗加上綠星，於 1960 年採用。", "The pan-African colours carry a star of unity and hope.", "泛非色彩承載團結與希望之星。"),
"RS": ("Serbia’s red-blue-white flag with the lesser arms was adopted in 2004 and standardized later.", "塞爾維亞紅藍白旗加上小國徽，於 2004 年採用，其後再標準化。", "The pan-Slavic colours carry the historic Serbian arms.", "泛斯拉夫色彩承載塞爾維亞歷史紋章。"),
"SC": ("Seychelles’ five-band radiating flag was adopted in 1996.", "塞席爾五色放射旗於 1996 年採用。", "Blue is the sky and sea, yellow the sun, red the people, white social justice, and green the land.", "藍色代表天與海，黃色代表太陽，紅色代表人民，白色代表社會正義，綠色代表土地。"),
"SL": ("Sierra Leone’s green-white-blue flag was adopted at independence in 1961.", "獅子山綠白藍旗於 1961 年獨立時採用。", "Green is agriculture and mountains, white unity and justice, and blue the harbour and hope.", "綠色代表農業與山岳，白色代表團結與正義，藍色代表港灣與希望。"),
"SK": ("Slovakia’s white-blue-red flag with the arms was adopted in 1992.", "斯洛伐克白藍紅旗加上國徽，於 1992 年採用。", "The pan-Slavic colours carry the double cross on three hills.", "泛斯拉夫色彩承載三丘上的雙十字。"),
"SI": ("Slovenia’s white-blue-red flag with the Triglav arms was adopted in 1991.", "斯洛維尼亞白藍紅旗加上特里格拉夫國徽，於 1991 年採用。", "The arms show the mountain Triglav, the sea, and three stars.", "國徽有特里格拉夫山、海洋與三星。"),
"SB": ("The Solomon Islands’ blue-and-green flag with a yellow diagonal and five stars was adopted in 1977.", "索羅門群島藍綠旗加上黃色斜帶與五星，於 1977 年採用。", "Blue is the ocean, green the land, yellow the sun, and the stars the island groups.", "藍色代表海洋，綠色代表土地，黃色代表太陽，星星代表各島群。"),
"SO": ("Somalia’s light-blue flag with a white star was adopted in 1954.", "索馬利亞淺藍旗加上白星，於 1954 年採用。", "Blue recalls the UN trusteeship years, and the five-point star the Somali regions.", "藍色紀念聯合國託管年代，五角星代表索馬利亞各地區。"),
"KR": ("", "", "", ""),
"SS": ("South Sudan’s black-red-green flag with a blue triangle and yellow star was adopted at independence in 2011.", "南蘇丹黑紅綠旗加上藍色三角與黃星，於 2011 年獨立時採用。", "Black is the people, red the struggle, green the land, blue the Nile, and the star unity.", "黑色代表人民，紅色代表鬥爭，綠色代表土地，藍色代表尼羅河，星星代表團結。"),
"LK": ("Sri Lanka’s gold lion flag with green and orange stripes was adopted in 1950 and refined in 1972.", "斯里蘭卡金獅旗加上綠橙條紋，於 1950 年採用，1972 年再修飾。", "The lion is the Sinhalese heritage. Green and orange represent Muslim and Tamil communities, and the bo leaves Buddhism.", "獅子代表僧伽羅淵源。綠與橙代表穆斯林與泰米爾社群，菩提葉代表佛教。"),
"SD": ("Sudan’s red-white-black flag with a green triangle was adopted in 1970.", "蘇丹紅白黑旗加上綠色三角，於 1970 年採用。", "The pan-Arab colours add green for Islam and agriculture.", "泛阿拉伯色彩再加上代表伊斯蘭與農業的綠色。"),
"SR": ("Suriname’s green-white-red-white-green flag with a yellow star was adopted at independence in 1975.", "蘇利南綠白紅白綠旗加上黃星，於 1975 年獨立時採用。", "Green is fertility, white justice, red progress, and the star unity and a golden future.", "綠色代表豐饒，白色代表正義，紅色代表進步，星星代表團結與金色未來。"),
"SY": ("Syria restored the green-white-black flag with three red stars in late 2024 after earlier flag changes.", "敘利亞在 2024 年底恢復綠白黑旗加上三顆紅星，此前國旗曾多次變更。", "The independence-era colours and three stars returned as the public national flag.", "獨立時期的色彩與三星重新成為公開使用的國旗。"),
"ST": ("São Tomé and Príncipe’s green-yellow-green flag with a red triangle and two black stars was adopted in 1975.", "聖多美普林西比綠黃綠旗加上紅色三角與兩顆黑星，於 1975 年採用。", "Green is vegetation, yellow cocoa and the sun, red independence, and the stars the two islands.", "綠色代表植被，黃色代表可可與太陽，紅色代表獨立，星星代表兩座島。"),
"TJ": ("Tajikistan’s red-white-green flag with a crown and stars was adopted in 1992.", "塔吉克紅白綠旗加上冠冕與星星，於 1992 年採用。", "Red is unity, white purity and cotton, green nature, and the crown and stars sovereignty.", "紅色代表團結，白色代表純潔與棉花，綠色代表自然，冠冕與星星代表主權。"),
"TZ": ("Tanzania’s green-yellow-black-yellow-blue flag was adopted in 1964 after the union of Tanganyika and Zanzibar.", "坦尚尼亞綠黃黑黃藍旗在坦干伊喀與桑吉巴聯合後，於 1964 年採用。", "Green is the land, yellow minerals, black the people, and blue the Indian Ocean and lakes.", "綠色代表土地，黃色代表礦產，黑色代表人民，藍色代表印度洋與湖泊。"),
"TL": ("Timor-Leste’s red flag with a yellow triangle, black triangle, and white star was adopted in 2002.", "東帝汶紅旗加上黃色三角、黑色三角與白星，於 2002 年採用。", "Red is the struggle, yellow the colonial past, black the obscurity to overcome, and the star peace.", "紅色代表鬥爭，黃色代表殖民過去，黑色代表要克服的黑暗，星星代表和平。"),
"TG": ("Togo’s green-yellow stripes with a red canton and white star were adopted in 1960.", "多哥綠黃條紋加上紅色旗角與白星，於 1960 年採用。", "Green is agriculture, yellow mineral wealth, red sacrifice, and the star hope.", "綠色代表農業，黃色代表礦產財富，紅色代表犧牲，星星代表希望。"),
"TO": ("Tonga’s red flag with a white canton and red cross was adopted in 1866.", "東加紅旗加上白色旗角與紅十字，於 1866 年採用。", "The cross marks Christianity, and red recalls the blood of Christ in the national Christian tradition.", "十字代表基督宗教，紅色在國家基督傳統中紀念基督的血。"),
"TT": ("Trinidad and Tobago’s red flag with a black-and-white diagonal was adopted at independence in 1962.", "千里達及托巴哥紅旗加上黑白斜帶，於 1962 年獨立時採用。", "Red is the people’s vitality, black strength and dedication, and white the sea and purity.", "紅色代表人民活力，黑色代表力量與投入，白色代表海洋與純潔。"),
"TN": ("Tunisia’s red flag with a white disc, crescent, and star was adopted in its modern form in 1999, continuing a 19th-century design.", "突尼西亞紅旗加上白色圓盤、新月與星，現代形式於 1999 年採用，延續 19 世紀設計。", "Red recalls Ottoman heritage and sacrifice. The crescent and star mark Islam.", "紅色紀念鄂圖曼淵源與犧牲。新月與星代表伊斯蘭。"),
"TM": ("Turkmenistan’s green flag with a carpet gul, crescent, and stars was adopted in 1992 and later adjusted.", "土庫曼綠旗加上地毯圖案、新月與星，於 1992 年採用，其後再調整。", "Green is Islam and the land. The carpet motifs honour the five traditional tribes.", "綠色代表伊斯蘭與土地。地毯圖案紀念五個傳統部族。"),
"TV": ("Tuvalu’s light-blue flag with the Union Jack and nine stars was adopted in 1995, restoring an earlier design.", "吐瓦魯淺藍旗加上英國國旗與九星，於 1995 年採用，恢復較早的設計。", "The nine stars mark the nine islands.", "九星代表九座島。"),
"UG": ("Uganda’s black-yellow-red flag with a grey crowned crane was adopted at independence in 1962.", "烏干達黑黃紅旗加上灰色皇冠鶴，於 1962 年獨立時採用。", "Black is the people, yellow the sun, and red African brotherhood. The crane is the national bird.", "黑色代表人民，黃色代表太陽，紅色代表非洲兄弟情誼。皇冠鶴是國鳥。"),
"UA": ("Ukraine’s blue-and-yellow flag was used by the 1918 republic and restored in 1992.", "烏克蘭藍黃旗由 1918 年的共和國使用，1992 年恢復。", "Blue is the sky, yellow the wheat fields.", "藍色代表天空，黃色代表麥田。"),
"AE": ("The United Arab Emirates’ red-green-white-black flag was adopted in 1971.", "阿拉伯聯合大公國紅綠白黑旗於 1971 年採用。", "The pan-Arab colours stand for unity among the emirates.", "泛阿拉伯色彩代表各酋長國的團結。"),
"UY": ("Uruguay’s white-and-blue striped flag with the Sun of May was adopted in 1830.", "烏拉圭白藍條紋旗加上五月太陽，於 1830 年採用。", "The nine stripes and sun recall Argentine and independence influences, with the sun marking the May Revolution.", "九道條紋與太陽呼應阿根廷與獨立影響，太陽紀念五月革命。"),
"UZ": ("Uzbekistan’s blue-white-green flag with a crescent, stars, and red fimbriations was adopted in 1991.", "烏茲別克藍白綠旗加上新月、星星與紅色細邊，於 1991 年採用。", "Blue is the sky and water, white peace, green nature, and the twelve stars months or regions. The crescent is a new beginning.", "藍色代表天空與水，白色代表和平，綠色代表自然，十二星代表月份或地區。新月代表新開始。"),
"VU": ("Vanuatu’s red-green flag with a black triangle and yellow-black Y was adopted in 1980.", "萬那杜紅綠旗加上黑色三角與黃黑 Y 字，於 1980 年採用。", "Red is blood and unity, green the land, black the people, and the Y the islands. The boar’s tusk and fern are traditional emblems.", "紅色代表血與團結，綠色代表土地，黑色代表人民，Y 字代表群島。豬牙與蕨葉是傳統象徵。"),
"VA": ("Vatican City’s yellow-and-white flag with the tiara and keys was adopted in 1929.", "梵蒂岡黃白旗加上三重冠與鑰匙，於 1929 年採用。", "The keys are those of Saint Peter, and the tiara the papal office.", "鑰匙是聖伯多祿的鑰匙，三重冠代表教宗職分。"),
"VE": ("Venezuela’s yellow-blue-red flag with an arc of stars was adopted in its current eight-star form in 2006, following the Bolivarian tricolour.", "委內瑞拉黃藍紅旗加上星弧，現行八星形式於 2006 年採用，沿用玻利瓦三色旗。", "Yellow is wealth, blue the sea, and red courage. The stars mark the provinces of the independence era.", "黃色代表財富，藍色代表海洋，紅色代表勇氣。星星代表獨立時期的省份。"),
"YE": ("Yemen’s red-white-black flag was adopted in 1990 at unification.", "葉門紅白黑旗於 1990 年統一時採用。", "The pan-Arab colours mark the unified republic.", "泛阿拉伯色彩標示統一後的共和國。"),
"ZM": ("Zambia’s green flag with red, black, and orange stripes and an eagle was adopted at independence in 1964.", "尚比亞綠旗加上紅黑橙條紋與雄鷹，於 1964 年獨立時採用。", "Green is the land, red the struggle, black the people, orange mineral wealth, and the eagle freedom.", "綠色代表土地，紅色代表鬥爭，黑色代表人民，橙色代表礦產財富，雄鷹代表自由。"),
"ZW": ("Zimbabwe’s green-gold-red-black flag with a white triangle, red star, and Zimbabwe Bird was adopted in 1980.", "辛巴威綠金紅黑旗加上白色三角、紅星與辛巴威鳥，於 1980 年採用。", "Green is agriculture, gold minerals, red the struggle, black the people, and the bird national heritage.", "綠色代表農業，金色代表礦產，紅色代表鬥爭，黑色代表人民，鳥代表國家遺產。"),
}

for cid, row in MORE.items():
    if cid == "KR":
        continue
    add(cid, *row)

def main():
    countries = json.loads((ROOT / "public/data/learn-countries.json").read_text())
    missing = [c["id"] for c in countries if c["id"] not in FLAGS]
    extra = [cid for cid in FLAGS if cid not in {c["id"] for c in countries}]
    dest = ROOT / "public/data/learn-flags.json"
    dest.write_text(json.dumps(FLAGS, ensure_ascii=False, separators=(",", ":")))
    print(f"wrote {dest} count={len(FLAGS)} missing={missing} extra={extra}")

if __name__ == "__main__":
    main()

