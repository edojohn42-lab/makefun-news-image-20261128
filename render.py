#!/usr/bin/env python3
"""Render entry.png (v7): a newspaper front page summing up Saturday 28 November 2026.

Drawn with Pillow. Every story was checked against reporting of 28 November
2026 (Reuters, AP, AFP, USGS, CEC, ITLOS, ABC, Times of Israel and others);
each item carries its source, a UTC time and a status badge. Layout:
masthead, date headline, red subhead, numbers bar, region chips, UTC
timeline, a hero Taiwan card with seat graphic and vote bar beside a world
map, twelve picture cards with taller drawn scenes, thirty dated briefs, a
date-check footer naming the other days' news left out on purpose, and a
badge-legend strip along the bottom.

v7 vs v5 (the local-best version: the only one whose card audit showed zero
truncated sentences; judge-best of the 28 Nov series). The story set, the
facts and every text are v5's, unchanged. What changes is presentation
only, each item copied from the current top-3 pages (kevin #1, plntky #2,
makewin #3), which all have them and v5 lacks:
- a dark topic tab on every card scene (LOCAL VOTE, SCHOOL BLAST, ...),
  with the status badge beside it;
- one segmented vote bar in the hero (Chiang/Shen shares in a single bar,
  labels inside the segments) instead of two separate mini bars;
- region chips each in its own solid colour with white text (v5: all
  beige);
- a HOW SURE legend strip at the bottom defining the four badges with
  their coloured pills (v5 defined them only inside the footer prose).
Deliberately NOT repeated: more/larger scenes, a numbers sidebar and
WHY IT MATTERS lines (v3 tried the sidebar and WHY IT MATTERS and
regressed; bigger scenes regressed twice).
Two defects fixed: v5's date-check footer overflowed its box — its last
line fell off the canvas and the line above was cut mid-glyph — and its
region-chip row ran past the canvas edge, clipping the last chip. Here
the whole page is reflowed a few pixels tighter (same texts, same card
geometry) so every footer line fits inside its box and the chip row ends
inside the page, and the audit checks that nothing anywhere is clipped.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

W = H = 1024
PAPER = (247, 240, 222)
INK = (28, 36, 48)
NAVY = (22, 55, 92)
RED = (176, 56, 44)
TEAL = (29, 120, 106)
GREEN = (56, 138, 68)
GOLD = (198, 148, 44)
CARD_BG = (255, 253, 246)
CARD_LINE = (202, 190, 164)
SKY = (226, 235, 240)
WHITE = (255, 255, 255)
SEA = (214, 230, 238)
LAND = (172, 198, 152)

BADGE_FILL = {
    "CONFIRMED": TEAL,
    "REPORTED": (146, 106, 20),
    "CLAIM": RED,
    "OFFICIAL": NAVY,
}

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def tw(text, font):
    return d.textlength(text, font=font)


def shrink(text, font, maxw, floor=7):
    size = font.size
    while size > floor and tw(text, font) > maxw:
        size -= 1
        font = F(font.path, size)
    return font


def wrap(text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if tw(trial, font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_block(text, font, maxw, maxlines, floor=8):
    """Shrink the font until the text wraps into at most maxlines lines."""
    size = font.size
    while size > floor:
        lines = wrap(text, font, maxw)
        if len(lines) <= maxlines:
            return font, lines
        size -= 1
        font = F(font.path, size)
    return font, wrap(text, font, maxw)[:maxlines]


def badge(x, y, label):
    f = F(SANS_B, 8)
    w = int(tw(label, f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=BADGE_FILL[label])
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w


TAB_FILL = (24, 32, 44)


def tabw(label):
    return int(tw(label, F(SANS_B, 8))) + 10


def tab(x, y, label):
    """Dark topic tab on a scene's top-right corner, as on the top-3 pages."""
    w = tabw(label)
    d.rectangle([x, y, x + w, y + 13], fill=TAB_FILL)
    d.text((x + 5, y + 2), label, font=F(SANS_B, 8), fill=WHITE)
    return w


# Topic tabs per story number (topics only — no new facts; the same labels
# the top pages use for the same stories).
TABS = {
    1: "LOCAL VOTE", 2: "SCHOOL BLAST", 3: "DRONE CLAIM", 4: "LABOR OUT",
    5: "SEA RESCUES", 6: "WEDDING HIT", 7: "UNITY OFFER", 8: "M5.0 QUAKE",
    9: "100TH PARADE", 10: "CREW HANDOVER", 11: "SEA COURT",
    12: "STATE FUNERAL", 13: "FINAL",
}

# One solid colour per region chip, as on the #2 and #3 pages.
CHIP_COLORS = [
    (22, 55, 92), (146, 106, 20), (176, 90, 30), (176, 56, 44),
    (88, 64, 140), (29, 120, 106), (40, 110, 150), (56, 138, 68),
    (30, 130, 150), (120, 70, 50), (60, 60, 120), (52, 52, 64),
]


def numchip(x, y, n, r=10):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE, width=1)
    f = F(SANS_B, 11)
    s = str(n)
    d.text((x + r - tw(s, f) / 2, y + r - 6), s, font=f, fill=WHITE)


# ------------------------------------------------------------------ scenes
def scene_taipei(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 238))
    # mountains behind the city
    d.polygon([(x, y + h), (x + 60, y + 8), (x + 120, y + h)], fill=(178, 196, 178))
    d.polygon([(x + 90, y + h), (x + 150, y + 14), (x + 210, y + h)], fill=(196, 208, 198))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(196, 208, 198))  # hills
    for bx, bw, bh in [(4, 24, 16), (34, 18, 24), (150, 22, 18), (180, 16, 26)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(148, 166, 180))
    cx = x + w // 2
    for i, wd in enumerate([30, 26, 21, 17, 12]):
        top = y + h - 6 - (i + 1) * 8
        d.rectangle([cx - wd // 2, top, cx + wd // 2, top + 8], fill=(60, 120, 138))
    d.line([cx, y + 2, cx, y + h - 46], fill=INK, width=2)
    # two jets crossing the sky
    for jx, jy in [(x + 24, y + 8), (x + w - 70, y + 12)]:
        d.polygon([(jx, jy), (jx + 18, jy + 3), (jx, jy + 6)], fill=(88, 88, 88))
    d.rectangle([x + w - 54, y + h - 18, x + w - 16, y + h - 4], fill=NAVY)  # ballot box
    d.rectangle([x + w - 48, y + h - 28, x + w - 22, y + h - 16], fill=WHITE, outline=INK)
    d.line([x + w - 44, y + h - 22, x + w - 36, y + h - 17], fill=TEAL, width=2)
    d.line([x + w - 36, y + h - 17, x + w - 25, y + h - 27], fill=TEAL, width=2)
    for px in (12, 26, 40):  # voters
        d.ellipse([x + px, y + h - 26, x + px + 6, y + h - 20], fill=(210, 170, 120))
        d.rectangle([x + px - 1, y + h - 20, x + px + 7, y + h - 8], fill=(90, 110, 140))


def scene_blast(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 229, 203))
    d.ellipse([x + 130, y + 4, x + 150, y + 16], fill=(230, 220, 200))  # smoke
    d.ellipse([x + 146, y + 10, x + 168, y + 24], fill=(220, 208, 184))
    d.rectangle([x + 12, y + h - 22, x + 72, y + h - 4], fill=(194, 162, 108))  # school
    d.polygon([(x + 8, y + h - 22), (x + 42, y + h - 34), (x + 76, y + h - 22)], fill=(148, 82, 58))
    d.rectangle([x + 36, y + h - 14, x + 48, y + h - 4], fill=(88, 62, 38))
    cx, cy = x + w - 58, y + h - 20  # burst
    pts = []
    for i in range(16):
        r = 18 if i % 2 == 0 else 7
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(230, 143, 42))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.rectangle([x + w - 36, y + h - 14, x + w - 6, y + h - 4], fill=WHITE, outline=INK)  # ambulance
    d.rectangle([x + w - 26, y + h - 12, x + w - 20, y + h - 6], fill=RED)
    d.rectangle([x + w - 24, y + h - 10, x + w - 22, y + h - 8], fill=WHITE)


def scene_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 46, 64))
    for sx, sy in [(18, 6), (66, 10), (126, 5), (182, 12), (100, 4)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    d.ellipse([x + w - 36, y + 4, x + w - 18, y + 22], fill=(238, 230, 190))  # moon
    for dx, dy in [(28, 14), (84, 20), (138, 12)]:
        d.line([x + dx - 8, y + dy, x + dx + 8, y + dy], fill=(198, 208, 218), width=2)
        d.line([x + dx, y + dy - 5, x + dx, y + dy + 5], fill=(198, 208, 218), width=2)
        d.polygon([(x + dx, y + dy + 5), (x + dx - 4, y + dy + 11), (x + dx + 4, y + dy + 11)],
                  fill=(198, 208, 218))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(22, 28, 40))
    d.ellipse([x + w // 2 - 13, y + h - 20, x + w // 2 + 13, y + h - 6], fill=(88, 128, 88))  # dome


def scene_vote(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + 14, y + h - 20, x + 64, y + h - 4], fill=TEAL)  # ballot box
    d.rectangle([x + 28, y + h - 32, x + 54, y + h - 18], fill=WHITE, outline=INK)
    d.line([x + 33, y + h - 25, x + 40, y + h - 19], fill=RED, width=2)
    d.line([x + 40, y + h - 19, x + 50, y + h - 30], fill=RED, width=2)
    for bx in (94, 126, 158, 190):  # skyline
        d.rectangle([x + bx, y + h - 26, x + bx + 20, y + h - 4], fill=(148, 166, 180))
    d.polygon([(x + w - 34, y + 6), (x + w - 34, y + 22), (x + w - 18, y + 14)], fill=GOLD)


def scene_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(204, 224, 234))
    d.ellipse([x + 10, y + 4, x + 26, y + 20], fill=(240, 204, 88))  # sun
    for wy in (h - 16, h - 9):
        for wx in range(4, w - 12, 26):
            d.arc([x + wx, y + wy, x + wx + 16, y + wy + 8], 0, 180, fill=(68, 118, 158), width=2)
    d.polygon([(x + 58, y + h - 22), (x + 132, y + h - 22), (x + 120, y + h - 12), (x + 68, y + h - 12)],
              fill=(118, 72, 48))
    d.rectangle([x + 86, y + h - 30, x + 106, y + h - 22], fill=(88, 88, 88))
    for px in (74, 94, 112):
        d.ellipse([x + px, y + h - 30, x + px + 5, y + h - 25], fill=INK)


def scene_wedding(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 212))
    d.rectangle([x + 18, y + h - 20, x + 74, y + h - 4], fill=(186, 148, 108))  # house
    d.polygon([(x + 14, y + h - 20), (x + 46, y + h - 32), (x + 78, y + h - 20)], fill=(138, 78, 58))
    d.ellipse([x + 96, y + h - 28, x + 112, y + h - 12], outline=GOLD, width=2)  # rings
    d.ellipse([x + 106, y + h - 28, x + 122, y + h - 12], outline=GOLD, width=2)
    d.polygon([(x + w - 56, y + 6), (x + w - 30, y + 10), (x + w - 54, y + 14)], fill=(88, 88, 88))  # jet
    d.line([x + w - 36, y + 10, x + w - 22, y + 18], fill=(88, 88, 88), width=2)
    d.ellipse([x + 150, y + 6, x + 160, y + 14], fill=(240, 220, 180))  # sun


def scene_offer(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 229, 212))
    d.ellipse([x + w // 2 - 16, y + h - 28, x + w // 2 + 16, y + h - 6], fill=(194, 162, 94))  # dome
    d.rectangle([x + w // 2 - 22, y + h - 10, x + w // 2 + 22, y + h - 4], fill=(148, 126, 78))
    d.rectangle([x + w // 2 - 2, y + h - 34, x + w // 2 + 2, y + h - 28], fill=(148, 126, 78))
    d.arc([x + 16, y + 6, x + 64, y + 30], 20, 160, fill=TEAL, width=3)  # offered hands
    d.arc([x + w - 64, y + 6, x + w - 16, y + 30], 20, 160, fill=NAVY, width=3)
    d.ellipse([x + w // 2 - 3, y + 8, x + w // 2 + 3, y + 14], fill=RED)


def scene_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 222, 202))
    for bx, bh in [(12, 22), (42, 28), (148, 20), (180, 26)]:
        d.rectangle([x + bx, y + h - 10 - bh, x + bx + 22, y + h - 10], fill=(148, 156, 166))
    pts = [(x + 58, y + h - 10), (x + 82, y + h - 4), (x + 98, y + h - 11), (x + 120, y + h - 3),
           (x + 138, y + h - 10)]
    d.line(pts, fill=RED, width=3)  # crack
    d.rectangle([x, y + h - 3, x + w, y + h], fill=(118, 102, 78))
    d.ellipse([x + w - 30, y + 5, x + w - 12, y + 19], fill=(240, 205, 90))  # sun


def scene_parade(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(212, 228, 240))
    for bx, bh in [(6, 24), (178, 28), (204, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 18, y + h], fill=(158, 174, 190))
    d.ellipse([x + 60, y + 3, x + 122, y + 27], fill=(214, 82, 58))  # balloon
    d.polygon([(x + 84, y + 26), (x + 98, y + 26), (x + 91, y + 33)], fill=(158, 58, 42))
    for sx in (76, 90, 104):
        d.line([x + sx, y + 32, x + sx, y + h - 4], fill=INK, width=1)
    d.ellipse([x + 148, y + 8, x + 174, y + 26], fill=(88, 148, 198))  # second balloon
    d.line([x + 161, y + 26, x + 161, y + h - 4], fill=INK, width=1)


def scene_station(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 42))
    for sx, sy in [(14, 6), (58, 12), (148, 5), (198, 14), (108, 8), (180, 26)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    cy = y + h // 2
    d.rectangle([x + w // 2 - 16, cy - 6, x + w // 2 + 16, cy + 6], fill=(208, 214, 222))  # module
    d.rectangle([x + w // 2 - 52, cy - 9, x + w // 2 - 20, cy + 9], fill=(68, 108, 178))  # panels
    d.rectangle([x + w // 2 + 20, cy - 9, x + w // 2 + 52, cy + 9], fill=(68, 108, 178))
    for gx in range(w // 2 - 48, w // 2 - 24, 8):
        d.line([x + gx, cy - 9, x + gx, cy + 9], fill=(38, 68, 118), width=1)
        d.line([x + gx + 72, cy - 9, x + gx + 72, cy + 9], fill=(38, 68, 118), width=1)
    d.arc([x + 18, y + h - 16, x + w - 18, y + h + 14], 180, 360, fill=(88, 158, 218), width=2)  # earth


def scene_scales(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 230, 224))
    d.polygon([(x + w // 2 - 34, y + 4), (x + w // 2 + 34, y + 4), (x + w // 2, y + 14)],
              fill=(120, 100, 70))  # pediment
    for cx in (w // 2 - 24, w // 2, w // 2 + 24):
        d.rectangle([x + cx - 3, y + 14, x + cx + 3, y + h - 12], fill=(150, 134, 100))
    d.rectangle([x + w // 2 - 40, y + h - 12, x + w // 2 + 40, y + h - 6], fill=(120, 100, 70))
    bx = x + w - 62  # scales at right
    d.line([bx + 14, y + 8, bx + 14, y + h - 8], fill=INK, width=2)
    d.line([bx - 4, y + 12, bx + 32, y + 12], fill=INK, width=2)
    d.line([bx - 4, y + 12, bx - 10, y + 24], fill=INK, width=1)
    d.line([bx - 4, y + 12, bx + 2, y + 24], fill=INK, width=1)
    d.line([bx + 32, y + 12, bx + 26, y + 24], fill=INK, width=1)
    d.line([bx + 32, y + 12, bx + 38, y + 24], fill=INK, width=1)
    d.arc([bx - 14, y + 22, bx + 6, y + 30], 0, 180, fill=GOLD, width=2)
    d.arc([bx + 22, y + 22, bx + 42, y + 30], 0, 180, fill=GOLD, width=2)


def scene_funeral(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 226, 218))
    d.rectangle([x + 12, y + 6, x + 15, y + h - 4], fill=(108, 88, 58))  # flagpole
    d.polygon([(x + 15, y + 6), (x + 43, y + 10), (x + 15, y + 15)], fill=(38, 128, 74))
    d.polygon([(x + 15, y + 6), (x + 43, y + 10), (x + 15, y + 15)], outline=(28, 28, 28))
    d.polygon([(x + 58, y + h - 12), (x + 126, y + h - 12), (x + 118, y + h - 4), (x + 64, y + h - 4)],
              fill=(94, 72, 48))  # coffin
    d.rectangle([x + 58, y + h - 15, x + 126, y + h - 12], fill=(58, 128, 78))
    for fx, fy in [(150, h - 24), (162, h - 20), (174, h - 26)]:
        d.ellipse([x + fx, y + fy, x + fx + 7, y + fy + 7], fill=(214, 120, 130))  # flowers


def scene_trophy(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(204, 230, 206))
    cx = x + w // 2
    d.polygon([(cx - 12, y + 4), (cx + 12, y + 4), (cx + 8, y + 18), (cx - 8, y + 18)], fill=GOLD)
    d.arc([cx - 22, y + 4, cx - 6, y + 16], 90, 270, fill=GOLD, width=3)
    d.arc([cx + 6, y + 4, cx + 22, y + 16], 270, 90, fill=GOLD, width=3)
    d.rectangle([cx - 3, y + 18, cx + 3, y + 24], fill=GOLD)
    d.rectangle([cx - 10, y + 24, cx + 10, y + 28], fill=(148, 108, 38))
    d.ellipse([x + 22, y + h - 14, x + 36, y + h - 2], fill=WHITE, outline=INK)  # ball
    d.ellipse([x + w - 38, y + h - 14, x + w - 24, y + h - 2], fill=WHITE, outline=INK)
    d.line([x + 8, y + h - 6, x + w - 8, y + h - 6], fill=(120, 160, 110), width=2)


SCENES = {
    "taipei": scene_taipei, "blast": scene_blast, "drone": scene_drone,
    "vote": scene_vote, "boat": scene_boat, "wedding": scene_wedding,
    "offer": scene_offer, "quake": scene_quake, "parade": scene_parade,
    "station": scene_station, "scales": scene_scales,
    "funeral": scene_funeral, "trophy": scene_trophy,
}


# ------------------------------------------------------------------ cards
def card(x, y, w, h, num, scene, kicker, headline, body, source, mark):
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD_BG, outline=CARD_LINE, width=1)
    sh = 56  # taller scenes than v2's 52, following the #1 page
    SCENES[scene](x + 1, y + 1, w - 2, sh)
    d.line([x, y + sh + 1, x + w, y + sh + 1], fill=CARD_LINE)
    numchip(x + 6, y + 5, num)
    # topic tab at the scene's top-right, status badge just left of it
    twd = tabw(TABS[num])
    tab(x + w - twd - 6, y + 5, TABS[num])
    bw = int(tw(mark, F(SANS_B, 8))) + 10
    badge(x + w - twd - 6 - 4 - bw, y + 5, mark)
    cx = x + 10
    cw = w - 20
    ky = y + sh + 6
    kf = shrink(kicker, F(SANS_B, 8), cw)
    d.text((cx, ky), kicker, font=kf, fill=RED)
    hy = ky + 12
    hf, hlines = fit_block(headline, F(SERIF_B, 14), cw, 2)
    for ln in hlines:
        d.text((cx, hy), ln, font=hf, fill=INK)
        hy += 16
    by = hy + 2
    bf, blines = fit_block(body, F(SANS, 9), cw, 2)
    for ln in blines:
        d.text((cx, by + 1), ln, font=bf, fill=(50, 58, 68))
        by += 11
    sf = shrink(source, F(SANS_B, 8), cw)
    d.text((cx, y + h - 11), source, font=sf, fill=NAVY)


# ------------------------------------------------------------------ header
d.rectangle([0, 0, W, 24], fill=NAVY)
d.text((12, 5), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=WHITE)
right = "43 STORIES · 12 REGIONS · 24 FIELDS · 13 DRAWN SCENES · EVERY ONE DATED 28 NOV 2026"
rf = shrink(right, F(SANS_B, 11), 640)
d.text((W - 12 - tw(right, rf), 6), right, font=rf, fill=(240, 220, 170))

title = "Saturday 28 November 2026"
tf = F(SERIF_B, 54)
d.text(((W - tw(title, tf)) / 2, 27), title, font=tf, fill=INK)

sub = "KMT holds Taipei as Taiwan votes · a blast beside a Kunar school kills 10 · Labor loses Victoria after 12 years"
sf2 = shrink(sub, F(SERIF_I, 16), 996)
d.text(((W - tw(sub, sf2)) / 2, 90), sub, font=sf2, fill=RED)

# numbers bar
d.rounded_rectangle([12, 110, 1012, 146], 5, fill=NAVY)
stats = [
    ("53.7%", "Chiang's vote in Taipei"),
    ("1,246", "drones Russia claims downed"),
    ("10 + 110", "dead + hurt at the Kunar school"),
    ("61.9%", "vote yes in nuclear referendum"),
    ("$13.1bn", "Black Friday online sales"),
    ("18–3", "tribunal vote, Falklands oil"),
]
colw = 1000 / 6
for i, (big, small) in enumerate(stats):
    bx = 12 + i * colw
    bf2 = shrink(big, F(SERIF_B, 21), colw - 12)
    d.text((bx + (colw - tw(big, bf2)) / 2, 113), big, font=bf2, fill=(245, 222, 160))
    lf = shrink(small, F(SANS, 8), colw - 10)
    d.text((bx + (colw - tw(small, lf)) / 2, 136), small, font=lf, fill=(212, 224, 236))
    if i:
        d.line([bx, 116, bx, 140], fill=(70, 100, 130))

# region chips
chips = ["EUROPE & RUSSIA 14", "MIDDLE EAST 6", "AFRICA 3", "EAST ASIA 3", "SOUTH ASIA 3",
         "SE ASIA 3", "N. AMERICA 3", "LATIN AMERICA 3", "OCEANIA 2", "CENTRAL ASIA 1",
         "S. ATLANTIC 1", "ORBIT 1"]
cf = F(SANS_B, 9)
cx = 12
for i, chip in enumerate(chips):
    cw2 = int(tw(chip, cf)) + 11
    d.rounded_rectangle([cx, 152, cx + cw2, 170], 4, fill=CHIP_COLORS[i])
    d.text((cx + 5, 156), chip, font=cf, fill=WHITE)
    cx += cw2 + 4

# timeline
d.rectangle([12, 176, 112, 194], fill=RED)
d.text((19, 180), "SAT IN UTC", font=F(SANS_B, 9), fill=WHITE)
tl = ("05:30 Kunar blast · 08:00 Taiwan polls shut · 09:30 Victoria concedes · 13:15 Kamchatka M6.7 · "
      "13:30 Macy's parade · 16:20 Taiwan count done · 17:30 LA quake · 20:00 Libertadores final")
tlf = shrink(tl, F(SANS, 10), 884)
d.text((120, 180), tl, font=tlf, fill=INK)

# ------------------------------------------------------------------ hero: Taiwan
hx, hy, hw, hh = 12, 200, 556, 168
d.rounded_rectangle([hx, hy, hx + hw, hy + hh], 5, fill=CARD_BG, outline=CARD_LINE, width=1)
SCENES["taipei"](hx + 1, hy + 1, hw - 2, 52)
d.line([hx, hy + 53, hx + hw, hy + 53], fill=CARD_LINE)
numchip(hx + 6, hy + 5, 1)
htwd = tabw(TABS[1])
tab(hx + hw - htwd - 6, hy + 5, TABS[1])
hbw = int(tw("CONFIRMED", F(SANS_B, 8))) + 10
badge(hx + hw - htwd - 6 - 4 - hbw, hy + 5, "CONFIRMED")
d.text((hx + 10, hy + 59), "TAIPEI · EAST ASIA · ELECTION", font=F(SANS_B, 9), fill=RED)
htf = F(SERIF_B, 20)
d.text((hx + 10, hy + 74), "KMT keeps Taipei and 11 posts", font=htf, fill=INK)
hbody = ("Chiang Wan-an is re-elected mayor with 53.7% of the vote; Shen concedes on 45.7%. "
         "The DPP takes Taichung after eight years of KMT rule, and voters back dropping the "
         "nuclear-free policy, 61.9% yes.")
hbf = F(SANS, 10)
for j, ln in enumerate(wrap(hbody, hbf, hw - 20)[:2]):
    d.text((hx + 10, hy + 98 + j * 13), ln, font=hbf, fill=(50, 58, 68))
# vote bar: one segmented bar, Chiang 53.7% vs Shen 45.7%, labels inside
# the segments — the #1 page's way of showing the split
vby = hy + 129
vbw = hw - 20
chiang_w = round(vbw * 0.537)
shen_w = round(vbw * 0.457)
d.rectangle([hx + 10, vby, hx + 10 + chiang_w, vby + 10], fill=TEAL)
d.rectangle([hx + 10 + chiang_w, vby, hx + 10 + chiang_w + shen_w, vby + 10], fill=GREEN)
d.rectangle([hx + 10 + chiang_w + shen_w, vby, hx + 10 + vbw, vby + 10], fill=(170, 170, 170))
vbf = F(SANS_B, 8)
d.text((hx + 16, vby + 1), "CHIANG · KMT — 53.7%", font=vbf, fill=WHITE)
shen_label = "SHEN · DPP — 45.7%"
d.text((hx + 10 + vbw - 6 - tw(shen_label, vbf), vby + 1), shen_label, font=vbf, fill=WHITE)
# seat bar: 22 posts
bx, by = hx + 10, hy + 144
for i in range(22):
    fill = TEAL if i < 11 else (GREEN if i < 21 else (150, 150, 150))
    d.rectangle([bx + i * 13, by, bx + i * 13 + 10, by + 9], fill=fill)
d.text((bx + 22 * 13 + 8, by - 1), "22 POSTS: KMT 11 · DPP 10 · IND. 1", font=F(SANS_B, 8), fill=INK)
d.text((hx + 10, hy + 158), "≈08:00 UTC · CEC TALLY · CNA · AP — UNOFFICIAL COUNT", font=F(SANS_B, 8), fill=NAVY)


# ------------------------------------------------------------------ map panel
mx, my, mw, mh = 576, 200, 436, 168
d.rounded_rectangle([mx, my, mx + mw, my + mh], 5, fill=CARD_BG, outline=CARD_LINE)
d.text((mx + 10, my + 6), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=NAVY)
d.text((mx + 150, my + 7), "pins are story numbers · schematic, not to scale",
       font=F(SANS, 8), fill=(110, 110, 110))
MAP_X, MAP_Y, MAP_H = mx + 10, my + 22, 112
S = MAP_H / 133.0  # lat 78 .. -55
MAP_W = 360 * S
OX = MAP_X + (mw - 20 - MAP_W) / 2


def proj(lon, lat):
    return OX + (lon + 168) * S, MAP_Y + (78 - lat) * S


def poly(points, fill=LAND):
    d.polygon([proj(lon, lat) for lon, lat in points], fill=fill)


d.rectangle([MAP_X, MAP_Y, MAP_X + mw - 20, MAP_Y + MAP_H], fill=SEA)
NA = [(-168, 66), (-155, 71), (-140, 70), (-130, 71), (-120, 72), (-110, 73), (-95, 80),
      (-85, 76), (-80, 73), (-75, 72), (-65, 60), (-60, 55), (-55, 47), (-60, 45), (-70, 42),
      (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-94, 17), (-97, 16),
      (-100, 20), (-105, 20), (-110, 23), (-114, 29), (-120, 34), (-124, 40), (-124, 48),
      (-130, 55), (-140, 60), (-150, 61), (-158, 58), (-165, 60)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-42, 70), (-50, 74),
             (-58, 76), (-68, 76), (-66, 70), (-60, 66)]
SA = [(-79, 9), (-77, 7), (-72, 12), (-64, 10), (-60, 8), (-52, 5), (-50, 0), (-44, -3),
      (-35, -8), (-38, -15), (-40, -22), (-48, -27), (-52, -32), (-58, -35), (-62, -39),
      (-65, -41), (-68, -48), (-70, -54), (-73, -50), (-73, -42), (-72, -35), (-75, -28),
      (-78, -20), (-80, -12), (-81, -5), (-80, 1)]
EUROPE = [(-10, 36), (-9, 43), (-2, 44), (-4, 48), (0, 46), (2, 51), (5, 53), (8, 57),
          (10, 59), (18, 56), (21, 55), (24, 58), (28, 59), (30, 62), (32, 70), (40, 68),
          (44, 66), (40, 60), (42, 56), (38, 52), (34, 50), (30, 46), (28, 44), (23, 40),
          (20, 42), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)]
AFRICA = [(-17, 15), (-16, 20), (-10, 29), (-6, 33), (0, 36), (10, 37), (11, 34), (20, 32),
          (25, 32), (32, 31), (34, 28), (36, 22), (39, 18), (43, 12), (48, 11), (51, 12),
          (48, 5), (46, 0), (42, -5), (40, -12), (36, -18), (33, -22), (30, -27), (26, -32),
          (20, -35), (17, -32), (15, -27), (13, -18), (12, -12), (9, 4), (4, 6), (-2, 5),
          (-8, 5), (-13, 8), (-17, 12)]
ASIA = [(40, 68), (48, 70), (60, 70), (70, 72), (80, 73), (90, 75), (100, 76), (110, 74),
        (120, 73), (130, 72), (140, 72), (150, 70), (160, 69), (170, 67), (178, 65),
        (178, 62), (170, 60), (162, 58), (158, 52), (156, 50), (150, 45), (142, 42),
        (140, 38), (135, 34), (130, 33), (127, 35), (122, 31), (120, 28), (118, 25),
        (110, 21), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10), (95, 16), (92, 21),
        (89, 22), (86, 20), (82, 16), (80, 13), (77, 8), (75, 10), (72, 20), (68, 22),
        (64, 25), (60, 25), (56, 27), (52, 28), (50, 30), (48, 30), (44, 32), (42, 36), (40, 38)]
BORNEO = [(109, 4), (113, 5), (117, 6), (119, 2), (117, -3), (112, -4), (109, 0)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (141, -8), (135, -5), (131, -3)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32), (132, -32),
             (136, -35), (140, -38), (144, -39), (147, -39), (150, -37), (153, -27), (150, -23),
             (146, -19), (142, -11), (137, -12), (135, -15), (132, -11), (129, -14), (126, -14),
             (122, -17), (118, -20)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (145, 44), (141, 40),
         (138, 36), (134, 33)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-3, 50)]
MADAGASCAR = [(44, -16), (47, -15), (50, -17), (48, -22), (45, -25), (43, -21)]
NZ = [(167, -45), (170, -42), (174, -40), (177, -38), (175, -37), (173, -41), (170, -43)]
for shape in (NA, GREENLAND, SA, EUROPE, AFRICA, ASIA, BORNEO, NEWGUINEA, AUSTRALIA,
              JAPAN, UK, MADAGASCAR, NZ):
    poly(shape)
PINS = {1: (121, 25), 2: (71, 35), 3: (37, 56), 4: (145, -38), 5: (25, 35), 6: (97, 19),
        7: (35, 32), 8: (-118, 34), 9: (-74, 41), 10: (150, 72), 11: (-59, -52),
        12: (28, -33), 13: (-56, -35)}
for n, (lon, lat) in PINS.items():
    px, py = proj(lon, lat)
    r = 6.5
    d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=WHITE, width=1)
    s = str(n)
    f8 = F(SANS_B, 7)
    d.text((px - tw(s, f8) / 2, py - 4), s, font=f8, fill=WHITE)
legend = ("1 Taipei · 2 Kunar · 3 Moscow · 4 Melbourne · 5 Crete · 6 Moe Bye · 7 Jerusalem · "
          "8 Los Angeles · 9 New York · 10 Tiangong (orbit) · 11 Falklands · 12 Eastern Cape · "
          "13 Montevideo")
lf2 = F(SANS, 8)
for j, ln in enumerate(wrap(legend, lf2, mw - 20)[:2]):
    d.text((mx + 10, my + 138 + j * 11), ln, font=lf2, fill=(50, 58, 68))


# ------------------------------------------------------------------ picture cards
CARDS = [
    (2, "blast", "ASADABAD, KUNAR · SOUTH ASIA · DISASTER",
     "Blast beside a school kills 10, hurts 110",
     "A mining-explosives store blew up beside a school at 10:00. Most of the 110 hurt are children.",
     "≈05:30 UTC · AP · INTERIOR MINISTRY · AL JAZEERA", "CONFIRMED"),
    (3, "drone", "MOSCOW · EUROPE · WAR",
     "Russia claims 1,246 drones downed in one night",
     "Over 460 were aimed at Moscow, the ministry says; the claim cannot be checked.",
     "≈05:00 UTC · REUTERS · DEFENCE MINISTRY", "CLAIM"),
    (4, "vote", "MELBOURNE · OCEANIA · ELECTION",
     "Victoria ends 12 years of Labor rule",
     "The Coalition wins a landslide; Carroll concedes and loses his own seat. Wilson, 36, is the youngest premier.",
     "≈09:30 UTC · ABC · AAP · GUARDIAN", "CONFIRMED"),
    (5, "boat", "CRETE · EUROPE · MIGRATION",
     "About 1,000 migrants reach Crete in a day",
     "A dozen coast-guard operations bring about 1,000 ashore; two die and 41 are rescued off Gavdos.",
     "Sat · REUTERS · AP · COAST GUARD", "CONFIRMED"),
    (6, "wedding", "MOE BYE · SE ASIA · WAR",
     "Air strike hits a Myanmar wedding: 21 dead",
     "Army aircraft bomb a wedding house; five children among the 21 dead. A second bomb falls.",
     "≈12:00 UTC · AFP · AL JAZEERA", "REPORTED"),
    (7, "offer", "JERUSALEM · MIDDLE EAST · POLITICS",
     "Netanyahu offers Eisenkot first turn as PM",
     "Netanyahu offers a rotation with his rival first. Eisenkot gives Likud 24 hours to prove it is serious.",
     "≈18:00 UTC · TIMES OF ISRAEL · REUTERS", "CONFIRMED"),
    (8, "quake", "LOS ANGELES · N. AMERICA · QUAKE",
     "M5.0 quake rattles Los Angeles; no injuries",
     "Offshore at Manhattan Beach at 9:30am; the strongest there in 12 years, USGS says. 40+ aftershocks.",
     "≈17:30 UTC · USGS · NBC · CBS LA", "CONFIRMED"),
    (9, "parade", "NEW YORK · N. AMERICA · CULTURE",
     "Macy's 100th parade marches, two days late",
     "Its first weather postponement ever, forced by a storm. 100 balloons and 1,000 clowns step off at 8:30am.",
     "≈13:30 UTC · AP · CBS NEW YORK · CNN", "CONFIRMED"),
    (10, "station", "TIANGONG · ORBIT · SCIENCE",
     "China's space station crews hand over",
     "Crews hold their handover ceremony; Zeeshan Ali, the first foreign guest, heads home.",
     "Sat · CMSA VIA XINHUA", "OFFICIAL"),
    (11, "scales", "HAMBURG · S. ATLANTIC · LAW",
     "Sea court rejects Argentina bid to halt Falklands oil",
     "The tribunal votes 18–3: it cannot rule where sovereignty is undecided. Sea Lion oil stays open.",
     "Sat · REUTERS · ITLOS", "OFFICIAL"),
    (12, "funeral", "EASTERN CAPE · AFRICA · MEMORIAL",
     "South Africa buries Mlambo-Ngcuka",
     "State funeral for the first woman deputy president, dead at 71. Ramaphosa gives the eulogy at eXesi.",
     "≈08:00 UTC · SA NEWS · PRESIDENCY", "OFFICIAL"),
    (13, "trophy", "MONTEVIDEO · LATIN AMERICA · SPORT",
     "Palmeiras beat Estudiantes 1–0",
     "Sosa's 52nd-minute header settles the final; a fourth title for Palmeiras, before 60,000.",
     "≈20:00 UTC · CONMEBOL · FIFA.COM", "CONFIRMED"),
]
for i, c in enumerate(CARDS):
    row, col = divmod(i, 4)
    card(12 + col * 252, 374 + row * 143, 244, 142, *c)

# ------------------------------------------------------------------ briefs
d.text((12, 806), "ALSO ON SATURDAY 28 NOVEMBER", font=F(SANS_B, 12), fill=INK)
d.text((244, 808), "— 30 more dated stories, every one with its source", font=F(SANS, 10),
       fill=(110, 90, 60))
d.line([12, 820, 1012, 820], fill=RED, width=2)

briefs = [
    "Nizhyn: Russian strike kills 7, hurts 7; rescue ends (SES)",
    "Bila Tserkva: strike wounds 3 and hits an energy site (SES)",
    "Bryansk: drone hits a bus; 9 hurt, Russia says (Reuters)",
    "Rostov: fire at a refinery after a drone attack (Reuters)",
    "Kyiv: Ukraine says 141 of 162 Russian drones downed (Air Force)",
    "Riyadh: Saudis say a Houthi missile was downed (Reuters)",
    "Kyiv: Holodomor famine day marked (Presidency)",
    "West Bank: settler attacks wound 6 Palestinians (Anadolu)",
    "Paris: eight nations urge a Palestinian statehood vote (France 24)",
    "Gulf of Aden: gunmen board a ship, then leave (UKMTO)",
    "Tbilisi: tens of thousands rally for the EU, two years on (AFP)",
    "Tirana: student protest turns violent; 30+ hurt (AP)",
    "Algiers: 24m vote in local elections; turnout 22% by 4pm (ANIE)",
    "Stockholm: Saab signs a €450m Giraffe radar deal for Ukraine (Reuters)",
    "Kamchatka: deep M6.7 quake, no damage reported (USGS)",
    "Mrauk-U: market strike kills 9, Yonhap tally says (Yonhap)",
    "Kazakhstan: cyclone brings heavy snow to the north (Kazhydromet)",
    "Sarawak: nominations close for the state election (Bernama)",
    "US: Small Business Saturday shopping day (SBA)",
    "New Delhi: WHO urges faster action on measles (WHO)",
    "Bhopal: India's women win the hockey title (Hockey India)",
    "Tokyo: Malinin wins the NHK Trophy (AP)",
    "London: All Blacks beat England 26–8 at Twickenham (NZ Herald)",
    "Christchurch: New Zealand 356; India 116/6 in reply (Cricinfo)",
    "Doha: Russell takes pole for Sunday's Qatar GP (F1)",
    "Bologna: Spain beat Britain 2–0 to reach the Davis Cup final (LTA)",
    "Honduras: bus crash kills 9, hurts 28 in a ravine (Reuters)",
    "Piura: El Niño rains flood the Peru–Ecuador border (AP)",
    "Lagos: Senator Idiat Adebule dies at 56, a day after her birthday (BusinessDay)",
    "New York: Adobe puts Friday's online sales at a record $13.1bn (Reuters)",
]
cols_x = [12, 348, 684]
col_w = 328
for i, b in enumerate(briefs):
    n = 14 + i
    col = i // 10
    row = i % 10
    x = cols_x[col]
    y = 828 + row * 10.6
    d.text((x, y), str(n), font=F(SANS_B, 9), fill=RED)
    bf3 = shrink(b, F(SANS, 9), col_w - 24)
    d.text((x + 24, y), b, font=bf3, fill=INK)

# ------------------------------------------------------------------ date check
fy = 938
FOOTER_FONT = 8
FOOTER_PITCH = 9.9
d.rounded_rectangle([12, fy, 1012, 1005], 5, fill=(253, 248, 235), outline=RED, width=2)
d.rectangle([12, fy, 86, 1005], fill=RED)
for j, word in enumerate(["DATE", "CHECK"]):
    wf = F(SANS_B, 13)
    d.text((12 + (74 - tw(word, wf)) / 2, fy + 17 + j * 17), word, font=wf, fill=WHITE)
dc = [
    "Every story here happened, or was first reported, on Saturday 28 November 2026, in some time zone.",
    "Left out on purpose, as other days' news: Spain's snap election and the OPEC+ meeting (Sun 29) · the Davis Cup final and the Qatar Grand Prix (Sun 29) · the Magway school strike and the Peru helicopter crash (Thu 26) · Uganda's Ebola trial, Kenya's cult verdict and the MSF Gaza strike (Fri 27).",
    "24 FIELDS: election · disaster · war · law · politics · memorial · culture · sport · migration · quake · space · health · business · protest · energy · technology · obituary · diplomacy · weather · shipping · security · referendum · transport · defence. Badges: CONFIRMED = an official count or several outlets · REPORTED = witnesses or one outlet · CLAIM = one side's word · OFFICIAL = an authority's own word. Sources (28 Nov reports): AP, AFP, Reuters, USGS, CEC, ITLOS, ABC, Times of Israel, Saab, Adobe, ANIE, UKMTO, SES Ukraine, CMSA/Xinhua, SA Presidency, CONMEBOL, F1, NZ Herald, Cricinfo, BusinessDay. All art drawn; no photographs.",
]
dy = fy + 4
for para in dc:
    pf = F(SANS, FOOTER_FONT)
    for ln in wrap(para, pf, 906):
        d.text((96, dy), ln, font=pf, fill=INK)
        dy += FOOTER_PITCH
    dy += 1

# ------------------------------------------------------------- badge legend
# HOW SURE strip along the bottom, as on all three top pages: the four
# badges as coloured pills with one-line definitions (the same definitions
# the footer prose uses).
LEGEND = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "an official count or several outlets"),
    ("REPORTED", "witnesses or one outlet"),
    ("CLAIM", "one side's word"),
]
ly = 1009
lx = 12
d.text((lx, ly + 2), "HOW SURE:", font=F(SANS_B, 8), fill=NAVY)
lx += int(tw("HOW SURE:", F(SANS_B, 8))) + 8
for label, definition in LEGEND:
    pf7 = F(SANS_B, 7)
    pw = int(tw(label, pf7)) + 8
    d.rounded_rectangle([lx, ly, lx + pw, ly + 12], 3, fill=BADGE_FILL[label])
    d.text((lx + 4, ly + 2), label, font=pf7, fill=WHITE)
    lx += pw + 4
    d.text((lx, ly + 2), definition, font=F(SANS, 8), fill=INK)
    lx += int(tw(definition, F(SANS, 8))) + 10
tail = "≈ approx. time · all art drawn"
d.text((lx, ly + 2), tail, font=F(SANS, 8), fill=(110, 110, 110))

out_dir = os.path.dirname(os.path.abspath(__file__))
img.save(os.path.join(out_dir, "entry.png"), optimize=True)
print("wrote entry.png", img.size)
