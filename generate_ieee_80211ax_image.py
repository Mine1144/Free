from PIL import Image, ImageDraw, ImageFont
from textwrap import wrap
import os

# Canvas settings (A4 at 300 DPI approx -> 2480x3508). We'll use 1654x2339 (~A4 at 150dpi) for lighter file.
WIDTH, HEIGHT = 1654, 2339
MARGIN_X, MARGIN_Y = 80, 80
BG_COLOR = (245, 248, 250)
PRIMARY = (8, 71, 156)     # deep blue
ACCENT = (0, 166, 125)      # teal
TEXT = (22, 28, 35)         # near-black
SUBTLE = (110, 120, 130)
CARD_BG = (255, 255, 255)
CARD_BORDER = (225, 232, 237)

ROOT = "/workspace"
FONTS = {
    "title": os.path.join(ROOT, "assets/fonts/Kanit-Bold.ttf"),
    "bold": os.path.join(ROOT, "assets/fonts/Sarabun-Bold.ttf"),
    "regular": os.path.join(ROOT, "assets/fonts/Sarabun-Regular.ttf"),
}


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        # Fallback to default PIL font if truetype missing
        return ImageFont.load_default()


def draw_wrapped_text(draw: ImageDraw.ImageDraw, text: str, xy: tuple[int, int], font: ImageFont.ImageFont, fill, max_width: int, line_spacing: int = 6) -> int:
    # Wrap text to fit max_width and return the final y position after drawing
    words = text.split()
    lines = []
    current = []
    for w in words:
        test = (" ".join(current + [w])).strip()
        w_width = draw.textlength(test, font=font)
        if w_width <= max_width or not current:
            current.append(w)
        else:
            lines.append(" ".join(current))
            current = [w]
    if current:
        lines.append(" ".join(current))

    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        # compute line height
        ascent, descent = font.getmetrics()
        line_h = ascent + descent + line_spacing
        y += line_h
    return y


def rounded_rectangle(draw: ImageDraw.ImageDraw, xy, radius: int, fill, outline=None, width: int = 1):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=fill, outline=outline, width=width)


def create_infographic(output_path: str):
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Fonts
    title_font = load_font(FONTS["title"], 88)
    h2_font = load_font(FONTS["bold"], 44)
    h3_font = load_font(FONTS["bold"], 34)
    body_font = load_font(FONTS["regular"], 30)
    small_font = load_font(FONTS["regular"], 26)

    # Header band
    header_h = 260
    draw.rectangle([0, 0, WIDTH, header_h], fill=PRIMARY)
    title = "IEEE 802.11ax (Wi‑Fi 6/6E)"
    subtitle = "มาตรฐานเครือข่ายไร้สายยุคใหม่: เร็วขึ้น หน่วงต่ำ รองรับผู้ใช้หนาแน่น"

    title_w = draw.textlength(title, font=title_font)
    draw.text(((WIDTH - title_w)/2, 60), title, font=title_font, fill=(255,255,255))

    sub_w = draw.textlength(subtitle, font=body_font)
    draw.text(((WIDTH - sub_w)/2, 160), subtitle, font=body_font, fill=(230,240,245))

    y = header_h + 30

    # Left column: Key facts card
    col_gap = 30
    col_w = (WIDTH - (MARGIN_X*2) - col_gap) // 2
    left_x = MARGIN_X
    right_x = left_x + col_w + col_gap

    # Card 1: สรุปสั้น
    card1_h = 460
    rounded_rectangle(draw, (left_x, y, left_x + col_w, y + card1_h), radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((left_x + 24, y + 20), "สรุปสั้น", font=h2_font, fill=PRIMARY)

    text1 = (
        "802.11ax ยกระดับ Wi‑Fi โดยเน้นประสิทธิภาพในสภาพแวดล้อมที่มีผู้ใช้งานหนาแน่น "
        "เพิ่มความเร็วเฉลี่ยต่อผู้ใช้ ลดความหน่วง และใช้ช่องสัญญาณได้คุ้มค่ากว่าเดิม"
    )
    y_text = y + 100
    y_text = draw_wrapped_text(draw, text1, (left_x + 24, y_text), body_font, TEXT, max_width=col_w - 48)

    # Bullet points
    bullets = [
        "ความถี่ 2.4/5 และ 6 GHz (6E)",
        "ความกว้างช่อง 20/40/80/160 MHz",
        "ความเร็วเชิงทฤษฎีสูงสุด ~9.6 Gbps",
        "จำนวนสตรีม MIMO สูงสุด 8x8",
    ]
    yb = y_text + 12
    for b in bullets:
        draw.ellipse([left_x + 24, yb + 10, left_x + 24 + 10, yb + 20], fill=ACCENT)
        draw.text((left_x + 40, yb), b, font=body_font, fill=TEXT)
        yb += 48

    # Card 2: เทคโนโลยีหลัก
    y2 = y + card1_h + 24
    card2_h = 700
    rounded_rectangle(draw, (left_x, y2, left_x + col_w, y2 + card2_h), radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((left_x + 24, y2 + 20), "เทคโนโลยีหลัก", font=h2_font, fill=PRIMARY)

    features = [
        ("OFDMA", "แบ่งช่องเป็น subcarrier ย่อย ส่งข้อมูลผู้ใช้หลายคนพร้อมกัน เพิ่มประสิทธิภาพช่องสัญญาณ"),
        ("MU‑MIMO (ขึ้น/ลง)", "ส่ง‑รับพร้อมกันหลายอุปกรณ์ เพิ่มปริมาณงานรวม โดยเฉพาะดาวน์โหลด/อัปโหลดพร้อม ๆ กัน"),
        ("1024‑QAM", "เพิ่มบิตต่อสัญญาณ ทำให้ความเร็วสูงขึ้นเมื่อสัญญาณดี"),
        ("BSS Coloring", "ทำสีเครือข่าย ลดการชนกันของสัญญาณระหว่าง AP ใกล้เคียง เหมาะพื้นที่หนาแน่น"),
        ("TWT (Target Wake Time)", "จัดตารางปลุกอุปกรณ์ IoT ให้ประหยัดพลังงานและลดการชนกัน"),
        ("Spatial Reuse", "ปรับเกณฑ์รับสัญญาณให้ใช้ช่องร่วมกันได้ดีขึ้น")
    ]
    yt = y2 + 100
    for title_f, desc in features:
        draw.text((left_x + 24, yt), f"• {title_f}", font=h3_font, fill=ACCENT)
        yt = draw_wrapped_text(draw, desc, (left_x + 48, yt + 44), body_font, TEXT, max_width=col_w - 72)
        yt += 10

    # Right column
    # Card 3: ประสิทธิภาพและตัวเลขสำคัญ
    card3_h = 520
    rounded_rectangle(draw, (right_x, y, right_x + col_w, y + card3_h), radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((right_x + 24, y + 20), "ประสิทธิภาพสำคัญ", font=h2_font, fill=PRIMARY)

    stats = [
        ("Latency", "หน่วงเฉลี่ยต่ำลงในเครือข่ายหนาแน่น ด้วย OFDMA + TWT"),
        ("Throughput", "ปริมาณงานรวมของ AP สูงขึ้นมากเมื่อมีผู้ใช้จำนวนมาก"),
        ("Efficiency", "ใช้เวลาอากาศอย่างคุ้มค่า ผู้ใช้ได้ความเร็วเฉลี่ยสูงขึ้น"),
    ]
    ys = y + 100
    for k, v in stats:
        draw.text((right_x + 24, ys), k, font=h3_font, fill=ACCENT)
        ys = draw_wrapped_text(draw, v, (right_x + 24, ys + 44), body_font, TEXT, max_width=col_w - 48)
        ys += 8

    # Card 4: การใช้งาน แนะนำ และความเข้ากันได้
    y4 = y + card3_h + 24
    card4_h = 740
    rounded_rectangle(draw, (right_x, y4, right_x + col_w, y4 + card4_h), radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((right_x + 24, y4 + 20), "การใช้งาน & ข้อแนะนำ", font=h2_font, fill=PRIMARY)

    rec_title = "เหมาะกับ"
    recs = [
        "สำนักงาน/โรงเรียน ที่มีผู้ใช้หนาแน่น",
        "อพาร์ตเมนต์/คอนโด หลายเครือข่ายซ้อนทับ",
        "IoT ที่ต้องประหยัดพลังงานด้วย TWT",
        "งานสตรีมมิง/เกมมิงที่เน้นค่าหน่วงต่ำ",
    ]
    yr = y4 + 100
    draw.text((right_x + 24, yr), rec_title, font=h3_font, fill=ACCENT)
    yr += 44
    for r in recs:
        draw.rectangle([right_x + 24, yr + 18, right_x + 24 + 8, yr + 26], fill=ACCENT)
        draw.text((right_x + 40, yr), r, font=body_font, fill=TEXT)
        yr += 46

    notes_title = "ความเข้ากันได้"
    notes_text = (
        "อุปกรณ์ 802.11ax เข้ากันได้ย้อนหลังกับ 802.11a/b/g/n/ac บนย่านความถี่เดียวกัน แต่คุณสมบัติขั้นสูงเช่น OFDMA/1024‑QAM จะทำงานได้เต็มที่เมื่อทั้ง AP และไคลเอนต์รองรับ"
    )
    draw.text((right_x + 24, yr + 12), notes_title, font=h3_font, fill=ACCENT)
    draw_wrapped_text(draw, notes_text, (right_x + 24, yr + 56), body_font, TEXT, max_width=col_w - 48)

    # Footer
    footer = "สรุป: 802.11ax มุ่งเพิ่มประสิทธิภาพในโลกที่แออัด ให้ Wi‑Fi เร็วและเสถียรกว่าเดิม โดยเฉพาะเมื่อมีผู้ใช้จำนวนมาก"
    draw.text((MARGIN_X, HEIGHT - 120), footer, font=small_font, fill=SUBTLE)
    draw.text((WIDTH - MARGIN_X - draw.textlength("@NRPSC Report" , font=small_font), HEIGHT - 120), "@NRPSC Report", font=small_font, fill=SUBTLE)

    img.save(output_path, format="PNG")


if __name__ == "__main__":
    out = os.path.join(ROOT, "ieee_80211ax_infographic.png")
    create_infographic(out)
    print(out)
