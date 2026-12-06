#!/usr/bin/env python3
"""Render a breaking-news TV frame for 5 December 2026 world news.

Lead story: China's Tianwen-2 sampled asteroid 2016 HO3.
Ticker: Ukraine, Fujian, Papua, Hadjar pole, Riyadh missile.
Output: entry.png, 1024x1024.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).with_name("entry.png")

COND = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

RED = (217, 4, 41)
RED_DARK = (160, 0, 28)
NAVY = (7, 22, 51)
INK = (10, 14, 26)
WHITE = (255, 255, 255)
YELLOW = (255, 212, 0)
CYAN = (110, 210, 255)
GRAY = (90, 100, 118)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - text_w(draw, text, fnt) / 2, y), text, font=fnt, fill=fill)


def fit_font(draw, text, path, size, max_width):
    """Shrink a font until the text fits max_width (no clipped headlines)."""
    while size > 18 and text_w(draw, text, font(path, size)) > max_width:
        size -= 2
    return font(path, size)


def pill(draw, box, fill, outline=None, width=2, radius=14):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def gradient(draw, top, bottom, y0, y1):
    for y in range(y0, y1):
        t = (y - y0) / max(1, (y1 - y0 - 1))
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (W, y)], fill=color)


def stars(draw, y0, y1, count=190):
    rng = random.Random(20261205)
    for _ in range(count):
        x = rng.randrange(8, W - 8)
        y = rng.randrange(y0 + 8, y1 - 8)
        r = rng.choice([1, 1, 1, 2, 2, 3])
        shade = rng.randrange(140, 256)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(shade, shade, 255))


def asteroid(draw, cx, cy, radius):
    rng = random.Random(2016)
    points = []
    for i in range(28):
        angle = 2 * math.pi * i / 28
        wobble = 1.0 + rng.uniform(-0.13, 0.13)
        # Flatten the left side a little where the sampler touches.
        squash = 0.92 if math.cos(angle) < -0.6 else 1.0
        points.append(
            (
                cx + math.cos(angle) * radius * wobble * squash,
                cy + math.sin(angle) * radius * 0.88 * wobble,
            )
        )
    draw.polygon(points, fill=(122, 108, 96), outline=(196, 178, 154), width=5)
    # Shaded facets, kept close to the base tone so it reads as rock.
    for _ in range(26):
        angle = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(0, radius * 0.82)
        x = cx + math.cos(angle) * dist
        y = cy + math.sin(angle) * dist * 0.85
        r = rng.uniform(8, 30)
        tone = rng.choice([(110, 97, 85), (134, 118, 101), (116, 102, 89), (142, 126, 107)])
        draw.ellipse([x - r, y - r * 0.62, x + r, y + r * 0.62], fill=tone)
    # Craters with a lit rim.
    craters = [(-70, -58, 40), (62, -86, 30), (96, 38, 48), (-18, 78, 34), (28, 6, 24)]
    for dx, dy, r in craters:
        x, y = cx + dx, cy + dy
        draw.ellipse([x - r, y - r * 0.66, x + r, y + r * 0.66], fill=(82, 70, 60))
        draw.arc([x - r, y - r * 0.66, x + r, y + r * 0.66], 300, 130, fill=(205, 188, 162), width=5)
    # (No separate rim stroke: the polygon outline already catches the light.)


def spacecraft(draw, cx, cy):
    # Solar wings.
    for x0, x1 in [(cx - 238, cx - 58), (cx + 58, cx + 238)]:
        draw.rounded_rectangle([x0, cy - 34, x1, cy + 34], radius=8, fill=(24, 78, 160), outline=CYAN, width=3)
        for gx in range(int(x0) + 30, int(x1), 30):
            draw.line([(gx, cy - 34), (gx, cy + 34)], fill=(90, 160, 230), width=2)
        draw.line([(x0, cy), (x1, cy)], fill=(90, 160, 230), width=2)
    # Bus.
    draw.rounded_rectangle([cx - 62, cy - 58, cx + 62, cy + 62], radius=16, fill=(226, 232, 240), outline=(120, 135, 155), width=4)
    draw.rectangle([cx - 62, cy - 58, cx + 62, cy - 18], fill=(255, 196, 0))
    draw.ellipse([cx - 30, cy + 2, cx + 30, cy + 52], fill=(20, 40, 80), outline=CYAN, width=3)
    draw.ellipse([cx - 10, cy + 14, cx + 10, cy + 34], fill=CYAN)
    # Dish on a mast, tilted up toward Earth, red receiver at its focus.
    draw.line([(cx, cy - 58), (cx - 18, cy - 104)], fill=(200, 210, 225), width=7)
    draw.pieslice([cx - 78, cy - 150, cx + 42, cy - 62], 115, 315,
                  fill=(240, 244, 250), outline=(140, 155, 175), width=3)
    draw.ellipse([cx - 30, cy - 116, cx - 6, cy - 92], fill=RED, outline=WHITE, width=3)
    # Thruster glow.
    draw.polygon([(cx - 26, cy + 62), (cx + 26, cy + 62), (cx, cy + 112)], fill=(255, 170, 40))
    draw.polygon([(cx - 13, cy + 62), (cx + 13, cy + 62), (cx, cy + 94)], fill=(255, 232, 140))


def segments(draw, x, y, parts, fnt):
    """Draw (text, colour) parts left to right; return end x."""
    for text, colour in parts:
        draw.text((x, y), text, font=fnt, fill=colour)
        x += text_w(draw, text, fnt)
    return x


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img, "RGBA")

    # ---- main screen: space scene -------------------------------------
    gradient(draw, (2, 6, 24), (16, 52, 110), 108, 700)
    stars(draw, 108, 700)
    # Earth limb, lower left, peeking above the headline strap.
    draw.ellipse([-360, 360, 170, 890], fill=(28, 104, 196))
    draw.ellipse([-325, 395, 135, 855], fill=(44, 140, 220))
    for x, y, r in [(30, 488, 34), (78, 532, 22), (-14, 542, 26)]:
        draw.ellipse([x - r, y - r // 3, x + r, y + r // 3], fill=(225, 244, 255))
    draw.arc([-360, 360, 170, 890], 285, 75, fill=(170, 225, 255), width=7)

    asteroid(draw, 712, 356, 196)
    spacecraft(draw, 292, 286)

    # Sampling arm reaching to the asteroid surface.
    contact = (528, 330)
    draw.line([(348, 322), (440, 300), contact], fill=(235, 240, 248), width=11)
    draw.line([(348, 322), (440, 300), contact], fill=(130, 145, 165), width=3)
    for joint in [(348, 322), (440, 300)]:
        draw.ellipse([joint[0] - 13, joint[1] - 13, joint[0] + 13, joint[1] + 13], fill=YELLOW, outline=INK, width=3)
    draw.ellipse([contact[0] - 17, contact[1] - 17, contact[0] + 17, contact[1] + 17], fill=RED, outline=WHITE, width=4)
    # Dust burst at the touch point.
    rng = random.Random(59)
    for _ in range(70):
        angle = rng.uniform(math.pi * 0.55, math.pi * 1.65)
        dist = rng.uniform(18, 105)
        x = contact[0] + math.cos(angle) * dist
        y = contact[1] + math.sin(angle) * dist * 0.72
        r = rng.uniform(2, 7)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(232, 205, 160, 220))

    # Labels.
    label_f = font(COND, 34)
    pill(draw, [150, 416, 348, 468], (0, 0, 0, 190), outline=YELLOW, width=3)
    draw_center(draw, 249, 424, "TIANWEN-2", label_f, YELLOW)
    pill(draw, [592, 148, 892, 200], (0, 0, 0, 190), outline=CYAN, width=3)
    draw_center(draw, 742, 156, "ASTEROID 2016 HO3", label_f, WHITE)

    # Viewfinder corners on the screen.
    for x, y, sx, sy in [(26, 134, 1, 1), (998, 134, -1, 1), (26, 674, 1, -1), (998, 674, -1, -1)]:
        draw.line([(x, y), (x + 54 * sx, y)], fill=(255, 255, 255, 200), width=6)
        draw.line([(x, y), (x, y + 54 * sy)], fill=(255, 255, 255, 200), width=6)

    # Headline strap over the bottom of the screen.
    draw.rectangle([0, 552, W, 700], fill=(4, 10, 28, 225))
    draw.rectangle([0, 552, 18, 700], fill=RED)
    headline = "CHINA SAMPLES AN ASTEROID"
    headline_f = fit_font(draw, headline, COND, 84, W - 84)
    draw.text((42, 562), headline, font=headline_f, fill=WHITE)
    sub_f = font(SANS_B, 31)
    draw.text((44, 650), "Tianwen-2 collects first samples from a tiny asteroid", font=sub_f, fill=CYAN)

    # ---- top breaking banner ------------------------------------------
    draw.rectangle([0, 0, W, 108], fill=RED)
    for x in range(-108, W, 92):
        draw.polygon([(x, 108), (x + 46, 0), (x + 92, 0), (x + 46, 108)], fill=(255, 255, 255, 26))
    draw.rectangle([0, 100, W, 108], fill=RED_DARK)
    draw.text((34, 14), "BREAKING", font=font(COND, 80), fill=WHITE)
    draw.rectangle([408, 20, 414, 88], fill=(255, 255, 255, 180))
    draw.text((430, 22), "WORLD", font=font(COND, 38), fill=WHITE)
    draw.text((430, 58), "NEWS", font=font(COND, 38), fill=YELLOW)
    # Clock / date pill, top right.
    pill(draw, [656, 20, 990, 88], INK, outline=WHITE, width=3, radius=16)
    draw.ellipse([678, 42, 698, 62], fill=RED)
    draw.text((710, 32), "SAT 5 DEC 2026", font=font(COND, 44), fill=WHITE)

    # ---- lower third ----------------------------------------------------
    draw.rectangle([0, 700, W, 820], fill=WHITE)
    draw.rectangle([0, 700, W, 708], fill=YELLOW)
    pill(draw, [34, 728, 186, 794], RED, radius=10)
    draw_center(draw, 110, 736, "LIVE", font(COND, 46), WHITE)
    draw.text((212, 720), "Third country to sample an asteroid,", font=font(SANS_B, 35), fill=NAVY)
    draw.text((212, 762), "after Japan and the US  •  capsule due late 2027", font=font(SANS, 31), fill=(70, 80, 98))

    # ---- ticker ----------------------------------------------------------
    draw.rectangle([0, 820, W, H], fill=(8, 8, 12))
    draw.rectangle([0, 820, W, 828], fill=YELLOW)
    draw.text((34, 836), ">>> LATEST", font=font(COND, 34), fill=YELLOW)
    clock_note = "SAMPLED 03:59 UTC"
    draw.text((990 - text_w(draw, clock_note, font(COND, 34)), 836),
              clock_note, font=font(COND, 34), fill=CYAN)
    row1 = "UKRAINE 12 KILLED  •  FUJIAN TUNNEL FIRE 26 DEAD"
    row2 = "PAPUA 64 DEAD  •  HADJAR FIRST F1 POLE  •  RIYADH MISSILE INTERCEPTED"
    tick_f = fit_font(draw, max(row1, row2, key=len), COND, 42, W - 68)
    segments(draw, 34, 878, [
        ("UKRAINE ", WHITE), ("12 KILLED", YELLOW),
        ("  •  FUJIAN TUNNEL FIRE ", WHITE), ("26 DEAD", YELLOW),
    ], tick_f)
    segments(draw, 34, 928, [
        ("PAPUA ", WHITE), ("64 DEAD", YELLOW),
        ("  •  HADJAR FIRST F1 POLE", WHITE),
        ("  •  RIYADH MISSILE INTERCEPTED", WHITE),
    ], tick_f)
    draw.text((34, 986), "Sources: CNSA/Xinhua  •  Reuters  •  Polri  •  state media",
              font=font(SANS, 23), fill=(150, 158, 175))

    # TV frame edge + scanlines.
    for y in range(112, 700, 6):
        draw.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    draw.rectangle([0, 0, W - 1, H - 1], outline=(0, 0, 0), width=4)

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
