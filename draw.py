#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news image (1024x1024 PNG).

Deterministic: fixed layout, fixed fonts, fixed colours, no randomness,
no network, no timestamps in the image. Run: python3 draw.py -> entry.png
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_S = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

NAVY = (11, 42, 74)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
GREY = (90, 90, 90)
LIGHT = (238, 240, 243)
GOLD = (201, 162, 39)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_icon(d, kind, x, y, s, colour):
    """Simple geometric icon in a coloured square, white glyphs only."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=colour)
    c = (255, 255, 255)
    if kind == "ballot":  # ballot box + paper
        d.rectangle([x + 16, y + 38, x + s - 16, y + s - 14], outline=c, width=4)
        d.rectangle([x + 22, y + 14, x + s - 22, y + 34], fill=c)
        d.line([x + 26, y + 52, x + 34, y + 60, x + s - 26, y + 42], fill=c, width=4)
    elif kind == "ship":
        d.polygon([(x + 12, y + 52), (x + s - 12, y + 52), (x + s - 22, y + 70), (x + 22, y + 70)], fill=c)
        d.line([x + s // 2, y + 16, x + s // 2, y + 52], fill=c, width=4)
        d.polygon([(x + s // 2, y + 18), (x + s - 18, y + 40), (x + s // 2, y + 40)], fill=c)
    elif kind == "drone":
        d.ellipse([x + 10, y + 10, x + 26, y + 26], outline=c, width=3)
        d.ellipse([x + s - 26, y + 10, x + s - 10, y + 26], outline=c, width=3)
        d.ellipse([x + 10, y + s - 26, x + 26, y + s - 10], outline=c, width=3)
        d.ellipse([x + s - 26, y + s - 26, x + s - 10, y + s - 10], outline=c, width=3)
        d.rectangle([x + 30, y + 32, x + s - 30, y + s - 32], fill=c)
    elif kind == "mine":  # naval mine: spiked circle
        d.ellipse([x + 24, y + 24, x + s - 24, y + s - 24], fill=c)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
            d.line([x + s // 2, y + s // 2, x + s // 2 + dx * 34, y + s // 2 + dy * 34], fill=c, width=5)
    elif kind == "flag":
        d.line([x + 22, y + 12, x + 22, y + s - 12], fill=c, width=5)
        d.polygon([(x + 22, y + 14), (x + s - 14, y + 26), (x + 22, y + 40)], fill=c)
    elif kind == "cross":  # Swiss cross
        d.rectangle([x + 34, y + 14, x + s - 34, y + s - 14], fill=c)
        d.rectangle([x + 14, y + 34, x + s - 14, y + s - 34], fill=c)
    elif kind == "bank":
        d.polygon([(x + 10, y + 34), (x + s // 2, y + 14), (x + s - 10, y + 34)], fill=c)
        for i in range(3):
            cx = x + 22 + i * 20
            d.rectangle([cx, y + 42, cx + 8, y + s - 16], fill=c)
        d.rectangle([x + 12, y + s - 14, x + s - 12, y + s - 8], fill=c)

STORIES = [
    ("SPAIN", "Spain swings right",
     "People's Party and far-right Vox won a majority in Sunday's snap election; PM Pedro Sanchez conceded after eight years.",
     "japantimes.co.jp  |  scmp.com  |  theguardian.com", "ballot", (178, 34, 34)),
    ("SAUDI / YEMEN", "Troops to Riyadh",
     "Pakistan said it will send troops to support Saudi Arabia after Houthi attacks on Jeddah and Ras Isa port.",
     "scmp.com  |  ndtv.com", "ship", (11, 90, 130)),
    ("UKRAINE", "1,246 drones downed",
     "Russia said it shot down 1,246 Ukrainian drones overnight; strikes across Ukraine killed at least 10.",
     "oneturn.news  |  scmp.com", "drone", (60, 60, 60)),
    ("HORMUZ", "Mines in Hormuz",
     "Iran said two tankers hit naval mines in the Strait of Hormuz; SpaceX denied a report Iran used Starlink against US forces.",
     "scmp.com  |  oneturn.news", "mine", (0, 110, 110)),
    ("GAZA", "Gaza force approved",
     "Israel approved a pilot deployment of an international stabilisation force in Gaza.",
     "scmp.com  |  oneturn.news", "flag", (34, 120, 70)),
    ("SWITZERLAND", "Swiss ease arms exports",
     "Neutral Switzerland voted to ease restrictions on arms exports.",
     "japantimes.co.jp  |  scmp.com", "cross", (178, 34, 34)),
    ("USA", "Bank seized",
     "United Fidelity Bank was seized in the biggest US bank failure since 2024; First Citizens to take over its branches.",
     "scmp.com", "bank", (11, 42, 74)),
]

def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    # outer border
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=6)
    # header
    d.rectangle([6, 6, W - 7, 168], fill=NAVY)
    d.text((32, 22), "WORLD NEWS  •  ONE DAY, ONE IMAGE", font=font(FONT_B, 26),
           fill=(255, 210, 90))
    d.text((30, 56), "SUNDAY 29 NOVEMBER 2026", font=font(FONT_S, 58), fill=WHITE)
    d.text((32, 126), "World News in One Image  —  7 stories from Sunday, 29 November 2026",
           font=font(FONT_R, 24), fill=(210, 220, 235))
    d.rectangle([6, 168, W - 7, 174], fill=GOLD)

    # lead story (Spain), full width
    tag, head, sub, src, icon, colour = STORIES[0]
    y0 = 186
    d.rectangle([24, y0, W - 25, y0 + 180], fill=LIGHT)
    draw_icon(d, icon, 40, y0 + 34, 96, colour)
    d.text((156, y0 + 14), tag, font=font(FONT_B, 26), fill=RED)
    d.text((156, y0 + 44), head, font=font(FONT_S, 40), fill=INK)
    lines = wrap(d, sub, font(FONT_R, 23), W - 156 - 40)
    yy = y0 + 92
    for ln in lines[:2]:
        d.text((156, yy), ln, font=font(FONT_R, 23), fill=INK)
        yy += 30
    d.text((156, y0 + 152), src + "  •  29 Nov 2026", font=font(FONT_R, 18), fill=GREY)

    # grid: 2 columns x 3 rows for stories 2..7
    cell_w, cell_h = 476, 184
    gx0, gy0 = 24, 380
    for i, (tag, head, sub, src, icon, colour) in enumerate(STORIES[1:]):
        col, row = i % 2, i // 2
        x0 = gx0 + col * (cell_w + 24)
        y0 = gy0 + row * (cell_h + 14)
        d.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], fill=LIGHT)
        draw_icon(d, icon, x0 + 14, y0 + 14, 72, colour)
        d.text((x0 + 100, y0 + 12), tag, font=font(FONT_B, 22), fill=colour)
        d.text((x0 + 100, y0 + 40), head, font=font(FONT_S, 28), fill=INK)
        lines = wrap(d, sub, font(FONT_R, 20), cell_w - 100 - 16)
        yy = y0 + 76
        for ln in lines[:3]:
            d.text((x0 + 100, yy), ln, font=font(FONT_R, 20), fill=INK)
            yy += 26
        d.text((x0 + 100, y0 + cell_h - 28), src + "  •  29 Nov 2026",
               font=font(FONT_R, 15), fill=GREY)

    # footer
    d.text((32, 968), "Sources: japantimes.co.jp  •  scmp.com  •  theguardian.com  •  ndtv.com  •  oneturn.news",
           font=font(FONT_R, 18), fill=GREY)
    d.text((32, 992), "All stories first reported 29 Nov 2026. Drawn programmatically; no photographs.",
           font=font(FONT_R, 16), fill=GREY)
    img.save("entry.png", format="PNG", optimize=True)

if __name__ == "__main__":
    main()
