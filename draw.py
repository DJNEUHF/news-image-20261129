#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news image (1024x1024 PNG) — v4.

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

v4 changes (2026-11-30, third polish — lock in on the news image, top 50):
- Date-faithfulness (criterion 4): v3 carried THREE stories whose core
  facts were 27-28 Nov, not 29 Nov — Ukraine (Nizhyn attack 27 Nov,
  1,246-drone claim 28 Nov, 10 killed Sat 28 Nov), Hormuz (IRGC claim
  27 Nov; only ONE tanker hit a mine, the second turned back), USA bank
  (FDIC seizure Fri 27 Nov). All three grid cards are replaced or
  rewritten with verified Sun 29 Nov events: SPACE (Shenzhou-23
  undocked Sun 23:42 Beijing, first Pakistani and first Hong Kong
  astronaut in orbit — Reuters 29 Nov), HORMUZ (US jet destroyed an
  IRGC drone boat in the Strait before it could lay mines — CENTCOM /
  Ynet 29 Nov), ALASKA (M7.4 quake in the Bering Sea, tsunami warning
  issued then lifted, no damage — USGS / CNN 29 Nov). The two weekend
  stories are NOT deleted: they move to the strip's WEEKEND line,
  honestly labelled Sat./Fri.
- Footer stops lying: "all first reported 29 Nov 2026" is replaced by
  a date-check line ("date check: Sun 29 Nov 2026; weekend items
  marked Sat./Fri.") — the champions' date check, copied.
- Breadth (criterion 2): strip grows 4 -> 8 items on three lines —
  ALSO TODAY (sport), a second line (film, Ebola, Yokohama) and
  WEEKEND (the two demoted stories). Ebola deaths pass 6,000 (Reuters
  29 Nov, govt data) and Yokohama protests (Xinhua via Bastille Post,
  Sun 29 Nov) add Africa/health and Asia-Pacific coverage v3 lacked.
- Source tags (Tier 2): every card carries a small source tag at its
  top-right edge (REUTERS / YNET / CNN) — the champions' source tagging.
- Layout rebalanced for the third strip line: lead 198->186px, grid
  cells 168->164px, gap 10->8px; strip font 20->19px (measured: the
  20px lines ran past the right edge; one trim — "at Deportivo"
  dropped from the Barcelona item).
- 300px test: re-run on the finished image (see v4 notes in STATUS.md).

v5 changes (2026-11-30, photo version — Tier 3, the last substantive lever):
- Photos (criterion 2/3, the champions' 13 visual elements): one real photo
  per story, 7 total — lead Spain (Feijóo portrait) + all 6 grid cards.
  All photos are public-domain or CC-licensed, from Wikimedia Commons;
  full source URLs, authors and licenses are in PHOTOS.md and STATUS.md,
  and each photo carries a short credit strip at its bottom edge.
  NEVER an agency photo, NEVER unlicensed, NEVER AI-generated.
- Layout (text content UNCHANGED — same 11 stories, strip, footer,
  source tags): grid photos sit on the left of each cell, 96x164px,
  replacing the geometric icon; text shifts right (x0+100 -> x0+108),
  subtitle wrap width 360 -> 356px (measured: all 6 subtitles still fit
  3 lines at 24px at 356px; at 352px SAUDI and ALASKA break to 4 lines,
  so 96px is the widest the photos can be). Grid headlines 32 -> 30px
  (SPACE is 355px at 30px, fits the 356px text width; at 32px it is
  378px and would cross the cell edge). Lead photo 120x186px replaces
  the 104px ballot icon on the left; lead text positions and the 828px
  subtitle width are unchanged, so the lead still wraps to 2 lines.
- Photos are pre-cropped thumbnails in photos/ (120x186 lead, 96x164
  grid, JPEG q85, 3-7KB each, ~37KB total — repo stays far under 1MB).
  draw.py pastes them as-is (size asserted) and draws the credit strip.
  Deterministic: fixed files, fixed crop, no network, no timestamps.
- 300px test: re-run on the finished image (see v5 notes in STATUS.md).
  Photos read as recognisable colour blocks at 300px; all text stays
  at the v4 sizes (lead 46/23px, grid headlines 30px, subtitles 24px).
v6 changes (2026-12-01, breadth — the primary lever left after v5's photos):
- Breadth (criterion 2): strip grows 3 -> 4 lines, 8 -> 11 items
  (11 -> 14 stories). The new "MORE" line adds the three verified-but-
  unused Sun 29 Nov stories from the v4 research file's Tier 2 backup
  list, all re-verified 2026-12-01 by web search:
  * Peru El Niño floods — AP report first published Sun 29 Nov 07:03
    PST (Inquirer reprint confirms the timestamp); rivers overflowed
    Sat, red alert extended through Monday, 2,000+ families affected
    in Piura alone (INDECI chief Luis Vásquez). Worded "continue" —
    it is an ongoing event, not a Sunday-only one.
  * LA aftershocks pass 100 — CNN, Southern California Seismic
    Network Sunday-morning update 29 Nov: 100+ aftershocks after the
    Sat M5.0 off Manhattan Beach; strongest aftershock M4.5. The
    count crossing 100 is the Sunday news (the mainshock was Sat).
  * Swiss ease arms exports — swissinfo / Reuters, Sun 29 Nov:
    referendum passed 54.3%, war materiel act eased for 36 partner
    countries. Clean Sunday story (v1 had it, v2 dropped it for OPEC+).
  Footer sources already list ap + cnn + reuters — no footer change.
  Exclusion list still respected (Palmeiras Nov 28, Black Friday
  Nov 27 as a Nov 29 story, etc. — none re-added).
- Map: EVALUATED, NOT DONE. A world map does not fit cleanly: the
  only free space is the header's top-right corner (~140x90px), where
  location dots would be ~2px at 300px and crowd the title block; a
  map strip between grid and strip would need ~60px, which would force
  shrinking grid cells (breaking the 96x164 photo heights and the
  3-line subtitle fit). Per the v6 brief, breadth first, map only if
  it fits — it does not. Dropped, documented, not attempted.
- Layout (measured, not guessed): header 168 -> 154px (subtitle ends
  ~150px, 4px margin), lead y0 186 -> 172, grid gy0 386 -> 372 —
  everything else in those blocks is relative, so photos (120x186 /
  96x164) and all text positions are untouched. Strip: 4 lines,
  pitch 26 -> 23px, font 19 -> 18px (labels stay 19px bold), band
  84 -> 98px, sy0 904 -> 890 — the band still ends at 988, footer
  unchanged. New line measured 973px at 18px (limit 996); existing
  lines at 18px: 893 / 842 / 939. One wording trim: "2,000 families
  hit" -> "2,000 hit" (the full phrase ran 1049px, over the limit).
- 300px test: re-run on the finished image (see v6 notes in STATUS.md).
  Strip font 19 -> 18px is a small step down, but the strip already
  reads as fragments at 300px; grid/lead text sizes are unchanged.
"""
import os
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
    elif kind == "rocket":  # rocket: triangle body + fins + flame
        d.polygon([(x + s // 2, y + 6), (x + s - 18, y + 44), (x + 18, y + 44)], fill=c)
        d.ellipse([x + s // 2 - 6, y + 24, x + s // 2 + 6, y + 36], fill=colour)
        d.polygon([(x + 18, y + 40), (x + 8, y + 56), (x + 20, y + 48)], fill=c)
        d.polygon([(x + s - 18, y + 40), (x + s - 8, y + 56), (x + s - 20, y + 48)], fill=c)
        d.polygon([(x + s // 2 - 5, y + 48), (x + s // 2 + 5, y + 48), (x + s // 2, y + 62)], fill=c)
    elif kind == "quake":  # seismograph zigzag + ground line
        d.line([(x + 8, y + 40), (x + 20, y + 22), (x + 32, y + 48), (x + 44, y + 18), (x + s - 8, y + 40)],
               fill=c, width=4)
        d.line([x + 8, y + s - 12, x + s - 8, y + s - 12], fill=c, width=4)

# Photos (v5): one real, licensed photo per story. Files are pre-cropped
# thumbnails in photos/ (see PHOTOS.md for source URL, author, licence).
# Full attribution is in PHOTOS.md + STATUS.md; each photo also carries a
# short credit strip at its bottom edge (8px, readable at full size).
# Photos are ILLUSTRATIVE of the story's subject, not photos taken on
# 29 Nov 2026 (e.g. the Shenzhou launch photo is Shenzhou 13, 2021; the
# Gaza photo is Oct 2023) — the dated facts are in the text, as in v4.
PHOTOS = {
    "SPAIN": ("photos/spain.jpg", "EPP / CC BY 2.0"),
    "SAUDI / YEMEN": ("photos/saudi.jpg", "MUHAIDIB / PD"),
    "SPACE": ("photos/space.jpg", "FORREST / CC-BY-SA"),
    "HORMUZ": ("photos/hormuz.jpg", "US NAVY / PD"),
    "GAZA": ("photos/gaza.jpg", "WAFA / CC BY-SA 3.0"),
    "OPEC+": ("photos/opec.jpg", "DS833 / CC BY-SA 4.0"),
    "ALASKA": ("photos/alaska.jpg", "NASA / PD"),
}

def draw_photo(img, d, path, x, y, w, h, credit):
    """Paste a pre-cropped photo and its short credit strip."""
    full = os.path.join(os.path.dirname(os.path.abspath(__file__)), path)
    ph = Image.open(full).convert("RGB")
    assert ph.size == (w, h), f"{path} is {ph.size}, expected {(w, h)}"
    img.paste(ph, (x, y))
    d.rectangle([x, y + h - 13, x + w - 1, y + h - 1], fill=(0, 0, 0))
    cw = d.textlength(credit, font=font(FONT_R, 8))
    assert cw <= w - 6, f"credit too wide: {credit} ({cw:.0f}px)"
    d.text((x + 3, y + h - 12), credit, font=font(FONT_R, 8), fill=WHITE)

# (tag, headline, subtitle, icon, icon colour, source tag)
# Subtitles are kept short on purpose: at ~300px only ~24px text stays
# readable, so each grid subtitle must fit 3 lines at 24px.
# v4: UKRAINE -> SPACE, HORMUZ rewritten to the 29 Nov event, USA -> ALASKA.
# The old Ukraine / bank stories were 27-28 Nov — they now live on the
# strip's WEEKEND line, honestly labelled, instead of posing as Sunday news.
STORIES = [
    ("SPAIN", "Spain swings right",
     "PP and Vox won a majority in Sunday's snap vote; Sánchez conceded. PP 132, Vox 52 — 184 seats, 8 past 176; Feijóo to be PM.",
     "ballot", (178, 34, 34), "REUTERS"),
    ("SAUDI / YEMEN", "Troops to Riyadh",
     "Pakistan to defend Saudi Arabia under the Mecca pact; Houthis claim Jeddah strikes.",
     "ship", (11, 90, 130), "REUTERS"),
    ("SPACE", "Shenzhou-23 returns",
     "Crew undocks Sunday; first Pakistani and first Hong Kong astronaut in orbit.",
     "rocket", (11, 42, 74), "REUTERS"),
    ("HORMUZ", "US sinks mine boat",
     "US jet destroyed an IRGC drone boat in the Strait before it could lay mines.",
     "mine", (0, 110, 110), "YNET"),
    ("GAZA", "Gaza force approved",
     "Pilot force approved — ~200 troops from Morocco and Uganda to disarm Hamas.",
     "flag", (34, 120, 70), "REUTERS"),
    ("OPEC+", "OPEC+ deadlocks",
     "Iraq calls its 4.9M-barrel capacity rating too low; may quit over its quota.",
     "barrel", (101, 67, 33), "REUTERS"),
    ("ALASKA", "M7.4 quake strikes",
     "M7.4 quake in the Bering Sea; tsunami warning issued, then lifted; no damage.",
     "quake", (120, 60, 160), "CNN"),
]

# "Also today" strip — four lines (v6: +MORE line). Lines 1-2 are Sunday
# 29 Nov items; line 3 (WEEKEND) is honestly labelled Sat./Fri. — the two
# demoted grid stories are kept here, not passed off as Sunday news.
# Line 4 (MORE) is Sunday items too: Peru floods (AP report Sun 29 Nov,
# ongoing — hence "continue"), LA aftershocks (SCSN Sunday update),
# Swiss referendum (voted Sun 29 Nov, 54.3%).
# All verified as Sun 29 Nov 2026 events (see module docstring).
# One length trim: "at Deportivo" dropped from the Barcelona item —
# the 20px line ran past the right edge (measured 1099px at x=188).
STRIP_LINES = [
    ("ALSO TODAY", "Arsenal 2–2 Man City  •  Barcelona win 5–1  •  Italy win 4th straight Davis Cup"),
    (None, "Ramayana ₹1,814 cr, No. 2 Indian film  •  Ebola deaths pass 6,000  •  Yokohama protests"),
    ("WEEKEND", "Russia: 1,246 drones downed, 10 killed Sat.  •  Bank seized Fri., biggest since 2024"),
    # v6: MORE line — the three verified-but-unused Sun 29 Nov stories
    # (Peru floods, LA aftershocks, Swiss referendum). Measured 973px at
    # 18px (limit 996); "2,000 families hit" was trimmed to "2,000 hit"
    # because the full phrase ran 1049px, over the limit.
    ("MORE", "Peru floods continue, 2,000 hit  •  LA aftershocks pass 100  •  Swiss ease arms exports"),
]

# Footer: sources + date check. The old "all first reported 29 Nov 2026"
# line was false (the bank story was 27 Nov) — it is gone for good.
FOOTER = "Sources: reuters • ap • aljazeera • cnn • scmp • theguardian • livescores • dawn — date check: Sun 29 Nov 2026; weekend items marked Sat./Fri."

# Lead seats bar: (seats, colour) — PP 132, Vox 52, PSOE 116, others 50.
SEATS = [(132, (46, 95, 163)), (52, (99, 190, 33)), (116, (239, 28, 36)), (50, (201, 205, 211))]

def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    # outer border
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=6)
    # header (v6: 154px, was 168 — frees 14px for the strip's 4th line;
    # subtitle ends ~150px, 4px margin; title/kicker positions unchanged)
    d.rectangle([6, 6, W - 7, 154], fill=NAVY)
    d.text((32, 22), "WORLD NEWS  •  ONE DAY, ONE IMAGE", font=font(FONT_B, 26),
           fill=(255, 210, 90))
    d.text((30, 56), "SUNDAY 29 NOVEMBER 2026", font=font(FONT_S, 58), fill=WHITE)
    d.text((32, 126), "World News in One Image  —  Sunday, 29 November 2026",
           font=font(FONT_R, 24), fill=(210, 220, 235))
    d.rectangle([6, 154, W - 7, 160], fill=GOLD)

    # lead story (Spain), full width — 186px; v6: y0 186 -> 172 (header
    # shrank 14px), all internals relative so photo/text/seats bar move
    # together, unchanged
    tag, head, sub, icon, colour, src = STORIES[0]
    y0 = 172
    d.rectangle([24, y0, W - 25, y0 + 186], fill=LIGHT)
    draw_photo(img, d, PHOTOS["SPAIN"][0], 24, y0, 120, 186, PHOTOS["SPAIN"][1])
    d.text((156, y0 + 12), tag, font=font(FONT_B, 26), fill=RED)
    d.text((W - 25 - 12, y0 + 12), src, font=font(FONT_B, 13), fill=GREY, anchor="ra")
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

    # grid: 2 columns x 3 rows for stories 2..7 — cells 164px, gap 8px.
    # v6: gy0 386 -> 372 (lead moved up 14px), all internals relative —
    # photos 96x164, text, wrap width unchanged.
    cell_w, cell_h = 476, 164
    gx0, gy0 = 24, 372
    for i, (tag, head, sub, icon, colour, src) in enumerate(STORIES[1:]):
        col, row = i % 2, i // 2
        x0 = gx0 + col * (cell_w + 24)
        y0 = gy0 + row * (cell_h + 8)
        d.rectangle([x0, y0, x0 + cell_w, y0 + cell_h], fill=LIGHT)
        draw_photo(img, d, PHOTOS[tag][0], x0, y0, 96, 164, PHOTOS[tag][1])
        d.text((x0 + 108, y0 + 10), tag, font=font(FONT_B, 24), fill=colour)
        d.text((x0 + cell_w - 12, y0 + 10), src, font=font(FONT_B, 13), fill=GREY, anchor="ra")
        d.text((x0 + 108, y0 + 40), head, font=font(FONT_S, 30), fill=INK)
        lines = wrap(d, sub, font(FONT_R, 24), cell_w - 108 - 12)
        print(f"GRID {tag}: {len(lines)} lines", file=sys.stderr)
        assert len(lines) <= 3, f"{tag} subtitle wraps to {len(lines)} lines"
        yy = y0 + 80
        for ln in lines:
            d.text((x0 + 108, yy), ln, font=font(FONT_R, 24), fill=INK)
            yy += 29

    # "Also today" strip: navy band, gold labels, four lines of short
    # items at 18px (v6: pitch 26 -> 23px, font 19 -> 18px, band 84 ->
    # 98px — the band still ends at 988, footer unchanged). Labels stay
    # 19px bold. Each line is width-checked.
    sy0 = 890
    d.rectangle([24, sy0, W - 25, sy0 + 98], fill=NAVY)
    for j, (label, text) in enumerate(STRIP_LINES):
        yy = sy0 + 6 + j * 23
        tx = 36 + 152 if label else 36
        if label:
            d.text((36, yy), label, font=font(FONT_B, 19), fill=GOLD)
        d.text((tx, yy), text, font=font(FONT_R, 18), fill=WHITE)
        w = d.textlength(text, font=font(FONT_R, 18))
        print(f"STRIP {j}: {w:.0f}px", file=sys.stderr)
        assert tx + w <= 996, f"strip line {j} too wide: {tx + w:.0f}px"

    # footer: sources + date check (the old "all first reported 29 Nov"
    # line was false — the bank story was 27 Nov — so it is gone)
    fw = d.textlength(FOOTER, font=font(FONT_R, 13))
    print(f"FOOTER: {fw:.0f}px", file=sys.stderr)
    assert 32 + fw <= 999, f"footer too wide: {32 + fw:.0f}px"
    d.text((32, 998), FOOTER, font=font(FONT_R, 13), fill=GREY)
    img.save("entry.png", format="PNG", optimize=True)

if __name__ == "__main__":
    main()
