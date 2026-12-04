#!/usr/bin/env python3
"""Draw the Dec 4 news-image entry: a newspaper front page, 1024x1024.

Deterministic: fixed palette, fonts, layout and copy. No network, no clock,
no randomness. Renders entry.png beside this script (and into ../entry.png
when run from the repo root via the tools/ layout).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GOLD = (150, 105, 20)
GREY = (110, 105, 95)
LIGHT = (232, 226, 212)
PANEL = (255, 252, 245)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("NotoSerif-Bold.ttf", s)
SERIF = lambda s: font("NotoSerif-Regular.ttf", s)
SERIF_I = lambda s: font("NotoSerif-Italic.ttf", s)
SANS_B = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font; returns list of lines."""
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


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below the last line."""
    lh = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(19), fill=color)
    return y + 26


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def panel(draw, x0, y0, x1, y1, fill=PANEL, outline=INK, width=2):
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    R = W - M  # right edge

    # ---------- masthead ----------
    d.text((W // 2, 18), "THE WORLD IN ONE IMAGE", font=SERIF_B(62),
           fill=INK, anchor="ma")
    rule(d, M, R, 96, width=3)
    d.text((M, 104), "FRIDAY 4 DECEMBER 2026", font=SANS_B(21), fill=RED)
    d.text((R, 104), "ONE DAY  ·  ONE PICTURE  ·  THE WORLD",
           font=SANS_B(21), fill=INK, anchor="ra")
    rule(d, M, R, 132, width=5)

    # ---------- lead story: Riemann / AI proof ----------
    panel(d, M, 146, R, 452)
    lx, ly = M + 18, 162
    lw = 520  # lead text width
    ly = kicker(d, lx, ly, "MATHEMATICS  ·  ARTIFICIAL INTELLIGENCE")
    ly = para(d, lx, ly + 2, "AI CRACKS MATH'S GREATEST PUZZLE",
              SERIF_B(40), lw, leading=46)
    ly = para(d, lx, ly + 6,
              "Clay Institute undecided on its $1m prize after an "
              "AI-assisted proof of the Riemann Hypothesis.",
              SERIF_I(23), lw, fill=(60, 60, 60), leading=29)
    para(d, lx, ly + 10,
         "Anthropic's Levent Alpöge, working with Claude, posted a "
         "17-million-line machine-checked proof of the 1859 conjecture "
         "about the primes.",
         SANS(20), lw, leading=27)

    # lead art: complex plane, critical line, zeros, big zeta
    ax0, ay0, ax1, ay1 = 596, 164, R - 18, 434
    d.rectangle([ax0, ay0, ax1, ay1], fill=(238, 240, 244),
                outline=INK, width=2)
    d.text((ax0 + 26, ay0 + 18), "ζ", font=SERIF_B(84), fill=BLUE)
    # axes
    d.line([(ax0 + 30, ay1 - 40), (ax1 - 20, ay1 - 40)], fill=GREY, width=2)
    d.line([(ax0 + 60, ay0 + 110), (ax0 + 60, ay1 - 16)], fill=GREY, width=2)
    # critical line Re = 1/2
    cx = ax0 + 200
    d.line([(cx, ay0 + 16), (cx, ay1 - 40)], fill=RED, width=3)
    d.text((cx + 10, ay0 + 20), "Re(s) = ½", font=SANS_B(17), fill=RED)
    # zeros on the critical line
    for t in [0.42, 0.52, 0.62, 0.72, 0.82]:
        y = ay0 + 30 + t * (ay1 - ay0 - 90)
        d.ellipse([cx - 7, y - 7, cx + 7, y + 7], fill=BLUE,
                  outline=INK, width=2)
    d.text((ax0 + 36, ay1 - 34), "2  3  5  7  11  13  17  19  23",
           font=SANS_B(18), fill=INK)

    # ---------- row 2: two stories ----------
    y2, y2b = 466, 656
    mid = (M + R) // 2
    # India
    panel(d, M, y2, mid - 6, y2b)
    x = M + 16
    y = kicker(d, x, y2 + 12, "INDIA")
    # small dome icon, top-right of the panel
    ix0, iy0 = mid - 86, y2 + 12
    d.pieslice([ix0 + 12, iy0, ix0 + 52, iy0 + 34], 180, 360,
               fill=GOLD, outline=INK, width=2)
    for i in range(4):
        cxp = ix0 + 8 + i * 17
        d.line([(cxp, iy0 + 18), (cxp, iy0 + 34)], fill=INK, width=3)
    d.line([(ix0, iy0 + 34), (ix0 + 64, iy0 + 34)], fill=INK, width=3)
    y = para(d, x, y, "PARLIAMENT VOTES TO RESHAPE ITSELF",
             SERIF_B(29), mid - 6 - M - 32, leading=34)
    para(d, x, y + 6,
         "Both Houses pass women's reservation and delimitation bills: "
         "850 seats, a third reserved for women.",
         SANS(19), mid - 6 - M - 32, leading=25)
    # United States
    panel(d, mid + 6, y2, R, y2b)
    x = mid + 22
    y = kicker(d, x, y2 + 12, "UNITED STATES")
    # small files icon, top-right of the panel
    fx0, fy0 = R - 92, y2 + 12
    for i, off in enumerate([(0, 0), (8, -6), (16, -12)]):
        d.rectangle([fx0 + off[0], fy0 + off[1], fx0 + 56 + off[0],
                     fy0 + 34 + off[1]], fill=(255, 255, 255),
                    outline=INK, width=2)
        d.line([(fx0 + 8 + off[0], fy0 + 10 + off[1]),
                (fx0 + 48 + off[0], fy0 + 10 + off[1])], fill=GREY, width=2)
        d.line([(fx0 + 8 + off[0], fy0 + 19 + off[1]),
                (fx0 + 48 + off[0], fy0 + 19 + off[1])], fill=GREY, width=2)
    y = para(d, x, y, "EPSTEIN FILES BILL LANDS ON TRUMP'S DESK",
             SERIF_B(29), R - x - 16, leading=34)
    para(d, x, y + 6,
         "Senate passes the second Epstein act unanimously; survivors and "
         "states could sue for withheld files.",
         SANS(19), R - x - 16, leading=25)

    # ---------- row 3: three stories ----------
    y3, y3b = 670, 880
    cols = [(M, 342), (348, 676), (682, R)]
    stories = [
        ("SUDAN", "UAE QUITS THE SUDAN PEACE QUAD",
         "Abu Dhabi leaves the grouping on Sudan, citing differences over "
         "how to reach peace."),
        ("HUNGER", "UN APPEALS FOR $2.8BN FOR HORN OF AFRICA",
         "Secretary-General Guterres seeks funds as famine and "
         "malnutrition threaten the region."),
        ("EARTHQUAKE", "QUAKE OF 5.5 SHAKES TURKEY'S ÇORUM",
         "A magnitude 5.5 tremor strikes Turkey's central region, the "
         "disaster agency says."),
    ]
    for (x0, x1), (kick, head, body) in zip(cols, stories):
        panel(d, x0, y3, x1, y3b)
        x = x0 + 14
        y = kicker(d, x, y3 + 12, kick)
        y = para(d, x, y, head, SERIF_B(25), x1 - x0 - 28, leading=29)
        para(d, x, y + 6, body, SANS(18), x1 - x0 - 28, leading=24)

    # ---------- ticker ----------
    ty0, ty1 = 894, 1000
    d.rectangle([M, ty0, R, ty1], fill=INK)
    d.text((M + 14, ty0 + 12), "ALSO TODAY", font=SANS_B(20), fill=(247, 243, 234))
    ticker = ("Nepal declares 3,915 missing in the August floods dead  •  "
              "Strongest El Niño ever recorded set to peak, UN says  •  "
              "Nvidia chief Jensen Huang grilled by the US Senate  •  "
              "Hasina delays her return to Bangladesh")
    para(d, M + 14, ty0 + 40, ticker, SANS(18), R - M - 28,
         fill=(247, 243, 234), leading=24)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    draw()
