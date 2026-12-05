#!/usr/bin/env python3
"""Vertical 720x1280 cards for SumThing Sports Ep 1 — Bobby Bonilla Day.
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
# row of basketballs (circle + seams)
for i, x in enumerate(range(88, W - 60, 108)):
    cx, cy, r = x + 26, 116, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ORANGE, width=5)
    d.line([(cx - r, cy), (cx + r, cy)], fill=ORANGE, width=4)
    d.line([(cx, cy - r), (cx, cy + r)], fill=ORANGE, width=4)
    d.arc([cx - r - 14, cy - r, cx + r - 14, cy + r], start=270, end=90, fill=ORANGE, width=4)
    d.arc([cx + r - 38, cy - r, cx + 3 * r - 38, cy + r], start=90, end=270, fill=ORANGE, width=4)
y = 250
y = centered(d, y, "SUMTHING SPORTS  •  EP 1", font(BOLD, 30), SKY)
y += 30
hook_lines = ["HE GETS PAID", "$1.19M", "TO NOT PLAY"]
hs = fit_size(d, hook_lines, 84)
for line in hook_lines:
    y = centered(d, y, line, font(BOLD, hs), ORANGE if line == "$1.19M" else WHITE)
y += 18
centered(d, y, "Bobby Bonilla hasn't played since 2001.", font(REG, 30), LIGHT)
footer(d)
img.save(os.path.join(OUT, "hook.png"))

card("retired.png", "THE PLAYER",
     ["RETIRED", "IN 2001"],
     ["Bobby Bonilla's last game", "was over two decades ago."], 80)

card("july.png", "EVERY SINGLE YEAR",
     ["EVERY JULY 1ST:", "$1,193,248"],
     ["Wired by the Mets.", "Like clockwork."], 76, accent_lines=("$1,193,248",))

card("until.png", "AND IT DOESN'T STOP",
     ["UNTIL", "2035"],
     ["Twenty-five years of payments."], 88, accent_lines=("2035",))

card("interrupt.png", "SUMTHING SPORTS  •  EP 1",
     ["BUT HERE'S", "HOW"],
     ["The deal behind the payday."], 84)

card("owed.png", "BACK IN 2000",
     ["OWED $5.9M", "IN 2000"],
     ["The Mets owed him", "5.9 million dollars."], 76)

card("deferred.png", "THE DEAL",
     ["DEFERRED", "AT 8% INTEREST"],
     ["Don't pay it now. Defer it."], 64, accent_lines=("AT 8% INTEREST",))

card("became.png", "25 YEARS OF COMPOUNDING",
     ["$5.9M BECAME", "~$30M"],
     ["Interest did the heavy lifting."], 72, accent_lines=("~$30M",))

card("madoff.png", "WHERE THE OWNERS PUT IT",
     ["THE OWNERS INVESTED", "WITH MADOFF"],
     ["They expected even", "bigger returns elsewhere."], 54, accent_lines=("WITH MADOFF",))

card("loop.png", "FULL CIRCLE",
     ["PAID LIKE A STAR", "EVERY JULY 1ST"],
     ["Retired for two decades...", "which brings us back to July 1st."], 58)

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
