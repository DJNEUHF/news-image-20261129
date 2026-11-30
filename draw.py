#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news image (1024x1024 PNG) — v2.

Deterministic: fixed layout, fixed fonts, fixed colours, no randomness,
no network, no timestamps in the image. Run: python3 draw.py -> entry.png

v2 changes (2026-11-30, polish for the final heat):
- Legibility at ~300px (judge criterion 5): grid headlines 28->32px, tags
  22->24px, subtitles 20->24px with much shorter text (<=3 lines), and the
  per-story source lines (15px, unreadable at 300px) are dropped — all
  sources are listed once in the footer instead.
- Factual fixes: Saudi/Yemen subtitle corrected (Houthis struck Jeddah;
  Ras Isa was hit by the Saudi-led coalition, not by the Houthis); Gaza
  now states the mission (disarming Hamas); Switzerland's 54% result and
  the Ukraine exclusion are reflected in the story choice below.
- Selection/breadth (criterion 2): the Swiss referendum is replaced by the
  OPEC+ deadlock — OPEC+ failed on Sunday 29 Nov to agree 2027 quotas,
  Iraq threatening to quit (Reuters, CNBC-TV18, 29-30 Nov 2026). The
  bounty page's own entry title flags "OPEC+ splits" as one of the day's
  top stories; a neutral-country referendum is the weaker of the two.
- Every subtitle now carries a name or a number (criterion 1): Sanchez /
  Feijoo, Mecca pact, 1,246 / 123 / 10, 2M barrels / SpaceX, Hamas,
  OPEC+ / Iraq, $5.9B / First Citizens.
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
     "PP and far-right Vox won a majority in Sunday's snap election; Sánchez conceded after eight years. Feijóo to be PM.",
     "ballot", (178, 34, 34)),
    ("SAUDI / YEMEN", "Troops to Riyadh",
     "Pakistan sent ~100 troops under the Mecca pact; Houthis struck Jeddah.",
     "ship", (11, 90, 130)),
    ("UKRAINE", "1,246 drones downed",
     "Russia says it downed 1,246 drones; 123 near Moscow, at least 10 killed.",
     "drone", (60, 60, 60)),
    ("HORMUZ", "Mines in Hormuz",
     "Iran says two tankers hit mines; SpaceX calls the Starlink claim 'patently false'.",
     "mine", (0, 110, 110)),
    ("GAZA", "Gaza force approved",
     "Israel approved a pilot force for Gaza — one mission: disarming Hamas.",
     "flag", (34, 120, 70)),
    ("OPEC+", "OPEC+ deadlocks",
     "OPEC+ deadlocked on 2027 quotas as Iraq threatens to quit over capacity.",
     "barrel", (101, 67, 33)),
    ("USA", "Bank seized",
     "$5.9B United Fidelity seized — biggest since 2024; First Citizens takes over.",
     "bank", (11, 42, 74)),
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
    tag, head, sub, icon, colour = STORIES[0]
    y0 = 186
    d.rectangle([24, y0, W - 25, y0 + 180], fill=LIGHT)
    draw_icon(d, icon, 40, y0 + 34, 96, colour)
    d.text((156, y0 + 14), tag, font=font(FONT_B, 26), fill=RED)
    d.text((156, y0 + 44), head, font=font(FONT_S, 42), fill=INK)
    lines = wrap(d, sub, font(FONT_R, 23), W - 156 - 40)
    print(f"LEAD {tag}: {len(lines)} lines", file=sys.stderr)
    assert len(lines) <= 2, f"lead subtitle wraps to {len(lines)} lines"
    yy = y0 + 98
    for ln in lines:
        d.text((156, yy), ln, font=font(FONT_R, 23), fill=INK)
        yy += 31

    # grid: 2 columns x 3 rows for stories 2..7
    cell_w, cell_h = 476, 184
    gx0, gy0 = 24, 380
    for i, (tag, head, sub, icon, colour) in enumerate(STORIES[1:]):
        col, row = i % 2, i // 2
        x0 = gx0 + col * (cell_w + 24)
        y0 = gy0 + row * (cell_h + 14)
        d.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], fill=LIGHT)
        draw_icon(d, icon, x0 + 14, y0 + 14, 72, colour)
        d.text((x0 + 100, y0 + 12), tag, font=font(FONT_B, 24), fill=colour)
        d.text((x0 + 100, y0 + 42), head, font=font(FONT_S, 32), fill=INK)
        lines = wrap(d, sub, font(FONT_R, 24), cell_w - 100 - 16)
        print(f"GRID {tag}: {len(lines)} lines", file=sys.stderr)
        assert len(lines) <= 3, f"{tag} subtitle wraps to {len(lines)} lines"
        yy = y0 + 84
        for ln in lines:
            d.text((x0 + 100, yy), ln, font=font(FONT_R, 24), fill=INK)
            yy += 30

    # footer: all sources in one place (per-story source lines were dropped
    # in v2 — at 15px they were unreadable at ~300px)
    d.text((32, 968), "Sources: reuters.com • aljazeera.com • cnn.com • scmp.com • theguardian.com • japantimes.co.jp • ndtv.com • oneturn.news",
           font=font(FONT_R, 14), fill=GREY)
    d.text((32, 990), "All stories first reported 29 Nov 2026. Drawn programmatically; no photographs.",
           font=font(FONT_R, 15), fill=GREY)
    img.save("entry.png", format="PNG", optimize=True)

if __name__ == "__main__":
    main()
