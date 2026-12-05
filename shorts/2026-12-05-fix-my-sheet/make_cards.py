#!/usr/bin/env python3
"""Vertical 720x1280 cards for SumThing Data Short #6 — Fix My Sheet Ep 1 (cleanup)."""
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
card("hook.png", "FIX MY SHEET  •  EP 1",
     ["THIS", "SPREADSHEET", "IS A MESS"], "", 76,
     sub_lines=["Same customer, three spellings."])

# Pattern interrupt, halfway
card("interrupt.png", "FIX MY SHEET  •  EP 1",
     ["BUT HERE'S", "THE CATCH..."], "Don't fix it by hand.", 76)

# Formula card: the fix
img, d = base()
y = 300
y = centered(d, y, "THE FIX — THREE CLICKS", font(BOLD, 30), GREEN)
y += 60
for line in [
    "=TRIM(A2)  — kill spaces",
    "=PROPER(A2)  — fix case",
    "Data > Remove Duplicates",
]:
    w = d.textlength(line, font=font(MONO, 32))
    d.text(((W - w) / 2, y), line, font=font(MONO, 32), fill=WHITE)
    y += 58
y += 40
centered(d, y, "Clean names. Zero duplicates.", font(REG, 32), LIGHT)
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

# Loop card: last line flows back into the first (no voiceover today — TTS down)
card("loop.png", "FIX MY SHEET  •  EP 1",
     ["...AND THAT'S WHY", "THIS SPREADSHEET", "WAS A MESS."], "", 56)

print("cards done:", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
