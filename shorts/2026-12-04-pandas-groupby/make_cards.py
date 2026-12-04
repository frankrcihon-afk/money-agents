#!/usr/bin/env python3
"""Vertical 720x1280 cards for SumThing Data Short #5 — Python in 30 Seconds Ep 1 (groupby)."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 1280
NAVY = (11, 42, 74)
GREEN = (46, 204, 113)
WHITE = (255, 255, 255)
LIGHT = (200, 214, 226)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def base():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 12], fill=GREEN)
    d.rectangle([0, H - 12, W, H], fill=GREEN)
    return img, d

def centered(d, y, text, fnt, fill=WHITE):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 10

def footer(d):
    d.text((36, H - 70), "SumThing Data", font=font(BOLD, 24), fill=LIGHT)
    t = "Your numbers, explained."
    d.text((W - 36 - d.textlength(t, font=font(REG, 24)), H - 70), t, font=font(REG, 24), fill=LIGHT)

def card(name, kicker, lines, subtitle, title_size=72, sub_lines=None):
    img, d = base()
    y = 430
    y = centered(d, y, kicker, font(BOLD, 30), GREEN)
    y += 36
    for line in lines:
        y = centered(d, y, line, font(BOLD, title_size))
    y += 36
    for line in (sub_lines if sub_lines else [subtitle]):
        y = centered(d, y, line, font(REG, 32), LIGHT)
    footer(d)
    img.save(os.path.join(OUT, name))

# Frame 1 = the payoff (also the thumbnail)
card("hook.png", "PYTHON IN 30 SECONDS  •  EP 1",
     ["STOP LOOPING", "THROUGH ROWS"], "", 76,
     sub_lines=["A for loop over a DataFrame", "is the slow way."])

# Pattern interrupt, halfway
card("interrupt.png", "PYTHON IN 30 SECONDS  •  EP 1",
     ["BUT HERE'S", "THE CATCH..."], "groupby does it in ONE line.", 76)

# Formula card: the one-liner
img, d = base()
y = 330
y = centered(d, y, "THE FIX — ONE LINE", font(BOLD, 30), GREEN)
y += 60
for line in [
    "df.groupby('segment')",
    "  .agg(",
    "    revenue=('price','sum'),",
    "    n=('id','count')",
    "  )",
]:
    w = d.textlength(line, font=font(MONO, 34))
    d.text(((W - w) / 2, y), line, font=font(MONO, 34), fill=WHITE)
    y += 58
y += 40
centered(d, y, "Every segment totaled. No loop.", font(REG, 32), LIGHT)
footer(d)
img.save(os.path.join(OUT, "formula.png"))

# End card: standing CTA
img, d = base()
y = 470
y = centered(d, y, "FOLLOW", font(BOLD, 36), GREEN)
y += 12
y = centered(d, y, "@SumThingData", font(BOLD, 60))
y += 36
y = centered(d, y, "Like & subscribe for", font(REG, 34), LIGHT)
y = centered(d, y, "daily data tips", font(REG, 34), LIGHT)
y += 16
centered(d, y, "Your numbers, explained.", font(BOLD, 28), GREEN)
footer(d)
img.save(os.path.join(OUT, "endcard.png"))

print("cards done:", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
