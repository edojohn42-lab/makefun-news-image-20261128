#!/usr/bin/env python3
"""Render entry.png: one newspaper front page summing up Saturday 28 November 2026.

Original renderer written for this entry. Draws a 1024x1024 front page with
Pillow: masthead, a numbers bar, region chips, a UTC timeline, thirteen
illustrated story cards, a schematic world map, thirty brief stories and a
date-check footer. All story facts are the day's news as reported on
28 November 2026; wording and layout are this entry's own.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

FD = "/usr/share/fonts/truetype/dejavu"
SERIF = f"{FD}/DejaVuSerif.ttf"
SERIF_B = f"{FD}/DejaVuSerif-Bold.ttf"
SANS = f"{FD}/DejaVuSans.ttf"
SANS_B = f"{FD}/DejaVuSans-Bold.ttf"

W = H = 1024
PAPER = (246, 239, 221)
INK = (29, 39, 51)
NAVY = (23, 58, 94)
RED = (178, 58, 47)
TEAL = (31, 122, 109)
GOLD = (201, 150, 46)
CARD_BG = (255, 253, 246)
CARD_LINE = (203, 191, 165)
SKY = (232, 238, 242)
WHITE = (255, 255, 255)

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


def fit(text, font, maxw):
    """Shrink a one-line string's font size until it fits maxw."""
    size = font.size
    while size > 7 and tw(text, font) > maxw:
        size -= 1
        font = F(font.path, size)
    return font


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if tw(trial, font) <= maxw:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(x, y, label):
    f = F(SANS_B, 8)
    w = int(tw(label, f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=BADGE_FILL[label])
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w


def numchip(x, y, n):
    d.ellipse([x, y, x + 19, y + 19], fill=RED)
    f = F(SANS_B, 11)
    s = str(n)
    d.text((x + 9 - tw(s, f) / 2, y + 3), s, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
def scene_taipei(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 233, 238))
    for bx, bw, bh in [(6, 26, 18), (40, 20, 26), (150, 24, 20), (182, 18, 28)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(150, 168, 182))
    tcx = x + w // 2  # stepped tower, Taipei 101 style
    for i, twid in enumerate([26, 22, 18, 14, 10]):
        top = y + h - 8 - (i + 1) * 7
        d.rectangle([tcx - twid // 2, top, tcx + twid // 2, top + 7], fill=(63, 122, 140))
    d.line([tcx, y + 3, tcx, y + h - 8 - 35], fill=INK, width=2)
    d.rectangle([x + w - 52, y + h - 20, x + w - 14, y + h - 4], fill=NAVY)  # ballot box
    d.rectangle([x + w - 46, y + h - 30, x + w - 20, y + h - 18], fill=WHITE, outline=INK)
    d.line([x + w - 42, y + h - 24, x + w - 34, y + h - 19], fill=TEAL, width=2)
    d.line([x + w - 34, y + h - 19, x + w - 23, y + h - 29], fill=TEAL, width=2)


def scene_blast(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 205))
    d.rectangle([x + 14, y + h - 24, x + 74, y + h - 4], fill=(196, 164, 110))  # schoolhouse
    d.polygon([(x + 10, y + h - 24), (x + 44, y + h - 36), (x + 78, y + h - 24)], fill=(150, 84, 60))
    d.rectangle([x + 38, y + h - 16, x + 50, y + h - 4], fill=(90, 64, 40))
    cx, cy = x + w - 60, y + h - 22  # burst
    pts = []
    for i in range(16):
        r = 17 if i % 2 == 0 else 7
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 145, 44))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.rectangle([x + w - 34, y + h - 14, x + w - 6, y + h - 4], fill=WHITE, outline=INK)  # ambulance
    d.rectangle([x + w - 24, y + h - 12, x + w - 18, y + h - 6], fill=RED)
    d.rectangle([x + w - 22, y + h - 10, x + w - 20, y + h - 8], fill=WHITE)


def scene_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 66))
    for sx, sy in [(20, 6), (70, 10), (130, 5), (185, 12)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    d.ellipse([x + w - 34, y + 5, x + w - 18, y + 21], fill=(238, 230, 190))  # moon
    for dx, dy in [(30, 14), (86, 20), (140, 12)]:
        d.line([x + dx - 8, y + dy, x + dx + 8, y + dy], fill=(200, 210, 220), width=2)
        d.line([x + dx, y + dy - 5, x + dx, y + dy + 5], fill=(200, 210, 220), width=2)
        d.polygon([(x + dx, y + dy + 5), (x + dx - 4, y + dy + 11), (x + dx + 4, y + dy + 11)],
                  fill=(200, 210, 220))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(24, 30, 42))
    d.ellipse([x + w // 2 - 12, y + h - 20, x + w // 2 + 12, y + h - 6], fill=(90, 130, 90))  # dome


def scene_vote(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + 16, y + h - 22, x + 66, y + h - 4], fill=TEAL)  # ballot box
    d.rectangle([x + 30, y + h - 34, x + 56, y + h - 20], fill=WHITE, outline=INK)  # paper
    d.line([x + 35, y + h - 27, x + 42, y + h - 21], fill=RED, width=2)
    d.line([x + 42, y + h - 21, x + 52, y + h - 32], fill=RED, width=2)
    for bx in (96, 128, 160):  # skyline of a state capital
        d.rectangle([x + bx, y + h - 26, x + bx + 20, y + h - 4], fill=(150, 168, 182))
    d.polygon([(x + w - 34, y + 8), (x + w - 34, y + 24), (x + w - 18, y + 16)], fill=GOLD)  # pennant


def scene_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 226, 236))
    d.ellipse([x + 12, y + 4, x + 28, y + 20], fill=(240, 205, 90))  # sun
    for wy in (h - 16, h - 9):
        for wx in range(6, w - 10, 26):
            d.arc([x + wx, y + wy, x + wx + 16, y + wy + 8], 0, 180, fill=(70, 120, 160), width=2)
    d.polygon([(x + 60, y + h - 22), (x + 130, y + h - 22), (x + 118, y + h - 12), (x + 70, y + h - 12)],
              fill=(120, 74, 50))
    d.rectangle([x + 88, y + h - 30, x + 106, y + h - 22], fill=(90, 90, 90))
    for px in (76, 96, 112):
        d.ellipse([x + px, y + h - 30, x + px + 5, y + h - 25], fill=INK)


def scene_wedding(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 214))
    d.rectangle([x + 20, y + h - 22, x + 76, y + h - 4], fill=(188, 150, 110))  # house
    d.polygon([(x + 16, y + h - 22), (x + 48, y + h - 33), (x + 80, y + h - 22)], fill=(140, 80, 60))
    d.ellipse([x + 96, y + h - 30, x + 112, y + h - 14], outline=GOLD, width=2)  # two rings
    d.ellipse([x + 106, y + h - 30, x + 122, y + h - 14], outline=GOLD, width=2)
    d.polygon([(x + w - 52, y + 6), (x + w - 30, y + 10), (x + w - 50, y + 14)], fill=(90, 90, 90))  # jet
    d.line([x + w - 34, y + 10, x + w - 20, y + 18], fill=(90, 90, 90), width=2)


def scene_offer(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 230, 214))
    d.ellipse([x + w // 2 - 16, y + h - 30, x + w // 2 + 16, y + h - 8], fill=(196, 164, 96))  # dome
    d.rectangle([x + w // 2 - 22, y + h - 10, x + w // 2 + 22, y + h - 4], fill=(150, 128, 80))
    d.arc([x + 18, y + 6, x + 66, y + 30], 20, 160, fill=TEAL, width=3)  # offered hand arc
    d.arc([x + w - 66, y + 6, x + w - 18, y + 30], 20, 160, fill=NAVY, width=3)
    d.ellipse([x + w // 2 - 3, y + 8, x + w // 2 + 3, y + 14], fill=RED)


def scene_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 224, 205))
    for bx, bh, tilt in [(14, 24, 0), (44, 30, 2), (150, 22, -2), (182, 28, 0)]:
        d.rectangle([x + bx, y + h - 10 - bh, x + bx + 22, y + h - 10], fill=(150, 158, 168))
    pts = [(x + 60, y + h - 10), (x + 84, y + h - 4), (x + 100, y + h - 11), (x + 122, y + h - 3),
           (x + 140, y + h - 10)]
    d.line(pts, fill=RED, width=3)
    d.rectangle([x, y + h - 3, x + w, y + h], fill=(120, 104, 80))


def scene_parade(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 242))
    for bx, bh in [(8, 26), (180, 30), (206, 22)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 18, y + h], fill=(160, 176, 192))
    d.ellipse([x + 62, y + 3, x + 122, y + 27], fill=(216, 84, 60))  # balloon
    d.polygon([(x + 86, y + 26), (x + 98, y + 26), (x + 92, y + 33)], fill=(160, 60, 44))
    for sx in (78, 92, 106):
        d.line([x + sx, y + 32, x + sx, y + h - 4], fill=INK, width=1)
    d.ellipse([x + 150, y + 8, x + 176, y + 26], fill=(90, 150, 200))


def scene_station(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
    for sx, sy in [(16, 6), (60, 12), (150, 5), (200, 14), (110, 8)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    cy = y + h // 2
    d.rectangle([x + w // 2 - 16, cy - 6, x + w // 2 + 16, cy + 6], fill=(210, 216, 224))  # module
    d.rectangle([x + w // 2 - 52, cy - 9, x + w // 2 - 20, cy + 9], fill=(70, 110, 180))  # panels
    d.rectangle([x + w // 2 + 20, cy - 9, x + w // 2 + 52, cy + 9], fill=(70, 110, 180))
    for gx in range(w // 2 - 48, w // 2 - 24, 8):
        d.line([x + gx, cy - 9, x + gx, cy + 9], fill=(40, 70, 120), width=1)
        d.line([x + gx + 72, cy - 9, x + gx + 72, cy + 9], fill=(40, 70, 120), width=1)
    d.arc([x + 20, y + h - 16, x + w - 20, y + h + 14], 180, 360, fill=(90, 160, 220), width=2)  # earth limb


def scene_funeral(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 228, 220))
    d.rectangle([x + 14, y + 6, x + 17, y + h - 4], fill=(110, 90, 60))  # flagpole
    d.polygon([(x + 17, y + 6), (x + 45, y + 10), (x + 17, y + 15)], fill=(40, 130, 76))
    d.polygon([(x + 17, y + 6), (x + 45, y + 10), (x + 17, y + 15)], outline=(30, 30, 30))
    d.polygon([(x + 60, y + h - 12), (x + 128, y + h - 12), (x + 120, y + h - 4), (x + 66, y + h - 4)],
              fill=(96, 74, 50))  # coffin
    d.rectangle([x + 60, y + h - 15, x + 128, y + h - 12], fill=(60, 130, 80))


def scene_trophy(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 232, 208))
    cx = x + w // 2
    d.polygon([(cx - 12, y + 4), (cx + 12, y + 4), (cx + 8, y + 18), (cx - 8, y + 18)], fill=GOLD)
    d.arc([cx - 22, y + 4, cx - 6, y + 16], 90, 270, fill=GOLD, width=3)
    d.arc([cx + 6, y + 4, cx + 22, y + 16], 270, 90, fill=GOLD, width=3)
    d.rectangle([cx - 3, y + 18, cx + 3, y + 24], fill=GOLD)
    d.rectangle([cx - 10, y + 24, cx + 10, y + 28], fill=(150, 110, 40))
    d.ellipse([x + 24, y + h - 14, x + 38, y + h - 2], fill=WHITE, outline=INK)  # ball
    d.ellipse([x + w - 40, y + h - 14, x + w - 26, y + h - 2], fill=WHITE, outline=INK)


SCENES = {
    "taipei": scene_taipei, "blast": scene_blast, "drone": scene_drone,
    "vote": scene_vote, "boat": scene_boat, "wedding": scene_wedding,
    "offer": scene_offer, "quake": scene_quake, "parade": scene_parade,
    "station": scene_station, "funeral": scene_funeral, "trophy": scene_trophy,
}


# ---------------------------------------------------------------- cards
def card(x, y, w, h, num, scene, kicker, headline, body, source, mark, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD_BG, outline=CARD_LINE, width=1)
    sh = 46 if hero else 30
    SCENES[scene](x + 1, y + 1, w - 2, sh)
    d.line([x, y + sh + 1, x + w, y + sh + 1], fill=CARD_LINE)
    numchip(x + 6, y + 5, num)
    badge(x + w - int(tw(mark, F(SANS_B, 8))) - 16, y + 5, mark)
    cx = x + 10
    cw = w - 20
    ky = y + sh + 6
    d.text((cx, ky), kicker, font=F(SANS_B, 9 if hero else 8), fill=RED)
    hy = ky + (15 if hero else 12)
    hf = F(SERIF_B, 19 if hero else 13)
    hlines = wrap(headline, hf, cw)
    for ln in hlines[:2]:
        d.text((cx, hy), ln, font=hf, fill=INK)
        hy += 24 if hero else 16
    bf = F(SANS, 10 if hero else 9)
    blh = 13 if hero else 12
    room = int((y + h - 17 - hy) // blh)
    max_body = min(4 if hero else 2, max(0, room))
    for ln in wrap(body, bf, cw)[:max_body]:
        d.text((cx, hy + 1), ln, font=bf, fill=(52, 60, 70))
        hy += blh
    sf = fit(source, F(SANS_B, 8), cw)
    d.text((cx, y + h - 13), source, font=sf, fill=NAVY)
    return hy


# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 24], fill=NAVY)
d.text((12, 5), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=WHITE)
right = "42 STORIES · 12 REGIONS · ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026"
rf = fit(right, F(SANS_B, 11), 620)
d.text((W - 12 - tw(right, rf), 6), right, font=rf, fill=(240, 220, 170))

title = "Saturday 28 November 2026"
tf = F(SERIF_B, 55)
d.text(((W - tw(title, tf)) / 2, 30), title, font=tf, fill=INK)

sub = "Taipei votes and the KMT holds the capital · a blast beside a Kunar school kills 10 · Victoria changes hands after 12 years"
sf2 = fit(sub, F(SERIF, 16), 990)
d.text(((W - tw(sub, sf2)) / 2, 96), sub, font=sf2, fill=RED)

# numbers bar
d.rounded_rectangle([12, 122, 1012, 164], 5, fill=NAVY)
stats = [
    ("53.7%", "Chiang's vote in Taipei"),
    ("1,246", "drones Russia claims downed"),
    ("10 + 110", "dead + hurt at the Kunar school"),
    ("18–3", "tribunal vote, Falklands oil"),
    ("M6.7", "deep quake off Kamchatka"),
    ("100th", "Macy's parade, two days late"),
]
colw = 1000 / 6
for i, (big, small) in enumerate(stats):
    bx = 12 + i * colw
    bf2 = fit(big, F(SERIF_B, 21), colw - 12)
    d.text((bx + (colw - tw(big, bf2)) / 2, 127), big, font=bf2, fill=(245, 222, 160))
    lf = fit(small, F(SANS, 8), colw - 10)
    d.text((bx + (colw - tw(small, lf)) / 2, 152), small, font=lf, fill=(214, 226, 238))
    if i:
        d.line([bx, 128, bx, 158], fill=(70, 100, 130))

# region chips
chips = ["EUROPE & RUSSIA 10", "MIDDLE EAST 8", "AFRICA 4", "EAST ASIA 3", "SOUTH ASIA 3",
         "SE ASIA 3", "N. AMERICA 3", "LATIN AMERICA 3", "OCEANIA 2", "CENTRAL ASIA 1",
         "S. ATLANTIC 1", "ORBIT 1"]
cf = F(SANS_B, 9)
cx = 12
for chip in chips:
    cw2 = int(tw(chip, cf)) + 12
    d.rounded_rectangle([cx, 170, cx + cw2, 188], 4, fill=(233, 226, 204), outline=CARD_LINE)
    d.text((cx + 6, 174), chip, font=cf, fill=NAVY)
    cx += cw2 + 5

# timeline
d.rectangle([12, 194, 112, 212], fill=RED)
d.text((19, 198), "SAT IN UTC", font=F(SANS_B, 9), fill=WHITE)
tl = ("05:30 Kunar blast · 06:30 Aden boarding · 08:00 Taiwan polls shut · 09:30 Victoria concedes · "
      "13:15 Kamchatka M6.7 · 13:30 Macy's parade · 16:20 Taiwan count done · 17:30 LA quake · 20:00 Libertadores final")
tlf = fit(tl, F(SANS, 10), 884)
d.text((120, 198), tl, font=tlf, fill=INK)

# ---------------------------------------------------------------- story cards
card(12, 220, 556, 168, 1, "taipei", "TAIPEI · EAST ASIA · ELECTION",
     "KMT holds Taipei as the DPP doubles its map",
     "Chiang Wan-an is re-elected mayor with 53.7%. The unofficial count of the 22 city and "
     "county posts reads KMT 11, DPP 10, one independent; a second tally reads 12–9. The DPP "
     "takes Taichung, and the nuclear referendum passes, 7,197,135 yes to 4,425,494 no on "
     "the provisional count.",
     "CEC TALLY · CNA · AP — UNOFFICIAL COUNT", "CONFIRMED", hero=True)
# hero seat bar
bx, by = 22, 220 + 168 - 28
for i in range(22):
    fill = TEAL if i < 11 else ((58, 140, 70) if i < 21 else (150, 150, 150))
    d.rectangle([bx + i * 13, by, bx + i * 13 + 10, by + 9], fill=fill)
d.text((bx + 22 * 13 + 8, by - 1), "22 POSTS: KMT 11 · DPP 10 · IND. 1", font=F(SANS_B, 8), fill=INK)

card(576, 220, 436, 168, 2, "blast", "ASADABAD, KUNAR · SOUTH ASIA · DISASTER",
     "Blast beside a school kills 10, hurts 110",
     "A store of mining explosives blew up beside a primary and middle school outside "
     "Asadabad at 10:00 local time. Most of the 110 wounded are children, the Interior "
     "Ministry says, and it blames negligence at the depot.",
     "AP · INTERIOR MINISTRY · AL JAZEERA", "CONFIRMED")

row2 = [
    (3, "drone", "MOSCOW · EUROPE · WAR", "Russia claims 1,246 drones downed in one night",
     "Over 400 aimed at Moscow, the ministry says; the claim is unverified.",
     "REUTERS · DEFENCE MINISTRY", "CLAIM"),
    (4, "vote", "MELBOURNE · OCEANIA · ELECTION", "Victoria ends 12 years of Labor rule",
     "The Coalition wins a majority; Carroll concedes and loses his seat; "
     "Wilson to be premier.", "ABC · AAP · GUARDIAN", "CONFIRMED"),
    (5, "boat", "CRETE · EUROPE · MIGRATION", "About 1,000 migrants reach Crete in a day",
     "Coast guard counts the day's landings near 1,000; two died, 41 rescued "
     "off Gavdos.", "REUTERS · AP · COAST GUARD", "CONFIRMED"),
    (6, "wedding", "MOE BYE · SE ASIA · WAR", "Air strike hits a Myanmar wedding: 21 dead",
     "Witnesses: army aircraft bombed a wedding house; five children among "
     "the dead.", "AFP · AL JAZEERA", "REPORTED"),
]
for i, c in enumerate(row2):
    card(12 + i * 252, 394, 244, 128, *c)

row3 = [
    (7, "offer", "JERUSALEM · MIDDLE EAST · POLITICS", "Netanyahu offers Eisenkot first turn as PM",
     "A rotation is proposed, his rival first; Eisenkot has not answered.",
     "TIMES OF ISRAEL · REUTERS", "REPORTED"),
    (8, "quake", "LOS ANGELES · N. AMERICA · QUAKE", "M5.0 quake rattles Los Angeles; no injuries",
     "Offshore at Manhattan Beach; strongest there in 12 years (USGS); "
     "40+ aftershocks.", "USGS · NBC · CBS LA", "CONFIRMED"),
    (9, "parade", "NEW YORK · N. AMERICA · CULTURE", "Macy's 100th parade marches, two days late",
     "Its first weather postponement ever, forced by a storm; 95% of "
     "balloons march.", "AP · CBS NEW YORK · CNN", "CONFIRMED"),
    (10, "station", "TIANGONG · ORBIT · SCIENCE", "China's space station crews hand over",
     "Crew rotation complete; Pakistan's Zeeshan Ali, first foreign guest, "
     "home in days.", "CMSA VIA XINHUA", "OFFICIAL"),
]
for i, c in enumerate(row3):
    card(12 + i * 252, 528, 244, 128, *c)

# map panel
mx, my, mw, mh = 12, 662, 436, 118
d.rounded_rectangle([mx, my, mx + mw, my + mh], 5, fill=CARD_BG, outline=CARD_LINE)
d.text((mx + 10, my + 6), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=NAVY)
d.text((mx + 150, my + 7), "pins are story numbers · schematic, not to scale", font=F(SANS, 8), fill=(110, 110, 110))
ox, oy, ow, oh = mx + 10, my + 22, mw - 20, 62
d.rectangle([ox, oy, ox + ow, oy + oh], fill=(219, 231, 238))
LAND = (168, 198, 154)
d.ellipse([ox + 18, oy + 6, ox + 108, oy + 32], fill=LAND)    # North America
d.ellipse([ox + 82, oy + 30, ox + 122, oy + 58], fill=LAND)   # South America
d.ellipse([ox + 178, oy + 4, ox + 222, oy + 24], fill=LAND)   # Europe
d.ellipse([ox + 182, oy + 24, ox + 230, oy + 56], fill=LAND)  # Africa
d.ellipse([ox + 224, oy + 2, ox + 336, oy + 30], fill=LAND)   # Asia
d.ellipse([ox + 300, oy + 28, ox + 336, oy + 42], fill=LAND)  # SE Asia
d.ellipse([ox + 344, oy + 38, ox + 398, oy + 58], fill=LAND)  # Oceania
PINS = {1: (322, 16), 2: (272, 18), 3: (212, 9), 4: (376, 50), 5: (200, 21), 6: (300, 31),
        7: (190, 27), 8: (30, 17), 9: (62, 15), 10: (398, 8), 11: (214, 50), 12: (104, 48)}
for n, (px, py) in PINS.items():
    d.ellipse([ox + px - 7, oy + py - 7, ox + px + 7, oy + py + 7], fill=RED)
    s = str(n)
    f8 = F(SANS_B, 8)
    d.text((ox + px - tw(s, f8) / 2, oy + py - 4), s, font=f8, fill=WHITE)
legend = ("1 Taipei · 2 Kunar · 3 Moscow · 4 Melbourne · 5 Crete · 6 Moe Bye · 7 Jerusalem · "
          "8 Los Angeles · 9 New York · 10 Tiangong (orbit) · 11 Eastern Cape · 12 Montevideo")
lf2 = fit(legend, F(SANS, 8), mw - 20)
for j, ln in enumerate(wrap(legend, lf2, mw - 20)[:2]):
    d.text((mx + 10, my + 90 + j * 11), ln, font=lf2, fill=(52, 60, 70))

card(456, 662, 272, 118, 11, "funeral", "EASTERN CAPE · AFRICA · MEMORIAL",
     "SA buries Mlambo-Ngcuka",
     "State funeral for the first woman deputy president, dead at 71; "
     "Ramaphosa gives the eulogy.", "SA NEWS · PRESIDENCY", "OFFICIAL")
card(736, 662, 276, 118, 12, "trophy", "MONTEVIDEO · LATIN AMERICA · SPORT",
     "Palmeiras beat Estudiantes 1–0",
     "Ramón Sosa's header on 52 minutes settles the Libertadores final; a fourth "
     "title for Palmeiras.", "CONMEBOL · FIFA.COM", "CONFIRMED")

# ---------------------------------------------------------------- briefs
d.text((12, 788), "ALSO ON SATURDAY 28 NOVEMBER", font=F(SANS_B, 12), fill=INK)
d.text((238, 790), "— 30 more dated stories, every one with its source", font=F(SANS, 10), fill=(110, 90, 60))
d.line([12, 806, 1012, 806], fill=RED, width=2)

briefs = [
    "Hamburg: tribunal votes 18–3; Falklands oil can go ahead (ITLOS)",
    "Kamchatka: deep M6.7 quake, no damage reported (USGS)",
    "Kyiv: Russian drones kill 1, hurt 5 in the capital (Ukrinform)",
    "Bryansk: drone hits a bus; 9 hurt, Russia says (Reuters)",
    "Novoshakhtinsk: Kyiv says its drones hit a refinery (Al Jazeera)",
    "Riyadh: Saudis say a Houthi missile was downed (Reuters)",
    "West Bank: settler attacks wound 6 Palestinians (Anadolu)",
    "Gaza City: clinic strike claimed; two accounts conflict (ODN)",
    "Tehran: Iran says the Strait of Hormuz stays shut (Press TV)",
    "Paris: eight nations urge a Palestinian statehood vote (France 24)",
    "Aden: gunmen board a ship in the gulf, then leave (UKMTO)",
    "New Delhi: WHO urges faster action on measles (WHO)",
    "Bhopal: India's women win the hockey title (Hockey India)",
    "Kazakhstan: a cyclone dumps heavy snow in the north (Kazhydromet)",
    "Tokyo: Malinin wins the NHK Trophy (AP)",
    "Tirana: student protest turns violent; 30+ hurt (AP)",
    "Algiers: Algeria holds local elections (APS)",
    "Saly: Senegal beat Ghana 4–2 as the beach soccer cup opens (CAF)",
    "Lagos: Senator Adeleke dies at 56 (BusinessDay)",
    "Dili: Timor-Leste marks 51 years of independence (Presidency)",
    "Sarawak: nominations close for the state election (Bernama)",
    "Donghae: ground broken on a big AI data hub (Yonhap)",
    "London: All Blacks beat England 26–8 at Twickenham (NZ Herald)",
    "Christchurch: New Zealand 356; India 116/6 in reply (Cricinfo)",
    "Doha: Russell takes pole for Sunday's Qatar GP (F1)",
    "Honduras: a bus crash kills at least 8 (La Prensa)",
    "Piura: El Niño rains flood the Peru–Ecuador border (AP)",
    "Bethlehem: the Christmas season opens (AP)",
    "Stockholm: Saab signs a €450m radar deal for Ukraine (Reuters)",
    "Washington: Small Business Saturday, the shop-local day (SBA)",
]
cols_x = [12, 348, 684]
col_w = 328
for i, b in enumerate(briefs):
    n = 13 + i
    col = i // 10
    row = i % 10
    x = cols_x[col]
    y = 814 + row * 13
    d.text((x, y), f"{n}", font=F(SANS_B, 9), fill=RED)
    bf3 = fit(b, F(SANS, 9), col_w - 24)
    d.text((x + 24, y), b, font=bf3, fill=INK)

# ---------------------------------------------------------------- date check
fy = 946
d.rounded_rectangle([12, fy, 1012, 1020], 5, fill=(253, 248, 235), outline=RED, width=2)
d.rectangle([12, fy, 86, 1020], fill=RED)
for j, word in enumerate(["DATE", "CHECK"]):
    wf = F(SANS_B, 13)
    d.text((12 + (74 - tw(word, wf)) / 2, fy + 20 + j * 17), word, font=wf, fill=WHITE)
dc = [
    "Every story here happened, or was first reported, on Saturday 28 November 2026, in some time zone, or was confirmed during it.",
    "Left out on purpose, as other days' news: Spain's snap election and the OPEC+ meeting (Sun 29) · the Davis Cup final (Sun 29) · "
    "Uganda's Ebola trial, Kenya's cult verdict, Black Friday, the MSF killings in Gaza (Fri 27) · Peru's helicopter crash (Thu 26).",
    "Badges: CONFIRMED = official count or several outlets · REPORTED = witnesses or one outlet · CLAIM = one side's word · "
    "OFFICIAL = an authority's own word. Still to come as this page closed: Spain's result, the Davis Cup final, the Qatar Grand Prix.",
]
dy = fy + 7
for para in dc:
    pf = F(SANS, 9)
    for ln in wrap(para, pf, 906):
        d.text((96, dy), ln, font=pf, fill=INK)
        dy += 11
    dy += 1

out_dir = os.path.dirname(os.path.abspath(__file__))
img.save(os.path.join(out_dir, "entry.png"), optimize=True)
print("wrote entry.png", img.size)
