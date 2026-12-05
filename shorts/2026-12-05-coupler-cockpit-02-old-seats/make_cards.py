#!/usr/bin/env python3
"""Vertical 720x1280 cards for Coupler & Cockpit Short #2 — Where old airplane seats end up."""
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
STEEL = (71, 96, 122)
SEAT = (38, 78, 120)
SEAT_DARK = (25, 55, 88)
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

def card(name, kicker, lines, sub_lines, title_size=72):
    img, d = base()
    y = 430
    y = centered(d, y, kicker, font(BOLD, 30), SKY)
    y += 36
    for line in lines:
        y = centered(d, y, line, font(BOLD, title_size))
    y += 36
    for line in sub_lines:
        y = centered(d, y, line, font(REG, 32), LIGHT)
    footer(d)
    img.save(os.path.join(OUT, name))

def draw_seat(d, x, y, w, h, tone=SEAT):
    # Headrest + seat back + cushion, drawn as a simple bold pictogram.
    d.rounded_rectangle([x + w * 0.22, y, x + w * 0.78, y + h * 0.22], radius=18, fill=tone)
    d.rounded_rectangle([x, y + h * 0.16, x + w, y + h * 0.78], radius=26, fill=tone)
    d.rounded_rectangle([x + w * 0.10, y + h * 0.30, x + w * 0.90, y + h * 0.66], radius=18, outline=(140, 175, 205), width=4)
    d.rounded_rectangle([x - 8, y + h * 0.74, x + w + 8, y + h * 0.92], radius=16, fill=SEAT_DARK)

# ---- Hook card: gradient sky, boneyard rows of seats, the question up front ----
img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
for yy in range(H):
    t = yy / H
    d.line([(0, yy), (W, yy)], fill=(int(NAVY[0] + (NAVY2[0] - NAVY[0]) * t),
                                     int(NAVY[1] + (NAVY2[1] - NAVY[1]) * t),
                                     int(NAVY[2] + (NAVY2[2] - NAVY[2]) * t)))
d.rectangle([0, 0, W, 12], fill=AMBER)
d.rectangle([0, H - 12, W, H], fill=AMBER)
# Fuselage windows strip near the top
for i, x in enumerate(range(70, W - 60, 92)):
    d.rounded_rectangle([x, 92, x + 52, 140], radius=20, outline=SKY, width=5)
y = 250
y = centered(d, y, "COUPLER & COCKPIT  •  EP 2", font(BOLD, 30), SKY)
y += 30
for line in ["WHERE DO", "AIRPLANE SEATS", "GO TO DIE?"]:
    y = centered(d, y, line, font(BOLD, 74), AMBER if line == "GO TO DIE?" else WHITE)
y += 18
centered(d, y, "The answer is weirder than the boneyard.", font(REG, 30), LIGHT)
# Rows of retired seats along the bottom (boneyard feel)
for row, (ry, rw, rh, tone) in enumerate([(880, 118, 190, STEEL), (985, 140, 225, SEAT_DARK), (1110, 168, 260, SEAT)]):
    xs = [60, 245, 430] if row < 2 else [36, 258, 480]
    for x in xs:
        draw_seat(d, x, ry, rw, rh, tone)
d.rectangle([0, 1196, W, 1268], fill=NAVY2)  # clean band so the footer stays readable over the seats
footer(d)
img.save(os.path.join(OUT, "hook.png"))

card("rescued.png", "FIRST STOP",
     ["RESCUED &", "REFURBISHED"],
     ["Bought cheap. Re-skinned.", "Flying again on smaller carriers."], 72)

card("interrupt.png", "COUPLER & COCKPIT  •  EP 2",
     ["BUT HERE'S", "THE WEIRD PART..."],
     ["First-class seats escape the airport."], 72)

card("home.png", "FIRST-CLASS AFTERLIFE",
     ["HOME THEATERS", "& RESTAURANTS"],
     ["Plus offices with", "serious legroom."], 66)

card("sim.png", "NO FAKES ALLOWED",
     ["REAL SEATS.", "REAL SIMULATORS."],
     ["Flight simulators use the real thing."], 62)

card("shredded.png", "THE WORN-OUT REST?",
     ["SHREDDED &", "RECYCLED"],
     ["Leather • Foam • Aluminum", "Nothing just gets thrown away."], 72)

card("loop.png", "SO PICTURE THIS",
     ["YOUR OLD SEAT", "COULD BE A COUCH", "RIGHT NOW..."],
     ["Which is why it never really dies."], 62)

# End card: standing CTA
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
