#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page to entry.png.

Local build tool only (uses Pillow). The shipped program is main.py,
which copies the pre-rendered entry.png to the output directory.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = 1024
H = 1024
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

INK = (18, 18, 20)
PAPER = (250, 248, 243)
RED = (178, 34, 34)
NAVY = (24, 48, 92)
TEAL = (14, 107, 107)
GOLD = (176, 124, 18)
GREEN = (38, 110, 58)
PURPLE = (92, 48, 120)
GREY = (90, 90, 96)
LINE = (40, 40, 44)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color, fnt):
    draw.rectangle([x, y, x + 10, y + 22], fill=color)
    draw.text((x + 18, y - 1), label, font=fnt, fill=color)
    return y + 30


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 8], fill=INK)
d.text((32, 22), "THE WORLD TODAY", font=font(SERIF_B, 62), fill=INK)
d.text((34, 94), "Thursday 3 December 2026", font=font(SANS_B, 34), fill=RED)
d.text((600, 100), "World news in one page", font=font(SERIF_R, 24), fill=GREY)
d.line([32, 142, 992, 142], fill=INK, width=4)
d.line([32, 150, 992, 150], fill=INK, width=1)

# ---------- lead story ----------
lx, ly, lw = 32, 164, 620
y = kicker(d, lx, ly, "UKRAINE  ·  LEAD STORY", RED, font(SANS_B, 20))
y = text_block(d, lx, y + 4, "Russian drones hit Kyiv again; German Embassy damaged",
               font(SERIF_B, 44), INK, lw, 48)
y = text_block(d, lx, y + 6,
               "Shahed drones struck central Kyiv near the National Opera. "
               "A drone fell beside Germany's embassy, shattering windows. "
               "President Zelensky said 8 people were killed in Kyiv; "
               "officials put the toll at 24 across Ukraine. Berlin's "
               "Johann Wadephul: staff unhurt, in shelters. It was the "
               "2nd diplomatic building hit in 2 days.",
               font(SANS_R, 21), INK, lw, 27)

# lead illustration: skyline + drone
bx, by, bw, bh = 672, 164, 320, 300
d.rectangle([bx, by, bx + bw, by + bh], fill=(30, 38, 58))
for i, (gx, gh) in enumerate([(0, 120), (52, 170), (104, 105), (156, 150), (208, 90), (260, 135)]):
    d.rectangle([bx + 8 + gx, by + bh - gh, bx + 48 + gx, by + bh], fill=(52, 64, 92))
    for r in range(3):
        for c in range(2):
            d.rectangle([bx + 16 + gx + c * 16, by + bh - gh + 14 + r * 26,
                         bx + 26 + gx + c * 16, by + bh - gh + 26 + r * 26],
                        fill=(240, 200, 90))
# drone: quadcopter seen from below
dx, dy = bx + 190, by + 58
d.rectangle([dx - 16, dy - 10, dx + 16, dy + 10], fill=(230, 230, 235))
d.ellipse([dx - 6, dy - 6, dx + 6, dy + 6], fill=RED)
for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
    ex, ey = dx + sx * 34, dy + sy * 24
    d.line([dx + sx * 10, dy + sy * 6, ex, ey], fill=(230, 230, 235), width=5)
    d.ellipse([ex - 13, ey - 5, ex + 13, ey + 5], fill=(200, 200, 208))
d.text((bx + 12, by + 10), "KYIV", font=font(SANS_B, 22), fill=(255, 255, 255))
d.rectangle([bx, by + bh - 34, bx + bw, by + bh], fill=(18, 24, 40))
d.text((bx + 12, by + bh - 28), "8 killed in Kyiv  ·  24 in Ukraine", font=font(SANS_B, 17), fill=(255, 255, 255))

d.line([32, 478, 992, 478], fill=LINE, width=2)

# ---------- second row: three columns ----------
col_w = 304
cols = [32, 360, 688]
cy = 492

# col 1: Mauritania boat
x = cols[0]
y = kicker(d, x, cy, "ATLANTIC  ·  MIGRATION", TEAL, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Migrant boat: 100+ feared dead",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "A boat from Bargny, Senegal, bound for Spain's Canaries "
               "reached Mauritania with 176 people aboard after food and "
               "water ran out 6 days out, the IOM said. A 2-year-old died "
               "on arrival.",
               font(SANS_R, 18), INK, col_w, 23)

# col 2: US Supreme Court
x = cols[1]
y = kicker(d, x, cy, "UNITED STATES  ·  COURTS", NAVY, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Supreme Court split over AR-15 bans",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "Justices heard challenges to bans in Connecticut and "
               "Cook County, Illinois. Four conservatives leaned to strike "
               "them down, 3 liberals to uphold; Roberts and Barrett look "
               "decisive. 11 states + DC ban such rifles. A ruling could "
               "reset gun law nationwide.",
               font(SANS_R, 18), INK, col_w, 23)

# col 3: India delimitation
x = cols[2]
y = kicker(d, x, cy, "INDIA  ·  PARLIAMENT", GOLD, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Delimitation bills pass Lok Sabha 363–166",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "The 132nd Amendment package would grow the Lok Sabha by "
               "50% (543 to 816 seats) and bring in one-third seats for "
               "women by 2029. It cleared the two-thirds bar by 10 votes. "
               "The Rajya Sabha votes today, 3 December.",
               font(SANS_R, 18), INK, col_w, 23)

for vx in (344, 672):
    d.line([vx, 492, vx, 738], fill=(180, 178, 170), width=1)
d.line([32, 748, 992, 748], fill=LINE, width=2)

# ---------- third row ----------
ry = 762
# Kim / Xi
x = cols[0]
y = kicker(d, x, ry, "BEIJING  ·  DIPLOMACY", PURPLE, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Kim's first state visit to China",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "Kim Jong Un arrived by train for a 21-gun salute from Xi "
               "Jinping - the first state visit by a North Korean leader "
               "in 44 years. Both pledged deeper ties.",
               font(SANS_R, 18), INK, col_w, 23)

# Chess
x = cols[1]
y = kicker(d, x, ry, "GENEVA  ·  CHESS", INK, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Sindarov still leads Gukesh 4.5-2.5",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "Game 7 ended in a 48-move draw. Challenger Javokhir "
               "Sindarov survived with 8 seconds left. Champion Gukesh "
               "Dommaraju pressed hard. Game 8 is today.",
               font(SANS_R, 18), INK, col_w, 23)

# NASA
x = cols[2]
y = kicker(d, x, ry, "SPACE  ·  SCIENCE", GREEN, font(SANS_B, 17))
y = text_block(d, x, y + 2, "Space cucumbers pass the CO2 test",
               font(SERIF_B, 27), INK, col_w, 31)
y = text_block(d, x, y + 4,
               "NASA grew cucumbers and melons in ISS-like chambers at "
               "7x Earth's CO2 (about 3,000 ppm). Cucumbers kept fruiting; "
               "melons struggled.",
               font(SANS_R, 18), INK, col_w, 23)

# ---------- footer ticker ----------
d.rectangle([0, 984, W, H], fill=INK)
d.text((32, 994),
       "Also today:  Estonia keeps Russia border closed  ·  UN probes Lebanon claims  ·  S. Africa beat Bangladesh",
       font=font(SANS_B, 16), fill=(255, 255, 255))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
