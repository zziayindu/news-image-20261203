#!/usr/bin/env python3
"""Draw the news-image-20261203 front page: one image summing up
Thursday 3 December 2026 (UTC), early edition.

Runs on this machine only (Pillow + DejaVu fonts are installed here).
The entry program (main.py) never runs this file: it only copies the
entry.png this script produces.  All scenes are drawn in code with
Pillow primitives; no photos, no network, no copied artwork.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---- palette ---------------------------------------------------------
PAPER = (253, 248, 238)      # ivory newsprint
INK = (17, 17, 17)           # near-black text
RED = (176, 30, 30)          # headline red
NAVY = (20, 36, 62)          # dark scene sky
SKY = (214, 231, 242)        # pale map ocean
LAND = (232, 220, 192)       # map land
LAND_LINE = (90, 80, 60)
GREY = (85, 85, 85)
LIGHT_GREY = (150, 150, 150)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
CREAM = (246, 236, 214)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSerif.ttf", s)  # no oblique on disk; serif = quote voice


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, max_w, max_lines, leading):
    """Draw wrapped text; returns the y just below the last line drawn."""
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def tag(draw, x, y, label, bg=RED, fg=WHITE, fnt=None):
    """Small filled label; returns width used."""
    fnt = fnt or SANS_B(11)
    w = int(draw.textlength(label, font=fnt)) + 12
    h = 17
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    draw.text((x + 6, y + 2), label, font=fnt, fill=fg)
    return w


# ---- canvas ----------------------------------------------------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# =====================================================================
# MASTHEAD
# =====================================================================
rule(d, 14, 10, 1010, INK, 4)
d.text((14, 18), "ONE DAY  ·  ONE PAGE", font=SANS_B(12), fill=GREY)
d.text((1010, 18), "EARLY EDITION", font=SANS_B(12), fill=RED, anchor="ra")
d.text((512, 26), "THE WORLD IN ONE DAY", font=SERIF_B(52),
       fill=INK, anchor="ma")
d.text((512, 82), "THURSDAY  3  DECEMBER  2026",
       font=SANS_B(17), fill=RED, anchor="ma")
rule(d, 14, 106, 1010, INK, 2)
counts = ("13 STORIES  ·  6 REGIONS  ·  7 FIELDS  ·  8 DRAWN SCENES  ·  "
          "ALL DATED THU 3 DEC 2026 (UTC)")
d.text((512, 112), counts, font=SANS_B(12), fill=INK, anchor="ma")

# three headline teasers, one red line
teasers = "KIM HEADS HOME    ·    KING WELCOMES GERMAN PRESIDENT    ·    INDIA VOTES TODAY"
d.text((512, 132), teasers, font=SANS_B(14), fill=RED, anchor="ma")
rule(d, 14, 154, 1010, INK, 2)

# =====================================================================
# NUMBER STRIP — six big numbers, biggest first
# =====================================================================
strip = [
    ("850", "LOK SABHA MAX SEATS"),
    ("44", "YEARS SINCE LAST N. KOREAN STATE VISIT"),
    ("178", "NDA VOTES PROJECTED IN RAJYA SABHA"),
    ("163", "VOTES NEEDED TO PASS"),
    ("33%", "SEATS RESERVED FOR WOMEN"),
    ("27", "YEARS SINCE LAST GERMAN STATE VISIT"),
]
strip_y, strip_h = 162, 58
col_w = 996 // 6
for i, (num, label) in enumerate(strip):
    x0 = 14 + i * col_w
    cx = x0 + col_w // 2
    d.text((cx, strip_y), num, font=SANS_B(40), fill=RED if i == 0 else INK,
           anchor="ma")
    for j, ln in enumerate(wrap(d, label, SANS_B(10), col_w - 12)):
        d.text((cx, strip_y + 42 + j * 11), ln, font=SANS_B(10),
               fill=GREY, anchor="ma")
    if i:
        d.line([(x0, strip_y + 4), (x0, strip_y + strip_h - 4)],
               fill=LIGHT_GREY, width=1)
rule(d, 14, 226, 1010, INK, 2)

# =====================================================================
# SCENES — drawn in code, each must read at 100 px wide
# =====================================================================

def scene_train(x, y, w, h):
    """Night train leaving for home: dark sky, lit windows, bridge."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    for sx, sy in [(18, 14), (60, 26), (120, 10), (180, 22), (250, 12),
                   (300, 28), (90, 34), (210, 36), (280, 44)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                  fill=(255, 244, 200))
    d.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(245, 240, 210))
    # ground + bridge
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(12, 20, 38))
    for bx in range(0, w, 34):
        d.line([(x + bx, y + h - 26), (x + bx + 17, y + h - 8),
                (x + bx + 34, y + h - 26)], fill=(70, 90, 130), width=2)
    # train body
    ty = y + h - 78
    d.rectangle([x + 14, ty, x + w - 14, ty + 44], fill=(150, 40, 36))
    d.rectangle([x + 14, ty, x + w - 14, ty + 10], fill=(110, 28, 26))
    for i in range(6):
        wx = x + 30 + i * 46
        d.rectangle([wx, ty + 16, wx + 30, ty + 34], fill=(255, 214, 90))
    # engine front + headlight
    d.rectangle([x + w - 52, ty - 6, x + w - 14, ty + 44], fill=(120, 30, 28))
    d.ellipse([x + w - 26, ty + 36, x + w - 14, ty + 48], fill=(255, 240, 160))
    for wx in range(x + 34, x + w - 10, 52):
        d.ellipse([wx, ty + 46, wx + 16, ty + 58], fill=(30, 30, 30),
                  outline=(200, 200, 200))
    # small red flag on the roof
    d.line([(x + 60, ty - 22), (x + 60, ty)], fill=(220, 220, 220), width=2)
    d.polygon([(x + 60, ty - 22), (x + 84, ty - 16), (x + 60, ty - 10)],
              fill=RED)


def scene_castle(x, y, w, h):
    """Windsor: stone towers with battlements, flags, green lawn."""
    d.rectangle([x, y, x + w, y + h], fill=(183, 214, 235))
    d.ellipse([x + w - 66, y + 12, x + w - 26, y + 52], fill=(255, 236, 160))
    for cx, cy, r in [(30, 26, 12), (90, 16, 9), (200, 20, 10), (260, 30, 8)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=WHITE)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(96, 150, 80))
    # main keep
    d.rectangle([x + 96, y + 34, x + w - 96, y + h - 26], fill=(168, 156, 132))
    for bx in range(96, w - 96, 26):
        d.rectangle([x + bx, y + 24, x + bx + 14, y + 36], fill=(168, 156, 132))
    # side towers
    for tx in (34, w - 78):
        d.rectangle([x + tx, y + 52, x + tx + 44, y + h - 26],
                    fill=(150, 138, 114))
        for bx in range(tx, tx + 44, 15):
            d.rectangle([x + bx, y + 44, x + bx + 9, y + 54],
                        fill=(150, 138, 114))
        d.rectangle([x + tx + 15, y + 74, x + tx + 29, y + 94],
                    fill=(60, 50, 40))
    # arched gate + windows
    d.pieslice([x + w // 2 - 18, y + h - 62, x + w // 2 + 18, y + h - 26],
               180, 360, fill=(60, 50, 40))
    for wx in (126, 176, 226):
        d.rectangle([x + wx, y + 56, x + wx + 12, y + 74], fill=(60, 50, 40))
    # flag on the keep: red cross on white
    d.line([(x + w // 2, y + 2), (x + w // 2, y + 26)], fill=(80, 70, 60),
           width=2)
    d.rectangle([x + w // 2, y + 2, x + w // 2 + 34, y + 18], fill=WHITE)
    d.rectangle([x + w // 2 + 15, y + 2, x + w // 2 + 19, y + 18], fill=RED)
    d.rectangle([x + w // 2, y + 8, x + w // 2 + 34, y + 12], fill=RED)


def scene_parliament(x, y, w, h):
    """New Delhi: circular colonnaded parliament house, tricolour flag."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 226, 240))
    d.ellipse([x + 26, y + 12, x + 62, y + 48], fill=(255, 236, 160))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(110, 160, 90))
    # circular drum + colonnade
    d.rectangle([x + 30, y + 52, x + w - 30, y + h - 22], fill=(198, 164, 110))
    d.ellipse([x + 30, y + 40, x + w - 30, y + 66], fill=(214, 182, 128))
    for cx in range(44, w - 40, 24):
        d.rectangle([x + cx, y + 68, x + cx + 9, y + h - 22], fill=(120, 96, 60))
    d.rectangle([x + 30, y + 62, x + w - 30, y + 68], fill=(120, 96, 60))
    d.rectangle([x + 30, y + h - 30, x + w - 30, y + h - 22],
                fill=(120, 96, 60))
    # central dome + flagpole
    d.pieslice([x + w // 2 - 34, y + 8, x + w // 2 + 34, y + 52], 180, 360,
               fill=(150, 120, 76))
    d.line([(x + w // 2, y - 2), (x + w // 2, y + 10)], fill=(80, 70, 60),
           width=2)
    # tricolour: saffron / white / green
    fx = x + w // 2 + 2
    d.rectangle([fx, y + 0, fx + 34, y + 5], fill=(255, 153, 51))
    d.rectangle([fx, y + 5, fx + 34, y + 10], fill=WHITE)
    d.rectangle([fx, y + 10, fx + 34, y + 15], fill=(19, 136, 8))
    # steps
    for i in range(3):
        d.rectangle([x + w // 2 - 46 + i * 8, y + h - 22 + i * 0,
                     x + w // 2 + 46 - i * 8, y + h - 16], fill=(140, 112, 70))


def scene_plane(x, y, w, h):
    """Small plane on a dashed route arc (delegation to Russia)."""
    d.rectangle([x, y, x + w, y + h], fill=(183, 214, 235))
    d.ellipse([x + w - 40, y + 6, x + w - 16, y + 30], fill=(255, 236, 160))
    # dashed arc
    for t in range(0, 21):
        ax = x + 12 + t * (w - 40) // 20
        ay = y + h - 12 - int(26 * (1 - ((t - 10) / 10.0) ** 2))
        if t % 2 == 0:
            d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=GREY)
    # plane silhouette
    px, py = x + w // 2 - 8, y + 12
    d.polygon([(px, py + 10), (px + 46, py + 10), (px + 58, py + 14),
               (px + 46, py + 18), (px, py + 18)], fill=NAVY)
    d.polygon([(px + 18, py + 10), (px + 30, py - 6), (px + 36, py - 6),
               (px + 28, py + 10)], fill=NAVY)
    d.polygon([(px + 18, py + 18), (px + 26, py + 28), (px + 32, py + 28),
               (px + 28, py + 18)], fill=NAVY)
    d.polygon([(px + 44, py + 8), (px + 52, py + 2), (px + 56, py + 4),
               (px + 50, py + 12)], fill=NAVY)


def scene_door(x, y, w, h):
    """No 10: black door, fanlight, brass 10."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 60, 64))
    d.rectangle([x + w // 2 - 42, y + 4, x + w // 2 + 42, y + h - 4],
                fill=(16, 16, 16))
    # fanlight
    d.pieslice([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 40], 180, 360,
               fill=(255, 214, 90))
    for lx in (-16, 0, 16):
        d.line([(x + w // 2 + lx, y + 10), (x + w // 2 + lx, y + 26)],
               fill=(16, 16, 16), width=2)
    # panels + number
    d.rectangle([x + w // 2 - 30, y + 44, x + w // 2 - 6, y + h - 14],
                outline=(90, 90, 90), width=1)
    d.rectangle([x + w // 2 + 6, y + 44, x + w // 2 + 30, y + h - 14],
                outline=(90, 90, 90), width=1)
    d.text((x + w // 2, y + h - 34), "10", font=SANS_B(20), fill=GOLD,
           anchor="ma")
    d.ellipse([x + w // 2 + 34, y + h // 2, x + w // 2 + 40, y + h // 2 + 6],
              fill=GOLD)


def scene_bars(x, y, w, h):
    """Two bars: 543 seats now, 850 seats after the vote."""
    d.rectangle([x, y, x + w, y + h], fill=CREAM)
    base = y + h - 14
    d.line([(x + 10, base), (x + w - 10, base)], fill=INK, width=2)
    # 543 bar (grey-blue) and 850 bar (red)
    bw = 52
    h1 = int((h - 34) * 543 / 850)
    h2 = h - 34
    d.rectangle([x + 34, base - h1, x + 34 + bw, base], fill=(90, 110, 140))
    d.rectangle([x + 34 + bw + 26, base - h2, x + 34 + bw + 26 + bw, base],
                fill=RED)
    d.text((x + 34 + bw // 2, base - h1 - 15), "543", font=SANS_B(13),
           fill=INK, anchor="ma")
    d.text((x + 34 + bw + 26 + bw // 2, base - h2 - 15), "850",
           font=SANS_B(13), fill=RED, anchor="ma")
    d.text((x + 34 + bw // 2, base + 2), "NOW", font=SANS_B(9), fill=GREY,
           anchor="ma")
    d.text((x + 34 + bw + 26 + bw // 2, base + 2), "AFTER", font=SANS_B(9),
           fill=GREY, anchor="ma")


def scene_flow(x, y, w, h):
    """Three boxes with arrows: Parliament -> States -> President."""
    d.rectangle([x, y, x + w, y + h], fill=CREAM)
    boxes = ["PARLIAMENT", "STATES", "PRESIDENT"]
    bw, bh = 56, 26
    gap = (w - 3 * bw - 16) // 2
    cy = y + (h - bh) // 2
    for i, label in enumerate(boxes):
        bx = x + 8 + i * (bw + gap)
        fill = RED if i == 0 else (NAVY if i == 2 else (90, 110, 140))
        d.rectangle([bx, cy, bx + bw, cy + bh], fill=fill)
        d.text((bx + bw // 2, cy + 7), label, font=SANS_B(8), fill=WHITE,
               anchor="ma")
        if i < 2:
            ax = bx + bw + 2
            d.line([(ax, cy + bh // 2), (ax + gap - 4, cy + bh // 2)],
                   fill=INK, width=2)
            d.polygon([(ax + gap - 4, cy + bh // 2 - 4),
                       (ax + gap - 4, cy + bh // 2 + 4),
                       (ax + gap + 2, cy + bh // 2)], fill=INK)


def scene_banquet(x, y, w, h):
    """State banquet: warm hall, chandelier, long table, candles."""
    d.rectangle([x, y, x + w, y + h], fill=(74, 52, 40))
    # chandelier
    cx, cy = x + w // 2, y + 14
    d.line([(cx, y), (cx, cy)], fill=GOLD, width=2)
    d.ellipse([cx - 26, cy, cx + 26, cy + 12], fill=GOLD)
    for ox in (-20, -7, 7, 20):
        d.ellipse([cx + ox - 3, cy - 8, cx + ox + 3, cy - 2], fill=(255, 220, 120))
    # long table + cloth
    d.rectangle([x + 16, y + h - 26, x + w - 16, y + h - 8], fill=(250, 244, 226))
    d.rectangle([x + 16, y + h - 26, x + w - 16, y + h - 20], fill=RED)
    # candles
    for cxx in (x + 44, x + w // 2, x + w - 44):
        d.rectangle([cxx - 2, y + h - 42, cxx + 2, y + h - 26], fill=WHITE)
        d.ellipse([cxx - 3, y + h - 50, cxx + 3, y + h - 42],
                  fill=(255, 200, 60))
    # wall panels
    for px in (x + 8, x + w - 20):
        d.rectangle([px, y + 8, px + 12, y + h - 30], fill=(96, 70, 52))

# =====================================================================
# HEADLINE CARDS
# =====================================================================
headlines = [
    {
        "tag": "EAST ASIA · DIPLOMACY",
        "title": "KIM HEADS HOME",
        "scene": scene_train,
        "body": ("KCNA reports Thu 3 Dec: Kim visited Tianjin on Wed and "
                 "left by train late Wed. First state visit by a North "
                 "Korean leader in 44 years."),
        "why": "Why it matters: Pyongyang's closest ally publicly re-embraces Kim.",
    },
    {
        "tag": "EUROPE · ROYALTY",
        "title": "KING WELCOMES GERMAN PRESIDENT",
        "scene": scene_castle,
        "body": ("Charles and Camilla welcome Steinmeier at Windsor. First "
                 "German state visit in 27 years. Talks with PM Starmer; "
                 "banquet tonight."),
        "why": "Why it matters: Europe's two biggest powers show unity.",
    },
    {
        "tag": "SOUTH ASIA · PARLIAMENT",
        "title": "INDIA VOTES TODAY",
        "scene": scene_parliament,
        "body": ("Rajya Sabha votes Thu on the delimitation bill. NDA counts "
                 "178 votes; 163 needed. Lok Sabha passed it Tue, 363–166. "
                 "Max 850 seats; 33% for women."),
        "why": "Why it matters: India's electoral map is redrawn for a generation.",
    },
]

card_y, card_h = 232, 304
card_w = 328
for i, hd in enumerate(headlines):
    x0 = 14 + i * (card_w + 4)
    d.rectangle([x0, card_y, x0 + card_w, card_y + card_h],
                outline=GREY, width=1)
    hd["scene"](x0 + 1, card_y + 1, card_w - 2, 126)
    ty = card_y + 134
    tag(d, x0 + 10, ty, hd["tag"])
    text_block(d, x0 + 10, ty + 24, hd["title"], SANS_B(27), INK,
               card_w - 20, 2, 30)
    text_block(d, x0 + 10, ty + 88, hd["body"], SANS(13), INK,
               card_w - 20, 3, 16)
    text_block(d, x0 + 10, ty + 138, hd["why"], SANS_I(12), RED,
               card_w - 20, 2, 14)

# =====================================================================
# MID-CARDS
# =====================================================================
mids = [
    ("RUSSIA · DIPLOMACY", "N. KOREA TEAM TO RUSSIA", scene_plane,
     "First Vice Premier Kim Tok Hun flies to Russia on Wed, KCNA says. "
     "Reported Thu 3 Dec."),
    ("EUROPE · DEFENCE", "STARMER TALKS AT NO 10", scene_door,
     "Steinmeier meets PM Starmer at No 10. Visit backs the Kensington "
     "Treaty on defence and trade."),
    ("SOUTH ASIA · VOTE", "WHAT THE VOTE CHANGES", scene_bars,
     "Every state gains 50% more seats. Assemblies grow too. Seat shares "
     "freeze until 2051."),
    ("SOUTH ASIA · LAW", "STATES MUST RATIFY", scene_flow,
     "Half of state legislatures must approve it. Then presidential assent, "
     "then a new commission."),
    ("EUROPE · ROYALTY", "A GIFT, A TREE, A BANQUET", scene_banquet,
     "Steinmeier brings the King an umbrella. A 6-metre tree with 3,000 "
     "lights fills St George's Hall."),
]

mid_y, mid_h = 544, 224
mid_w = 192
for i, (tg, title, scene, body) in enumerate(mids):
    x0 = 14 + i * (mid_w + 4)
    d.rectangle([x0, mid_y, x0 + mid_w, mid_y + mid_h], outline=GREY, width=1)
    scene(x0 + 1, mid_y + 1, mid_w - 2, 62)
    ty = mid_y + 70
    d.text((x0 + 8, ty), tg, font=SANS_B(9), fill=RED)
    text_block(d, x0 + 8, ty + 14, title, SANS_B(19), INK, mid_w - 16, 2, 21)
    text_block(d, x0 + 8, ty + 58, body, SANS(11), INK, mid_w - 16, 4, 13)

rule(d, 14, 776, 1010, INK, 2)

# =====================================================================
# BOTTOM — ALSO ON / MAP / DATE CHECK
# =====================================================================
bot_y = 784
d.text((14, bot_y), "ALSO ON — THU 3 DEC", font=SANS_B(15), fill=INK)
also = [
    ("VIGIL TONIGHT — ", "Barnegat, NJ, 6pm EST, for Officer Evan Sands, "
     "killed in the Ocean County shootings."),
    ("BORDER CROSSING — ", "Kim's train should cross into North Korea at "
     "Dandong on Thu morning."),
    ("BANQUET TONIGHT — ", "State banquet for Steinmeier in St George's "
     "Hall, Windsor."),
    ("E-VOTE THU — ", "Rajya Sabha holds its electronic vote after a "
     "16-hour debate."),
    ("UN DAY — ", "Thu 3 Dec is the International Day of Persons with "
     "Disabilities."),
]
ay = bot_y + 24
for lead, rest in also:
    # Line 1: bold lead + rest wrapped to the width that remains after it;
    # line 2: the rest of the rest at full width.  Measuring the bold lead
    # separately is essential: bold is wider than regular at the same size,
    # so overlaying it on a regular-wrapped line overprints the text.
    lead_w = d.textlength(lead, font=SANS_B(11))
    first = wrap(d, rest, SANS(11), 322 - lead_w)
    d.text((14, ay), lead, font=SANS_B(11), fill=RED)
    d.text((14 + lead_w, ay), first[0], font=SANS(11), fill=INK)
    remaining = rest[len(first[0]):].strip()
    second = wrap(d, remaining, SANS(11), 322)
    if second:
        d.text((14, ay + 13), second[0], font=SANS(11), fill=INK)
    ay += 36

# ---- world map -------------------------------------------------------
map_x, map_y, map_w, map_h = 344, 806, 336, 156
d.text((344, bot_y), "WHERE IT HAPPENED", font=SANS_B(15), fill=INK)
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=SKY,
            outline=GREY)


def lonlat(lon, lat):
    px = map_x + (lon + 180) / 360.0 * map_w
    py = map_y + (80 - lat) / 135.0 * map_h
    return px, py


CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 26), (-85, 20), (-90, 15), (-95, 17), (-105, 20), (-115, 28),
     (-125, 40), (-125, 50), (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-60, -30),
     (-65, -40), (-70, -52), (-65, -55), (-55, -35), (-48, -28),
     (-40, -20), (-35, -8), (-45, 0), (-55, 5), (-65, 8), (-75, 10)],
    # Africa
    [(-10, 35), (-5, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (48, 10), (51, 12), (45, 0), (40, -10), (35, -20),
     (30, -30), (20, -35), (15, -30), (12, -18), (10, -5), (5, 5),
     (-5, 5), (-15, 10), (-17, 15), (-15, 25), (-10, 30)],
    # Europe
    [(-10, 37), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (15, 58), (20, 60), (25, 65), (30, 70), (35, 68), (40, 60), (30, 55),
     (25, 50), (20, 45), (15, 40), (10, 38), (5, 38), (0, 36), (-5, 36),
     (-9, 38)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 52), (-2, 51)],
    # Asia
    [(30, 70), (40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 68), (170, 66), (175, 62), (170, 60), (160, 60), (155, 55),
     (150, 60), (140, 55), (135, 45), (130, 40), (127, 38), (122, 32),
     (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22),
     (85, 20), (80, 10), (75, 8), (70, 20), (65, 25), (60, 25), (55, 28),
     (50, 30), (45, 30), (40, 35), (35, 36), (30, 40)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -30), (150, -25),
     (145, -15), (142, -11), (137, -12), (132, -12), (127, -14),
     (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    pts = [lonlat(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=LAND, outline=LAND_LINE)


def pin(num, lon, lat):
    px, py = lonlat(lon, lat)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
              outline=WHITE, width=2)
    d.text((px, py - 6), str(num), font=SANS_B(11), fill=WHITE, anchor="ma")


# Beijing / Tianjin / Dandong sit within a few pixels of each other:
# one shared dot, three small numbered badges around it.
cx, cy = lonlat(118.5, 39.6)
d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED, outline=WHITE, width=2)
for num, ox, oy in ((1, -14, -12), (2, 10, -12), (3, -2, 12)):
    d.ellipse([cx + ox - 8, cy + oy - 8, cx + ox + 8, cy + oy + 8],
              fill=RED, outline=WHITE, width=1)
    d.text((cx + ox, cy + oy - 6), str(num), font=SANS_B(10), fill=WHITE,
           anchor="ma")
pin(4, -0.6, 51.5)     # Windsor
pin(5, 77.2, 28.6)     # New Delhi
pin(6, 37.6, 55.8)     # Moscow
pin(7, -74.2, 39.8)    # Barnegat, NJ
d.text((512, map_y + map_h + 4),
       "1 Beijing · 2 Tianjin · 3 Dandong · 4 Windsor",
       font=SANS(10), fill=GREY, anchor="ma")
d.text((512, map_y + map_h + 16),
       "5 New Delhi · 6 Moscow · 7 Barnegat, NJ",
       font=SANS(10), fill=GREY, anchor="ma")

# ---- DATE CHECK ------------------------------------------------------
dx = 688
d.text((dx, bot_y), "DATE CHECK", font=SANS_B(15), fill=INK)
checks = [
    ("EARLIER — TUE 1 DEC", [
        "Buffett dies, 96 · Caine dies, 93",
        "Lok Sabha passes delimitation 363–166",
        "Schumer re-elected Senate leader 38–12",
        "Kim arrives in Beijing",
    ]),
    ("EARLIER — WED 2 DEC", [
        "Epstein files bill passes Senate; on Trump's desk",
        "Haiti's main hospital reopens",
        "NATO split on Poland shootdown request",
        "Brent tops $96 after tanker strikes",
    ]),
    ("STILL TO COME", [
        "Rajya Sabha vote result (later today)",
        "State banquet tonight, Windsor",
        "Kim's border crossing, Thu morning",
    ]),
]
cy = bot_y + 24
for heading, items in checks:
    d.text((dx, cy), heading, font=SANS_B(11), fill=RED)
    cy += 15
    for item in items:
        d.text((dx + 10, cy), "– " + item, font=SANS(10), fill=INK)
        cy += 13
    cy += 6

# =====================================================================
# FOOTER
# =====================================================================
rule(d, 14, 998, 1010, INK, 2)
footer = ("Sources: Reuters · AP · KCNA · Yonhap · BBC · AFP · AZERTAC · "
          "The Hindu · Free Malaysia Today · Windsor Council — Scenes are "
          "drawings, not photos · Times UTC · Early edition, news cutoff "
          "01:30 UTC, Thu 3 Dec 2026")
d.text((512, 1004), footer, font=SANS(9), fill=GREY, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
