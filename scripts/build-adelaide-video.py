#!/usr/bin/env python3
"""Build the ~3-minute zh-TW narrated Adelaide intro video (1080p H.264, <20 MB)."""
import asyncio
import json
import subprocess
import textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
IMG_DIR = ROOT / "public/img/cities/adelaide"
OUT_DIR = ROOT / "public/video/cities"
OUT_DIR.mkdir(parents=True, exist_ok=True)
WORK = Path("/workspace/adlvideo/build")
WORK.mkdir(parents=True, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
VOICE = "zh-TW-HsiaoChenNeural"

# Each cue: (id, badge_text, image_file, source_caption, narration_zh)
CUES = [
    ("01_intro", "3 分鐘看懂阿德萊德", "photo-skyline.webp",
     "照片：Wikimedia Commons · Yu Chu Chin (CC BY-SA 4.0)",
     "歡迎來到南澳首府阿德萊德！接下來三分鐘，帶你快速掌握從台灣出發、交通、景點到必吃美食。"),

    ("02_flights_1", "1. 從台灣到阿德萊德", "flights-adl-airlines.webp",
     "截圖：Adelaide Airport 官網",
     "台灣目前沒有直飛阿德萊德，最常見的是轉機一次：搭新航經新加坡，或馬航經吉隆坡。"),

    ("03_flights_2", "1. 從台灣到阿德萊德", "flights-cathay-adl.webp",
     "截圖：Adelaide Airport 官網",
     "國泰在南半球夏季有香港直飛季節航班；也可搭華航、長榮或星宇飛雪梨、墨爾本再轉國內線。"),

    ("04_flights_3", "1. 時差與簽證 ETA", "flights-eta-homeaffairs.webp",
     "截圖：澳洲內政部 Home Affairs 官網",
     "南澳採半小時時區，夏季日光節約比台北快兩小時半，冬季快一小時半。出發前記得辦澳洲 ETA。"),

    ("05_airport_1", "2. 阿德萊德機場 ADL", "airport-terminal-photo.webp",
     "照片：Wikimedia Commons · Luke848 (CC0)",
     "阿德萊德機場距市區僅約六公里，國際與國內線共用單一主航廈，步行轉機與通關相當單純。"),

    ("06_airport_2", "2. 阿德萊德機場 ADL", "airport-arrivals.webp",
     "截圖：Adelaide Airport 官網",
     "一樓行李提領旁就是租車櫃檯；機場晚間十一點至清晨六點宵禁，國際航班多在白天與傍晚起降。"),

    ("07_transfer_1", "3. 機場到市中心", "transfer-airport-bus.webp",
     "截圖：Adelaide Airport 官網",
     "走出航廈兩到五分鐘到十號站牌，就能搭 Adelaide Metro 的 J1 或 J2 公車直達市中心。"),

    ("08_transfer_2", "3. 機場到市中心", "transfer-metro-airport-bus.webp",
     "截圖：Adelaide Metro 官網",
     "公車尖峰四點七五澳幣、離峰兩點七零澳幣，可刷信用卡感應；搭計程車或共乘約十五到二十分鐘。"),

    ("09_sight_nt", "4. 必去景點 · 北露台", "photo-slsa.webp",
     "照片：Wikimedia Commons · Yu Chu Chin (CC BY-SA 4.0)",
     "北露台文化大道匯集州立圖書館摩洛克廳、南澳美術館與南澳博物館，免費參觀，散步就能逛完。"),

    ("10_sight_bg", "4. 必去景點 · 植物園與橢圓球場", "photo-botanic-palm.webp",
     "照片：Wikimedia Commons · Ashton 29 (CC BY-SA 4.0)",
     "往東走進五十公頃阿德萊德植物園；跨過托倫斯河就是板球與澳式足球主場阿德萊德橢圓球場。"),

    ("11_sight_glenelg", "4. 必去景點 · 格萊內爾格", "photo-glenelg-beach.webp",
     "照片：Wikimedia Commons · Luke Anderson (CC BY-SA 2.0)",
     "從市區搭輕軌約半小時即達格萊內爾格海灘，沿碼頭路散步看海與夕陽最愜意。"),

    ("12_sight_hills", "4. 必去景點 · 漢多夫與洛夫蒂山", "photo-hahndorf.webp",
     "照片：Wikimedia Commons · Yeti Hunter (CC BY-SA 3.0)",
     "開車不到半小時進阿德萊德山，造訪澳洲最古老的德國村漢多夫，並登洛夫蒂山頂俯瞰全城。"),

    ("13_sight_wine_ki", "4. 必去景點 · 巴羅莎與袋鼠島", "photo-remarkable-rocks.webp",
     "照片：Wikimedia Commons · Bernard Gagnon (CC BY-SA 4.0)",
     "往北一小時是巴羅莎酒鄉、往南有麥克拉倫谷；時間充裕可搭渡輪登袋鼠島看壯觀的神奇岩石。"),

    ("14_transit_1", "5. 大眾運輸 · 票價與感應付費", "transit-fares.webp",
     "截圖：Adelaide Metro 官網",
     "Adelaide Metro 公車、火車與輕軌同價，刷卡或感應尖峰四點七五、離峰兩點七零澳幣，兩小時免費轉乘。"),

    ("15_transit_2", "5. 大眾運輸 · 免費市區環線與輕軌", "photo-glenelg-tram.webp",
     "照片：Wikimedia Commons · Normangerman (Public domain)",
     "市區有 98A、98C 與平日 99A、99C 免費環線公車；輕軌南露台至娛樂中心與海邊段皆免收費。"),

    ("16_food_pie", "6. 必吃美食 · 豌豆湯肉派 Pie Floater", "food-pie-floater.webp",
     "照片：Wikimedia Commons (Public domain)",
     "必吃美食首推南澳招牌豌豆湯肉派 Pie Floater，濃郁豌豆泥包覆熱肉派，淋番茄醬最道地。"),

    ("17_food_fuic", "6. 必吃美食 · Farmers Union 冰咖啡", "food-farmers-union.webp",
     "照片：Wikimedia Commons · Industrialerror (CC0)",
     "再配一盒南澳國民飲料 Farmers Union 冰咖啡，在當地人氣甚至超越可樂。"),

    ("18_food_haighs", "6. 必吃美食 · Haigh's 手工巧克力", "food-haighs.webp",
     "照片：Wikimedia Commons · Nicole Kearney (CC BY-SA 4.0)",
     "甜點必買一九一五年創立於阿德萊德的 Haigh's 手工巧克力，造型可愛又適合送禮。"),

    ("19_food_fruchocs", "6. 必吃美食 · FruChocs 巧克力水果球", "food-fruchocs-official.webp",
     "截圖：Menz FruChocs 官網",
     "還有南澳經典零嘴 Menz FruChocs，牛奶巧克力裹著杏桃與水蜜桃果心。"),

    ("20_food_frog_kitch", "6. 必吃美食 · 青蛙蛋糕與吉欽納麵包", "food-frog-cake.webp",
     "照片：Wikimedia Commons · Bilby (CC BY-SA 3.0)",
     "Balfours 青蛙蛋糕與夾滿果醬鮮奶油的吉欽納麵包，都是南澳獨有的懷舊糕點。"),

    ("21_food_market_oyst", "6. 必吃美食 · 中央市場與南澳生蠔", "food-oysters.webp",
     "照片：Wikimedia Commons · Edsel Little (CC BY-SA 2.0)",
     "逛進一八六九年開業的中央市場，現挑在地起司與新鮮肥美的科芬灣生蠔。"),

    ("22_food_yiros", "6. 必吃美食 · 阿德萊德希臘捲餅 Yiros", "food-yiros.webp",
     "照片：Wikimedia Commons · Antonio Fajardo i López (CC BY-SA 3.0)",
     "在阿德萊德，希臘烤肉捲餅稱為 Yiros，熱餅皮夾滿碳烤肉片與優格醬，份量十足。"),

    ("23_food_wine_beer", "6. 必吃美食 · 巴羅莎紅酒與 Coopers 啤酒", "food-coopers.webp",
     "照片：Wikimedia Commons · calflier001 (CC BY-SA 2.0)",
     "最後別忘了品嚐巴羅莎希哈紅酒、阿德萊德精釀 Coopers 啤酒，以及漢多夫德式豬腳！"),
]

CREDITS_LINES = [
    "資料與影像來源",
    "",
    "官方網站截圖（2027-01-02 擷取）：",
    "Adelaide Airport · Adelaide Metro · 澳洲內政部 Home Affairs · Adelaide Central Market",
    "AGSA · SA Museum · Botanic Gardens of SA · Barossa · South Australia Tourism · SeaLink · Menz FruChocs · Coopers · Haigh's",
    "",
    "Wikimedia Commons 實拍照片：",
    "阿德萊德天際線／州立圖書館／南澳博物館／中央市場：Yu Chu Chin (CC BY-SA 4.0)",
    "阿德萊德機場：Luke848 (CC0) ｜ 阿德萊德植物園：Ashton 29 (CC BY-SA 4.0) ｜ 橢圓球場：DXR (CC BY-SA 4.0)",
    "格萊內爾格：Luke Anderson (CC BY-SA 2.0) ｜ 輕軌：Normangerman (Public domain) ｜ 漢多夫：Yeti Hunter (CC BY-SA 3.0)",
    "袋鼠島神奇岩石：Bernard Gagnon (CC BY-SA 4.0) ｜ 豌豆湯肉派：Public domain ｜ Farmers Union 冰咖啡：Industrialerror (CC0)",
    "Haigh's 巧克力：Nicole Kearney (CC BY-SA 4.0) ｜ 青蛙蛋糕／吉欽納麵包：Bilby (CC BY-SA 3.0)",
    "生蠔：Edsel Little (CC BY-SA 2.0) ｜ 希臘捲餅 Yiros：Antonio Fajardo i López (CC BY-SA 3.0)",
    "Coopers 啤酒：calflier001 (CC BY-SA 2.0) ｜ 巴羅莎酒鄉：Tanunda (CC BY-SA 3.0) ｜ 德式豬腳：Erich Ferdinand (CC BY 2.0)",
    "",
    "旁白：繁體中文語音合成 (zh-TW-HsiaoChenNeural)",
]

def ffprobe_dur(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ]).decode().strip()
    return float(out)

async def gen_tts():
    for cid, _, _, _, text in CUES:
        mp3 = WORK / f"{cid}.mp3"
        if not mp3.exists():
            comm = edge_tts.Communicate(text, VOICE, rate="+10%")
            await comm.save(str(mp3))

def draw_rounded_rect(draw, xy, radius, fill):
    draw.rounded_rectangle(xy, radius=radius, fill=fill)

def render_slide(cid, badge, img_name, source, subtitle, out_png: Path):
    W, H = 1920, 1080
    src_im = Image.open(IMG_DIR / img_name).convert("RGB")
    # Blurred dark background
    bg = src_im.resize((W, H), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (12, 16, 24)), 0.65)

    # Fit main image nicely in safe area (leaving room for top badge and bottom subtitle)
    max_w, max_h = 1720, 790
    im_fit = src_im.copy()
    im_fit.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    ix = (W - im_fit.width) // 2
    iy = 96 + (max_h - im_fit.height) // 2

    # Subtle drop shadow
    canvas = bg.convert("RGBA")
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rounded_rectangle([ix - 6, iy - 6, ix + im_fit.width + 6, iy + im_fit.height + 6], radius=14, fill=(0, 0, 0, 140))
    canvas = Image.alpha_composite(canvas, shadow)
    canvas.paste(im_fit.convert("RGBA"), (ix, iy))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    font_badge = ImageFont.truetype(FONT_BOLD, 34)
    font_sub = ImageFont.truetype(FONT_BOLD, 38)
    font_src = ImageFont.truetype(FONT_BOLD, 22)

    # Top-left badge
    bbox = draw.textbbox((0, 0), badge, font=font_badge)
    bw, bh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw_rounded_rect(draw, [44, 28, 44 + bw + 40, 28 + bh + 22], 12, (15, 23, 42, 220))
    draw.text((64, 36), badge, font=font_badge, fill=(248, 250, 252, 255))

    # Top-right source caption
    sb = draw.textbbox((0, 0), source, font=font_src)
    sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    draw_rounded_rect(draw, [W - 44 - sw - 28, 34, W - 44, 34 + sh + 16], 8, (15, 23, 42, 195))
    draw.text((W - 44 - sw - 14, 40), source, font=font_src, fill=(203, 213, 225, 255))

    # Bottom subtitle bar (wrapped cleanly to max 2 lines)
    lines = textwrap.wrap(subtitle, width=32)[:2]
    line_h = 52
    box_h = len(lines) * line_h + 28
    box_y = H - box_h - 24
    draw_rounded_rect(draw, [80, box_y, W - 80, box_y + box_h], 14, (10, 14, 22, 225))
    for i, line in enumerate(lines):
        lb = draw.textbbox((0, 0), line, font=font_sub)
        lw = lb[2] - lb[0]
        draw.text(((W - lw) // 2, box_y + 12 + i * line_h), line, font=font_sub, fill=(255, 255, 255, 255))

    out = Image.alpha_composite(canvas, overlay).convert("RGB")
    out.save(out_png, "PNG")

def render_credits(out_png: Path):
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), (14, 18, 28))
    draw = ImageDraw.Draw(im)
    f_title = ImageFont.truetype(FONT_BOLD, 46)
    f_body = ImageFont.truetype(FONT_BOLD, 24)
    y = 95
    for idx, line in enumerate(CREDITS_LINES):
        if idx == 0:
            tb = draw.textbbox((0, 0), line, font=f_title)
            draw.text(((W - (tb[2] - tb[0])) // 2, y), line, font=f_title, fill=(248, 250, 252))
            y += 76
        elif line == "":
            y += 22
        else:
            tb = draw.textbbox((0, 0), line, font=f_body)
            draw.text(((W - (tb[2] - tb[0])) // 2, y), line, font=f_body, fill=(203, 213, 225))
            y += 42
    im.save(out_png, "PNG")

def main():
    asyncio.run(gen_tts())
    seg_files = []
    total_dur = 0.0
    for cid, badge, img_name, source, text in CUES:
        mp3 = WORK / f"{cid}.mp3"
        dur = ffprobe_dur(mp3) + 0.20
        total_dur += dur
        png = WORK / f"{cid}.png"
        render_slide(cid, badge, img_name, source, text, png)
        seg = WORK / f"{cid}.mp4"
        subprocess.check_call([
            "ffmpeg", "-y", "-loglevel", "error",
            "-loop", "1", "-t", f"{dur:.3f}", "-i", str(png),
            "-i", str(mp3),
            "-c:v", "libx264", "-tune", "stillimage", "-r", "24",
            "-pix_fmt", "yuv420p", "-crf", "26",
            "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
            "-af", "apad=pad_dur=0.20", "-shortest",
            str(seg)
        ])
        seg_files.append(seg)
        print(f"  {cid}: {dur:.2f}s")

    # Credits slide (5.0s silent)
    cred_png = WORK / "99_credits.png"
    render_credits(cred_png)
    cred_seg = WORK / "99_credits.mp4"
    subprocess.check_call([
        "ffmpeg", "-y", "-loglevel", "error",
        "-loop", "1", "-t", "5.0", "-i", str(cred_png),
        "-f", "lavfi", "-t", "5.0", "-i", "anullsrc=r=44100:cl=stereo",
        "-c:v", "libx264", "-tune", "stillimage", "-r", "24",
        "-pix_fmt", "yuv420p", "-crf", "26",
        "-c:a", "aac", "-b:a", "128k", "-shortest",
        str(cred_seg)
    ])
    seg_files.append(cred_seg)
    total_dur += 5.0

    concat_txt = WORK / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in seg_files) + "\n")

    final_mp4 = OUT_DIR / "adelaide-intro.mp4"
    subprocess.check_call([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-c", "copy", "-movflags", "+faststart",
        str(final_mp4)
    ])

    # Poster from 01_intro.png
    Image.open(WORK / "01_intro.png").resize((1280, 720), Image.Resampling.LANCZOS).save(
        OUT_DIR / "adelaide-intro.jpg", "JPEG", quality=86
    )

    # Copy to /workspace/adlvideo/
    import shutil
    shutil.copy2(final_mp4, "/workspace/adlvideo/adelaide-intro.mp4")

    # Build 4x4 contact sheet from evenly spaced frames of the final video
    actual_dur = ffprobe_dur(final_mp4)
    size_mb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"DONE: {final_mp4} | duration={actual_dur:.1f}s ({int(actual_dur//60)}:{int(actual_dur%60):02d}) | size={size_mb:.2f} MB")

    cols, rows = 4, 4
    tw, th = 400, 225
    sheet = Image.new("RGB", (cols * tw, rows * th), (10, 12, 18))
    for i in range(16):
        ts = min(actual_dur - 0.5, (i + 0.5) * actual_dur / 16.0)
        fpng = WORK / f"cs_{i}.png"
        subprocess.check_call([
            "ffmpeg", "-y", "-loglevel", "error",
            "-ss", f"{ts:.2f}", "-i", str(final_mp4),
            "-frames:v", "1", "-vf", f"scale={tw}:{th}", str(fpng)
        ])
        r, c = divmod(i, cols)
        sheet.paste(Image.open(fpng), (c * tw, r * th))
    sheet.save("/workspace/adlvideo/video-contact-sheet.jpg", "JPEG", quality=85)
    print("Saved /workspace/adlvideo/video-contact-sheet.jpg")

if __name__ == "__main__":
    main()
