#!/usr/bin/env python3
"""Vertical 720x1280 cards for SumThing Sports Ep 2 — Ohtani's $700M contract.
Fleet style (Coupler & Cockpit pipeline) re-skinned: deep navy, ORANGE accents."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 1280
NAVY = (10, 26, 54)
NAVY2 = (6, 16, 36)
SKY = (125, 211, 252)
ORANGE = (249, 115, 22)
WHITE = (255, 255, 255)
LIGHT = (203, 213, 225)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def base():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 12], fill=ORANGE)
    d.rectangle([0, H - 12, W, H], fill=ORANGE)
    return img, d

def centered(d, y, text, fnt, fill=WHITE):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 10

def footer(d):
    d.text((36, H - 70), "SumThing Sports", font=font(BOLD, 24), fill=LIGHT)
    t = "Athletes • Money • Records"
    d.text((W - 36 - d.textlength(t, font=font(REG, 24)), H - 70), t, font=font(REG, 24), fill=LIGHT)

def fit_size(d, lines, size, limit=684):
    while size > 30 and any(d.textlength(l, font=font(BOLD, size)) > limit for l in lines):
        size -= 2
    return size

def card(name, kicker, lines, sub_lines, title_size=72, accent_lines=()):
    img, d = base()
    title_size = fit_size(d, lines, title_size)
    y = 430
    y = centered(d, y, kicker, font(BOLD, 30), SKY)
    y += 36
    for line in lines:
        y = centered(d, y, line, font(BOLD, title_size), ORANGE if line in accent_lines else WHITE)
    y += 36
    for line in sub_lines:
        y = centered(d, y, line, font(REG, 32), LIGHT)
    footer(d)
    img.save(os.path.join(OUT, name))

# ---- Hook card: gradient, basketball row, hook up front ----
img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
for yy in range(H):
    t = yy / H
    d.line([(0, yy), (W, yy)], fill=(int(NAVY[0] + (NAVY2[0] - NAVY[0]) * t),
                                     int(NAVY[1] + (NAVY2[1] - NAVY[1]) * t),
                                     int(NAVY[2] + (NAVY2[2] - NAVY[2]) * t)))
d.rectangle([0, 0, W, 12], fill=ORANGE)
d.rectangle([0, H - 12, W, H], fill=ORANGE)
for i, x in enumerate(range(88, W - 60, 108)):
    cx, cy, r = x + 26, 116, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ORANGE, width=5)
    d.line([(cx - r, cy), (cx + r, cy)], fill=ORANGE, width=4)
    d.line([(cx, cy - r), (cx, cy + r)], fill=ORANGE, width=4)
    d.arc([cx - r - 14, cy - r, cx + r - 14, cy + r], start=270, end=90, fill=ORANGE, width=4)
    d.arc([cx + r - 38, cy - r, cx + 3 * r - 38, cy + r], start=90, end=270, fill=ORANGE, width=4)
y = 250
y = centered(d, y, "SUMTHING SPORTS  •  EP 2", font(BOLD, 30), SKY)
y += 30
hook_lines = ["A $700M", "CONTRACT"]
hs = fit_size(d, hook_lines, 96)
for line in hook_lines:
    y = centered(d, y, line, font(BOLD, hs), ORANGE if line == "A $700M" else WHITE)
y += 18
centered(d, y, "Shohei Ohtani. The biggest deal in sports.", font(REG, 30), LIGHT)
footer(d)
img.save(os.path.join(OUT, "hook.png"))

card("paycheck.png", "BUT HIS PAYCHECK THIS YEAR?",
     ["JUST", "$2M"],
     ["Two million. That's it."], 96, accent_lines=("$2M",))

card("interrupt.png", "SUMTHING SPORTS  •  EP 2",
     ["THE WILDEST STRUCTURE", "IN SPORTS"],
     ["Here's how it works."], 52)

card("deferred.png", "THE STRUCTURE",
     ["$680M", "DEFERRED"],
     ["Of the 700 million —", "pushed years into the future."], 84, accent_lines=("$680M",))

card("later.png", "THE BACK END",
     ["$68M A YEAR,", "2034–2043"],
     ["Long after this deal ends."], 72, accent_lines=("2034–2043",))

card("dodgers.png", "WHY DO IT?",
     ["FREES THE DODGERS", "TO SPEND NOW"],
     ["More stars on the roster today."], 56)

card("math.png", "STILL NOT BAD",
     ["BUT DO", "THE MATH"],
     ["Even 2 million adds up fast."], 80)

card("perday.png", "AT $2M A YEAR",
     ["$5,479", "A DAY"],
     ["Every single day of the year."], 88, accent_lines=("$5,479",))

card("perhour.png", "AROUND THE CLOCK",
     ["$228 AN HOUR,", "EVEN ASLEEP"],
     ["Every hour. Even while he sleeps."], 60, accent_lines=("$228 AN HOUR,",))

card("laterday.png", "WHEN THE DEFERRED MONEY STARTS",
     ["LATER:", "$186,000 A DAY"],
     ["From the 68-million-dollar years."], 66, accent_lines=("$186,000 A DAY",))

card("loop.png", "FULL CIRCLE",
     ["ONE CONTRACT.", "TWO CAREERS."],
     ["Which brings us back", "to the signing..."], 64)

# End card: standing CTA
img, d = base()
y = 470
y = centered(d, y, "FOLLOW", font(BOLD, 36), SKY)
y += 12
y = centered(d, y, "@SumThingSports", font(BOLD, 52))
y += 36
y = centered(d, y, "Like & subscribe for", font(REG, 34), LIGHT)
y = centered(d, y, "daily athlete stories", font(REG, 34), LIGHT)
y += 16
centered(d, y, "New Shorts every day.", font(BOLD, 28), SKY)
footer(d)
img.save(os.path.join(OUT, "endcard.png"))

print("cards done:", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
