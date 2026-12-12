#!/usr/bin/env python3
"""Coupler & Cockpit merch design builder.

Builds print-ready transparent PNGs (4500x5400 apparel front/back,
4500x2025 mug wrap, 3000x3000 sticker) to Spring (Teespring) specs;
same files work on Fourthwall/Amaze. Front = design, back = @CouplerAndCockpit.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.join(BASE, "designs")
PREVIEWS = os.path.join(BASE, "previews")
LOGO_SRC = os.path.expanduser("~/workspace/imagine_media/coupler-cockpit-logo.png")

NAVY = (14, 20, 32, 255)        # SumThing navy #0e1420
ORANGE = (245, 130, 31, 255)    # logo orange
BLUE = (62, 140, 196, 255)      # propeller blue, brightened for print
GREEN = (34, 197, 94, 255)      # SumThing green accent
WHITE = (255, 255, 255, 255)
YELLOW = (250, 204, 21, 255)

FONT_BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
FONT_XBOLD = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

W, H = 4500, 5400  # apparel print canvas (Spring spec, 300 DPI)


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, max_w, start=900):
    size = start
    while size > 40:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 20
    return font(path, 40)


def center_text(draw, cx, y, text, f, fill, stroke=0, stroke_fill=None, tracking=0):
    if tracking:
        widths = [draw.textlength(c, font=f) for c in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = cx - total / 2
        for c, wch in zip(text, widths):
            draw.text((x, y), c, font=f, fill=fill, stroke_width=stroke,
                      stroke_fill=stroke_fill)
            x += wch + tracking
        return total
    w = draw.textlength(text, font=f)
    draw.text((cx - w / 2, y), text, font=f, fill=fill, stroke_width=stroke,
              stroke_fill=stroke_fill)
    return w


def text_h(draw, text, f):
    bbox = draw.textbbox((0, 0), text, font=f)
    return bbox[3] - bbox[1]


# ---------------------------------------------------------------- logo prep
def extract_logo():
    """Remove the solid navy background from the channel logo -> transparent PNG."""
    im = Image.open(LOGO_SRC).convert("RGB")
    px = im.load()
    corners = [px[5, 5], px[im.width - 6, 5], px[5, im.height - 6],
               px[im.width - 6, im.height - 6]]
    bg = tuple(sum(c[i] for c in corners) // 4 for i in range(3))
    print("logo bg sampled:", bg)
    out = Image.new("RGBA", im.size)
    opx = out.load()
    lo, hi = 28.0, 90.0  # distance ramp for alpha
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            d = math.sqrt((r - bg[0]) ** 2 + (g - bg[1]) ** 2 + (b - bg[2]) ** 2)
            if d <= lo:
                opx[x, y] = (r, g, b, 0)
            elif d >= hi:
                opx[x, y] = (r, g, b, 255)
            else:
                a = int(255 * (d - lo) / (hi - lo))
                # decontaminate: push color away from bg to kill navy fringe
                t = a / 255.0
                nr = min(255, max(0, int(bg[0] + (r - bg[0]) / max(t, 0.15))))
                ng = min(255, max(0, int(bg[1] + (g - bg[1]) / max(t, 0.15))))
                nb = min(255, max(0, int(bg[2] + (b - bg[2]) / max(t, 0.15))))
                opx[x, y] = (nr, ng, nb, a)
    bbox = out.getbbox()
    out = out.crop(bbox)
    # upscale 2x with Lanczos for print smoothness (source is 1600px)
    out = out.resize((out.width * 2, out.height * 2), Image.LANCZOS)
    path = os.path.join(DESIGNS, "coupler-cockpit-logo-transparent.png")
    out.save(path)
    print("transparent logo:", out.size, "->", path)
    return out


def paste_center(canvas, img, cx, top, target_w):
    scale = target_w / img.width
    resized = img.resize((target_w, int(img.height * scale)), Image.LANCZOS)
    canvas.alpha_composite(resized, (int(cx - target_w / 2), int(top)))
    return resized.height


# ---------------------------------------------------------------- icons
def draw_plane(draw, cx, cy, size, color):
    """Top-view airplane silhouette pointing up."""
    s = size / 2
    # fuselage
    draw.ellipse([cx - 0.11 * s, cy - s, cx + 0.11 * s, cy + 0.85 * s], fill=color)
    # main wings (swept)
    draw.polygon([(cx - 0.08 * s, cy - 0.05 * s), (cx - s, cy + 0.42 * s),
                  (cx - s, cy + 0.62 * s), (cx - 0.08 * s, cy + 0.38 * s)], fill=color)
    draw.polygon([(cx + 0.08 * s, cy - 0.05 * s), (cx + s, cy + 0.42 * s),
                  (cx + s, cy + 0.62 * s), (cx + 0.08 * s, cy + 0.38 * s)], fill=color)
    # tail wings
    draw.polygon([(cx - 0.06 * s, cy + 0.62 * s), (cx - 0.42 * s, cy + 0.88 * s),
                  (cx - 0.42 * s, cy + 1.0 * s), (cx - 0.06 * s, cy + 0.85 * s)], fill=color)
    draw.polygon([(cx + 0.06 * s, cy + 0.62 * s), (cx + 0.42 * s, cy + 0.88 * s),
                  (cx + 0.42 * s, cy + 1.0 * s), (cx + 0.06 * s, cy + 0.85 * s)], fill=color)


def draw_train_front(draw, cx, cy, size, body, accent, dark):
    """Front view of a locomotive."""
    w, h = size, size * 1.05
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    r = int(w * 0.14)
    draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=body)
    # windshield
    draw.rounded_rectangle([x0 + w * 0.12, y0 + h * 0.10, x1 - w * 0.12, y0 + h * 0.38],
                           radius=int(w * 0.08), fill=dark)
    draw.rectangle([cx - w * 0.015, y0 + h * 0.10, cx + w * 0.015, y0 + h * 0.38], fill=body)
    # stripe
    draw.rectangle([x0, y0 + h * 0.52, x1, y0 + h * 0.62], fill=accent)
    # headlights
    for fx in (0.22, 0.78):
        lx, ly, lr = x0 + w * fx, y0 + h * 0.74, w * 0.085
        draw.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=YELLOW)
    # center light
    lr = w * 0.07
    draw.ellipse([cx - lr, y0 + h * 0.44 - lr, cx + lr, y0 + h * 0.44 + lr], fill=YELLOW)
    # cowcatcher / plow
    draw.polygon([(x0 + w * 0.06, y1), (x1 - w * 0.06, y1), (cx, y1 + h * 0.16)], fill=accent)
    # rails
    for fx in (0.30, 0.70):
        rx = x0 + w * fx
        draw.line([rx, y1 + h * 0.10, rx - w * 0.10, y1 + h * 0.34], fill=accent, width=int(w * 0.045))
        draw.line([rx, y1 + h * 0.10, rx + w * 0.10, y1 + h * 0.34], fill=accent, width=int(w * 0.045))


def draw_train_side(draw, x, y, length, height, body, accent, dark):
    """Side-view locomotive + one car, facing right. (x,y) = top-left of loco."""
    loco_w = length * 0.58
    # car
    car_x = x + loco_w + length * 0.03
    car_w = length - loco_w - length * 0.03
    draw.rounded_rectangle([car_x, y + height * 0.12, car_x + car_w, y + height * 0.78],
                           radius=int(height * 0.08), fill=accent)
    for i in range(3):
        wx = car_x + car_w * (0.12 + i * 0.30)
        draw.rounded_rectangle([wx, y + height * 0.26, wx + car_w * 0.20, y + height * 0.52],
                               radius=int(height * 0.05), fill=dark)
    # loco body
    draw.rounded_rectangle([x, y + height * 0.05, x + loco_w, y + height * 0.78],
                           radius=int(height * 0.08), fill=body)
    # cab window (front = right)
    draw.rounded_rectangle([x + loco_w * 0.72, y + height * 0.16,
                            x + loco_w * 0.94, y + height * 0.46],
                           radius=int(height * 0.05), fill=dark)
    # stripe + nose light
    draw.rectangle([x, y + height * 0.56, x + loco_w, y + height * 0.66], fill=accent)
    lr = height * 0.07
    draw.ellipse([x + loco_w - lr * 1.4, y + height * 0.44 - lr,
                  x + loco_w + lr * 0.6, y + height * 0.44 + lr], fill=YELLOW)
    # wheels
    for fx in (0.14, 0.38, 0.62, 0.86):
        wx, wr = x + loco_w * fx, height * 0.13
        draw.ellipse([wx - wr, y + height * 0.78 - wr * 0.4, wx + wr, y + height * 0.78 + wr * 1.6],
                     fill=dark)
    for fx in (0.25, 0.75):
        wx, wr = car_x + car_w * fx, height * 0.13
        draw.ellipse([wx - wr, y + height * 0.78 - wr * 0.4, wx + wr, y + height * 0.78 + wr * 1.6],
                     fill=dark)


def logo_strip(canvas, logo, y, logo_w=620):
    """Small logo + channel name lockup centered at y (top). Returns bottom y."""
    draw = ImageDraw.Draw(canvas)
    h = paste_center(canvas, logo, W // 2, y, logo_w)
    f = fit_font(draw, "COUPLER & COCKPIT", FONT_XBOLD, 2400, start=300)
    ty = y + h + 40
    center_text(draw, W // 2, ty, "COUPLER & COCKPIT", f, WHITE, tracking=30)
    return ty + text_h(draw, "COUPLER & COCKPIT", f)


# ---------------------------------------------------------------- fronts
def front_logo(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, logo, W // 2, 300, 2350)
    y = 300 + h + 170
    f1 = fit_font(d, "COUPLER", FONT_BLACK, 4000, start=860)
    center_text(d, W // 2, y, "COUPLER", f1, WHITE, tracking=10)
    y += text_h(d, "COUPLER", f1) + 60
    f2 = fit_font(d, "& COCKPIT", FONT_BLACK, 4000, start=860)
    center_text(d, W // 2, y, "& COCKPIT", f2, ORANGE, tracking=10)
    y += text_h(d, "& COCKPIT", f2) + 300
    # green rule with plane/train dots
    d.rectangle([W // 2 - 1300, y, W // 2 + 1300, y + 26], fill=GREEN)
    y += 110
    f3 = fit_font(d, "PLANES • TRAINS • BIG NUMBERS", FONT_XBOLD, 3800, start=330)
    center_text(d, W // 2, y, "PLANES • TRAINS • BIG NUMBERS", f3, GREEN, tracking=26)
    return c


def front_clear_to_cross(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f1 = fit_font(d, "CLEAR TO", FONT_BLACK, 3900, start=900)
    center_text(d, W // 2, 300, "CLEAR TO", f1, WHITE, tracking=16)
    y = 300 + text_h(d, "CLEAR TO", f1) + 40
    f2 = fit_font(d, "CROSS", FONT_BLACK, 3900, start=1250)
    center_text(d, W // 2, y, "CROSS", f2, ORANGE, tracking=30)
    y += text_h(d, "CROSS", f2) + 180
    # runway in perspective with train crossing it
    rw_top, rw_bot = y, y + 1500
    cx = W // 2
    d.polygon([(cx - 620, rw_top), (cx + 620, rw_top),
               (cx + 1750, rw_bot), (cx - 1750, rw_bot)], fill=(38, 48, 66, 255))
    # threshold stripes
    for i in range(-2, 3):
        sx = cx + i * 230
        d.polygon([(sx - 62, rw_top + 40), (sx + 62, rw_top + 40),
                   (sx + 92, rw_top + 330), (sx - 92, rw_top + 330)], fill=WHITE)
    # centerline dashes
    for i, t in enumerate((0.34, 0.55, 0.78)):
        dy = rw_top + (rw_bot - rw_top) * t
        dw = 60 + i * 55
        dh = 130 + i * 90
        d.rectangle([cx - dw / 2, dy, cx + dw / 2, dy + dh], fill=YELLOW)
    # edge lines
    d.line([cx - 620, rw_top, cx - 1750, rw_bot], fill=WHITE, width=34)
    d.line([cx + 620, rw_top, cx + 1750, rw_bot], fill=WHITE, width=34)
    # train crossing horizontally over the runway
    draw_train_side(d, 420, rw_top + 560, 3660, 760, ORANGE, BLUE, NAVY)
    # plane above runway vanishing point
    draw_plane(d, cx, rw_top - 60, 560, BLUE)
    y = rw_bot + 150
    f3 = fit_font(d, "YES, THE TRAIN REALLY CROSSES THE RUNWAY", FONT_XBOLD, 3950, start=300)
    center_text(d, W // 2, y, "YES, THE TRAIN REALLY CROSSES THE RUNWAY", f3, GREEN, tracking=8)
    logo_strip(c, logo, y + 330)
    return c


def front_plane_vs_train(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # PLANE side (top)
    f1 = fit_font(d, "PLANE", FONT_BLACK, 3000, start=900)
    center_text(d, W // 2, 260, "PLANE", f1, BLUE, tracking=40)
    draw_plane(d, W // 2, 1620, 1250, BLUE)
    # VS badge
    cy = 2520
    d.ellipse([W // 2 - 430, cy - 430, W // 2 + 430, cy + 430], fill=ORANGE)
    fvs = font(FONT_BLACK, 560)
    bbox = d.textbbox((0, 0), "VS", font=fvs)
    d.text((W // 2 - (bbox[2] - bbox[0]) / 2 - bbox[0],
            cy - (bbox[3] - bbox[1]) / 2 - bbox[1]), "VS", font=fvs, fill=NAVY)
    # divider lines
    d.rectangle([350, cy - 16, W // 2 - 560, cy + 16], fill=GREEN)
    d.rectangle([W // 2 + 560, cy - 16, W - 350, cy + 16], fill=GREEN)
    # TRAIN side (bottom)
    draw_train_front(d, W // 2, 3560, 1150, ORANGE, BLUE, NAVY)
    f2 = fit_font(d, "TRAIN", FONT_BLACK, 3000, start=900)
    center_text(d, W // 2, 4080, "TRAIN", f2, ORANGE, tracking=40)
    logo_strip(c, logo, 4760, logo_w=320)
    return c


def front_126_million(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f1 = fit_font(d, "1.26", FONT_BLACK, 3800, start=1320)
    center_text(d, W // 2, 260, "1.26", f1, WHITE)
    y = 260 + text_h(d, "1.26", f1) + 190
    f2 = fit_font(d, "MILLION", FONT_BLACK, 3950, start=1050)
    center_text(d, W // 2, y, "MILLION", f2, ORANGE, tracking=24)
    y += text_h(d, "MILLION", f2) + 240
    f3 = fit_font(d, "PEOPLE TOOK THE TRAIN", FONT_XBOLD, 3900, start=430)
    center_text(d, W // 2, y, "PEOPLE TOOK THE TRAIN", f3, WHITE, tracking=14)
    y += text_h(d, "PEOPLE TOOK THE TRAIN", f3) + 60
    f4 = fit_font(d, "FOR THANKSGIVING", FONT_XBOLD, 3900, start=430)
    center_text(d, W // 2, y, "FOR THANKSGIVING", f4, GREEN, tracking=14)
    y += text_h(d, "FOR THANKSGIVING", f4) + 200
    draw_train_side(d, 520, y, 3460, 720, ORANGE, BLUE, NAVY)
    # track line
    ty = y + 720 * 0.98
    d.rectangle([350, ty, W - 350, ty + 30], fill=BLUE)
    for i in range(9):
        tx = 480 + i * 440
        d.rectangle([tx, ty + 52, tx + 200, ty + 92], fill=BLUE)
    logo_strip(c, logo, ty + 260)
    return c


def front_brake(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # crossbuck sign
    cx, cy = W // 2, 1050
    blade_w, blade_h = 2300, 330
    for angle in (32, -32):
        blade = Image.new("RGBA", (blade_w, blade_h), (0, 0, 0, 0))
        bd = ImageDraw.Draw(blade)
        bd.rounded_rectangle([0, 0, blade_w, blade_h], radius=90, fill=WHITE)
        bd.rounded_rectangle([26, 26, blade_w - 26, blade_h - 26], radius=70,
                             outline=NAVY, width=26)
        rot = blade.rotate(angle, expand=True, resample=Image.BICUBIC)
        c.alpha_composite(rot, (cx - rot.width // 2, cy - rot.height // 2))
    d = ImageDraw.Draw(c)
    # signal lights under crossbuck
    for dx in (-330, 330):
        d.ellipse([cx + dx - 185, cy + 560, cx + dx + 185, cy + 930], fill=NAVY)
        d.ellipse([cx + dx - 135, cy + 610, cx + dx + 135, cy + 880], fill=(220, 38, 38, 255))
    d.rectangle([cx - 55, cy + 430, cx + 55, cy + 1080], fill=BLUE)
    y = cy + 1250
    f1 = fit_font(d, "I BRAKE FOR", FONT_BLACK, 3900, start=760)
    center_text(d, W // 2, y, "I BRAKE FOR", f1, WHITE, tracking=18)
    y += text_h(d, "I BRAKE FOR", f1) + 50
    f2 = fit_font(d, "RUNWAY", FONT_BLACK, 3900, start=980)
    center_text(d, W // 2, y, "RUNWAY", f2, ORANGE, tracking=24)
    y += text_h(d, "RUNWAY", f2) + 50
    f3 = fit_font(d, "CROSSINGS", FONT_BLACK, 3900, start=980)
    center_text(d, W // 2, y, "CROSSINGS", f3, BLUE, tracking=24)
    y += text_h(d, "CROSSINGS", f3) + 240
    logo_strip(c, logo, y)
    return c


# ---------------------------------------------------------------- back
def back_handle(logo):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, logo, W // 2, 650, 1900)
    y = 650 + h + 220
    # @ in orange + handle in white, fitted as one line
    text = "@CouplerAndCockpit"
    f = fit_font(d, text, FONT_BLACK, 4050, start=620)
    total = d.textlength(text, font=f)
    x = W // 2 - total / 2
    d.text((x, y), "@", font=f, fill=ORANGE)
    d.text((x + d.textlength("@", font=f), y), "CouplerAndCockpit", font=f, fill=WHITE)
    y += text_h(d, text, f) + 150
    d.rectangle([W // 2 - 1150, y, W // 2 + 1150, y + 24], fill=GREEN)
    y += 105
    f2 = fit_font(d, "PLANES • TRAINS • BIG NUMBERS", FONT_XBOLD, 3600, start=300)
    center_text(d, W // 2, y, "PLANES • TRAINS • BIG NUMBERS", f2, GREEN, tracking=24)
    return c


# ---------------------------------------------------------------- mug/sticker
def mug_wrap(logo):
    mw, mh = 4500, 2025
    c = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # left: logo; center: CLEAR TO CROSS; right: handle + tagline (white mug -> navy text)
    paste_center(c, logo, 780, 240, 1250)
    f1 = fit_font(d, "CLEAR TO", FONT_BLACK, 1900, start=560)
    center_text(d, 2350, 330, "CLEAR TO", f1, NAVY, tracking=10)
    f2 = fit_font(d, "CROSS", FONT_BLACK, 1900, start=760)
    center_text(d, 2350, 330 + text_h(d, "CLEAR TO", f1) + 30, "CROSS", f2, ORANGE, tracking=26)
    draw_plane(d, 2350, 1620, 430, BLUE)
    # right block
    f3 = fit_font(d, "@Coupler", FONT_BLACK, 1120, start=320)
    center_text(d, 3840, 560, "@Coupler", f3, NAVY)
    f4 = fit_font(d, "AndCockpit", FONT_BLACK, 1120, start=320)
    center_text(d, 3840, 560 + text_h(d, "@Coupler", f3) + 26, "AndCockpit", f4, NAVY)
    f5 = fit_font(d, "PLANES • TRAINS", FONT_XBOLD, 1100, start=200)
    center_text(d, 3840, 1330, "PLANES • TRAINS", f5, GREEN, tracking=8)
    return c


def sticker(logo):
    s = 3000
    c = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.ellipse([30, 30, s - 30, s - 30], fill=WHITE)          # die-cut border
    d.ellipse([150, 150, s - 150, s - 150], fill=NAVY)       # badge
    d.ellipse([150, 150, s - 150, s - 150], outline=GREEN, width=18)
    paste_center(c, logo, s // 2, 430, 1650)
    d = ImageDraw.Draw(c)
    f1 = fit_font(d, "COUPLER & COCKPIT", FONT_BLACK, 2250, start=330)
    center_text(d, s // 2, 2080, "COUPLER & COCKPIT", f1, WHITE, tracking=6)
    f2 = fit_font(d, "@CouplerAndCockpit", FONT_XBOLD, 2050, start=250)
    center_text(d, s // 2, 2080 + text_h(d, "COUPLER & COCKPIT", f1) + 55,
                "@CouplerAndCockpit", f2, ORANGE)
    return c


# ---------------------------------------------------------------- previews
def preview_sheet(name, img, backgrounds):
    tiles = []
    for bg_name, bg in backgrounds:
        tile = Image.new("RGBA", (900, 1080), bg)
        thumb = img.copy()
        thumb.thumbnail((820, 1000), Image.LANCZOS)
        tile.alpha_composite(thumb, ((900 - thumb.width) // 2, (1080 - thumb.height) // 2))
        td = ImageDraw.Draw(tile)
        td.rectangle([0, 1030, 900, 1080], fill=(0, 0, 0, 255))
        td.text((24, 1040), f"{name} on {bg_name}", font=font(FONT_BOLD, 34), fill=WHITE)
        tiles.append(tile)
    sheet = Image.new("RGBA", (900 * len(tiles), 1080), (0, 0, 0, 255))
    for i, t in enumerate(tiles):
        sheet.alpha_composite(t, (i * 900, 0))
    sheet.convert("RGB").save(os.path.join(PREVIEWS, f"preview-{name}.jpg"), quality=88)


def main():
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(PREVIEWS, exist_ok=True)
    logo = extract_logo()

    fronts = {
        "logo": front_logo(logo),
        "clear-to-cross": front_clear_to_cross(logo),
        "plane-vs-train": front_plane_vs_train(logo),
        "126-million": front_126_million(logo),
        "brake-for-crossings": front_brake(logo),
    }
    back = back_handle(logo)
    backgrounds = [("navy", NAVY), ("black", (10, 10, 10, 255)), ("white", WHITE)]

    for name, img in fronts.items():
        img.save(os.path.join(DESIGNS, f"{name}-front.png"), dpi=(300, 300))
        back.save(os.path.join(DESIGNS, f"{name}-back.png"), dpi=(300, 300))
        preview_sheet(f"{name}-front", img, backgrounds)
        print("saved", name)
    preview_sheet("back-handle", back, backgrounds)

    mug = mug_wrap(logo)
    mug.save(os.path.join(DESIGNS, "mug-clear-to-cross-wrap.png"), dpi=(300, 300))
    preview_sheet("mug-wrap", mug, [("white mug", WHITE), ("navy", NAVY), ("black", (10, 10, 10, 255))])

    stk = sticker(logo)
    stk.save(os.path.join(DESIGNS, "sticker-logo-badge.png"), dpi=(300, 300))
    preview_sheet("sticker", stk, backgrounds)
    print("done")


if __name__ == "__main__":
    main()
