#!/usr/bin/env python3
"""Draw THE WORLD IN ONE DAY — Sunday 6 December 2026.

A dense newspaper front page, 1024x1024 PNG, rendered with PIL only.
Six hero scenes, sixteen medium cards, a UTC timeline and a numbered
index of all 50 stories. Every story happened or was first reported on
Sunday 6 December 2026 (see STORIES.md).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 24, 34)
NAVY = (13, 42, 71)
NAVY2 = (20, 58, 96)
GOLD = (201, 162, 39)
GOLD_LT = (232, 196, 90)
CARD = (255, 255, 255)
LINE = (190, 184, 168)
MUTED = (90, 92, 96)
RED = (176, 42, 34)
TEAL = (14, 110, 110)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(draw, text, fnt, maxw):
    """Greedy word wrap measured with the real font; never overflows."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, color, lh=None):
    lh = lh or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def rrect(draw, box, rad, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- icons
# Each icon draws a flat pictogram inside box (x0, y0, x1, y1) on a
# coloured rounded square. All primitives, no external assets.

def icon_bg(draw, box, color):
    rrect(draw, box, 10, fill=color)


def ic_gaza(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (43, 52, 66))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    # buildings
    for bx, bw, bh in ((x0 + 14, 22, 52), (x0 + 40, 26, 68), (x0 + 70, 22, 44)):
        draw.rectangle([bx, y1 - 12 - bh, bx + bw, y1 - 12], fill=(120, 128, 142))
    draw.rectangle([x0 + 10, y1 - 12, x1 - 10, y1 - 8], fill=(90, 96, 110))
    # blast star, orange-red, with smoke puffs over the skyline
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        draw.line([cx, cy - 26, cx + int(26 * math.cos(a)), cy - 26 + int(26 * math.sin(a))],
                  fill=(255, 120, 40), width=5)
    draw.ellipse([cx - 12, cy - 38, cx + 12, cy - 14], fill=(255, 170, 40))
    draw.ellipse([cx - 6, cy - 32, cx + 6, cy - 20], fill=(255, 230, 150))
    draw.ellipse([cx - 34, cy - 52, cx - 14, cy - 34], fill=(150, 150, 155))
    draw.ellipse([cx + 16, cy - 56, cx + 36, cy - 38], fill=(170, 170, 175))


def ic_f1(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (150, 24, 24))
    # checkered flag
    fx, fy = x1 - 52, y0 + 12
    for r in range(3):
        for c in range(4):
            col = (255, 255, 255) if (r + c) % 2 == 0 else (20, 20, 20)
            draw.rectangle([fx + c * 10, fy + r * 10, fx + c * 10 + 10, fy + r * 10 + 10], fill=col)
    draw.line([fx, fy + 30, fx - 4, y1 - 18], fill=(220, 220, 220), width=3)
    # race car
    cx, cy = x0 + 52, y0 + 62
    draw.rounded_rectangle([cx - 46, cy - 8, cx + 46, cy + 12], radius=8, fill=(255, 255, 255))
    draw.polygon([(cx - 22, cy - 8), (cx - 8, cy - 24), (cx + 22, cy - 24), (cx + 34, cy - 8)],
                 fill=(255, 255, 255))
    draw.ellipse([cx - 34, cy + 8, cx - 14, cy + 28], fill=(20, 20, 20))
    draw.ellipse([cx + 16, cy + 8, cx + 36, cy + 28], fill=(20, 20, 20))
    draw.ellipse([cx - 29, cy + 13, cx - 19, cy + 23], fill=(180, 180, 180))
    draw.ellipse([cx + 21, cy + 13, cx + 31, cy + 23], fill=(180, 180, 180))
    # speed lines
    for i, yy in enumerate((cy - 34, cy - 26, cy - 18)):
        draw.line([x0 + 8, yy, x0 + 30 + i * 6, yy], fill=GOLD_LT, width=3)


def ic_schumer(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, NAVY2)
    cx = (x0 + x1) // 2
    # podium
    draw.polygon([(cx - 34, y1 - 14), (cx + 34, y1 - 14), (cx + 24, y0 + 52), (cx - 24, y0 + 52)],
                 fill=(120, 140, 170))
    draw.rectangle([cx - 40, y1 - 18, cx + 40, y1 - 12], fill=(200, 210, 225))
    # microphone
    draw.rounded_rectangle([cx - 9, y0 + 12, cx + 9, y0 + 36], radius=8, fill=(255, 255, 255))
    draw.arc([cx - 12, y0 + 28, cx + 12, y0 + 52], 0, 180, fill=(255, 255, 255), width=3)
    draw.line([cx, y0 + 50, cx, y0 + 56], fill=(255, 255, 255), width=3)
    # stars
    for sx in (x0 + 16, x1 - 16):
        draw.text((sx - 5, y0 + 10), "*", font=SANS_B(16), fill=GOLD_LT)


def ic_hormuz(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (16, 92, 110))
    # sea
    for i, yy in enumerate((y1 - 30, y1 - 20, y1 - 10)):
        draw.arc([x0 + 6, yy - 8, x1 - 6, yy + 8], 180, 360, fill=(140, 210, 225), width=3)
    # jet
    jx, jy = x0 + 46, y0 + 30
    draw.polygon([(jx - 34, jy), (jx + 30, jy - 12), (jx + 44, jy), (jx + 30, jy + 12)],
                 fill=(240, 240, 240))
    draw.polygon([(jx + 6, jy - 4), (jx - 6, jy - 22), (jx + 2, jy - 4)], fill=(200, 200, 200))
    # drone boat
    bx, by = x0 + 96, y1 - 44
    draw.polygon([(bx - 34, by), (bx + 34, by), (bx + 22, by + 12), (bx - 22, by + 12)],
                 fill=(255, 190, 60))
    draw.line([bx, by, bx, by - 18], fill=(255, 255, 255), width=3)
    draw.ellipse([bx - 4, by - 24, bx + 4, by - 16], fill=(255, 255, 255))


def ic_reko(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (122, 74, 24))
    # mountains / mine
    draw.polygon([(x0 + 8, y1 - 12), (x0 + 62, y0 + 22), (x0 + 116, y1 - 12)], fill=(210, 170, 110))
    draw.polygon([(x0 + 62, y0 + 22), (x0 + 82, y0 + 44), (x0 + 62, y0 + 52), (x0 + 46, y0 + 44)],
                 fill=(255, 255, 255))
    draw.polygon([(x0 + 96, y1 - 12), (x0 + 150, y0 + 40), (x1 - 8, y1 - 12)], fill=(170, 130, 80))
    # truck
    tx, ty = x0 + 30, y1 - 40
    draw.rectangle([tx, ty, tx + 46, ty + 18], fill=(40, 40, 40))
    draw.rectangle([tx + 46, ty + 6, tx + 64, ty + 18], fill=(40, 40, 40))
    draw.ellipse([tx + 8, ty + 14, tx + 22, ty + 28], fill=(20, 20, 20))
    draw.ellipse([tx + 44, ty + 14, tx + 58, ty + 28], fill=(20, 20, 20))


def ic_golf(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (24, 110, 60))
    # green
    draw.ellipse([x0 + 8, y1 - 34, x1 - 8, y1 - 6], fill=(60, 170, 90))
    # flag pole + flag
    cx = (x0 + x1) // 2 + 18
    draw.line([cx, y0 + 18, cx, y1 - 22], fill=(255, 255, 255), width=4)
    draw.polygon([(cx, y0 + 18), (cx + 34, y0 + 28), (cx, y0 + 38)], fill=(255, 70, 60))
    # hole + ball
    draw.ellipse([cx - 12, y1 - 30, cx + 12, y1 - 22], fill=(20, 20, 20))
    draw.ellipse([x0 + 22, y1 - 44, x0 + 38, y1 - 28], fill=(255, 255, 255))
    # sun
    draw.ellipse([x0 + 14, y0 + 12, x0 + 34, y0 + 32], fill=(255, 214, 90))


def ic_mh370(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (10, 50, 90))
    # sonar rings
    cx, cy = (x0 + x1) // 2, y1 - 30
    for r in (18, 34, 50):
        draw.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(120, 200, 240), width=3)
    # plane silhouette
    px, py = cx, y0 + 34
    draw.polygon([(px - 44, py), (px + 40, py - 14), (px + 54, py), (px + 40, py + 14)],
                 fill=(240, 240, 240))
    draw.polygon([(px + 8, py - 4), (px - 6, py - 26), (px + 2, py - 4)], fill=(200, 200, 200))
    draw.polygon([(px + 8, py + 4), (px - 6, py + 26), (px + 2, py + 4)], fill=(200, 200, 200))
    # waves
    for yy in (y1 - 14, y1 - 6):
        draw.arc([x0 + 6, yy - 6, x1 - 6, yy + 6], 180, 360, fill=(140, 210, 235), width=3)


def ic_gambia(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (196, 110, 20))
    cx = (x0 + x1) // 2
    # ballot drum
    draw.rounded_rectangle([cx - 34, y0 + 44, cx + 34, y1 - 14], radius=8, fill=(255, 244, 214))
    draw.rectangle([cx - 34, y0 + 44, cx + 34, y0 + 58], fill=(176, 42, 34))
    draw.line([cx - 14, y0 + 44, cx - 14, y0 + 58], fill=(255, 255, 255), width=3)
    # marble dropping
    draw.ellipse([cx - 8, y0 + 16, cx + 8, y0 + 32], fill=(60, 140, 220))
    draw.ellipse([cx - 4, y0 + 20, cx + 2, y0 + 26], fill=(180, 220, 255))
    # check mark
    draw.line([cx - 16, y1 - 34, cx - 4, y1 - 22, cx + 18, y1 - 46], fill=(30, 130, 60), width=5)


def ic_ukraine(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (18, 90, 120))
    # dam wall
    draw.rectangle([x0 + 12, y0 + 30, x1 - 12, y1 - 26], fill=(220, 225, 230))
    for gx in range(x0 + 22, x1 - 14, 16):
        draw.line([gx, y0 + 30, gx, y1 - 26], fill=(160, 168, 178), width=2)
    # water bursting
    for i, yy in enumerate((y1 - 26, y1 - 18, y1 - 10)):
        draw.arc([x0 + 6, yy - 6, x1 - 6, yy + 6], 180, 360, fill=(140, 210, 235), width=3)
    # warning triangle
    cx = (x0 + x1) // 2
    draw.polygon([(cx, y0 + 8), (cx + 14, y0 + 30), (cx - 14, y0 + 30)], fill=(255, 200, 40))
    draw.text((cx - 2, y0 + 16), "!", font=SANS_B(12), fill=(20, 20, 20))


def ic_houthi(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (120, 30, 30))
    cx = (x0 + x1) // 2
    # tower
    draw.rectangle([cx - 12, y0 + 30, cx + 12, y1 - 12], fill=(230, 230, 230))
    draw.polygon([(cx - 16, y0 + 30), (cx + 16, y0 + 30), (cx, y0 + 12)], fill=(200, 200, 200))
    # rocket streak
    draw.polygon([(x1 - 34, y0 + 12), (x1 - 14, y0 + 22), (x1 - 34, y0 + 30)], fill=GOLD_LT)
    draw.line([x1 - 40, y0 + 20, x0 + 20, y0 + 20], fill=GOLD_LT, width=3)


def ic_doha(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (110, 70, 120))
    cx = (x0 + x1) // 2
    # dome
    draw.pieslice([cx - 34, y0 + 22, cx + 34, y0 + 90], 180, 360, fill=(245, 240, 220))
    draw.rectangle([cx - 40, y0 + 56, cx + 40, y1 - 12], fill=(220, 210, 190))
    draw.line([cx, y0 + 12, cx, y0 + 24], fill=GOLD_LT, width=3)
    draw.ellipse([cx - 3, y0 + 8, cx + 3, y0 + 14], fill=GOLD_LT)
    # flags
    for fx in (x0 + 12, x1 - 22):
        draw.line([fx + 5, y0 + 34, fx + 5, y0 + 62], fill=(255, 255, 255), width=2)
        draw.polygon([(fx + 5, y0 + 34), (fx + 18, y0 + 39), (fx + 5, y0 + 44)], fill=(255, 120, 90))


def ic_texas(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (90, 100, 110))
    # factory
    draw.rectangle([x0 + 12, y0 + 44, x1 - 12, y1 - 14], fill=(60, 66, 76))
    draw.rectangle([x0 + 18, y0 + 24, x0 + 28, y0 + 46], fill=(60, 66, 76))
    draw.rectangle([x0 + 32, y0 + 32, x0 + 40, y0 + 46], fill=(60, 66, 76))
    for wx in (x0 + 20, x0 + 38, x0 + 56):
        draw.rectangle([wx, y0 + 54, wx + 10, y0 + 64], fill=(255, 220, 90))
    # toxic drop
    draw.ellipse([x1 - 34, y0 + 12, x1 - 18, y0 + 28], fill=(120, 220, 120))
    draw.polygon([(x1 - 34, y0 + 22), (x1 - 18, y0 + 22), (x1 - 26, y0 + 8)], fill=(120, 220, 120))


def ic_elnino(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (190, 110, 20))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 6
    import math
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        draw.line([cx + int(24 * math.cos(a)), cy + int(24 * math.sin(a)),
                   cx + int(34 * math.cos(a)), cy + int(34 * math.sin(a))],
                  fill=(255, 230, 140), width=4)
    draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(255, 214, 90))
    # cracked ground
    draw.line([x0 + 12, y1 - 14, x0 + 40, y1 - 22, x0 + 58, y1 - 14, x0 + 86, y1 - 22],
              fill=(120, 70, 20), width=3)


def ic_flood(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (30, 90, 130))
    # rain cloud
    draw.ellipse([x0 + 16, y0 + 12, x0 + 52, y0 + 36], fill=(240, 240, 240))
    draw.ellipse([x0 + 34, y0 + 6, x0 + 70, y0 + 32], fill=(255, 255, 255))
    for rx in (x0 + 24, x0 + 42, x0 + 60):
        draw.line([rx, y0 + 40, rx - 4, y0 + 52], fill=(160, 210, 240), width=3)
    # tent
    cx = (x0 + x1) // 2
    draw.polygon([(cx - 30, y1 - 12), (cx, y0 + 52), (cx + 30, y1 - 12)], fill=(255, 244, 214))
    draw.line([cx, y0 + 52, cx, y1 - 12], fill=(176, 42, 34), width=3)
    # water
    draw.arc([x0 + 8, y1 - 16, x1 - 8, y1 - 4], 180, 360, fill=(140, 210, 235), width=3)


def ic_duterte(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (70, 60, 90))
    # gavel
    draw.line([x0 + 18, y0 + 58, x1 - 18, y0 + 22], fill=(200, 160, 90), width=7)
    draw.rounded_rectangle([x0 + 46, y0 + 12, x0 + 78, y0 + 30], radius=6, fill=(220, 180, 110))
    draw.rounded_rectangle([x1 - 40, y1 - 34, x1 - 12, y1 - 22], radius=4, fill=(220, 180, 110))
    # sound block
    draw.rectangle([x0 + 14, y1 - 22, x0 + 62, y1 - 12], fill=(240, 240, 240))


def ic_ai(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (20, 60, 90))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    draw.rounded_rectangle([cx - 26, cy - 26, cx + 26, cy + 26], radius=6,
                           fill=(30, 90, 130), outline=(140, 210, 235), width=2)
    draw.rounded_rectangle([cx - 12, cy - 12, cx + 12, cy + 12], radius=3, fill=(140, 210, 235))
    for px in (cx - 26, cx - 13, cx, cx + 13, cx + 26):
        draw.line([px, cy - 36, px, cy - 26], fill=(140, 210, 235), width=3)
        draw.line([px, cy + 26, px, cy + 36], fill=(140, 210, 235), width=3)
    for py in (cy - 26, cy - 13, cy, cy + 13, cy + 26):
        draw.line([cx - 36, py, cx - 26, py], fill=(140, 210, 235), width=3)
        draw.line([cx + 26, py, cx + 36, py], fill=(140, 210, 235), width=3)


def ic_stockholm(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (150, 90, 30))
    cx = (x0 + x1) // 2
    # cocktail glass
    draw.polygon([(cx - 28, y0 + 16), (cx + 28, y0 + 16), (cx, y0 + 48)], fill=(255, 255, 255))
    draw.line([cx, y0 + 48, cx, y1 - 14], fill=(255, 255, 255), width=4)
    draw.line([cx - 14, y1 - 14, cx + 14, y1 - 14], fill=(255, 255, 255), width=4)
    draw.ellipse([cx - 20, y0 + 18, cx + 20, y0 + 30], fill=(255, 170, 60))
    # olive
    draw.ellipse([cx + 8, y0 + 8, cx + 18, y0 + 18], fill=(90, 140, 60))


def ic_senegal(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (16, 110, 90))
    # boat
    draw.polygon([(x0 + 14, y0 + 52), (x1 - 14, y0 + 52), (x1 - 26, y1 - 16), (x0 + 26, y1 - 16)],
                 fill=(230, 220, 190))
    draw.line([(x0 + x1) // 2, y0 + 52, (x0 + x1) // 2, y0 + 16], fill=(255, 255, 255), width=3)
    draw.polygon([((x0 + x1) // 2, y0 + 16), ((x0 + x1) // 2 + 26, y0 + 44),
                  ((x0 + x1) // 2, y0 + 44)], fill=(255, 255, 255))
    # waves + sun
    draw.ellipse([x1 - 36, y0 + 10, x1 - 16, y0 + 30], fill=(255, 214, 90))
    draw.arc([x0 + 8, y1 - 12, x1 - 8, y1 + 2], 180, 360, fill=(140, 210, 225), width=3)


def ic_channel(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (40, 80, 130))
    # big waves
    for yy in (y0 + 30, y0 + 50, y0 + 70):
        draw.arc([x0 + 6, yy - 12, x1 - 6, yy + 12], 180, 360, fill=(160, 215, 240), width=4)
    # small boat
    bx, by = (x0 + x1) // 2, y0 + 44
    draw.polygon([(bx - 26, by), (bx + 26, by), (bx + 16, by + 10), (bx - 16, by + 10)],
                 fill=(255, 190, 60))


def ic_shark(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (20, 100, 120))
    # sea
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(10, 70, 95))
    # shark fin
    cx = (x0 + x1) // 2
    draw.polygon([(cx - 26, y1 - 26), (cx - 2, y0 + 22), (cx + 18, y1 - 26)], fill=(200, 210, 220))
    draw.polygon([(cx + 8, y1 - 26), (cx + 22, y0 + 52), (cx + 30, y1 - 26)], fill=(170, 185, 200))
    # surfboard
    draw.ellipse([x0 + 12, y1 - 34, x0 + 44, y1 - 24], fill=(255, 190, 60))


def ic_ban(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (90, 40, 90))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    draw.rounded_rectangle([cx - 22, cy - 34, cx + 22, cy + 34], radius=8,
                           fill=(40, 40, 50), outline=(255, 255, 255), width=2)
    draw.rectangle([cx - 14, cy - 24, cx + 14, cy + 16], fill=(120, 200, 240))
    draw.line([cx - 28, cy - 40, cx + 28, cy + 40], fill=(255, 70, 60), width=6)
    draw.ellipse([cx - 4, cy + 24, cx + 4, cy + 30], fill=(255, 255, 255))


def ic_ecuador(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (30, 110, 70))
    # mountain + rain
    draw.polygon([(x0 + 8, y1 - 12), (x0 + 52, y0 + 26), (x0 + 96, y1 - 12)], fill=(120, 170, 120))
    draw.polygon([(x0 + 52, y0 + 26), (x0 + 66, y0 + 42), (x0 + 52, y0 + 48), (x0 + 40, y0 + 42)],
                 fill=(255, 255, 255))
    for rx in (x0 + 18, x0 + 38, x0 + 58, x0 + 78):
        draw.line([rx, y0 + 12, rx - 4, y0 + 24], fill=(160, 210, 240), width=3)


def ic_azores(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (20, 90, 140))
    # house in flood
    draw.polygon([(x0 + 22, y0 + 34), ((x0 + x1) // 2, y0 + 14), (x1 - 22, y0 + 34)],
                 fill=(176, 42, 34))
    draw.rectangle([x0 + 28, y0 + 34, x1 - 28, y0 + 62], fill=(245, 240, 220))
    draw.rectangle([(x0 + x1) // 2 - 7, y0 + 44, (x0 + x1) // 2 + 7, y0 + 62], fill=(90, 60, 40))
    for yy in (y0 + 66, y0 + 76):
        draw.arc([x0 + 8, yy - 6, x1 - 8, yy + 6], 180, 360, fill=(160, 215, 240), width=3)


def ic_indonesia(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (140, 70, 30))
    # collapsing market roof
    draw.polygon([(x0 + 10, y0 + 30), ((x0 + x1) // 2, y0 + 12), (x1 - 10, y0 + 30)],
                 fill=(220, 200, 160))
    draw.line([x0 + 16, y0 + 30, x0 + 40, y0 + 52], fill=(220, 200, 160), width=4)
    draw.line([x1 - 16, y0 + 30, x1 - 40, y0 + 52], fill=(220, 200, 160), width=4)
    # stalls
    draw.rectangle([x0 + 16, y0 + 56, x0 + 44, y1 - 14], fill=(255, 244, 214))
    draw.rectangle([x1 - 44, y0 + 56, x1 - 16, y1 - 14], fill=(255, 244, 214))
    draw.ellipse([(x0 + x1) // 2 - 8, y0 + 58, (x0 + x1) // 2 + 8, y0 + 74], fill=(255, 70, 60))


def ic_port(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (16, 110, 90))
    # gantry crane
    draw.rectangle([x0 + 20, y0 + 34, x0 + 32, y1 - 14], fill=(230, 230, 230))
    draw.rectangle([x0 + 20, y0 + 34, x1 - 16, y0 + 46], fill=(230, 230, 230))
    draw.line([x1 - 44, y0 + 46, x1 - 44, y0 + 70], fill=(255, 255, 255), width=3)
    draw.rectangle([x1 - 54, y0 + 70, x1 - 34, y0 + 84], fill=(255, 190, 60))
    # stacked containers
    draw.rectangle([x0 + 44, y1 - 44, x0 + 82, y1 - 30], fill=(176, 42, 34))
    draw.rectangle([x0 + 44, y1 - 28, x0 + 82, y1 - 14], fill=(201, 162, 39))
    draw.rectangle([x0 + 86, y1 - 28, x0 + 124, y1 - 14], fill=(30, 90, 130))


def ic_pope(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (110, 70, 120))
    cx = (x0 + x1) // 2
    # cross
    draw.line([cx, y0 + 10, cx, y0 + 28], fill=GOLD_LT, width=4)
    draw.line([cx - 8, y0 + 17, cx + 8, y0 + 17], fill=GOLD_LT, width=4)
    # dome
    draw.pieslice([cx - 32, y0 + 28, cx + 32, y0 + 92], 180, 360, fill=(245, 240, 220))
    # basilica body
    draw.rectangle([cx - 38, y0 + 60, cx + 38, y1 - 12], fill=(220, 210, 190))
    # arched door
    draw.rectangle([cx - 8, y0 + 76, cx + 8, y1 - 12], fill=(90, 60, 40))
    draw.pieslice([cx - 8, y0 + 68, cx + 8, y0 + 84], 180, 360, fill=(90, 60, 40))


def ic_ballot(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (30, 110, 70))
    cx = (x0 + x1) // 2
    # ballot paper dropping into the box
    draw.polygon([(cx - 16, y0 + 12), (cx + 8, y0 + 12), (cx + 2, y0 + 46), (cx - 22, y0 + 46)], fill=(255, 255, 255))
    draw.line([cx - 14, y0 + 24, cx - 6, y0 + 34, cx + 4, y0 + 20], fill=(30, 130, 60), width=3)
    # ballot box
    draw.rectangle([cx - 38, y0 + 48, cx + 38, y1 - 12], fill=(255, 244, 214))
    draw.rectangle([cx - 38, y0 + 48, cx + 38, y0 + 62], fill=(176, 42, 34))
    draw.rectangle([cx - 12, y0 + 53, cx + 12, y0 + 57], fill=(255, 255, 255))


def ic_torch(draw, b):
    x0, y0, x1, y1 = b
    icon_bg(draw, b, (20, 90, 140))
    cx = (x0 + x1) // 2
    # flame
    draw.polygon([(cx, y0 + 8), (cx + 16, y0 + 34), (cx + 10, y0 + 50), (cx - 10, y0 + 50), (cx - 16, y0 + 34)], fill=(255, 170, 40))
    draw.polygon([(cx, y0 + 24), (cx + 8, y0 + 38), (cx + 5, y0 + 50), (cx - 5, y0 + 50), (cx - 8, y0 + 38)], fill=(255, 230, 150))
    # handle
    draw.polygon([(cx - 10, y0 + 50), (cx + 10, y0 + 50), (cx + 6, y1 - 18), (cx - 6, y1 - 18)], fill=(120, 90, 60))
    draw.rectangle([cx - 14, y1 - 22, cx + 14, y1 - 12], fill=(200, 170, 110))
    # snowflakes
    for sx, sy in ((x0 + 16, y0 + 18), (x1 - 20, y0 + 28), (x0 + 22, y0 + 62)):
        draw.text((sx, sy), "*", font=SANS_B(14), fill=(200, 225, 245))


# Icons are drawn once at 160x160 on a scratch canvas, then resized into
# their placement box, so every pictogram keeps its proportions.
def draw_icon(fn, box):
    tmp = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    fn(td, (8, 8, 152, 152))
    x0, y0, x1, y1 = box
    scaled = tmp.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    img.paste(scaled, (x0, y0), scaled)


# ------------------------------------------------------------ masthead
d.rectangle([0, 0, W, 86], fill=NAVY)
d.rectangle([0, 86, W, 88], fill=GOLD)
title = "THE WORLD IN ONE DAY"
tf = SERIF_B(56)
tw = d.textlength(title, font=tf)
d.text(((W - tw) / 2, 12), title, font=tf, fill=(255, 255, 255))
# small globe flanking the title
gx = (W - tw) / 2 - 52
d.ellipse([gx, 26, gx + 34, 60], outline=GOLD_LT, width=3)
d.ellipse([gx + 11, 26, gx + 23, 60], outline=GOLD_LT, width=2)
d.line([gx, 43, gx + 34, 43], fill=GOLD_LT, width=2)
gx2 = (W + tw) / 2 + 18
d.ellipse([gx2, 26, gx2 + 34, 60], outline=GOLD_LT, width=3)
d.ellipse([gx2 + 11, 26, gx2 + 23, 60], outline=GOLD_LT, width=2)
d.line([gx2, 43, gx2 + 34, 43], fill=GOLD_LT, width=2)

# gold date strip — the day, big and unmistakable
d.rectangle([0, 88, W, 120], fill=GOLD)
df = SANS_B(27)
datetxt = "SUNDAY  6  DECEMBER  2026"
dw = d.textlength(datetxt, font=df)
d.text(((W - dw) / 2, 91), datetxt, font=df, fill=NAVY)
sf = SANS_B(11)
d.text((14, 101), "50 STORIES", font=sf, fill=NAVY)
rt = "6 CONTINENTS"
d.text((W - 14 - d.textlength(rt, font=sf), 101), rt, font=sf, fill=NAVY)

# sub strip
sub = "50 STORIES  \u2022  6 CONTINENTS  \u2022  27 DRAWN SCENES  \u2022  ALL FROM SUNDAY 6 DECEMBER 2026"
subf = SANS_B(12)
sw = d.textlength(sub, font=subf)
d.text(((W - sw) / 2, 126), sub, font=subf, fill=INK)

# ------------------------------------------------------------ UTC timeline
d.rectangle([0, 141, W, 181], fill=(232, 226, 208))
d.text((12, 148), "SUNDAY IN UTC", font=SANS_B(10), fill=MUTED)
tl_x0, tl_x1, tl_y = 130, 1012, 168
d.line([tl_x0, tl_y, tl_x1, tl_y], fill=(120, 114, 100), width=2)
for h in range(0, 25, 3):
    x = tl_x0 + (tl_x1 - tl_x0) * h / 24
    d.line([x, tl_y - 4, x, tl_y + 4], fill=(120, 114, 100), width=2)
    lab = f"{h:02d}:00"
    d.text((x - d.textlength(lab, font=SANS(8)) / 2, 152), lab, font=SANS(8), fill=MUTED)

TIMELINE = [
    (3.0, "GAZA STRIKE", (176, 42, 34)),
    (10.0, "GAMBIA COUNT", (196, 110, 20)),
    (13.0, "F1 ABU DHABI", (150, 24, 24)),
    (16.0, "SCHUMER SPEECH", (20, 58, 96)),
    (22.0, "EISENKOT DEADLINE", (14, 110, 110)),
]
for hour, label, col in TIMELINE:
    x = tl_x0 + (tl_x1 - tl_x0) * hour / 24
    d.ellipse([x - 7, tl_y - 7, x + 7, tl_y + 7], fill=col, outline=(255, 255, 255), width=2)
    lw = d.textlength(label, font=SANS_B(8))
    lx = min(max(x - lw / 2, tl_x0), tl_x1 - lw)
    d.text((lx, 141), label, font=SANS_B(8), fill=col)

# ------------------------------------------------------------ hero cards
def hero_big(x, y, w, h, kicker, kcolor, title, body, iconfn):
    rrect(d, (x, y, x + w, y + h), 8, fill=CARD, outline=LINE, width=1)
    iw = 168
    draw_icon(iconfn, (x + 8, y + 8, x + 8 + iw, y + h - 8))
    tx = x + 8 + iw + 12
    tw_ = x + w - 10 - tx
    d.text((tx, y + 12), kicker, font=SANS_B(11), fill=kcolor)
    y2 = text_block(d, tx, y + 30, wrap(d, title, SANS_B(19), tw_), SANS_B(19), INK, 23)
    text_block(d, tx, y2 + 4, wrap(d, body, SANS(12.5), tw_), SANS(12.5), (52, 56, 62), 16)


def hero_med(x, y, w, h, kicker, kcolor, title, body, iconfn):
    rrect(d, (x, y, x + w, y + h), 8, fill=CARD, outline=LINE, width=1)
    draw_icon(iconfn, (x + 6, y + 8, x + 62, y + 64))
    tx = x + 70
    tw_ = x + w - 8 - tx
    d.text((tx, y + 10), kicker, font=SANS_B(10), fill=kcolor)
    y2 = text_block(d, tx, y + 26, wrap(d, title, SANS_B(14.5), tw_), SANS_B(14.5), INK, 17)
    text_block(d, x + 10, y + 70, wrap(d, body, SANS(11), x + w - 10 - (x + 10)),
               SANS(11), (52, 56, 62), 14)


hero_big(8, 187, 503, 168, "GAZA", RED,
         "HAMAS MILITARY CHIEF KILLED",
         "Israel says an overnight strike in Gaza City killed Nafez Sabih, head of "
         "Hamas's armed wing \u2014 the fifth senior commander killed since Oct 2023. "
         "Several killed, incl. children.",
         ic_gaza)
hero_big(513, 187, 503, 168, "ABU DHABI  \u2022  F1", RED,
         "VERSTAPPEN WINS THE FINALE",
         "Max Verstappen wins the Abu Dhabi finale ahead of Oscar Piastri and world "
         "champion Kimi Antonelli. George Russell takes fifth to clinch third in the "
         "title race, ahead of Lando Norris. Alex Dunne is F2 champion, a first for Ireland.",
         ic_f1)

MED = [
    ("USA", NAVY2, "SCHUMER TO RETIRE IN 2028",
     "Chuck Schumer, 76, tells the NYT he will not seek re-election: \u201cIt\u2019s time to "
     "pass the torch.\u201d He becomes Senate Majority Leader in January.", ic_schumer),
    ("AUSTRALIAN OPEN  \u2022  GOLF", (24, 110, 60), "NIEMANN WINS IN PLAYOFF",
     "Joaqu\u00edn Niemann beats Ryo Hisatsune in a playoff at Kingston Heath for a "
     "second Australian Open title, after Hisatsune's course-record 63. Niemann "
     "earns a 2027 Masters spot; both earn Open spots.", ic_golf),
    ("MH370", (10, 50, 90), "MH370 SEARCH RETURNS",
     "Ocean Infinity's seabed hunt for MH370 is due to resume on Sunday, families say \u2014 "
     "12 years after the jet vanished. A $70m no-find, no-fee deal covers 15,000 sq km.",
     ic_mh370),
    ("THE GAMBIA", (196, 110, 20), "BARROW LEADS THE COUNT",
     "Votes cast with glass marbles on Saturday; counting on Sunday puts Barrow at "
     "49.9% with 64% of constituencies reporting, Darboe 27.9%. Result expected tonight.", ic_gambia),
]
for i, (k, kc, t, b, fn) in enumerate(MED):
    hero_med(8 + i * 253, 361, 247, 146, k, kc, t, b, fn)

# ------------------------------------------------------------ medium grid
GRID = [
    ("UKRAINE", (18, 90, 120), "SUNDAY STRIKES WOUND 29",
     "Russian strikes on Sunday wound 29 in Zaporizhzhia, incl. four children; "
     "two killed in Kramatorsk; drones hit the Dnipro hydro plant.", ic_ukraine),
    ("SAUDI ARABIA", RED, "RIYADH DRONE DOWNED",
     "On Sunday the Saudi-led coalition says it shot down a Houthi drone bound "
     "for Riyadh; it says it destroyed missile launchers in Sanaa and Dhamar.", ic_houthi),
    ("DOHA FORUM", (110, 70, 120), "QATAR HOSTS IRAN TALKS",
     "Qatar's PM chairs a ministerial meeting with Iran, Saudi Arabia, Egypt, "
     "Turkiye and Pakistan on de-escalation, on the forum's sidelines.", ic_doha),
    ("TEXAS", (90, 100, 110), "TOXINS IN THE WATER",
     "NYT tests find carcinogens flowing from a chemical plant freed from new pollution rules.", ic_texas),
    ("CLIMATE", (190, 110, 20), "EL NI\u00d1O BITES",
     "Drought and fires tied to El Ni\u00f1o weaken a key natural defence against warming.", ic_elnino),
    ("GAZA", RED, "103,630 TENTS FLOODED",
     "Gaza's media office says three storms flooded or damaged 103,630 tents, "
     "hitting 220,000 displaced; another storm due Sun\u2013Mon, winds to 60 km/h.", ic_flood),
    ("PHILIPPINES", (70, 60, 90), "DUTERTE TRIAL RESUMES",
     "The ICC hearing continues Monday, the court confirms on Sunday.", ic_duterte),
    ("TECH", (20, 60, 90), "US\u2013CHINA AI RACE",
     "NYT: a race for AI supremacy leaves the world \u201cnervous spectators\u201d.", ic_ai),
    ("SWEDEN", (150, 90, 30), "A BAR FOR OVER-55s",
     "Stockholm's new bar for the over-55s draws a crowd.", ic_stockholm),
    ("SOUTH AFRICA", (16, 110, 90), "CYBERATTACK HITS PORTS",
     "Transnet declares force majeure after a cyberattack isolates a terminal system.", ic_port),
    ("VATICAN", (110, 70, 120), "POPE CONDEMNS STRIKES",
     "Leo XIV condemns attacks on Ukrainian civilians and urges aid for Gaza floods.", ic_pope),
    ("AUSTRALIA", (20, 100, 120), "SURFER KILLED BY SHARK",
     "Phillip Davies, 22, dies at Handkerchief Beach, south of Narooma, NSW.", ic_shark),
    ("AUSTRALIA", (90, 40, 90), "1.5M ACCOUNTS CUT",
     "Meta removed 1.5m accounts in year one of the under-16s ban.", ic_ban),
    ("PERU", (30, 110, 70), "PERU VOTES IN RUNOFFS",
     "12.4m voters choose governors in 15 regions; polls open 07:00-17:00.", ic_ballot),
    ("FINLAND", (20, 90, 140), "109TH INDEPENDENCE DAY",
     "Students carry torches through Helsinki; the President hosts about 1,700 guests.", ic_torch),
    ("INDONESIA", (140, 70, 30), "MARKET ROOF COLLAPSES",
     "Three die as a market building collapses in East Java.", ic_indonesia),
]


def grid_card(x, y, w, h, kicker, kcolor, title, body, iconfn):
    rrect(d, (x, y, x + w, y + h), 7, fill=CARD, outline=LINE, width=1)
    draw_icon(iconfn, (x + 6, y + 16, x + 62, y + 72))
    tx = x + 68
    tw_ = x + w - 8 - tx
    d.text((tx, y + 7), kicker, font=SANS_B(9), fill=kcolor)
    y2 = text_block(d, tx, y + 20, wrap(d, title, SANS_B(12.5), tw_), SANS_B(12.5), INK, 15)
    text_block(d, tx, y2 + 1, wrap(d, body, SANS(10.5), tw_), SANS(10.5), (52, 56, 62), 13)


for i, (k, kc, t, b, fn) in enumerate(GRID):
    r_, c_ = divmod(i, 4)
    grid_card(8 + c_ * 253, 513 + r_ * 94, 247, 88, k, kc, t, b, fn)

# ------------------------------------------------------------ index strip
INDEX = [
    "GAZA: HAMAS CHIEF KILLED", "ISRAEL: EISENKOT DEADLINE",
    "USA: SCHUMER RETIRES 2028", "F1: VERSTAPPEN WINS FINALE",
    "MH370: SEARCH RESUMES", "NIEMANN WINS AUSTRALIAN OPEN",
    "GAMBIA: BARROW LEADS COUNT", "UKRAINE: SUNDAY STRIKES WOUND 29",
    "SAUDI: RIYADH DRONE DOWNED", "DOHA: QATAR HOSTS IRAN TALKS",
    "TEXAS: TOXINS IN WATER", "EL NIÑO DROUGHT & FIRES",
    "GAZA: 103,630 TENTS FLOODED", "DUTERTE TRIAL RESUMES MON",
    "US–CHINA AI RACE", "STOCKHOLM BAR FOR OVER-55s",
    "BRENT $91.63; MARKETS FALL", "S. AFRICA: PORT CYBERATTACK",
    "POPE CONDEMNS UKRAINE STRIKES", "AUSTRALIA: SHARK KILLS SURFER",
    "AUSTRALIA: 1.5M ACCOUNTS CUT", "PERU VOTES IN REGIONAL RUNOFFS",
    "FINLAND: 109TH INDEPENDENCE DAY", "INDONESIA: MARKET COLLAPSE",
    "AUSTRALIA: 45°C HEATWAVE", "LEBANON: AOUN URGES CALM",
    "MALAYSIA: ASEAN–GCC ENERGY TIES", "VENEZUELA: OIL DEALS REVIEW",
    "DRC: EBOLA WORKERS KILLED", "ZELENSKYY: ARMY DAY ADDRESS",
    "CLINTON LEADS DOHA PANEL", "STEINMEIER URGES MIDEAST TALKS",
    "JAPAN: BOJ PLANS RATE RISE TO 1.5%", "MODI PRAYS AT MADURAI TEMPLE",
    "EGYPT: DEBT TARGET 69.5% BY 2030", "NZ: LUXON ACTING FINANCE MINISTER",
    "REDKINO PLANT HIT BY DRONES", "CARLSON: NO PRESIDENTIAL RUN",
    "SPAIN MARKS CONSTITUTION DAY", "CHINA: JAPAN BOAT DRIVEN OFF",
    "MITSOTAKIS JOINS DOHA FORUM", "FIDAN URGES REGIONAL OWNERSHIP",
    "LE PEN MEETS MELONI", "LADAKH: CONGRESS WINS COUNCIL",
    "TURKISH CYPRIOTS VOTE", "THAI PM REASSURES CHINA'S LI",
    "ECUADOR VOLCANOES SPEW ASH", "S. KOREA: EXPORTS TO HIT $1,400BN",
    "THAILAND SEEKS OXFORD DRUG PACT", "BONDI: TRIBUTE AND ARREST",
]
assert len(INDEX) == 50
d.rectangle([0, 889, W, 997], fill=NAVY)
d.text((12, 893), "ALL 50 STORIES \u2014 SUNDAY 6 DECEMBER 2026", font=SANS_B(11), fill=GOLD_LT)
idxf = SANS(8.5)
colw = (W - 24) / 5
for i, item in enumerate(INDEX):
    c_, r_ = divmod(i, 10)
    x = 12 + c_ * colw
    y = 912 + r_ * 8.6
    d.text((x, y), f"{i+1:02d}  {item}", font=idxf, fill=(235, 235, 235))

# ------------------------------------------------------------ footer
d.rectangle([0, 999, W, H], fill=PAPER)
foot = ("All 50 stories happened or were first reported on Sunday 6 December 2026.  "
        "Sources: Reuters, NYT, AP, AFP, BBC, Al Jazeera, Yonhap, Straits Times, "
        "ABC, Le Monde.  Full list: STORIES.md")
ff = SANS(10.5)
fw = d.textlength(foot, font=ff)
d.text(((W - fw) / 2, 1005), foot, font=ff, fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
