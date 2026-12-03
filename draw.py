#!/usr/bin/env python3
"""Draw the front page for news-image-20261203 (v3, midday edition).

Pure PIL drawing. Run: python3 draw.py  -> writes entry.png (1024x1024).
All copy was written for this edition; every story is dated 3 Dec 2026
unless the DATE CHECK box says otherwise. News cutoff 13:30 UTC.
v3 fixes: Steinmeier 2025 cluster removed; new lead is the Hormuz
tanker mine (IRGC claim, 08:46 UTC); Trump power-plant pause was
23 Mar 2026, not today (see DATE CHECK).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
RED = (168, 28, 34)
DARKBLUE = (28, 47, 74)
GOLD = (200, 162, 74)
GREY = (90, 86, 76)
LIGHT = (238, 231, 214)
CARD = (255, 253, 247)
RULE = (180, 172, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(SERIF_B, 40)
F_DATE = font(SANS_B, 12)
F_SUB = font(SANS_B, 13)
F_COUNT = font(SANS_B, 14)
F_NUM = font(SANS_B, 40)
F_NUMLAB = font(SANS_B, 10)
F_TL = font(SANS_B, 10)
F_TLT = font(SANS_B, 11)
F_REG = font(SANS_B, 11)
F_HTAG = font(SANS_B, 10)
F_HT = font(SANS_B, 16)
F_HB = font(SANS, 11)
F_WHY = font(SANS_B, 10)
F_MTAG = font(SANS_B, 9)
F_MT = font(SANS_B, 14)
F_MB = font(SANS, 10)
F_ALSO_H = font(SANS_B, 13)
F_ALSO = font(SANS, 12)
F_MAP = font(SANS, 9)
F_DC_H = font(SANS_B, 10)
F_DC = font(SANS, 9)
F_FOOT = font(SANS, 9)
F_PIN = font(SANS_B, 9)


def wrap(text, fnt, maxw, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- scenes
def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    d.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=(240, 230, 180))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(40, 44, 40))
    d.rectangle([x + 8, y + h - 52, x + w - 8, y + h - 22], fill=(168, 28, 34))
    for i in range(5):
        wx = x + 14 + i * 20
        d.rectangle([wx, y + h - 46, wx + 13, y + h - 30], fill=(250, 210, 90))
    d.rectangle([x + w - 22, y + h - 52, x + w - 8, y + h - 22], fill=(90, 30, 30))
    d.rectangle([x + 4, y + h - 20, x + w - 4, y + h - 16], fill=(120, 120, 120))


def scene_castle(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(135, 175, 215))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 140, 80))
    d.rectangle([x + 10, y + 26, x + w - 10, y + h - 26], fill=(214, 200, 170))
    d.rectangle([x + 16, y + 14, x + 34, y + h - 26], fill=(200, 186, 156))
    d.rectangle([x + w - 34, y + 14, x + w - 16, y + h - 26], fill=(200, 186, 156))
    d.polygon([(x + 14, y + 14), (x + 25, y + 2), (x + 36, y + 14)], fill=(120, 40, 40))
    d.polygon([(x + w - 36, y + 14), (x + w - 25, y + 2), (x + w - 14, y + 14)],
              fill=(120, 40, 40))
    d.rectangle([x + 44, y + 40, x + w - 44, y + h - 26], fill=(226, 212, 182))
    d.polygon([(x + 40, y + 40), (x + w // 2, y + 22), (x + w - 40, y + 40)],
              fill=(120, 40, 40))
    d.rectangle([x + w // 2 - 6, y + h - 48, x + w // 2 + 6, y + h - 26],
                fill=(90, 60, 30))
    for wx in (x + 48, x + w // 2 - 14, x + w - 60):
        d.rectangle([wx, y + 50, wx + 10, y + 64], fill=(60, 70, 90))
    d.rectangle([x + w // 2 - 1, y + 2, x + w // 2 + 1, y + 22], fill=(60, 60, 60))
    d.polygon([(x + w // 2 + 1, y + 2), (x + w // 2 + 16, y + 6),
               (x + w // 2 + 1, y + 11)], fill=(168, 28, 34))


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 225, 240))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(120, 150, 110))
    d.rectangle([x + 8, y + h - 20, x + w - 8, y + h - 14], fill=(232, 222, 200))
    for i in range(6):
        cx = x + 16 + i * 17
        d.rectangle([cx, y + 44, cx + 8, y + h - 20], fill=(250, 250, 245))
    d.rectangle([x + 8, y + 38, x + w - 8, y + 44], fill=(240, 232, 210))
    cx = x + w // 2
    d.pieslice([cx - 22, y + 2, cx + 22, y + 38], 180, 360, fill=(168, 28, 34))
    d.rectangle([cx - 22, y + 20, cx + 22, y + 38], fill=(168, 28, 34))
    d.rectangle([cx - 2, y + 0, cx + 2, y + 4], fill=(200, 162, 74))
    d.rectangle([x + 6, y + h - 12, x + 26, y + h - 4], fill=(255, 140, 0))
    d.rectangle([x + 26, y + h - 12, x + 46, y + h - 4], fill=(255, 255, 255))
    d.rectangle([x + 46, y + h - 12, x + 66, y + h - 4], fill=(20, 120, 60))


def scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 205, 235))
    d.ellipse([x + w - 22, y + 6, x + w - 8, y + 20], fill=(250, 240, 170))
    d.ellipse([x + 6, y + h - 30, x + w - 6, y + h - 8], fill=(255, 255, 255),
              outline=(200, 200, 200))
    cx, cy = x + w // 2, y + h // 2 - 4
    d.polygon([(cx - 34, cy), (cx - 8, cy - 8), (cx + 26, cy - 6), (cx + 40, cy),
               (cx + 26, cy + 6), (cx - 8, cy + 8)], fill=(230, 235, 240),
              outline=(90, 90, 90))
    d.polygon([(cx - 6, cy - 6), (cx + 4, cy - 22), (cx + 10, cy - 6)],
              fill=(200, 40, 40))
    d.polygon([(cx - 6, cy + 6), (cx + 4, cy + 22), (cx + 10, cy + 6)],
              fill=(200, 40, 40))
    for i in range(4):
        d.line([x + 8 + i * 8, y + h - 16, x + 12 + i * 8, y + h - 10],
               fill=(120, 120, 120), width=1)


def scene_door10(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    d.rectangle([x + 14, y + 8, x + w - 14, y + h - 6], fill=(20, 20, 20))
    d.rectangle([x + 18, y + 12, x + w - 18, y + h - 10], fill=(35, 35, 35))
    d.ellipse([x + w // 2 - 12, y + 16, x + w // 2 + 12, y + 40],
              outline=(200, 162, 74), width=3)
    text(d, (x + w // 2, y + 28), "10", font(SANS_B, 18), fill=GOLD,
         anchor="mm")
    d.rectangle([x + w // 2 - 1, y + 44, x + w // 2 + 1, y + h - 12],
                fill=(120, 120, 120))
    d.ellipse([x + w - 26, y + h - 22, x + w - 16, y + h - 12], fill=GOLD)
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(150, 150, 150))


def scene_banquet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 20, 28))
    d.polygon([(x + w // 2 - 16, y + 4), (x + w // 2 + 16, y + 4),
               (x + w // 2 + 24, y + h - 30), (x + w // 2 - 24, y + h - 30)],
              fill=(30, 90, 50))
    for i in range(3):
        gy = y + 14 + i * 14
        d.ellipse([x + w // 2 - 18 + i * 4, gy, x + w // 2 - 12 + i * 4, gy + 6],
                  fill=(250, 220, 100))
        d.ellipse([x + w // 2 + 12 - i * 4, gy, x + w // 2 + 18 - i * 4, gy + 6],
                  fill=(250, 220, 100))
    d.rectangle([x + 6, y + h - 30, x + w - 6, y + h - 18], fill=(245, 240, 225))
    d.rectangle([x + 6, y + h - 18, x + w - 6, y + h - 12], fill=(120, 60, 30))
    for i in range(4):
        cx = x + 16 + i * 20
        d.rectangle([cx, y + h - 44, cx + 2, y + h - 30], fill=(200, 200, 200))
        d.ellipse([cx - 2, y + h - 50, cx + 4, y + h - 44], fill=(255, 200, 60))
    d.ellipse([x + w // 2 - 4, y + h - 52, x + w // 2 + 4, y + h - 44],
              fill=(255, 200, 60))


def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(45, 45, 55))
    d.rectangle([x + 8, y + h - 34, x + w - 8, y + h - 10], fill=(120, 118, 110))
    d.rectangle([x + 12, y + h - 52, x + w - 12, y + h - 34], fill=(150, 148, 140))
    for i in range(3):
        wx = x + 18 + i * 22
        d.rectangle([wx, y + h - 46, wx + 12, y + h - 38], fill=(250, 220, 120))
    d.polygon([(x + w // 2 - 16, y + h - 34), (x + w // 2, y + h - 62),
               (x + w // 2 + 16, y + h - 34)], fill=(230, 90, 20))
    d.polygon([(x + w // 2 - 9, y + h - 34), (x + w // 2, y + h - 52),
               (x + w // 2 + 9, y + h - 34)], fill=(250, 200, 60))
    d.ellipse([x + 6, y + 4, x + 22, y + 16], fill=(200, 200, 200))
    d.ellipse([x + w - 24, y + 8, x + w - 8, y + 18], fill=(180, 180, 180))


def scene_street(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 190, 170))
    d.rectangle([x + 6, y + 10, x + w // 2 - 4, y + h - 22], fill=(150, 130, 110))
    d.rectangle([x + w // 2 + 4, y + 16, x + w - 6, y + h - 22],
                fill=(165, 145, 125))
    for bx, by in ((x + 12, y + 18), (x + 12, y + 34), (x + w // 2 + 10, y + 24)):
        d.rectangle([bx, by, bx + 12, by + 9], fill=(250, 220, 130))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(80, 80, 80))
    d.rectangle([x + w // 2 - 2, y + h - 22, x + w // 2 + 2, y + h],
                fill=(240, 220, 60))
    d.polygon([(x + w // 2 - 14, y + h - 44), (x + w // 2, y + h - 62),
               (x + w // 2 + 14, y + h - 44)], fill=(230, 90, 20))
    d.polygon([(x + w // 2 - 8, y + h - 44), (x + w // 2, y + h - 56),
               (x + w // 2 + 8, y + h - 44)], fill=(250, 190, 40))
    d.ellipse([x + w - 16, y + 4, x + w - 6, y + 14], fill=(120, 120, 120))


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 210, 225))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 140, 120))
    d.polygon([(x + 8, y + 22), (x + w // 2, y + 6), (x + w - 8, y + 22)],
              fill=(200, 60, 50))
    d.rectangle([x + 10, y + 22, x + w - 10, y + 28], fill=(230, 225, 210))
    for i in range(4):
        cx = x + 16 + i * 18
        d.rectangle([cx, y + 28, cx + 8, y + h - 12], fill=(245, 242, 235))
    d.rectangle([x + 8, y + h - 18, x + w - 8, y + h - 12], fill=(230, 225, 210))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 50))
    d.rectangle([x + w // 2 - 16, y + h // 2 - 16, x + w // 2 + 16,
                 y + h // 2 + 16], fill=(20, 20, 20), outline=GOLD, width=2)
    d.rectangle([x + w // 2 - 8, y + h // 2 - 8, x + w // 2 + 8,
                 y + h // 2 + 8], fill=(60, 140, 110))
    for i in range(4):
        px = x + w // 2 - 12 + i * 8
        d.line([px, y + h // 2 - 24, px, y + h // 2 - 16], fill=GOLD, width=2)
        d.line([px, y + h // 2 + 16, px, y + h // 2 + 24], fill=GOLD, width=2)
        py = y + h // 2 - 12 + i * 8
        d.line([x + w // 2 - 24, py, x + w // 2 - 16, py], fill=GOLD, width=2)
        d.line([x + w // 2 + 16, py, x + w // 2 + 24, py], fill=GOLD, width=2)


def scene_globe(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(25, 60, 110))
    cx, cy, r = x + w // 2, y + h // 2 + 2, 24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 160, 220))
    d.ellipse([cx - 14, cy - 18, cx + 2, cy - 2], fill=(60, 160, 90))
    d.ellipse([cx - 2, cy + 4, cx + 16, cy + 18], fill=(60, 160, 90))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(240, 240, 240), width=2)
    d.ellipse([x + w - 18, y + 6, x + w - 6, y + 18], fill=(250, 210, 80))
    d.polygon([(cx - r - 6, cy + r - 2), (cx + r + 6, cy + r - 2),
               (cx + r + 2, cy + r + 6), (cx - r - 2, cy + r + 6)],
              fill=(120, 90, 50))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 240))
    d.ellipse([x + w - 20, y + 6, x + w - 6, y + 20], fill=(250, 220, 90))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 110, 170))
    d.rectangle([x + 8, y + h - 46, x + w - 8, y + h - 26], fill=(150, 40, 35))
    d.rectangle([x + w - 26, y + h - 62, x + w - 12, y + h - 46],
                fill=(240, 240, 235))
    d.rectangle([x + 14, y + h - 44, x + 34, y + h - 36], fill=(240, 240, 235))
    d.polygon([(x + w // 2 - 8, y + h - 46), (x + w // 2, y + h - 62),
               (x + w // 2 + 8, y + h - 46)], fill=(230, 90, 20))
    d.rectangle([x + 10, y + h - 24, x + w - 10, y + h - 20], fill=(255, 255, 255))


def scene_containers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 230))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 100, 110))
    cols = [(200, 60, 50), (40, 110, 170), (220, 150, 40)]
    for r in range(2):
        for c in range(3):
            bx = x + 8 + c * 24
            by = y + h - 40 - r * 16
            d.rectangle([bx, by, bx + 20, by + 13], fill=cols[(r + c) % 3],
                        outline=(255, 255, 255))
    d.rectangle([x + w - 20, y + 6, x + w - 8, y + 30], fill=(60, 60, 60))
    d.line([x + w - 14, y + 6, x + w - 14, y + h - 40], fill=(60, 60, 60),
           width=2)


def scene_ev(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 240))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(110, 110, 110))
    d.polygon([(x + 10, y + h - 34), (x + 22, y + h - 48), (x + 52, y + h - 48),
               (x + 66, y + h - 34)], fill=(40, 120, 200))
    d.rectangle([x + 8, y + h - 36, x + w - 8, y + h - 22], fill=(40, 120, 200))
    d.ellipse([x + 18, y + h - 24, x + 30, y + h - 12], fill=(30, 30, 30))
    d.ellipse([x + 54, y + h - 24, x + 66, y + h - 12], fill=(30, 30, 30))
    d.ellipse([x + 21, y + h - 21, x + 27, y + h - 15], fill=(200, 200, 200))
    d.ellipse([x + 57, y + h - 21, x + 63, y + h - 15], fill=(200, 200, 200))
    d.line([x + w - 12, y + h - 40, x + w - 6, y + h - 40], fill=(30, 30, 30),
           width=3)
    d.polygon([(x + w - 8, y + h - 52), (x + w - 2, y + h - 46),
               (x + w - 10, y + h - 42)], fill=(250, 200, 40))


def scene_supreme(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(130, 140, 130))
    d.polygon([(x + 10, y + 16), (x + w // 2, y + 4), (x + w - 10, y + 16)],
              fill=(240, 240, 235), outline=(120, 120, 120))
    d.rectangle([x + 12, y + 16, x + w - 12, y + 22], fill=(230, 228, 220))
    for i in range(5):
        cx = x + 14 + i * 14
        d.rectangle([cx, y + 22, cx + 7, y + h - 10], fill=(250, 248, 242))
    d.rectangle([x + 10, y + h - 16, x + w - 10, y + h - 10],
                fill=(230, 228, 220))
    d.rectangle([x + w // 2 - 10, y + 30, x + w // 2 + 10, y + h - 16],
                fill=(60, 60, 70))


def scene_strait(d, x, y, w, h):
    # Night strait: dark sea, burning tanker silhouette, spiky mine.
    d.rectangle([x, y, x + w, y + h], fill=(12, 20, 44))
    d.ellipse([x + w - 30, y + 4, x + w - 12, y + 22], fill=(240, 230, 180))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(16, 40, 70))
    d.rectangle([x + 10, y + h - 48, x + w - 60, y + h - 26],
                fill=(178, 62, 48))
    d.rectangle([x + 10, y + h - 30, x + w - 60, y + h - 26],
                fill=(240, 240, 235))
    d.rectangle([x + w - 78, y + h - 62, x + w - 64, y + h - 48],
                fill=(205, 205, 200))
    d.polygon([(x + w // 2 - 14, y + h - 48), (x + w // 2, y + h - 68),
               (x + w // 2 + 14, y + h - 48)], fill=(230, 90, 20))
    d.polygon([(x + w // 2 - 7, y + h - 48), (x + w // 2, y + h - 60),
               (x + w // 2 + 7, y + h - 48)], fill=(250, 200, 60))
    d.ellipse([x + w // 2 - 4, y + 6, x + w // 2 + 12, y + 18],
              fill=(90, 90, 90))
    mx, my, r = x + w - 30, y + h - 16, 9
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=(120, 120, 120),
              outline=(220, 220, 220))
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-0.7, -0.7),
                   (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)):
        d.line([mx, my, mx + dx * (r + 5), my + dy * (r + 5)],
               fill=(120, 120, 120), width=2)
    d.rectangle([x + 8, y + h - 24, x + w - 8, y + h - 20],
                fill=(240, 120, 40))
    d.line([x + 14, y + h - 10, x + 52, y + h - 10], fill=(120, 160, 200),
           width=2)
    d.line([x + w - 52, y + h - 8, x + w - 12, y + h - 8],
           fill=(120, 160, 200), width=2)


def scene_gavel(d, x, y, w, h):
    # Judge's gavel above its sound block on a dark bench.
    d.rectangle([x, y, x + w, y + h], fill=(74, 52, 36))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(52, 36, 24))
    d.rectangle([x + w // 2 - 16, y + h - 24, x + w // 2 + 16, y + h - 12],
                fill=(168, 124, 68))
    d.ellipse([x + w // 2 - 16, y + h - 28, x + w // 2 + 16, y + h - 20],
              fill=(190, 144, 84))
    d.rectangle([x + 12, y + 12, x + 40, y + 26], fill=(186, 138, 72))
    d.ellipse([x + 8, y + 12, x + 16, y + 26], fill=(205, 158, 88))
    d.ellipse([x + 36, y + 12, x + 44, y + 26], fill=(205, 158, 88))
    d.polygon([(x + 38, y + 20), (x + w - 16, y + h - 28),
               (x + w - 22, y + h - 22), (x + 34, y + 26)], fill=(150, 105, 55))


def scene_plant(d, x, y, w, h):
    # Petrochemical plant: chimneys, smoke, flame at the base.
    d.rectangle([x, y, x + w, y + h], fill=(180, 190, 200))
    d.ellipse([x + 6, y + 4, x + 22, y + 16], fill=(240, 240, 240))
    d.ellipse([x + w - 24, y + 6, x + w - 10, y + 16], fill=(230, 230, 230))
    d.ellipse([x + 12, y + 2, x + 26, y + 12], fill=(200, 200, 200))
    d.rectangle([x + 10, y + 18, x + 20, y + h - 12], fill=(110, 110, 115))
    d.rectangle([x + 26, y + 26, x + 36, y + h - 12], fill=(130, 130, 135))
    d.rectangle([x + 42, y + 14, x + 54, y + h - 12], fill=(100, 100, 105))
    d.rectangle([x + 8, y + 14, x + 22, y + 18], fill=(90, 90, 95))
    d.rectangle([x + 40, y + 10, x + 56, y + 14], fill=(90, 90, 95))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 95, 90))
    d.polygon([(x + w // 2 - 10, y + h - 12), (x + w // 2, y + h - 34),
               (x + w // 2 + 10, y + h - 12)], fill=(230, 90, 20))
    d.polygon([(x + w // 2 - 5, y + h - 12), (x + w // 2, y + h - 26),
               (x + w // 2 + 5, y + h - 12)], fill=(250, 200, 60))


def scene_usflag(d, x, y, w, h):
    # United States flag: thirteen stripes, blue canton, stars.
    d.rectangle([x, y, x + w, y + h], fill=(240, 240, 235))
    for i in range(13):
        y0 = y + i * h // 13
        y1 = y + (i + 1) * h // 13
        if i % 2 == 0:
            d.rectangle([x, y0, x + w, y1], fill=(178, 34, 52))
    cw, ch = int(w * 0.42), int(h * 0.55)
    d.rectangle([x, y, x + cw, y + ch], fill=(28, 47, 94))
    for r in range(4):
        for c in range(4):
            sx = x + 4 + c * 6
            sy = y + 4 + r * 8
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))


SCENES = {
    "train": scene_train, "castle": scene_castle, "parliament": scene_parliament,
    "plane": scene_plane, "door10": scene_door10, "banquet": scene_banquet,
    "fire": scene_fire, "street": scene_street, "court": scene_court,
    "chip": scene_chip, "globe": scene_globe, "tanker": scene_tanker,
    "containers": scene_containers, "ev": scene_ev, "supreme": scene_supreme,
    "strait": scene_strait, "gavel": scene_gavel, "plant": scene_plant,
    "usflag": scene_usflag,
}

# ---------------------------------------------------------------- data
NUMBERS = [
    ("177", "RAJYA SABHA AYES"),
    ("49M", "MORE AT FOOD RISK"),
    ("850", "MAX LOK SABHA SEATS"),
    ("$95.53", "BRENT, 3RD DAY UP"),
    ("55,104", "UK ELECTRIC CARS"),
    ("33%", "SEATS FOR WOMEN"),
]

TIMELINE = [
    ("THU AM", "KCNA: Tianjin", False),
    ("00:03", "UK EV record", False),
    ("02:00", "Kim's term kept", False),
    ("02:05", "Brent $95.53", False),
    ("06:36", "Muhyiddin freed", False),
    ("08:46", "Tanker mined", False),
    ("09:15", "Kyiv: 4 dead", False),
    ("09:16", "Rajya Sabha", False),
    ("11:39", "Iran warns hubs", False),
    ("13:30", "CUTOFF", True),
    ("23:00*", "Vigil", False),
]

# Region buckets, by story number (sum = 33 stories):
# EAST ASIA 1, 5, 9 | EUROPE 14, 30, 31 | SOUTH ASIA 3, 13 |
# RUSSIA 4, 25, 32 | UKRAINE 7, 16, 22 | MIDDLE EAST 2, 8, 21, 26, 27, 28 |
# AMERICAS 6, 10, 15, 17, 19, 29 | WORLD 11, 12, 18, 20, 23 | SPORT 24, 33
REGIONS = [("EAST ASIA", 3), ("EUROPE", 3), ("SOUTH ASIA", 2), ("RUSSIA", 3),
           ("UKRAINE", 3), ("MIDDLE EAST", 6), ("AMERICAS", 6), ("WORLD", 5),
           ("SPORT", 2)]

HEADLINES = [
    dict(n=1, tag="REPORTED · KCNA / YONHAP", scene="train",
         title="KIM HEADS HOME AFTER TIANJIN TOUR",
         body=("Kim toured Tianjin's plan hall and old street, then was "
               "believed to have boarded his train late Wed. Xinhua: he "
               "stayed into Thu."),
         why="Ends his first state visit to China."),
    dict(n=2, tag="CLAIM · IRGC / REPORTED · REUTERS", scene="strait",
         title="TANKER HITS MINE IN HORMUZ",
         body=("A tanker explodes and burns after hitting a mine in "
               "Hormuz, the IRGC says. Tehran warns it will hit regional "
               "energy hubs if attacked."),
         why="War at the world's oil chokepoint."),
    dict(n=3, tag="OFFICIAL · RAJYA SABHA", scene="parliament",
         title="INDIA PASSES DELIMITATION BILL 177-65",
         body=("Upper house clears the 132nd Amendment after 16 hours of "
               "debate. Lok Sabha grows to at most 850 seats; 33% reserved "
               "for women from 2029."),
         why="Redraws India's electoral map."),
]

MIDS = [
    dict(n=4, tag="REPORTED · KCNA", scene="plane",
         title="N. KOREA TEAM FLIES TO RUSSIA",
         body="Kim Tok Hun left Pyongyang Wed for Russia, KCNA said Thu."),
    dict(n=5, tag="OFFICIAL · SUPREME COURT", scene="gavel",
         title="KIM KEON HEE'S 5-YEAR TERM KEPT",
         body="Top court keeps Kim Keon Hee's 5-year term. She now faces "
              "9 years in all."),
    dict(n=6, tag="REPORTED · REUTERS", scene="plant",
         title="FIRE AT ARGENTINA PETROCHEM PLANT",
         body="Blaze at a PECOM petrochemical plant in Chubut; workers "
              "evacuated, crews on site."),
    dict(n=7, tag="CONFIRMED · KYIV MAYOR", scene="fire",
         title="KYIV MALL HIT AT DAWN, 4 KILLED",
         body="Jet drone hit a mall roof in Obolon; 26 hurt. A day after "
              "24 died in Ukraine."),
    dict(n=8, tag="REPORTED · NNA", scene="street",
         title="BEIRUT BURNS ON NIGHT TWO",
         body="Hezbollah supporters clash with troops; 780kg case goes "
              "to court."),
    dict(n=9, tag="CONFIRMED · REUTERS", scene="court",
         title="MUHYIDDIN WALKS FREE",
         body="Malaysia drops a sedition charge after a royal pardon. "
              "He led in 2020-21."),
    dict(n=10, tag="REPORTED · REUTERS", scene="chip",
         title="NVIDIA LAWYER CONTRADICTS HUANG",
         body="Alibaba and ByteDance fed back on US chip-sale rules, "
              "Congress told."),
    dict(n=11, tag="OFFICIAL · WMO", scene="globe",
         title="EL NINO TO LAST INTO 2027",
         body="Strongest El Nino on record nears its peak. 49M more face "
              "food risk."),
    dict(n=12, tag="REPORTED · REUTERS", scene="tanker",
         title="BRENT $95.53, THIRD DAY UP",
         body="Gulf tanker attacks lift oil a third day. ANZ: Brent could "
              "top $100."),
    dict(n=13, tag="OFFICIAL · COMMERCE MINISTRY", scene="containers",
         title="INDIA-US TRADE TALKS 'POSITIVE'",
         body="Greer's team held talks in Delhi, Nov 30-Dec 2. Deal would "
              "cut 50% to 18%."),
    dict(n=14, tag="OFFICIAL · NEW AUTOMOTIVE", scene="ev",
         title="UK ELECTRIC CARS HIT RECORD",
         body="BEVs took 34.3% of Nov sales: 55,104, up 42%. Tesla led."),
    dict(n=15, tag="REPORTED · REUTERS", scene="usflag",
         title="US TOP COURT COOLS ON RIFLE BANS",
         body="Justices signal scepticism over bans on powerful "
              "semi-automatic rifles."),
]

ALSO = [
    ("16", "Ukraine: 88 drones up overnight, 76 downed",
     "OFFICIAL · UKR AIR FORCE"),
    ("17", "US snubs IMF, World Bank heads at G20",
     "REPORTED · BLOOMBERG"),
    ("18", "Asian stocks up a 6th day; Fed odds 91.3%",
     "REPORTED · REUTERS"),
    ("19", "Barnegat vigil for Officer Sands, 18:00 EST",
     "REPORTED · ASBURY PARK PRESS"),
    ("20", "Gambia votes Sat; migrants hope for jobs",
     "REPORTED · REUTERS"),
    ("21", "Eisenkot back on track after Bennett snub",
     "REPORTED · REUTERS"),
    ("22", "Ukrainian father on life after 3 years captive",
     "REPORTED · REUTERS"),
    ("23", "Bitcoin $59,003; ether $1,646", "REPORTED · REUTERS"),
    ("24", "Persib seal perfect 6-of-6 Asian group run",
     "REPORTED · AFC"),
    ("25", "Serbia's NIS seeks US sanctions waiver",
     "REPORTED · REUTERS"),
    ("26", "Iran warns it will hit regional energy hubs",
     "REPORTED · AL JAZEERA"),
    ("27", "Houthi missile debris injures 4 in Riyadh",
     "REPORTED · REUTERS"),
    ("28", "Iran says it downed a US drone in the Gulf",
     "CLAIM · IRAN ARMY"),
    ("29", "ICE agents deploy to US airports from today",
     "REPORTED · NBC"),
    ("30", "Italy ends voting on constitution reform",
     "REPORTED · EURONEWS"),
    ("31", "Von der Leyen begins Australia visit",
     "OFFICIAL · EU COMMISSION"),
    ("32", "Russian oil tax up 45%; Urals tops $101",
     "REPORTED · REUTERS"),
    ("33", "Doncic triple-double lifts Lakers, 129-123",
     "REPORTED · FIELD LEVEL MEDIA"),
]

DATECHECK = {
    "EARLIER TUE 1 DEC": [
        "Buffett, 96, and Caine, 93, die; Kim in Beijing 14:00",
        "Lok Sabha 363-166; Schumer wins 38-12",
        "Mauritania wreck kills 224 (Dec 1 event)",
    ],
    "EARLIER WED 2 DEC": [
        "Epstein bill passes Senate, goes to Trump",
        "Haiti hospital reopens; NATO split on Poland",
        "Brent $96.06 at 10:30 GMT; Kyiv strikes kill 24",
        "Trump's Iran plant pause: 23 Mar",
    ],
}

STILL = [
    "Dandong crossing not yet confirmed",
    "Barnegat vigil 18:00 EST (23:00 UTC)",
    "Gambia votes Sat",
    "Denmark votes Fri",
    "Senate vote on Saudi nuclear pact this week",
]

PIN_OFF = {2: (-10, -9), 12: (10, 9), 3: (-8, 0), 13: (9, 7),
           10: (-8, 0), 15: (9, 0)}

MAP_PINS = [
    (1, 116, 40, "Beijing"), (2, 56, 26, "Hormuz"),
    (3, 77, 28.6, "New Delhi"), (4, 37.6, 55.7, "Moscow"),
    (5, 127, 37.5, "Seoul"), (6, -65, -43, "Chubut"),
    (7, 30.5, 50.4, "Kyiv"), (8, 35.5, 33.9, "Beirut"),
    (9, 101.7, 3.1, "Kuala Lumpur"), (10, -77, 38.9, "Washington"),
    (11, -140, 0, "Pacific"), (12, 51, 26, "Gulf"),
    (13, 77, 28.6, "New Delhi"), (14, -0.1, 51.5, "London"),
    (15, -77, 38.9, "Washington"),
]

CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
           (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
           (-105, 20), (-117, 32), (-125, 40), (-124, 48), (-140, 60),
           (-155, 58), (-168, 66)],
    "SA": [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-40, -20),
           (-48, -28), (-58, -35), (-65, -41), (-70, -54), (-73, -40),
           (-70, -20), (-80, -5), (-80, 10)],
    "AF": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
           (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
           (32, -29), (26, -34), (18, -35), (12, -18), (9, -1), (9, 4),
           (-8, 5), (-17, 15)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
           (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 66),
           (40, 68), (44, 66), (40, 60), (35, 55), (30, 50), (28, 46),
           (23, 40), (19, 42), (12, 44), (8, 44), (3, 42), (-2, 37),
           (-10, 36)],
    "AS": [(30, 62), (40, 68), (60, 69), (70, 72), (90, 75), (110, 76),
           (130, 72), (150, 70), (162, 66), (170, 66), (178, 65), (170, 60),
           (162, 55), (158, 50), (150, 45), (142, 42), (140, 38), (135, 33),
           (130, 30), (127, 35), (122, 38), (120, 32), (115, 23), (110, 20),
           (108, 12), (105, 9), (100, 8), (97, 15), (95, 16), (92, 21),
           (88, 22), (85, 19), (80, 15), (76, 10), (72, 20), (66, 25),
           (62, 25), (58, 26), (55, 26), (52, 28), (50, 30), (48, 30),
           (44, 29), (43, 27), (40, 30), (38, 32), (36, 36), (33, 36),
           (30, 36), (30, 42), (28, 46), (30, 50), (32, 55), (30, 62)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
           (132, -32), (136, -35), (140, -38), (145, -38), (150, -37),
           (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
           (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
           (126, -14), (122, -17), (118, -20), (113, -22)],
}


# ---------------------------------------------------------------- draw
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240),
                outline=RULE)
    text(d, (x + 6, y + 3), "WHERE IT HAPPENED", F_DC_H, fill=INK)

    def px(lon, lat):
        mx = x + 8 + (lon + 180) / 360.0 * (w - 16)
        my = y + 16 + (90 - lat) / 180.0 * (h - 34)
        return (mx, my)

    for pts in CONTINENTS.values():
        d.polygon([px(lo, la) for lo, la in pts], fill=(232, 222, 190),
                  outline=(120, 110, 90))
    placed = {}
    for n, lon, lat, name in MAP_PINS:
        mx, my = px(lon, lat)
        key = (round(mx), round(my))
        off = placed.get(key, 0)
        placed[key] = off + 1
        ox, oy = PIN_OFF.get(n, (0, 0))
        cx = mx + (off - 0.5) * 13 + ox if n not in PIN_OFF else mx + ox
        cy = my - 6 + (off % 2) * 8 + oy if n not in PIN_OFF else my + oy
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                  outline=(255, 255, 255))
        text(d, (cx, cy), str(n), F_PIN, fill=(255, 255, 255), anchor="mm")
    leg1 = "1 Beijing  2 Hormuz  3 New Delhi  4 Moscow  5 Seoul  6 Chubut"
    leg2 = ("7 Kyiv  8 Beirut  9 Kuala Lumpur  10 Washington  11 Pacific  "
            "12 Gulf  13 New Delhi  14 London  15 Washington")
    text(d, (x + 6, y + h - 26), leg1, F_MAP, fill=INK)
    text(d, (x + 6, y + h - 14), leg2, F_MAP, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 0

    # masthead
    d.rectangle([0, 0, W, 4], fill=RED)
    text(d, (16, 10), "THURSDAY 3 DECEMBER 2026", F_DATE, fill=INK)
    text(d, (W - 16, 10), "MIDDAY EDITION", F_DATE, fill=RED, anchor="ra")
    text(d, (W // 2, 26), "THE WORLD IN ONE DAY", F_TITLE, fill=INK,
         anchor="ma")
    text(d, (W // 2, 68),
         "33 STORIES  ·  9 REGIONS  ·  15 DRAWN SCENES  ·  NEWS CUTOFF 13:30 UTC",
         F_COUNT, fill=INK, anchor="ma")
    d.line([16, 88, W - 16, 88], fill=INK, width=2)
    y = 96

    # standfirst
    text(d, (W // 2, y), "KIM HEADS HOME AFTER TIANJIN TOUR  ·  TANKER HITS "
         "MINE IN HORMUZ  ·  INDIA PASSES DELIMITATION BILL 177-65",
         F_SUB, fill=RED, anchor="ma")
    y += 20

    # number bar
    d.rectangle([8, y, W - 8, y + 58], fill=DARKBLUE)
    cw = (W - 16) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 8 + cw * i + cw // 2
        text(d, (cx, y + 2), num, F_NUM, fill=(255, 255, 255), anchor="ma")
        lines = wrap(lab, F_NUMLAB, cw - 10, d)
        ly = y + 44
        for ln in lines[:1]:
            text(d, (cx, ly), ln, F_NUMLAB, fill=(210, 210, 210), anchor="ma")
    y += 64

    # timeline
    text(d, (16, y), "THE DAY IN UTC", F_TLT, fill=INK)
    text(d, (W - 16, y), "* = scheduled", F_TL, fill=GREY, anchor="ra")
    y += 14
    tx0, tx1 = 16, W - 16
    ty = y + 14
    d.line([tx0, ty, tx1, ty], fill=INK, width=2)
    n = len(TIMELINE)
    for i, (t, lab, cut) in enumerate(TIMELINE):
        fx = tx0 + (tx1 - tx0) * i / (n - 1)
        col = RED if cut else INK
        d.ellipse([fx - 4, ty - 4, fx + 4, ty + 4], fill=col)
        if i == 0:
            anch, lx = "la", fx
        elif i == n - 1:
            anch, lx = "ra", fx
        else:
            anch, lx = "ma", fx
        text(d, (lx, ty - 13), t, font(SANS_B, 10), fill=col, anchor=anch)
        text(d, (lx, ty + 8), lab, font(SANS, 9), fill=INK, anchor=anch)
    y += 52

    # region bar
    parts = []
    for name, c in REGIONS:
        parts.append("%s %d" % (name, c))
    text(d, (W // 2, y), "  ·  ".join(parts), F_REG, fill=DARKBLUE, anchor="ma")
    d.line([16, y + 16, W - 16, y + 16], fill=RULE, width=1)
    y += 22

    # headlines
    hw, hg, gap = 325, 176, 8
    hx = 8
    for hd in HEADLINES:
        x = hx
        d.rectangle([x, y, x + hw, y + hg], fill=CARD, outline=RULE)
        SCENES[hd["scene"]](d, x + 4, y + 4, hw - 8, 70)
        text(d, (x + 8, y + 78), "%d  %s" % (hd["n"], hd["tag"]), F_HTAG,
             fill=RED)
        lines = wrap(hd["title"], F_HT, hw - 16, d)
        ly = y + 92
        for ln in lines[:2]:
            text(d, (x + 8, ly), ln, F_HT, fill=INK)
            ly += 18
        bl = wrap(hd["body"], F_HB, hw - 16, d)
        for ln in bl[:3]:
            text(d, (x + 8, ly), ln, F_HB, fill=INK)
            ly += 12
        text(d, (x + 8, y + hg - 12), "WHY IT MATTERS: " + hd["why"], F_WHY,
             fill=DARKBLUE)
        hx += hw + gap
    y += hg + 6

    # mid cards: 3 cols x 4 rows
    mw, mh = 325, 72
    for ri in range(4):
        for ci in range(3):
            idx = ri * 3 + ci
            if idx >= len(MIDS):
                break
            m = MIDS[idx]
            x = 8 + ci * (mw + gap)
            yy = y + ri * (mh + 6)
            d.rectangle([x, yy, x + mw, yy + mh], fill=CARD, outline=RULE)
            SCENES[m["scene"]](d, x + 4, yy + 4, 66, mh - 8)
            tx = x + 76
            text(d, (tx, yy + 4), "%d  %s" % (m["n"], m["tag"]), F_MTAG,
                 fill=RED)
            tl = wrap(m["title"], F_MT, mw - 82, d)
            ly = yy + 16
            for ln in tl[:2]:
                text(d, (tx, ly), ln, F_MT, fill=INK)
                ly += 16
            bl = wrap(m["body"], F_MB, mw - 82, d)
            for ln in bl[:2]:
                text(d, (tx, ly), ln, F_MB, fill=INK)
                ly += 12
    y += 4 * mh + 3 * 6 + 6

    # map + date check
    map_w, dc_w = 500, 492
    box_h = 120
    draw_map(d, 8, y, map_w, box_h)
    dx = 8 + map_w + 8
    d.rectangle([dx, y, dx + dc_w, y + box_h], fill=CARD, outline=RULE)
    text(d, (dx + 6, y + 3), "DATE CHECK", F_DC_H, fill=RED)
    col_w = dc_w // 2 - 8
    lx, rx = dx + 6, dx + dc_w // 2 + 2
    ly = y + 18
    for head, items in DATECHECK.items():
        text(d, (lx, ly), head, font(SANS_B, 9), fill=INK)
        ly += 11
        for it in items:
            lines = wrap("- " + it, F_DC, col_w, d)
            for ln in lines[:1]:
                text(d, (lx, ly), ln, F_DC, fill=INK)
                ly += 10
        ly += 2
    ry = y + 18
    text(d, (rx, ry), "STILL TO COME", font(SANS_B, 9), fill=INK)
    ry += 11
    for it in STILL:
        lines = wrap("- " + it, F_DC, col_w, d)
        for ln in lines[:1]:
            text(d, (rx, ry), ln, F_DC, fill=INK)
            ry += 10
    y += box_h + 6

    # ALSO ON
    text(d, (16, y), "ALSO ON", F_ALSO_H, fill=RED)
    y += 16
    colw = (W - 32) // 3
    for i, (num, item, tag) in enumerate(ALSO):
        ci, ri = i % 3, i // 3
        ax = 16 + ci * colw
        ay = y + ri * 13
        s = "%s. %s" % (num, item)
        lines = wrap(s, F_ALSO, colw - 12, d)
        text(d, (ax, ay), lines[0] if lines else s, F_ALSO, fill=INK)
    y += 6 * 13 + 4

    # footer
    d.line([16, y, W - 16, y], fill=INK, width=1)
    y += 5
    text(d, (16, y), "CONFIRMED = verified by the source  ·  OFFICIAL = from "
         "the body itself  ·  REPORTED = wires report it  ·  CLAIM = one "
         "side's claim", F_FOOT, fill=INK)
    y += 11
    text(d, (16, y), "Sources: Reuters · AP · AFP · BBC · KCNA · Yonhap · "
         "Xinhua · The Hindu · NNA · WMO · Asbury Park Press · "
         "New AutoMotive · AFC · Dawn · Al Jazeera · Fars · Field Level Media",
         F_FOOT, fill=INK)
    y += 11
    text(d, (16, y), "Scenes are drawings, not photos · Times UTC · '3 Dec' "
         "= hour reported · News cutoff 13:30 UTC, Thu 3 Dec 2026",
         F_FOOT, fill=GREY)
    print("final y:", y, "of", H)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
