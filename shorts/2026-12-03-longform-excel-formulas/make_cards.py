#!/usr/bin/env python3
"""Build title/formula cards for the SumThing Data long-form #1 (navy + green theme)."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1280, 720
NAVY = (11, 42, 74)
NAVY2 = (16, 58, 100)
GREEN = (46, 204, 113)
WHITE = (255, 255, 255)
LIGHT = (200, 214, 226)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def base():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=GREEN)
    d.rectangle([0, H - 10, W, H], fill=GREEN)
    return img, d


def centered(d, y, text, fnt, fill=WHITE):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 8


def card(name, kicker, title, subtitle, title_size=84):
    img, d = base()
    y = 150
    y = centered(d, y, kicker, font(BOLD, 34), GREEN)
    y += 30
    for line in title:
        y = centered(d, y, line, font(BOLD, title_size))
    y += 30
    centered(d, y, subtitle, font(REG, 36), LIGHT)
    d.text((40, H - 64), "SumThing Data", font=font(BOLD, 26), fill=LIGHT)
    d.text((W - 40 - d.textlength("Your numbers, explained.", font=font(REG, 26)), H - 64),
           "Your numbers, explained.", font=font(REG, 26), fill=LIGHT)
    img.save(os.path.join(OUT, name))


card("hook.png", "SUMTHING DATA  •  EXCEL FORMULAS FIELD GUIDE",
     ["6 Excel Formulas", "That Do 90% of the Work"],
     "The full walkthrough — every group, shown step by step")

card("card1.png", "1  •  LOOKUPS", ["XLOOKUP"], "Stop using VLOOKUP")
card("card2.png", "2  •  CONDITIONAL SUMS", ["SUMIFS"], "Add only the rows that match")
card("card3.png", "3  •  MESSY TEXT", ["TEXTSPLIT  +  TRIM"], "Clean text in, clean analysis out")
card("card4.png", "4  •  DATES", ["EOMONTH  +  NETWORKDAYS"], "Month-ends and working days, done")
card("card5.png", "5  •  LOGIC", ["IFERROR  +  IFS"], "Errors handled, nested IFs gone")
card("card6.png", "6  •  DYNAMIC ARRAYS", ["FILTER  +  UNIQUE"], "Lists that update themselves")

# Formula card for the dates section (clip 4 failed to generate; text card instead)
img, d = base()
y = 90
y = centered(d, y, "4  •  DATES — THE FORMULAS", font(BOLD, 34), GREEN)
y += 50
for formula, desc in [
    ("=EOMONTH(A2, 0)", "last day of the month — month-end reporting"),
    ("=NETWORKDAYS(A2, B2)", "working days between two dates, weekends skipped"),
]:
    w = d.textlength(formula, font=font(MONO, 44))
    d.text(((W - w) / 2, y), formula, font=font(MONO, 44), fill=WHITE)
    y += 62
    y = centered(d, y, desc, font(REG, 32), LIGHT)
    y += 46
d.text((40, H - 64), "SumThing Data", font=font(BOLD, 26), fill=LIGHT)
d.text((W - 40 - d.textlength("Your numbers, explained.", font=font(REG, 26)), H - 64),
       "Your numbers, explained.", font=font(REG, 26), fill=LIGHT)
img.save(os.path.join(OUT, "formula4.png"))

# Recap card: all six
img, d = base()
y = 70
y = centered(d, y, "QUICK RECAP — THE SIX", font(BOLD, 34), GREEN)
y += 26
rows = [
    ("XLOOKUP", "look it up"),
    ("SUMIFS", "add with conditions"),
    ("TEXTSPLIT  +  TRIM", "clean messy text"),
    ("EOMONTH  +  NETWORKDAYS", "month-ends & working days"),
    ("IFERROR  +  IFS", "handle errors, ditch nested IFs"),
    ("FILTER  +  UNIQUE", "live, self-updating lists"),
]
for name, desc in rows:
    d.text((120, y), name, font=font(BOLD, 32), fill=WHITE)
    d.text((700, y + 2), desc, font=font(REG, 30), fill=LIGHT)
    y += 62
d.text((40, H - 64), "SumThing Data", font=font(BOLD, 26), fill=LIGHT)
d.text((W - 40 - d.textlength("Your numbers, explained.", font=font(REG, 26)), H - 64),
       "Your numbers, explained.", font=font(REG, 26), fill=LIGHT)
img.save(os.path.join(OUT, "recap.png"))

# End card: standing CTA
img, d = base()
y = 190
y = centered(d, y, "FOLLOW", font(BOLD, 40), GREEN)
y += 10
y = centered(d, y, "@SumThingData", font(BOLD, 96))
y += 30
y = centered(d, y, "Like & subscribe for daily data tips", font(REG, 38), LIGHT)
y += 12
centered(d, y, "Your numbers, explained.", font(BOLD, 30), GREEN)
img.save(os.path.join(OUT, "endcard.png"))

print("cards done:", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
