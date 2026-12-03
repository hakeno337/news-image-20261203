"""Draw THE DAILY GLOBE: one-page illustrated broadsheet of Thursday 3 Dec 2026.

Hand-written for the make.fun news-image-20261203 bounty. Builds a 1024x1024
PNG with Pillow: masthead, black date band, big-number stat strip, three
illustrated lead panels, a numbered world map, a grid of brief stories, an
"ALSO ON THURSDAY" micro-list and a DATE CHECK box. Deterministic: no clock,
no random numbers, fixed fonts, fixed layout.
"""

import math
import os
import shutil

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
BLACK = (0, 0, 0)
RED = (178, 28, 28)
BLUE = (29, 78, 176)
TEAL = (13, 110, 110)
GOLD = (176, 132, 16)
GREY = (90, 86, 78)
LIGHT = (232, 226, 212)
MAPSEA = (206, 224, 232)
MAPLAND = (214, 200, 160)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def centre(draw, cx, y, s, fnt, fill=INK):
    draw.text((cx, y), s, font=fnt, fill=fill, anchor="ma")


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def badge(draw, cx, cy, num, r=11, fill=RED):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=2)
    centre(draw, cx, cy - 8, str(num), SANS_B(13), fill=(255, 255, 255))

# ---------------------------------------------------------------- scenes

def scene_beijing(draw, x, y, w, h):
    """Red sky, Great Wall zigzag over hills, armoured train, two flags."""
    draw.rectangle([x, y, x + w, y + h], fill=(146, 24, 24))
    draw.ellipse([x + w - 58, y + 10, x + w - 14, y + 54], fill=(247, 242, 231))
    for hx, hy, hw in [(0, 108, 130), (110, 92, 140), (230, 104, 100)]:
        draw.polygon([(x + hx, y + h), (x + hx, y + hy + 22), (x + hx + hw, y + hy + 22),
                      (x + hx + hw, y + h)], fill=(96, 16, 16))
    wall = [(x + 6, y + 108), (x + 60, y + 88), (x + 118, y + 102), (x + 176, y + 84),
            (x + 234, y + 98), (x + 292, y + 86), (x + w - 6, y + 96)]
    draw.line(wall, fill=(247, 242, 231), width=5, joint="curve")
    for wx, wy in [(x + 58, y + 80), (x + 174, y + 76), (x + 290, y + 78)]:
        draw.rectangle([wx - 8, wy - 2, wx + 8, wy + 12], fill=(247, 242, 231))
    ty = y + h - 30
    draw.rectangle([x + 14, ty, x + w - 14, ty + 18], fill=(24, 24, 24))
    for wx in range(x + 24, x + w - 20, 26):
        draw.rectangle([wx, ty + 4, wx + 16, ty + 13], fill=(232, 196, 90))
    for wx in range(x + 22, x + w - 14, 24):
        draw.ellipse([wx, ty + 18, wx + 10, ty + 24], fill=(17, 17, 17))
    draw.rectangle([x + 72, y + 12, x + 90, y + 40], fill=(222, 41, 16))
    for sx, sy in [(81, 26), (87, 22), (87, 30), (84, 20), (84, 31)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 222, 0))
    draw.rectangle([x + 102, y + 12, x + 120, y + 40], fill=(255, 255, 255))
    draw.ellipse([x + 106, y + 16, x + 116, y + 26], fill=(0, 60, 140))
    draw.rectangle([x + 106, y + 27, x + 116, y + 36], fill=(222, 41, 16))


def scene_un(draw, x, y, w, h):
    """UN blue, white globe with grid lines, olive branches, UN banner."""
    draw.rectangle([x, y, x + w, y + h], fill=(18, 78, 150))
    cx, cy, r = x + w // 2, y + 72, 52
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    draw.ellipse([cx - 20, cy - r, cx + 20, cy + r], outline=(18, 78, 150), width=2)
    draw.line([(cx - r, cy - 18), (cx + r, cy - 18)], fill=(18, 78, 150), width=2)
    draw.line([(cx - r, cy + 16), (cx + r, cy + 16)], fill=(18, 78, 150), width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=(18, 78, 150), width=2)
    draw.arc([cx - 78, cy - 8, cx - 30, cy + 62], 300, 60, fill=(90, 180, 90), width=5)
    draw.arc([cx + 30, cy - 8, cx + 78, cy + 62], 120, 240, fill=(90, 180, 90), width=5)
    draw.rectangle([x + 72, y + 10, x + 122, y + 34], fill=(255, 255, 255))
    centre(draw, x + 97, y + 14, "UN", SANS_B(16), fill=(18, 78, 150))
    draw.rectangle([x + w - 92, y + h - 26, x + w - 12, y + h - 8], fill=(255, 255, 255))
    centre(draw, x + w - 52, y + h - 24, "LEBANON", SANS_B(10), fill=(178, 28, 28))


def scene_kyiv(draw, x, y, w, h):
    """Night skyline, orange blast, drone silhouette, searchlights."""
    draw.rectangle([x, y, x + w, y + h], fill=(12, 16, 40))
    for sx, sy in [(x + 40, y + 18), (x + 150, y + 10), (x + 260, y + 22), (x + 300, y + 14)]:
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(247, 242, 231))
    base = y + h - 14
    for bx, bw, bh in [(0, 44, 62), (50, 34, 88), (90, 40, 70), (136, 30, 96),
                       (172, 38, 64), (216, 32, 82), (254, 36, 58), (296, 28, 74)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(30, 36, 62))
        for wy in range(base - bh + 8, base - 6, 13):
            for wx in range(x + bx + 6, x + bx + bw - 5, 11):
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(232, 196, 90))
    ex, ey = x + w - 88, y + 58
    for rr, col in [(40, (222, 90, 20)), (28, (245, 158, 40)), (16, (255, 220, 110))]:
        draw.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=col)
    for ang in range(0, 360, 45):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        draw.line([(ex + dx * 34, ey + dy * 34), (ex + dx * 48, ey + dy * 48)],
                  fill=(245, 158, 40), width=3)
    dx0, dy0 = x + 52, y + 34
    draw.ellipse([dx0 - 8, dy0 - 3, dx0 + 8, dy0 + 3], fill=(17, 17, 17))
    draw.ellipse([dx0 - 16, dy0 - 8, dx0 - 10, dy0 - 2], fill=(17, 17, 17))
    draw.ellipse([dx0 + 10, dy0 - 8, dx0 + 16, dy0 - 2], fill=(17, 17, 17))
    draw.ellipse([dx0 - 2, dy0 + 4, dx0 + 2, dy0 + 8], fill=(255, 60, 60))
    draw.line([(x + 20, base), (x + 90, y + 30)], fill=(120, 160, 220), width=2)
    draw.line([(x + w - 30, base), (x + w - 110, y + 26)], fill=(120, 160, 220), width=2)


# ---------------------------------------------------------------- icons
# Each draws a small glyph inside a 30x30 box at (x, y).

def _ico_bg(draw, x, y, fill):
    draw.rounded_rectangle([x, y, x + 30, y + 30], radius=6, fill=fill)


def icon_camera(draw, x, y):
    _ico_bg(draw, x, y, (44, 54, 86))
    draw.rectangle([x + 5, y + 10, x + 25, y + 23], fill=(247, 242, 231))
    draw.ellipse([x + 12, y + 13, x + 19, y + 20], fill=(44, 54, 86))
    draw.rectangle([x + 18, y + 6, x + 23, y + 10], fill=(247, 242, 231))


def icon_satellite(draw, x, y):
    _ico_bg(draw, x, y, (24, 32, 56))
    draw.rectangle([x + 12, y + 12, x + 18, y + 18], fill=(232, 196, 90))
    draw.rectangle([x + 4, y + 13, x + 11, y + 17], fill=(120, 160, 220))
    draw.rectangle([x + 19, y + 13, x + 26, y + 17], fill=(120, 160, 220))
    draw.line([(x + 15, y + 12), (x + 21, y + 5)], fill=(247, 242, 231), width=2)
    draw.ellipse([x + 19, y + 3, x + 23, y + 7], fill=(247, 242, 231))


def icon_cross(draw, x, y):
    _ico_bg(draw, x, y, (178, 28, 28))
    draw.rectangle([x + 13, y + 6, x + 17, y + 24], fill=(255, 255, 255))
    draw.rectangle([x + 7, y + 12, x + 23, y + 16], fill=(255, 255, 255))


def icon_scales(draw, x, y):
    _ico_bg(draw, x, y, (29, 78, 176))
    draw.line([(x + 15, y + 5), (x + 15, y + 24)], fill=(255, 255, 255), width=2)
    draw.line([(x + 6, y + 9), (x + 24, y + 9)], fill=(255, 255, 255), width=2)
    draw.polygon([(x + 4, y + 18), (x + 9, y + 18), (x + 6, y + 10)], fill=(255, 255, 255))
    draw.polygon([(x + 21, y + 18), (x + 26, y + 18), (x + 24, y + 10)], fill=(255, 255, 255))
    draw.rectangle([x + 10, y + 24, x + 20, y + 26], fill=(255, 255, 255))


def icon_bus(draw, x, y):
    _ico_bg(draw, x, y, (176, 132, 16))
    draw.rectangle([x + 4, y + 8, x + 26, y + 20], fill=(247, 242, 231))
    for wx in range(x + 7, x + 24, 6):
        draw.rectangle([wx, y + 11, wx + 4, y + 15], fill=(44, 54, 86))
    draw.ellipse([x + 8, y + 20, x + 13, y + 25], fill=(17, 17, 17))
    draw.ellipse([x + 18, y + 20, x + 23, y + 25], fill=(17, 17, 17))


def icon_orbit(draw, x, y):
    _ico_bg(draw, x, y, (24, 32, 56))
    draw.ellipse([x + 3, y + 9, x + 27, y + 21], outline=(232, 196, 90), width=2)
    draw.ellipse([x + 12, y + 12, x + 18, y + 18], fill=(232, 196, 90))
    draw.ellipse([x + 22, y + 5, x + 26, y + 9], fill=(255, 255, 255))


def icon_gavel(draw, x, y):
    _ico_bg(draw, x, y, (90, 86, 78))
    draw.rectangle([x + 7, y + 7, x + 20, y + 13], fill=(247, 242, 231))
    draw.line([(x + 15, y + 13), (x + 22, y + 23)], fill=(247, 242, 231), width=3)
    draw.rectangle([x + 6, y + 24, x + 24, y + 26], fill=(247, 242, 231))


def icon_derrick(draw, x, y):
    _ico_bg(draw, x, y, (17, 17, 17))
    draw.polygon([(x + 8, y + 25), (x + 13, y + 6), (x + 18, y + 6), (x + 23, y + 25)],
                 outline=(232, 196, 90), width=2)
    draw.line([(x + 9, y + 18), (x + 22, y + 18)], fill=(232, 196, 90), width=2)
    draw.ellipse([x + 20, y + 22, x + 25, y + 27], fill=(232, 196, 90))


def icon_church(draw, x, y):
    _ico_bg(draw, x, y, (146, 24, 24))
    draw.polygon([(x + 5, y + 15), (x + 15, y + 6), (x + 25, y + 15)], fill=(247, 242, 231))
    draw.rectangle([x + 7, y + 15, x + 23, y + 25], fill=(247, 242, 231))
    draw.rectangle([x + 13, y + 18, x + 17, y + 25], fill=(146, 24, 24))
    draw.rectangle([x + 14, y + 2, x + 16, y + 7], fill=(247, 242, 231))
    draw.rectangle([x + 12, y + 4, x + 18, y + 6], fill=(247, 242, 231))


def icon_dome(draw, x, y):
    _ico_bg(draw, x, y, (29, 78, 176))
    draw.pieslice([x + 8, y + 6, x + 22, y + 18], 180, 360, fill=(247, 242, 231))
    draw.rectangle([x + 6, y + 17, x + 24, y + 25], fill=(247, 242, 231))
    draw.line([(x + 15, y + 3), (x + 15, y + 6)], fill=(247, 242, 231), width=2)


def icon_bat(draw, x, y):
    _ico_bg(draw, x, y, (13, 110, 110))
    draw.rectangle([x + 8, y + 5, x + 14, y + 18], fill=(247, 242, 231))
    draw.line([(x + 11, y + 18), (x + 17, y + 26)], fill=(247, 242, 231), width=3)
    draw.ellipse([x + 20, y + 20, x + 25, y + 25], fill=(178, 28, 28))


def icon_doc(draw, x, y):
    _ico_bg(draw, x, y, (29, 78, 176))
    draw.polygon([(x + 8, y + 5), (x + 20, y + 5), (x + 23, y + 9), (x + 23, y + 25),
                  (x + 8, y + 25)], fill=(247, 242, 231))
    for ly in (11, 15, 19):
        draw.line([(x + 11, y + ly), (x + 20, y + ly)], fill=(29, 78, 176), width=2)
    draw.ellipse([x + 19, y + 20, x + 25, y + 26], fill=(178, 28, 28))


def icon_boat(draw, x, y):
    _ico_bg(draw, x, y, (13, 110, 110))
    draw.polygon([(x + 5, y + 16), (x + 25, y + 16), (x + 21, y + 23), (x + 9, y + 23)],
                 fill=(247, 242, 231))
    draw.line([(x + 15, y + 16), (x + 15, y + 6)], fill=(247, 242, 231), width=2)
    draw.polygon([(x + 15, y + 6), (x + 15, y + 14), (x + 22, y + 14)], fill=(232, 196, 90))
    draw.line([(x + 4, y + 26), (x + 26, y + 26)], fill=(255, 255, 255), width=2)


def icon_barrier(draw, x, y):
    _ico_bg(draw, x, y, (178, 28, 28))
    draw.rectangle([x + 4, y + 10, x + 26, y + 15], fill=(247, 242, 231))
    for bx in (6, 12, 18):
        draw.polygon([(x + bx, y + 10), (x + bx + 4, y + 10), (x + bx + 1, y + 15),
                      (x + bx - 3, y + 15)], fill=(178, 28, 28))
    draw.rectangle([x + 8, y + 15, x + 10, y + 25], fill=(247, 242, 231))
    draw.rectangle([x + 20, y + 15, x + 22, y + 25], fill=(247, 242, 231))

# ---------------------------------------------------------------- world map

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-75, 73), (-65, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    # Greenland
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-50, 76), (-58, 70)],
    # South America
    [(-80, 9), (-72, 12), (-60, 8), (-52, 5), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -54), (-73, -40),
     (-72, -20), (-77, -12), (-80, -4)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 66),
     (20, 70), (15, 70), (10, 64), (5, 60), (-2, 58), (-8, 55), (-10, 50),
     (-9, 43), (-6, 36), (0, 38), (10, 38), (18, 40), (23, 40), (26, 38),
     (28, 36), (22, 37), (15, 38), (8, 39), (3, 42), (-2, 37)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 20),
     (43, 12), (48, 11), (51, 10), (44, 0), (40, -10), (35, -18), (32, -26),
     (28, -33), (20, -35), (16, -28), (12, -18), (12, -6), (8, 4), (-8, 5),
     (-13, 8), (-17, 15), (-16, 20), (-15, 27), (-10, 31)],
    # Asia
    [(30, 62), (40, 68), (60, 69), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (160, 55), (150, 59),
     (142, 50), (140, 40), (130, 35), (127, 38), (122, 32), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 13), (77, 8), (72, 20), (66, 25), (60, 25), (55, 26),
     (50, 29), (48, 30), (43, 28), (40, 20), (38, 18), (35, 15),
     (35, 12), (40, 15), (45, 20), (50, 25), (55, 26), (58, 26),
     (57, 27), (52, 28), (48, 29), (44, 29), (40, 32), (36, 36),
     (30, 36), (28, 40), (25, 42), (22, 45), (20, 45), (18, 42)],
    # Australia
    [(113, -22), (122, -14), (132, -12), (142, -11), (147, -19), (153, -27),
     (150, -37), (140, -38), (130, -32), (122, -34), (114, -30)],
]

PINS = [
    (1, 116, 40, "Beijing", 0, 0), (2, 36, 34, "Beirut", 0, -12),
    (3, 30, 50, "Kyiv", 0, 0), (4, 0, 51, "London", 0, 0),
    (5, -77, 39, "Washington", 0, 0), (6, 34, 31, "Gaza", 0, 11),
    (7, -17, 20, "Mauritania", 0, 0), (8, 25, 59, "Tallinn", 0, 0),
    (9, 96, 21, "Myanmar", 0, 0), (10, 53, 32, "Iran", 0, 0),
    (11, -99, 31, "Texas", 0, 0), (12, -59, -52, "Falklands", 0, 0),
    (13, 35, 32, "West Bank", 13, 3), (14, 77, 28, "New Delhi", 0, 0),
    (15, 78, 20, "India", 0, 0), (16, 18, -34, "Cape Town", 0, 0),
]


def draw_map(draw, x0, y0, mw, mh):
    draw.rectangle([x0, y0, x0 + mw, y0 + mh], fill=MAPSEA, outline=INK, width=1)
    for lon in range(-150, 181, 30):
        gx = x0 + (lon + 170) / 360 * mw
        draw.line([(gx, y0), (gx, y0 + mh)], fill=(190, 210, 220), width=1)
    for lat in (-30, 0, 30, 60):
        gy = y0 + (80 - lat) / 135 * mh
        draw.line([(x0, gy), (x0 + mw, gy)], fill=(190, 210, 220), width=1)

    def px(lon, lat):
        return (x0 + (lon + 170) / 360 * mw, y0 + (80 - lat) / 135 * mh)

    for poly in CONTINENTS:
        draw.polygon([px(lon, lat) for lon, lat in poly], fill=MAPLAND,
                     outline=(140, 125, 95))
    for num, lon, lat, _name, dx, dy in PINS:
        cx, cy = px(lon, lat)
        cx, cy = cx + dx, cy + dy
        r = 9
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        centre(draw, cx, cy - 7, str(num), SANS_B(10), fill=(255, 255, 255))


# ---------------------------------------------------------------- data

LEADS = [
    (1, scene_beijing, "KIM ENDS BEIJING VISIT",
     "First state visit since 1982 ends in talks and a banquet; Xi pledges closer ties.", "BBC"),
    (2, scene_un, "UN: WAR CRIMES IN LEBANON",
     "UN rights report finds reasonable grounds; Hezbollah attacks on civilians also war crimes.", "UN"),
    (3, scene_kyiv, "KYIV HIT AGAIN: 8 DEAD",
     "Drones hit the German embassy and opera area; UK residence was hit the day before.", "REUTERS"),
]

STATS = [
    ("224", "MAURITANIA BOAT TOLL"), ("8", "KYIV DEAD"),
    ("850", "LOK SABHA SEATS"), ("24", "MYANMAR BUS DEAD"),
    ("$96", "BRENT CRUDE"), ("122", "CAPE TOWN BODIES"),
]

GRID = [
    (4, icon_camera, "CAINE DIES AT 93",
     "Oscar-winning British star; cinema mourns a legend.", "BBC"),
    (5, icon_doc, "EPSTEIN BILL TO TRUMP",
     "Senate passes it unanimously; House voted 419-4.", "AP"),
    (6, icon_cross, "GAZA CLINIC HIT",
     "Israeli strike kills two Doctors Without Borders staff.", "AP"),
    (7, icon_boat, "MAURITANIA BOAT TOLL",
     "Toll put at 224; 171 of 395 aboard survived.", "BBC"),
    (8, icon_barrier, "ESTONIA SHUTS BORDER",
     "All crossings shut over sabotage plots blamed on Moscow.", "AP"),
    (9, icon_bus, "MYANMAR BUS CRASH",
     "Twenty-four killed, students among the dead.", "AP"),
    (10, icon_orbit, "STARLINK IN IRAN STRIKES",
     "Tehran used Starlink in attacks on US forces.", "WASHINGTON POST"),
    (11, icon_gavel, "EXECUTION HALTED",
     "Judge blocks Nidal Hasan firing-squad execution.", "AP"),
    (12, icon_derrick, "FALKLANDS DRILLING ON",
     "Tribunal rejects Argentina's bid to halt UK oil work.", "REUTERS"),
    (13, icon_church, "CHURCHES TORCHED",
     "Settlers set fire to churches in the West Bank.", "AFP"),
    (14, icon_dome, "BIGGER PARLIAMENT",
     "Lok Sabha passes Delimitation Bill; 850 seats.", "PTI"),
    (15, icon_bat, "TEST ENDS IN DRAW",
     "India-New Zealand second Test drawn; series 0-0.", "AP"),
]

ALSO = [
    (16, "Cape Town funeral probe: 122 bodies found", "BBC"),
    (17, "Tata Sons pours Rs 11,500 cr into Air India", "REUTERS"),
    (18, "Sensex slides 852 points; Nifty 25,670", "REUTERS"),
    (19, "Brent crude tops $96 on Hormuz fears", "REUTERS"),
    (20, "Gukesh faces must-win Game 8 today", "CHESS.COM"),
    (21, "Schumer survives Senate leadership challenge", "AP"),
    (22, "Eisenkot nears coalition to lead Israel", "AP"),
    (23, "Canada hit by suspected AI cyberattack", "REUTERS"),
    (24, "LA braces for life-threatening flash floods", "AP"),
    (25, "OpenAI countersues Apple over trade secrets", "REUTERS"),
    (26, "Hackers breach US Air Force cloud platform", "REUTERS"),
    (27, "Dire-wolf pups Baer, Ghost join pack of five", "COLOSSAL"),
    (28, "DR Congo halts cobalt exports, prices firm", "REUTERS"),
    (29, "NASA grows strawberries in ISS-like chambers", "NASA"),
    (30, "Rubio: Ukraine war risks spreading", "BBC"),
    (31, "NATO aid to Ukraine totals \u20ac67bn", "NATO"),
    (32, "US top court weighs assault-rifle bans", "BBC"),
    (33, "Sussexes lose police protection bid", "BBC"),
    (34, "Ford recalls 700,000 cars over fumes", "BBC"),
    (35, "EU boards shadow fleet ship in Arabian Sea", "BBC"),
    (36, "Spotify Wrapped 2026 lands", "BBC"),
    (37, "Jose Chameleone dies at 47", "BBC"),
    (38, "Australia GDP slows to 1.9%", "THE WEST"),
    (39, "UK Parliament bans smart glasses", "BBC"),
    (40, "Tusk accuses predecessors of Pegasus wiretap", "REUTERS"),
    (41, "African nations seek stake in De Beers", "REUTERS"),
    (42, "Russia aims back to Moon by decade's end", "TASS"),
    (43, "MT Glasgow hit in Hormuz; Indians safe", "ANI"),
    (44, "PNG rejects Bougainville independence", "AP"),
    (45, "Four Indian women boxers reach World Cup finals", "TOI"),
]

# ---------------------------------------------------------------- layout

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    text(d, 16, 6, "THE DAILY GLOBE", SERIF_B(40), fill=INK)
    text(d, 1008, 14, "EST. 2026", SANS_B(11), fill=GREY, anchor="ra")
    text(d, 1008, 30, "ONE DAY, ONE PAGE", SANS(10), fill=GREY, anchor="ra")
    rule(d, 16, 52, 1008, 3)

    # Black date band
    d.rectangle([16, 54, 1008, 92], fill=BLACK)
    centre(d, 512, 62, "THURSDAY  3  DECEMBER  2026", SANS_B(24), fill=(255, 255, 255))

    # Stat strip
    for i, (num, label) in enumerate(STATS):
        cx = 16 + (i + 0.5) * 992 / 6
        centre(d, cx, 98, num, SERIF_B(26), fill=RED)
        centre(d, cx, 126, label, SANS_B(9), fill=GREY)
        if i:
            d.line([(16 + i * 992 / 6, 98), (16 + i * 992 / 6, 136)], fill=LIGHT, width=1)
    rule(d, 16, 140, 1008, 1, fill=LIGHT)

    # Three lead panels
    for i, (num, scene, head, summ, src) in enumerate(LEADS):
        x = 16 + i * 334
        scene(d, x, 146, 324, 140)
        badge(d, x + 16, 160, num, r=12)
        lines = wrap(d, head, SERIF_B(17), 324)
        ly = 292
        for ln in lines:
            text(d, x, ly, ln, SERIF_B(17))
            ly += 21
        for ln in wrap(d, summ, SANS(11), 324):
            text(d, x, ly, ln, SANS(11))
            ly += 14
        text(d, x, 346, "SOURCE: " + src, SANS_B(9), fill=RED)
        if i:
            d.line([(x - 5, 146), (x - 5, 360)], fill=LIGHT, width=1)
    rule(d, 16, 356, 1008, 2)

    # World map + pin key
    text(d, 16, 362, "WHERE IT HAPPENED", SANS_B(12))
    text(d, 648, 364, "PINS ARE NUMBERED TO MATCH THE STORIES", SANS(9), fill=GREY)
    draw_map(d, 16, 380, 632, 132)
    text(d, 664, 380, "PIN KEY", SANS_B(11), fill=RED)
    for j, (_n, _lo, _la, name, _dx, _dy) in enumerate(PINS):
        col = j // 8
        row = j % 8
        kx = 664 + col * 172
        ky = 398 + row * 15
        text(d, kx, ky, f"{j + 1}. {name}", SANS(9))
    rule(d, 16, 518, 1008, 2)

    # Grid of brief stories
    text(d, 16, 524, "THE DAY IN BRIEF", SANS_B(12))
    text(d, 1008, 526, "EVERY STORY NAMES ITS SOURCE", SANS(9), fill=GREY, anchor="ra")
    for idx, (num, icon, head, summ, src) in enumerate(GRID):
        col, row = idx % 4, idx // 4
        x = 16 + col * 250
        y = 542 + row * 90
        icon(d, x, y)
        num_w = d.textlength(f"{num}. ", font=SANS_B(11))
        text(d, x + 36, y - 1, f"{num}.", SANS_B(11), fill=RED)
        hx = x + 36 + num_w
        hl = wrap(d, head, SANS_B(12), 241 - 36 - num_w)
        hy = y
        for ln in hl:
            text(d, hx, hy, ln, SANS_B(12))
            hy += 15
        for ln in wrap(d, summ, SANS(10), 205):
            text(d, x + 36, hy, ln, SANS(10))
            hy += 13
        text(d, x + 36, y + 76, src, SANS_B(8), fill=GREY)
        if col:
            d.line([(x - 5, y), (x - 5, y + 88)], fill=LIGHT, width=1)
    rule(d, 16, 818, 1008, 2)

    # ALSO ON THURSDAY micro-list, three columns
    text(d, 16, 824, "ALSO ON THURSDAY", SANS_B(12))
    text(d, 1008, 826, "THE REST OF THE DAY, IN BRIEF", SANS(9), fill=GREY, anchor="ra")
    cols = [ALSO[0:10], ALSO[10:20], ALSO[20:30]]
    for ci, group in enumerate(cols):
        x = 16 + ci * 334
        for ri, (num, item, src) in enumerate(group):
            y = 842 + ri * 9
            text(d, x, y, f"{num}.", SANS_B(9), fill=RED)
            text(d, x + 22, y, f"{item} — {src}", SANS(9))
    rule(d, 16, 938, 1008, 2)

    # DATE CHECK box + footer
    d.rectangle([16, 944, 1008, 1014], outline=BLACK, width=2)
    d.rectangle([18, 946, 1006, 1012], fill=(255, 250, 225))
    text(d, 26, 949, "DATE CHECK", SANS_B(11), fill=RED)
    text(d, 26, 961,
         "Wires read to 01:00 UTC, 3 Dec 2026. Every story on this page happened, or was first",
         SANS(10))
    text(d, 26, 972,
         "reported, on Thursday 3 December 2026. NOT TODAY, SO NOT HERE: Alaska 7.5 quake (29-30 Nov) •",
         SANS(10))
    text(d, 26, 983,
         "Mexico 6.8 quake (30 Nov) • Kim's arrival by train (1 Dec) • China space-weapon test (1 Dec) •",
         SANS(10))
    text(d, 26, 994,
         "Buffett died (1 Dec) • Gaia Data Release 4 (2 Dec) • Gukesh-Sindarov Game 7 (2 Dec) • Abu Dhabi GP (6 Dec).",
         SANS(10))
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    print(f"wrote {path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
