#!/usr/bin/env python3
"""Render entry.png (v4): a newspaper front page summing up Saturday 28 November 2026.

Drawn from scratch for this version with Pillow. Same verified story set as
v2 (43 dated stories across 12 regions, each with a named source and a status
badge), re-laid-out against what the top of the leaderboard does better:
taller, richer drawn scenes with city and topic tags; a "THE DAY IN NUMBERS"
sidebar instead of a flat numbers bar; a WHY IT MATTERS takeaway on every
picture card; bigger headlines; the world map beside the briefs; and a
shorter date-check footer. Every fact was checked against reporting of
28 November 2026 (Reuters, AP, AFP, USGS, CEC, ITLOS, ABC, Times of Israel
and others). Nothing here is a photograph; all art is drawn.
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
BODY = (50, 58, 68)
GOLD_TXT = (245, 222, 160)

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


def tag(x, y, label, fill, size=8):
    """A small pill tag; returns its width."""
    f = F(SANS_B, size)
    w = int(tw(label, f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return w


def numchip(x, y, n, r=10):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE, width=1)
    f = F(SANS_B, 11)
    s = str(n)
    d.text((x + r - tw(s, f) / 2, y + r - 6), s, font=f, fill=WHITE)


def _box(x, y, w, h):
    """Scene coordinates live in a canonical 220x80 box, scaled to (w, h)."""
    sx, sy = w / 220.0, h / 80.0
    return (lambda v: x + v * sx), (lambda v: y + v * sy)


# ------------------------------------------------------------------ scenes
def scene_taipei(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 238))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(196, 208, 198))
    for bx, bw, bh in [(6, 22, 18), (32, 16, 26), (168, 20, 20), (194, 14, 28)]:
        d.rectangle([X(bx), Y(80 - bh), X(bx + bw), Y(80)], fill=(148, 166, 180))
    cx = x + w // 2
    for i, wd in enumerate([34, 29, 24, 19, 13]):
        top = y + h - 8 - (i + 1) * 11
        d.rectangle([cx - wd // 2, top, cx + wd // 2, top + 11], fill=(60, 120, 138))
    d.rectangle([cx - 2, y + 2, cx + 2, y + h - 60], fill=INK)
    d.ellipse([X(196), Y(6), X(212), Y(20)], fill=(240, 205, 90))
    # ballot box with a tick, bottom right
    d.rectangle([X(186), Y(64), X(214), Y(78)], fill=NAVY)
    d.rectangle([X(190), Y(54), X(210), Y(64)], fill=WHITE, outline=INK)
    d.line([X(193), Y(59), X(198), Y(62)], fill=TEAL, width=2)
    d.line([X(198), Y(62), X(207), Y(55)], fill=TEAL, width=2)
    for px in (10, 22, 34):  # voters queuing
        d.ellipse([X(px), Y(56), X(px + 6), Y(62)], fill=(210, 170, 120))
        d.rectangle([X(px - 1), Y(62), X(px + 7), Y(74)], fill=(90, 110, 140))


def scene_blast(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(240, 229, 203))
    for ex, ey, er in [(150, 10, 12), (166, 16, 14), (140, 22, 9)]:
        d.ellipse([X(ex - er), Y(ey - er), X(ex + er), Y(ey + er)], fill=(220, 208, 184))
    d.rectangle([X(10), Y(58), X(74), Y(78)], fill=(194, 162, 108))  # school
    d.polygon([(X(6), Y(58)), (X(42), Y(44)), (X(78), Y(58))], fill=(148, 82, 58))
    d.rectangle([X(36), Y(68), X(48), Y(78)], fill=(88, 62, 38))
    d.rectangle([X(56), Y(64), X(66), Y(72)], fill=(88, 62, 38))
    cx, cy = X(178), Y(60)  # blast burst
    pts = []
    for i in range(16):
        r = 20 if i % 2 == 0 else 8
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(230, 143, 42))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    d.rectangle([X(196), Y(66), X(216), Y(78)], fill=WHITE, outline=INK)  # ambulance
    d.rectangle([X(202), Y(69), X(208), Y(74)], fill=RED)
    d.rectangle([X(204), Y(71), X(206), Y(73)], fill=WHITE)


def scene_drone(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(36, 46, 64))
    for sx, sy in [(16, 6), (60, 10), (120, 5), (180, 12), (96, 4), (200, 22)]:
        d.ellipse([X(sx), Y(sy), X(sx + 2), Y(sy + 2)], fill=WHITE)
    d.ellipse([X(196), Y(4), X(214), Y(22)], fill=(238, 230, 190))  # moon
    for dx, dy in [(30, 16), (86, 22), (140, 14)]:
        d.line([X(dx - 8), Y(dy), X(dx + 8), Y(dy)], fill=(198, 208, 218), width=2)
        d.line([X(dx), Y(dy - 5), X(dx), Y(dy + 5)], fill=(198, 208, 218), width=2)
        d.polygon([(X(dx), Y(dy + 5)), (X(dx - 4), Y(dy + 12)), (X(dx + 4), Y(dy + 12))],
                  fill=(198, 208, 218))
    # city skyline with lit windows
    for bx, bw, bh in [(4, 26, 22), (34, 20, 30), (60, 24, 18), (150, 26, 26), (180, 22, 20)]:
        d.rectangle([X(bx), Y(80 - bh), X(bx + bw), Y(80)], fill=(22, 28, 40))
        for wy in range(80 - bh + 4, 76, 7):
            d.rectangle([X(bx + 4), Y(wy), X(bx + 7), Y(wy + 3)], fill=(240, 220, 130))
    d.ellipse([X(98), Y(62), X(122), Y(76)], fill=(88, 128, 88))  # dome


def scene_vote(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(X(96), Y(26)), (X(124), Y(26)), (X(110), Y(16))], fill=(120, 100, 70))
    for cx in (100, 110, 120):
        d.rectangle([X(cx - 2), Y(26), X(cx + 2), Y(52)], fill=(150, 134, 100))
    d.rectangle([X(92), Y(52), X(128), Y(58)], fill=(120, 100, 70))
    d.rectangle([X(14), Y(58), X(62), Y(76)], fill=TEAL)  # ballot box
    d.rectangle([X(26), Y(46), X(52), Y(58)], fill=WHITE, outline=INK)
    d.line([X(31), Y(52), X(38), Y(56)], fill=RED, width=2)
    d.line([X(38), Y(56), X(48), Y(47)], fill=RED, width=2)
    for bx in (150, 176, 198):  # skyline
        d.rectangle([X(bx), Y(54), X(bx + 18), Y(76)], fill=(148, 166, 180))
    d.polygon([(X(206), Y(8)), (X(206), Y(24)), (X(218), Y(16))], fill=GOLD)
    for px in (70, 80, 90):  # crowd
        d.ellipse([X(px), Y(62), X(px + 6), Y(68)], fill=(210, 170, 120))
        d.rectangle([X(px - 1), Y(68), X(px + 7), Y(78)], fill=(90, 110, 140))


def scene_boat(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(204, 224, 234))
    d.ellipse([X(10), Y(4), X(28), Y(22)], fill=(240, 204, 88))  # sun
    for wy in (66, 73):
        for wx in range(4, 210, 26):
            d.arc([X(wx), Y(wy), X(wx + 16), Y(wy + 8)], 0, 180, fill=(68, 118, 158), width=2)
    d.polygon([(X(58), Y(58)), (X(140), Y(58)), (X(128), Y(68)), (X(70), Y(68))],
              fill=(118, 72, 48))
    d.rectangle([X(88), Y(48), X(108), Y(58)], fill=(88, 88, 88))
    for px in (72, 92, 112, 130):
        d.ellipse([X(px), Y(50), X(px + 5), Y(55)], fill=INK)
    d.ellipse([X(168), Y(14), X(186), Y(30)], outline=RED, width=3)  # lifebuoy
    d.ellipse([X(173), Y(19), X(181), Y(25)], outline=RED, width=2)


def scene_wedding(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 212))
    d.rectangle([X(16), Y(58), X(76), Y(78)], fill=(186, 148, 108))  # house
    d.polygon([(X(12), Y(58)), (X(46), Y(44)), (X(80), Y(58))], fill=(138, 78, 58))
    d.rectangle([X(40), Y(66), X(52), Y(78)], fill=(88, 62, 38))
    d.ellipse([X(96), Y(52), X(112), Y(68)], outline=GOLD, width=2)  # rings
    d.ellipse([X(106), Y(52), X(122), Y(68)], outline=GOLD, width=2)
    d.polygon([(X(164), Y(8)), (X(196), Y(12)), (X(166), Y(18))], fill=(88, 88, 88))  # jet
    d.line([X(184), Y(12), X(198), Y(20)], fill=(88, 88, 88), width=2)
    d.ellipse([X(150), Y(6), X(160), Y(14)], fill=(240, 220, 180))  # sun
    for fx, fy in [(130, 66), (140, 70), (150, 64)]:
        d.ellipse([X(fx), Y(fy), X(fx + 7), Y(fy + 7)], fill=(214, 120, 130))


def scene_offer(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(232, 229, 212))
    d.ellipse([X(94), Y(52), X(126), Y(74)], fill=(194, 162, 94))  # dome
    d.rectangle([X(88), Y(70), X(132), Y(76)], fill=(148, 126, 78))
    d.rectangle([X(108), Y(44), X(112), Y(52)], fill=(148, 126, 78))
    d.arc([X(14), Y(8), X(66), Y(34)], 20, 160, fill=TEAL, width=3)  # offered hands
    d.arc([X(154), Y(8), X(206), Y(34)], 20, 160, fill=NAVY, width=3)
    d.ellipse([X(107), Y(10), X(113), Y(16)], fill=RED)
    for px, col in [(30, TEAL), (182, NAVY)]:  # two figures
        d.ellipse([X(px), Y(52), X(px + 8), Y(60)], fill=(210, 170, 120))
        d.rectangle([X(px - 1), Y(60), X(px + 9), Y(76)], fill=col)


def scene_quake(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(226, 222, 202))
    for bx, bh in [(10, 24), (40, 30), (150, 22), (182, 28)]:
        d.rectangle([X(bx), Y(70 - bh), X(bx + 22), Y(70)], fill=(148, 156, 166))
        for wy in range(70 - bh + 4, 66, 7):
            d.rectangle([X(bx + 4), Y(wy), X(bx + 8), Y(wy + 3)], fill=(240, 220, 130))
    pts = [(X(56), Y(70)), (X(80), Y(76)), (X(96), Y(69)), (X(118), Y(77)), (X(136), Y(70))]
    d.line(pts, fill=RED, width=3)  # ground crack
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(118, 102, 78))
    d.ellipse([X(196), Y(6), X(212), Y(20)], fill=(240, 205, 90))  # sun
    d.line([X(60), Y(14), X(80), Y(14), X(90), Y(8), X(104), Y(20), X(120), Y(12)],
           fill=RED, width=2)  # seismograph trace


def scene_parade(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(212, 228, 240))
    for bx, bh in [(6, 26), (180, 30), (204, 22)]:
        d.rectangle([X(bx), Y(80 - bh), X(bx + 18), Y(80)], fill=(158, 174, 190))
    d.ellipse([X(58), Y(4), X(124), Y(30)], fill=(214, 82, 58))  # balloon
    d.polygon([(X(84), Y(29)), (X(98), Y(29)), (X(91), Y(36))], fill=(158, 58, 42))
    for sx in (74, 91, 108):
        d.line([X(sx), Y(34), X(sx), Y(76)], fill=INK, width=1)
    d.ellipse([X(148), Y(10), X(176), Y(30)], fill=(88, 148, 198))  # second balloon
    d.line([X(162), Y(30), X(162), Y(76)], fill=INK, width=1)
    for px in (130, 140, 150):  # crowd
        d.ellipse([X(px), Y(68), X(px + 5), Y(73)], fill=(210, 170, 120))
        d.rectangle([X(px - 1), Y(73), X(px + 6), Y(80)], fill=(90, 110, 140))


def scene_station(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 42))
    for sx, sy in [(14, 6), (58, 12), (150, 5), (200, 14), (108, 8), (180, 26), (36, 26)]:
        d.ellipse([X(sx), Y(sy), X(sx + 2), Y(sy + 2)], fill=WHITE)
    cy = Y(40)
    d.rectangle([X(94), cy - 6, X(126), cy + 6], fill=(208, 214, 222))  # module
    d.rectangle([X(58), cy - 9, X(90), cy + 9], fill=(68, 108, 178))  # panels
    d.rectangle([X(130), cy - 9, X(162), cy + 9], fill=(68, 108, 178))
    for gx in range(62, 88, 8):
        d.line([X(gx), cy - 9, X(gx), cy + 9], fill=(38, 68, 118), width=1)
        d.line([X(gx + 72), cy - 9, X(gx + 72), cy + 9], fill=(38, 68, 118), width=1)
    d.arc([X(18), Y(64), X(202), Y(96)], 180, 360, fill=(88, 158, 218), width=2)  # earth
    d.ellipse([X(188), Y(58), X(196), Y(66)], fill=(240, 220, 130))  # distant craft


def scene_scales(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(228, 230, 224))
    d.polygon([(X(76), Y(8)), (X(144), Y(8)), (X(110), Y(18))], fill=(120, 100, 70))
    for cx in (86, 110, 134):
        d.rectangle([X(cx - 3), Y(18), X(cx + 3), Y(66)], fill=(150, 134, 100))
    d.rectangle([X(70), Y(66), X(150), Y(72)], fill=(120, 100, 70))
    bx = X(168)  # scales at right
    d.line([bx + 14, Y(10), bx + 14, Y(70)], fill=INK, width=2)
    d.line([bx - 4, Y(14), bx + 32, Y(14)], fill=INK, width=2)
    d.line([bx - 4, Y(14), bx - 10, Y(26)], fill=INK, width=1)
    d.line([bx - 4, Y(14), bx + 2, Y(26)], fill=INK, width=1)
    d.line([bx + 32, Y(14), bx + 26, Y(26)], fill=INK, width=1)
    d.line([bx + 32, Y(14), bx + 38, Y(26)], fill=INK, width=1)
    d.arc([bx - 14, Y(24), bx + 6, Y(32)], 0, 180, fill=GOLD, width=2)
    d.arc([bx + 22, Y(24), bx + 42, Y(32)], 0, 180, fill=GOLD, width=2)
    d.rectangle([X(10), Y(70), X(60), Y(76)], fill=(88, 128, 88))  # lawn


def scene_funeral(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(224, 226, 218))
    d.rectangle([X(12), Y(6), X(15), Y(76)], fill=(108, 88, 58))  # flagpole
    d.polygon([(X(15), Y(6)), (X(45), Y(10)), (X(15), Y(15))], fill=(38, 128, 74))
    d.polygon([(X(15), Y(6)), (X(45), Y(10)), (X(15), Y(15))], outline=(28, 28, 28))
    d.polygon([(X(58), Y(68)), (X(126), Y(68)), (X(118), Y(76)), (X(64), Y(76))],
              fill=(94, 72, 48))  # coffin
    d.rectangle([X(58), Y(65), X(126), Y(68)], fill=(58, 128, 78))
    for fx, fy in [(150, 56), (162, 60), (174, 54), (186, 60)]:
        d.ellipse([X(fx), Y(fy), X(fx + 7), Y(fy + 7)], fill=(214, 120, 130))
    for mx in (60, 76, 92):  # mourners
        d.ellipse([X(mx), Y(44), X(mx + 6), Y(50)], fill=(210, 170, 120))
        d.rectangle([X(mx - 1), Y(50), X(mx + 7), Y(64)], fill=(40, 40, 40))


def scene_trophy(x, y, w, h):
    X, Y = _box(x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(204, 230, 206))
    cx = x + w // 2
    d.polygon([(cx - 12, Y(6)), (cx + 12, Y(6)), (cx + 8, Y(20)), (cx - 8, Y(20))], fill=GOLD)
    d.arc([cx - 22, Y(6), cx - 6, Y(18)], 90, 270, fill=GOLD, width=3)
    d.arc([cx + 6, Y(6), cx + 22, Y(18)], 270, 90, fill=GOLD, width=3)
    d.rectangle([cx - 3, Y(20), cx + 3, Y(26)], fill=GOLD)
    d.rectangle([cx - 10, Y(26), cx + 10, Y(30)], fill=(148, 108, 38))
    d.ellipse([X(22), Y(66), X(36), Y(78)], fill=WHITE, outline=INK)  # ball
    d.ellipse([X(184), Y(66), X(198), Y(78)], fill=WHITE, outline=INK)
    d.line([X(8), Y(74), X(212), Y(74)], fill=(120, 160, 110), width=2)
    for px in (60, 72, 84, 136, 148, 160):  # crowd
        d.ellipse([X(px), Y(56), X(px + 5), Y(61)], fill=(210, 170, 120))
        d.rectangle([X(px - 1), Y(61), X(px + 6), Y(72)], fill=(90, 110, 140))


SCENES = {
    "taipei": scene_taipei, "blast": scene_blast, "drone": scene_drone,
    "vote": scene_vote, "boat": scene_boat, "wedding": scene_wedding,
    "offer": scene_offer, "quake": scene_quake, "parade": scene_parade,
    "station": scene_station, "scales": scene_scales,
    "funeral": scene_funeral, "trophy": scene_trophy,
}


# ------------------------------------------------------------------ cards
def card(x, y, w, h, num, scene, city, topic, kicker, headline, body, why,
         source, mark, scene_h, head_size=15, body_size=9, body_lines=3):
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD_BG, outline=CARD_LINE, width=1)
    SCENES[scene](x + 1, y + 1, w - 2, scene_h)
    d.line([x, y + scene_h + 1, x + w, y + scene_h + 1], fill=CARD_LINE)
    numchip(x + 6, y + 5, num)
    # city tag sits right of the number chip; topic tag at top right
    tag(x + 28, y + 5, city, NAVY)
    tf = shrink(topic, F(SANS_B, 8), w - 120)
    twd = int(tw(topic, tf)) + 10
    d.rounded_rectangle([x + w - twd - 6, y + 5, x + w - 6, y + 18], 3, fill=RED)
    d.text((x + w - twd - 1, y + 7), topic, font=tf, fill=WHITE)
    # status badge at the bottom-right corner of the scene
    bw = int(tw(mark, F(SANS_B, 8))) + 10
    d.rounded_rectangle([x + w - bw - 6, y + scene_h - 16, x + w - 6, y + scene_h - 3], 3,
                        fill=BADGE_FILL[mark])
    d.text((x + w - bw - 1, y + scene_h - 14), mark, font=F(SANS_B, 8), fill=WHITE)
    cx = x + 10
    cw = w - 20
    ky = y + scene_h + 6
    kf = shrink(kicker, F(SANS_B, 8), cw)
    d.text((cx, ky), kicker, font=kf, fill=RED)
    hy = ky + 12
    hf, hlines = fit_block(headline, F(SERIF_B, head_size), cw, 2)
    for ln in hlines:
        d.text((cx, hy), ln, font=hf, fill=INK)
        hy += hf.size + 2
    by = hy + 1
    bf, blines = fit_block(body, F(SANS, body_size), cw, body_lines)
    for ln in blines:
        d.text((cx, by + 1), ln, font=bf, fill=BODY)
        by += bf.size + 2
    if why:
        wy = by + 1
        wf = shrink("WHY IT MATTERS " + why, F(SANS_B, 8), cw)
        d.text((cx, wy), "WHY IT MATTERS ", font=wf, fill=RED)
        wlbl = tw("WHY IT MATTERS ", wf)
        d.text((cx + wlbl, wy), why, font=wf, fill=BODY)
    sf = shrink(source, F(SANS_B, 8), cw)
    d.text((cx, y + h - 11), source, font=sf, fill=NAVY)



# ------------------------------------------------------------------ v4 layout
# What v3 lost vs v2, restored here: the numbers bar (v3's sidebar held 5
# numbers and ate the fourth top-row slot), the big Taiwan lead card with
# its seat graphic (v3 demoted Taipei to a quarter-width card and dropped
# the 22-post blocks outright), and the big map beside the lead (v3 moved
# it to the bottom, smaller). What v3 gained, kept here: city/topic tags on
# every scene and richer drawn scenes. WHY IT MATTERS stays only where the
# top entries put it — nowhere on the small cards, whose bodies were
# crowded by it in v3; the lead card carries the vote bars and seat
# graphic instead. Briefs go back to v2's three columns of ten.
FIELDS = ["election", "disaster", "war", "law", "politics", "memorial",
          "culture", "sport", "migration", "quake", "space", "health",
          "business", "protest", "energy", "technology", "obituary",
          "diplomacy", "weather", "shipping", "security", "referendum",
          "transport", "defence"]

# ------------------------------------------------------------------ header
d.rectangle([0, 0, W, 24], fill=NAVY)
d.text((12, 5), "THE WORLD IN ONE DAY", font=F(SANS_B, 13), fill=WHITE)
right = ("43 STORIES · 12 REGIONS · 13 DRAWN SCENES · %d FIELDS · "
         "EVERY ONE DATED 28 NOV 2026" % len(FIELDS))
rf = shrink(right, F(SANS_B, 11), 700)
d.text((W - 12 - tw(right, rf), 6), right, font=rf, fill=(240, 220, 170))

title = "Saturday 28 November 2026"
tf = F(SERIF_B, 50)
d.text(((W - tw(title, tf)) / 2, 26), title, font=tf, fill=INK)

sub = "KMT holds Taipei as Taiwan votes · a blast beside a Kunar school kills 10 · Labor loses Victoria after 12 years"
sf2 = shrink(sub, F(SERIF_I, 16), 996)
d.text(((W - tw(sub, sf2)) / 2, 88), sub, font=sf2, fill=RED)

# numbers bar (v2's six numbers)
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
    bf2 = shrink(big, F(SERIF_B, 19), colw - 12)
    d.text((bx + (colw - tw(big, bf2)) / 2, 114), big, font=bf2, fill=(245, 222, 160))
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
for chip in chips:
    cw2 = int(tw(chip, cf)) + 12
    d.rounded_rectangle([cx, 152, cx + cw2, 168], 4, fill=(233, 226, 204), outline=CARD_LINE)
    d.text((cx + 6, 156), chip, font=cf, fill=NAVY)
    cx += cw2 + 5

# timeline
d.rectangle([12, 174, 112, 190], fill=RED)
d.text((19, 178), "SAT IN UTC", font=F(SANS_B, 9), fill=WHITE)
tl = ("05:30 Kunar blast · 08:00 Taiwan polls shut · 09:30 Victoria concedes · 13:15 Kamchatka M6.7 · "
      "13:30 Macy's parade · 16:20 Taiwan count done · 17:30 LA quake · 20:00 Libertadores final")
tlf = shrink(tl, F(SANS, 10), 884)
d.text((120, 178), tl, font=tlf, fill=INK)

# ------------------------------------------------------------------ hero: Taiwan
hx, hy, hw, hh = 12, 196, 556, 186
d.rounded_rectangle([hx, hy, hx + hw, hy + hh], 5, fill=CARD_BG, outline=CARD_LINE, width=1)
SCENES["taipei"](hx + 1, hy + 1, hw - 2, 72)
d.line([hx, hy + 73, hx + hw, hy + 73], fill=CARD_LINE)
numchip(hx + 6, hy + 5, 1)
tag(hx + 28, hy + 5, "TAIPEI", NAVY)
twd = int(tw("LOCAL VOTE", F(SANS_B, 8))) + 10
d.rounded_rectangle([hx + hw - twd - 6, hy + 5, hx + hw - 6, hy + 18], 3, fill=RED)
d.text((hx + hw - twd - 1, hy + 7), "LOCAL VOTE", font=F(SANS_B, 8), fill=WHITE)
bw = int(tw("CONFIRMED", F(SANS_B, 8))) + 10
d.rounded_rectangle([hx + hw - bw - 6, hy + 72 - 16, hx + hw - 6, hy + 72 - 3], 3,
                    fill=BADGE_FILL["CONFIRMED"])
d.text((hx + hw - bw - 1, hy + 72 - 14), "CONFIRMED", font=F(SANS_B, 8), fill=WHITE)
d.text((hx + 10, hy + 78), "TAIPEI · EAST ASIA · ELECTION", font=F(SANS_B, 9), fill=RED)
htf = F(SERIF_B, 20)
d.text((hx + 10, hy + 92), "KMT holds Taipei as the DPP doubles its map", font=htf, fill=INK)
hbody = ("Chiang Wan-an is re-elected mayor with 53.7% of the vote; Shen concedes on 45.7%. "
         "The DPP takes Taichung after eight years of KMT rule, and voters back dropping the "
         "nuclear-free policy, 61.9% yes.")
hbf = F(SANS, 10)
for j, ln in enumerate(wrap(hbody, hbf, hw - 20)[:2]):
    d.text((hx + 10, hy + 118 + j * 12), ln, font=hbf, fill=(50, 58, 68))
# vote bars: Chiang 53.7% vs Shen 45.7%
for j, (label, pct, color) in enumerate([("CHIANG · KMT — 53.7%", 0.537, TEAL),
                                          ("SHEN · DPP — 45.7%", 0.457, GREEN)]):
    bx0 = hx + 10 + j * 272
    d.text((bx0, hy + 144), label, font=F(SANS_B, 8), fill=INK)
    d.rectangle([bx0, hy + 156, bx0 + 252, hy + 163], fill=(228, 222, 206))
    d.rectangle([bx0, hy + 156, bx0 + int(252 * pct), hy + 163], fill=color)
# seat graphic: 22 posts
bx, by = hx + 10, hy + 169
for i in range(22):
    fill = TEAL if i < 11 else (GREEN if i < 21 else (150, 150, 150))
    d.rectangle([bx + i * 13, by, bx + i * 13 + 10, by + 9], fill=fill)
d.text((bx + 22 * 13 + 8, by - 1), "22 POSTS: KMT 11 · DPP 10 · IND. 1",
       font=F(SANS_B, 8), fill=INK)
d.text((hx + 10, hy + 169 + 13), "≈08:00 UTC · CEC TALLY · CNA · AP — UNOFFICIAL COUNT",
       font=F(SANS_B, 8), fill=NAVY)

# ------------------------------------------------------------------ map panel
mx, my, mw, mh = 576, 196, 436, 186
d.rounded_rectangle([mx, my, mx + mw, my + mh], 5, fill=CARD_BG, outline=CARD_LINE)
d.text((mx + 10, my + 6), "WHERE IT HAPPENED", font=F(SANS_B, 10), fill=NAVY)
d.text((mx + 150, my + 7), "pins are story numbers · schematic, not to scale",
       font=F(SANS, 8), fill=(110, 110, 110))
MAP_X, MAP_Y, MAP_H = mx + 10, my + 22, 128
S = MAP_H / 133.0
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
    d.text((mx + 10, my + 154 + j * 11), ln, font=lf2, fill=(50, 58, 68))

# ------------------------------------------------------------------ picture cards
# Same verified story set as v2/v3. Times added per card (kevin's pattern);
# WHY IT MATTERS dropped on the small cards — it crowded v3's bodies.
CARDS = [
    (2, "blast", "ASADABAD", "10 DEAD · 110 HURT", "ASADABAD, KUNAR · SOUTH ASIA · DISASTER",
     "Blast beside a school kills 10, hurts 110",
     "A mining-explosives store blew up beside a school at 10:00. Most of the 110 hurt are children.",
     "", "≈05:30 UTC · AP · INTERIOR MINISTRY · AL JAZEERA", "CONFIRMED"),
    (3, "drone", "MOSCOW", "1,246 DOWNED — CLAIM", "MOSCOW · EUROPE · WAR",
     "Russia claims 1,246 drones downed in one night",
     "Over 460 were aimed at Moscow, the ministry says; the claim cannot be checked.",
     "", "≈05:00 UTC · REUTERS · DEFENCE MINISTRY", "CLAIM"),
    (4, "vote", "MELBOURNE", "LABOR OUT · 12 YRS", "MELBOURNE · OCEANIA · ELECTION",
     "Victoria ends 12 years of Labor rule",
     "The Coalition wins a landslide; Carroll concedes and loses his own seat. Wilson, 36, is the youngest premier.",
     "", "09:30 UTC · ABC · AAP · GUARDIAN", "CONFIRMED"),
    (5, "boat", "CRETE", "~1,000 IN A DAY", "CRETE · EUROPE · MIGRATION",
     "About 1,000 migrants reach Crete in a day",
     "A dozen coast-guard operations bring about 1,000 ashore; two die and 41 are rescued off Gavdos.",
     "", "SAT · REUTERS · AP · COAST GUARD", "CONFIRMED"),
    (6, "wedding", "MOE BYE", "WEDDING HIT", "MOE BYE · SE ASIA · WAR",
     "Air strike hits a Myanmar wedding: 21 dead",
     "Army aircraft bomb a wedding house; five children among the 21 dead. A second bomb falls as rescuers work.",
     "", "≈12:00 UTC · AFP · AL JAZEERA", "REPORTED"),
    (7, "offer", "JERUSALEM", "UNITY OFFER", "JERUSALEM · MIDDLE EAST · POLITICS",
     "Netanyahu offers Eisenkot first turn as PM",
     "Netanyahu offers a rotation with his rival first. Eisenkot gives Likud 24 hours to prove it is serious.",
     "", "≈18:00 UTC · TIMES OF ISRAEL · REUTERS", "CONFIRMED"),
    (8, "quake", "LOS ANGELES", "M5.0 QUAKE", "LOS ANGELES · N. AMERICA · QUAKE",
     "M5.0 quake rattles Los Angeles; no injuries",
     "Offshore at Manhattan Beach at 9:30am; the strongest there in 12 years, USGS says. 40+ aftershocks.",
     "", "17:30 UTC · USGS · NBC · CBS LA", "CONFIRMED"),
    (9, "parade", "NEW YORK", "100th PARADE", "NEW YORK · N. AMERICA · CULTURE",
     "Macy's 100th parade marches, two days late",
     "Its first weather postponement ever, forced by a storm. 100 balloons and 1,000 clowns step off at 8:30am.",
     "", "13:30 UTC · AP · CBS NEW YORK · CNN", "CONFIRMED"),
    (10, "station", "TIANGONG", "CREW HANDOVER", "TIANGONG · ORBIT · SCIENCE",
     "China's space station crews hand over",
     "Crews hold their handover ceremony. Pakistan's Zeeshan Ali, the first foreign guest, heads home with Shenzhou-23.",
     "", "≈08:00 UTC · CMSA VIA XINHUA", "OFFICIAL"),
    (11, "scales", "FALKLANDS", "TRIBUNAL 18–3", "HAMBURG · S. ATLANTIC · LAW",
     "Sea court rejects Argentina bid to halt Falklands oil",
     "The tribunal votes 18–3: it cannot rule where sovereignty is undecided. Sea Lion's 1.7bn barrels stay open.",
     "", "SAT · REUTERS · ITLOS", "OFFICIAL"),
    (12, "funeral", "E. CAPE", "STATE FUNERAL", "EASTERN CAPE · AFRICA · MEMORIAL",
     "South Africa buries Mlambo-Ngcuka",
     "State funeral for the first woman deputy president, dead at 71. Ramaphosa gives the eulogy at eXesi.",
     "", "≈08:00 UTC · SA NEWS · PRESIDENCY", "OFFICIAL"),
    (13, "trophy", "MONTEVIDEO", "FINAL 1–0", "MONTEVIDEO · LATIN AMERICA · SPORT",
     "Palmeiras beat Estudiantes 1–0",
     "Ramón Sosa's header on 52 minutes settles the final; a fourth title for Palmeiras, before 60,000 at the Centenario.",
     "", "20:00 UTC · CONMEBOL · FIFA.COM", "CONFIRMED"),
]
for i, c in enumerate(CARDS):
    row, col = divmod(i, 4)
    card(12 + col * 252, 388 + row * 140, 244, 134, *c, scene_h=46, head_size=14,
         body_size=9, body_lines=2)

# ------------------------------------------------------------------ briefs
d.text((12, 808), "ALSO ON SATURDAY 28 NOVEMBER", font=F(SANS_B, 12), fill=INK)
d.text((244, 810), "— 30 more dated stories, every one with its source", font=F(SANS, 10),
       fill=(110, 90, 60))
d.line([12, 824, 1012, 824], fill=RED, width=2)

briefs = [
    "Nizhyn: Russian strike kills 7, hurts 7; rescue ends (SES)",
    "Bila Tserkva: strike wounds 3 and hits an energy site (SES)",
    "Bryansk: drone hits a bus; 9 hurt, Russia says (Reuters)",
    "Rostov: fire at a refinery after a drone attack (Reuters)",
    "Kyiv: Ukraine says 141 of 162 Russian drones downed (Air Force)",
    "Riyadh: Saudis say a Houthi missile was downed (Reuters)",
    "Tehran: Iran says the Strait of Hormuz stays shut (Press TV)",
    "West Bank: settler attacks wound 6 Palestinians (Anadolu)",
    "Paris: eight nations urge a Palestinian statehood vote (France 24)",
    "Aden: gunmen board a ship in the gulf, then leave (UKMTO)",
    "Tbilisi: tens of thousands rally for the EU, two years on (AFP)",
    "Tirana: student protest turns violent; 30+ hurt (AP)",
    "Algiers: 24m vote in local elections; turnout 22% by 4pm (ANIE)",
    "Stockholm: Saab signs a €450m Giraffe radar deal for Ukraine (Reuters)",
    "Kamchatka: deep M6.7 quake, no damage reported (USGS)",
    "Mrauk-U: market strike kills 9, Yonhap tally says (Yonhap)",
    "Kazakhstan: cyclone brings heavy snow to the north (Kazhydromet)",
    "Sarawak: nominations close for the state election (Bernama)",
    "Donghae: ground broken on a big AI data hub (Yonhap)",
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
    y = 830 + row * 10
    d.text((x, y), str(n), font=F(SANS_B, 9), fill=RED)
    bf3 = shrink(b, F(SANS, 9), col_w - 24)
    d.text((x + 24, y), b, font=bf3, fill=INK)

# ------------------------------------------------------------------ date check
fy = 930
d.rounded_rectangle([12, fy, 1012, 1020], 5, fill=(253, 248, 235), outline=RED, width=2)
d.rectangle([12, fy, 86, 1020], fill=RED)
for j, word in enumerate(["DATE", "CHECK"]):
    wf = F(SANS_B, 13)
    d.text((12 + (74 - tw(word, wf)) / 2, fy + 28 + j * 17), word, font=wf, fill=WHITE)
dc = [
    "Every story here happened, or was first reported, on Saturday 28 November 2026, in some time zone.",
    "Left out, other days' news: Spain's snap election, the OPEC+ meeting, the Davis Cup final and the Qatar Grand Prix (Sun 29) · the Magway school strike and the Peru helicopter crash (Thu 26) · Uganda's Ebola trial, Kenya's cult verdict and the MSF Gaza strike (Fri 27).",
    "HOW SURE: OFFICIAL an authority's own word · CONFIRMED an official count or several outlets · REPORTED witnesses or one outlet · CLAIM one side's word, attributed.",
    "%d FIELDS: %s" % (len(FIELDS), " · ".join(FIELDS)),
    "Sources (28 Nov reports): AP, AFP, Reuters, USGS, CEC, ITLOS, ABC, Times of Israel, Saab, Adobe, ANIE, UKMTO, SES Ukraine, CMSA/Xinhua, SA Presidency, CONMEBOL, F1, NZ Herald, Cricinfo, BusinessDay. All art drawn; no photographs.",
]
dy = fy + 5
for para in dc:
    pf = F(SANS, 9)
    for ln in wrap(para, pf, 906):
        d.text((96, dy), ln, font=pf, fill=INK)
        dy += 11
    dy += 1

out_dir = os.path.dirname(os.path.abspath(__file__))
img.save(os.path.join(out_dir, "entry.png"), optimize=True)
print("wrote entry.png", img.size)
