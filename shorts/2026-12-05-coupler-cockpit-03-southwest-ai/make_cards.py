#!/usr/bin/env python3
"""Vertical 720x1280 cards for Coupler & Cockpit Ep 3 — Southwest AI plans + trademark filings.
Same navy channel style as Ep 2 (make_cards.py there)."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 1280
NAVY = (11, 42, 74)
NAVY2 = (7, 27, 48)
SKY = (56, 189, 248)
AMBER = (245, 158, 11)
WHITE = (255, 255, 255)
LIGHT = (200, 214, 226)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def base():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 12], fill=SKY)
    d.rectangle([0, H - 12, W, H], fill=SKY)
    return img, d

def centered(d, y, text, fnt, fill=WHITE):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 10

def footer(d):
    d.text((36, H - 70), "Coupler & Cockpit", font=font(BOLD, 24), fill=LIGHT)
    t = "Planes • Trains • Machines"
    d.text((W - 36 - d.textlength(t, font=font(REG, 24)), H - 70), t, font=font(REG, 24), fill=LIGHT)

def fit_size(d, lines, size, limit=684):
    while size > 30 and any(d.textlength(l, font=font(BOLD, size)) > limit for l in lines):
        size -= 2
    return size

def card(name, kicker, lines, sub_lines, title_size=72, amber_lines=()):
    img, d = base()
    title_size = fit_size(d, lines, title_size)
    y = 430
    y = centered(d, y, kicker, font(BOLD, 30), SKY)
    y += 36
    for line in lines:
        y = centered(d, y, line, font(BOLD, title_size), AMBER if line in amber_lines else WHITE)
    y += 36
    for line in sub_lines:
        y = centered(d, y, line, font(REG, 32), LIGHT)
    footer(d)
    img.save(os.path.join(OUT, name))

# ---- Hook card: gradient sky, fuselage windows, the hook up front (Ep 2 style) ----
img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
for yy in range(H):
    t = yy / H
    d.line([(0, yy), (W, yy)], fill=(int(NAVY[0] + (NAVY2[0] - NAVY[0]) * t),
                                     int(NAVY[1] + (NAVY2[1] - NAVY[1]) * t),
                                     int(NAVY[2] + (NAVY2[2] - NAVY[2]) * t)))
d.rectangle([0, 0, W, 12], fill=AMBER)
d.rectangle([0, H - 12, W, H], fill=AMBER)
for i, x in enumerate(range(70, W - 60, 92)):
    d.rounded_rectangle([x, 92, x + 52, 140], radius=20, outline=SKY, width=5)
y = 250
y = centered(d, y, "COUPLER & COCKPIT  •  EP 3", font(BOLD, 30), SKY)
y += 30
hook_lines = ["SOUTHWEST PUT", "AN AIRLINE", "INSIDE", "CHATGPT"]
hs = fit_size(d, hook_lines, 76)
for line in hook_lines:
    y = centered(d, y, line, font(BOLD, hs), AMBER if line == "CHATGPT" else WHITE)
y += 18
centered(d, y, "An airline. Inside a chatbot.", font(REG, 30), LIGHT)
footer(d)
img.save(os.path.join(OUT, "hook.png"))

card("first.png", "FIRST MOVER",
     ["FIRST U.S. AIRLINE", "IN CHATGPT"],
     ["The AI finds your flights —", "you pay on Southwest.com."], 64)

card("interrupt.png", "COUPLER & COCKPIT  •  EP 3",
     ["BUT HERE'S", "THE BIGGER PLAN..."],
     ["This is way bigger than a chatbot."], 72)

card("cloud.png", "THE 2028 MOVE",
     ["EVERYTHING MOVES", "TO THE CLOUD", "BY 2028"],
     ["The entire tech stack —", "to Amazon's cloud."], 66)

card("devs.png", "THE REBUILD CREW",
     ["2,700 DEVELOPERS", "+ AI CODING AGENTS"],
     ["Rebuilding the site", "with AI help."], 58)

card("meltdown.png", "WHY THE RUSH?",
     ["AFTER THE MELTDOWN:", "16,500 FLIGHTS", "CANCELLED"],
     ["The 2022 holiday collapse."], 60, amber_lines=("16,500 FLIGHTS",))

card("tm_pending.png", "MEANWHILE, AT THE USPTO",
     ["NEWEST TRADEMARK", "FILINGS? ALL PENDING"],
     ["Fresh applications —", "none approved yet."], 58)

card("tm_zero.png", "AND THE NAMES?",
     ["ZERO", "AI NAMES"],
     ["Not one. Seriously."], 84, amber_lines=("ZERO",))

card("tm_names.png", "THE PENDING THREE",
     ["HEART STANDARD", "ENTER AIRPLANE MODE", "LOVE IN THE AIR"],
     ["All still pending."], 54)

card("loop.png", "SO WHAT'S THE PRODUCT?",
     ["THE AI IS THE ENGINE.", "THE BRAND IS", "THE PRODUCT."],
     ["Which brings us back to that chatbot..."], 56)

# End card: standing CTA (same as Ep 2)
img, d = base()
y = 470
y = centered(d, y, "FOLLOW", font(BOLD, 36), SKY)
y += 12
y = centered(d, y, "@CouplerAndCockpit", font(BOLD, 48))
y += 36
y = centered(d, y, "Like & subscribe for", font(REG, 34), LIGHT)
y = centered(d, y, "daily planes & trains", font(REG, 34), LIGHT)
y += 16
centered(d, y, "New Shorts every day.", font(BOLD, 28), SKY)
footer(d)
img.save(os.path.join(OUT, "endcard.png"))

print("cards done:", sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
