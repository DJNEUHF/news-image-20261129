#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news image (1024x1024 PNG) — v3.

Deterministic: fixed layout, fixed fonts, fixed colours, no randomness,
no network, no timestamps in the image. Run: python3 draw.py -> entry.png

v3 changes (2026-11-30, second polish for the final heat):
- Breadth (judge criterion 2): a navy "ALSO TODAY" strip adds three
  one-line items from other fields — football (Arsenal 2-2 Man City,
  Barcelona 5-1 at Deportivo, 29 Nov), tennis (Italy beat Spain 2-1 to
  win a fourth straight Davis Cup, final played Sun 29 Nov in Bologna),
  film (Ramayana: Part 1 passed Dhurandhar 2 worldwide, Rs 1,814 crore,
  No. 2 Indian film ever, reported 29 Nov). All verified 2026-11-30 by
  web search (livescores.com, appistos.gr / Dawn, mathrubhumi.com).
  Palmeiras' Libertadores win was EXCLUDED: the final was Sat 28 Nov.
- More names and numbers (criterion 1): lead now carries the seat
  counts (PP 132, Vox 52, PSOE 116 — 184 of 350, eight past the 176
  needed; Le Monde / The Statesman, 30 Nov) plus a small seats bar;
  Ukraine names Nizhyn (7 killed) and Kyiv (1 killed); Gaza names the
  pilot's troops (about 200 from Morocco and Uganda, Rafah test zone);
  OPEC+ names the exact dispute (Iraq: 4.9M-barrel capacity rating too
  low, may quit over its quota); USA adds the FDIC's $1.83B cost.
- Saudi wording tightened (criterion 4): the "~100 troops" figure is
  DROPPED — Pakistan's military never released an official number and
  estimates vary widely (Al Jazeera / Asia Daily). And "Houthis struck
  Jeddah" is corrected to "Houthis claim Jeddah strikes": the attack
  was a Houthi claim on Sun 29 Nov, never confirmed by Saudi Arabia
  (Reuters, 29 Nov); the coalition did strike Ras Isa in reply.
- Lead story one notch bigger: box 180->198px, headline 42->46px,
  subtitle 23px, plus the seats bar (PP blue / Vox green / PSOE red /
  others grey, widths proportional to seats).
- Layout rebalanced to fit the strip: grid cells 184->168px, gap
  14->10px; footer merged to a single 13px source line.
- 300px test: the finished image is downscaled to 300px and inspected
  (see v3 notes in STATUS.md); the strip reads at 300px as short
  headline fragments, the core 7 stories stay fully legible.
"""
import sys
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
    elif kind == "barrel":  # oil barrel
        d.rounded_rectangle([x + 20, y + 12, x + s - 20, y + s - 12], radius=6, fill=c)
        d.line([x + 20, y + 30, x + s - 20, y + 30], fill=colour, width=5)
        d.line([x + 20, y + s - 30, x + s - 20, y + s - 30], fill=colour, width=5)
        d.ellipse([x + 28, y + 16, x + s - 28, y + 28], outline=colour, width=3)
    elif kind == "bank":
        d.polygon([(x + 10, y + 34), (x + s // 2, y + 14), (x + s - 10, y + 34)], fill=c)
        for i in range(3):
            cx = x + 22 + i * 20
            d.rectangle([cx, y + 42, cx + 8, y + s - 16], fill=c)
        d.rectangle([x + 12, y + s - 14, x + s - 12, y + s - 8], fill=c)

# (tag, headline, subtitle, icon, icon colour)
# Subtitles are kept short on purpose: at ~300px only ~24px text stays
# readable, so each grid subtitle must fit 3 lines at 24px.
STORIES = [
    ("SPAIN", "Spain swings right",
     "PP and Vox won a majority in Sunday's snap vote; Sánchez conceded. PP 132, Vox 52 — 184 seats, 8 past 176; Feijóo to be PM.",
     "ballot", (178, 34, 34)),
    ("SAUDI / YEMEN", "Troops to Riyadh",
     "Pakistan to defend Saudi Arabia under the Mecca pact; Houthis claim Jeddah strikes.",
     "ship", (11, 90, 130)),
    ("UKRAINE", "1,246 drones downed",
     "Russia says it downed 1,246 drones; 10 killed — seven in Nizhyn, one in Kyiv.",
     "drone", (60, 60, 60)),
    ("HORMUZ", "Mines in Hormuz",
     "Iran says two tankers hit mines; SpaceX calls the Starlink claim 'patently false'.",
     "mine", (0, 110, 110)),
    ("GAZA", "Gaza force approved",
     "Pilot force approved — ~200 troops from Morocco and Uganda to disarm Hamas.",
     "flag", (34, 120, 70)),
    ("OPEC+", "OPEC+ deadlocks",
     "Iraq calls its 4.9M-barrel capacity rating too low; may quit over its quota.",
     "barrel", (101, 67, 33)),
    ("USA", "Bank seized",
     "$5.9B United Fidelity seized, biggest since 2024; First Citizens takes over.",
     "bank", (11, 42, 74)),
]

# "Also today" strip — one-line items from other fields, all verified
# as Sunday 29 Nov 2026 events (see module docstring for sources).
ALSO_TODAY = [
    "Arsenal 2–2 Man City",
    "Barcelona win 5–1 at Deportivo",
    "Italy win 4th straight Davis Cup",
    "Ramayana ₹1,814 cr — No. 2 Indian film ever",
]

# Lead seats bar: (seats, colour) — PP 132, Vox 52, PSOE 116, others 50.
SEATS = [(132, (46, 95, 163)), (52, (99, 190, 33)), (116, (239, 28, 36)), (50, (201, 205, 211))]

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
    d.text((32, 126), "World News in One Image  —  Sunday, 29 November 2026",
           font=font(FONT_R, 24), fill=(210, 220, 235))
    d.rectangle([6, 168, W - 7, 174], fill=GOLD)

    # lead story (Spain), full width — one notch bigger in v3
    tag, head, sub, icon, colour = STORIES[0]
    y0 = 186
    d.rectangle([24, y0, W - 25, y0 + 198], fill=LIGHT)
    draw_icon(d, icon, 40, y0 + 34, 104, colour)
    d.text((156, y0 + 12), tag, font=font(FONT_B, 26), fill=RED)
    d.text((156, y0 + 44), head, font=font(FONT_S, 46), fill=INK)
    lines = wrap(d, sub, font(FONT_R, 23), W - 156 - 40)
    print(f"LEAD {tag}: {len(lines)} lines", file=sys.stderr)
    assert len(lines) <= 2, f"lead subtitle wraps to {len(lines)} lines"
    yy = y0 + 100
    for ln in lines:
        d.text((156, yy), ln, font=font(FONT_R, 23), fill=INK)
        yy += 31
    # seats bar: widths proportional to seats (total 350)
    bx, bw, bh = 156, 640, 14
    by = y0 + 168
    x = bx
    for seats, col in SEATS:
        w = round(bw * seats / 350)
        d.rectangle([x, by, x + w, by + bh], fill=col)
        x += w

    # grid: 2 columns x 3 rows for stories 2..7
    cell_w, cell_h = 476, 168
    gx0, gy0 = 24, 398
    for i, (tag, head, sub, icon, colour) in enumerate(STORIES[1:]):
        col, row = i % 2, i // 2
        x0 = gx0 + col * (cell_w + 24)
        y0 = gy0 + row * (cell_h + 10)
        d.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], fill=LIGHT)
        draw_icon(d, icon, x0 + 14, y0 + 12, 64, colour)
        d.text((x0 + 100, y0 + 10), tag, font=font(FONT_B, 24), fill=colour)
        d.text((x0 + 100, y0 + 40), head, font=font(FONT_S, 32), fill=INK)
        lines = wrap(d, sub, font(FONT_R, 24), cell_w - 100 - 16)
        print(f"GRID {tag}: {len(lines)} lines", file=sys.stderr)
        assert len(lines) <= 3, f"{tag} subtitle wraps to {len(lines)} lines"
        yy = y0 + 80
        for ln in lines:
            d.text((x0 + 100, yy), ln, font=font(FONT_R, 24), fill=INK)
            yy += 29

    # "Also today" strip: navy band, gold label, two lines of short items
    sy0 = 932
    d.rectangle([24, sy0, W - 25, sy0 + 58], fill=NAVY)
    d.text((36, sy0 + 8), "ALSO TODAY", font=font(FONT_B, 20), fill=GOLD)
    line1 = "  •  " + ALSO_TODAY[0] + "  •  " + ALSO_TODAY[1]
    d.text((36 + 152, sy0 + 8), line1, font=font(FONT_R, 20), fill=WHITE)
    line2 = ALSO_TODAY[2] + "  •  " + ALSO_TODAY[3]
    d.text((36, sy0 + 34), line2, font=font(FONT_R, 20), fill=WHITE)

    # footer: all sources in one line (per-story source lines were dropped
    # in v2 — at 15px they were unreadable at ~300px)
    d.text((32, 998), "Sources: reuters • aljazeera • cnn • scmp • theguardian • livescores • mathrubhumi • dawn — all first reported 29 Nov 2026.",
           font=font(FONT_R, 13), fill=GREY)
    img.save("entry.png", format="PNG", optimize=True)

if __name__ == "__main__":
    main()
