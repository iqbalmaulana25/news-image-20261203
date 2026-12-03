#!/usr/bin/env python3
"""Draw the 3 December 2026 front page for news-image-20261203.

One-page newspaper artifact, 1024x1024, rendered with PIL so every word is
crisp and legible. Stories are the events reported on Thursday 3 December
2026, each with its exact figure or name as reported that day.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 234)
INK = (18, 18, 18)
RED = (158, 22, 22)
GREY = (90, 86, 76)
RULE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap, returns list of lines fitting `width` pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 30  # margin
RX = W - MX

# ---- dateline strip -------------------------------------------------------
f_date = font(SANS_B, 21)
d.text((MX, 22), "THURSDAY 3 DECEMBER 2026", font=f_date, fill=INK)
right = "WORLD NEWS  •  ONE PAGE"
d.text((RX - d.textlength(right, font=f_date), 22), right, font=f_date, fill=INK)
hrule(d, MX, RX, 56, 3)

# ---- masthead -------------------------------------------------------------
f_mast = font(SERIF_B, 118)
mast = "THE WORLD"
d.text(((W - d.textlength(mast, font=f_mast)) / 2, 66), mast, font=f_mast, fill=INK)
f_kick = font(SANS_B, 22)
kick = "THE DAY'S NEWS IN ONE IMAGE"
d.text(((W - d.textlength(kick, font=f_kick)) / 2, 196), kick, font=f_kick, fill=RED)
hrule(d, MX, RX, 232, 2)
hrule(d, MX, RX, 237, 5)

# ---- lead story: Kim in Beijing -------------------------------------------
y = 258
f_lead = font(SERIF_B, 62)
d.text((MX, y), "KIM IN BEIJING", font=f_lead, fill=INK)
y += 74
f_deck = font(SERIF, 25)
y = para(d, MX, y, 600,
         "Kim Jong Un begins his first state visit to China in 15 years. "
         "Xi Jinping pledges closer ties as Beijing rolls out a red-carpet welcome.",
         f_deck, 33)
# drawn panel: Beijing skyline, red sun, flags
px0, py0, px1, py1 = 668, 258, RX, 430
d.rectangle([px0, py0, px1, py1], fill=(178, 34, 34))
d.ellipse([px0 + 118, py0 + 18, px0 + 178, py0 + 78], fill=(248, 220, 120))
# gate silhouette
d.rectangle([px0 + 18, py0 + 118, px1 - 18, py1 - 6], fill=(90, 12, 12))
d.rectangle([px0 + 40, py0 + 92, px1 - 40, py1 - 6], fill=(120, 16, 16))
d.rectangle([px0 + 84, py0 + 66, px1 - 84, py1 - 6], fill=(150, 20, 20))
d.rectangle([px0 + 128, py0 + 96, px0 + 168, py1 - 6], fill=(248, 244, 234))
d.rectangle([px0 + 18, py0 + 108, px1 - 18, py0 + 116], fill=(248, 220, 120))
d.rectangle([px0 + 40, py0 + 84, px1 - 40, py0 + 92], fill=(248, 220, 120))
# flags
for fx in (px0 + 34, px1 - 74):
    d.line([(fx, py0 + 30), (fx, py0 + 92)], fill=(248, 244, 234), width=3)
    d.polygon([(fx, py0 + 30), (fx + 34, py0 + 38), (fx, py0 + 46)], fill=(248, 220, 120))
f_cap = font(SANS, 17)
cap = "BEIJING  •  GREAT HALL OF THE PEOPLE"
d.text((px0, py1 + 8), cap, font=f_cap, fill=GREY)
hrule(d, MX, RX, 466, 2)

# ---- row 2: Mauritania / Kyiv --------------------------------------------
y = 488
col_w = 452
f_h2 = font(SERIF_B, 40)
f_b2 = font(SERIF, 22)
d.text((MX, y), "224 DEAD OFF", font=f_h2, fill=INK)
d.text((MX, y + 44), "MAURITANIA", font=f_h2, fill=INK)
para(d, MX, y + 96, col_w,
     "At least 224 migrants dead after a boat capsizes off Mauritania. "
     "Senegal asks TikTok to remove migrant-boat videos.",
     f_b2, 27)
x2 = MX + col_w + 40
d.line([(x2 - 20, y), (x2 - 20, y + 176)], fill=RULE, width=2)
d.text((x2, y), "25 KILLED IN", font=f_h2, fill=INK)
d.text((x2, y + 44), "KYIV STRIKES", font=f_h2, fill=INK)
para(d, x2, y + 96, col_w,
     "Russian attacks across Ukraine kill 25. The German embassy in Kyiv is "
     "damaged in the bombardment.",
     f_b2, 28)
hrule(d, MX, RX, 686, 2)

# ---- row 3: India / oil ----------------------------------------------------
y = 706
d.text((MX, y), "INDIA: 850-SEAT", font=f_h2, fill=INK)
d.text((MX, y + 44), "PARLIAMENT", font=f_h2, fill=INK)
para(d, MX, y + 96, col_w,
     "Lok Sabha passes the Delimitation Bill, 363 votes: Parliament grows "
     "to 850 seats, a third reserved for women.",
     f_b2, 27)
d.text((x2, y), "BRENT TOPS $96", font=f_h2, fill=INK)
para(d, x2, y + 96, col_w,
     "Oil climbs above $96 a barrel as shipping fears grow in the Strait of "
     "Hormuz.",
     f_b2, 28)
hrule(d, MX, RX, 896, 2)

# ---- bottom strip: three briefs -------------------------------------------
y = 914
f_b3 = font(SANS_B, 21)
f_t3 = font(SANS, 20)
briefs = [
    ("CRICKET  ", "India–New Zealand Test drawn; series ends 0–0."),
    ("WASHINGTON  ", "US House votes to release more Epstein files."),
    ("COURTS  ", "Supreme Court divided over assault-rifle bans."),
]
for label, text in briefs:
    d.text((MX, y), label, font=f_b3, fill=RED)
    lx = MX + d.textlength(label, font=f_b3)
    d.text((lx, y), text, font=f_t3, fill=INK)
    y += 28
hrule(d, MX, RX, 1000, 2)
f_foot = font(SANS, 16)
foot = "All stories reported on Thursday 3 December 2026."
d.text(((W - d.textlength(foot, font=f_foot)) / 2, 1006), foot, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
