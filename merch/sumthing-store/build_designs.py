#!/usr/bin/env python3
"""SumThing Store (all-channel fleet) merch design builder.

Builds print-ready transparent PNGs (4500x5400 apparel front/back, 300 DPI)
for Amaze Commerce, matching the Coupler & Cockpit store specs.
Front = channel logo hero + channel name; back = logo small + @handle.
Plus a fleet design with all 8 channel logos.
"""
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.join(BASE, "designs")
PREVIEWS = os.path.join(BASE, "previews")
MEDIA = os.path.expanduser("~/workspace/imagine_media")

NAVY = (14, 20, 32, 255)
GREEN = (34, 197, 94, 255)      # SumThing green
WHITE = (255, 255, 255, 255)
ORANGE = (245, 130, 31, 255)

FONT_BLACK = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
FONT_XBOLD = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

W, H = 4500, 5400

# slug, logo file, display name (front), handle, tagline, accent
CHANNELS = [
    ("sumthing-data", "cihonworks-logo.png", "SUMTHING DATA",
     "@SumThingData", "YOUR NUMBERS, EXPLAINED.", GREEN),
    ("sumthing-math", "sumthingmath-logo.png", "SUMTHING MATH",
     "@SumThingMath", "DAILY MATH SHORTS", ORANGE),
    ("sumthing-travel", "gateglobe-logo.png", "SUMTHING TRAVEL",
     "@SumThingTravel", "FLIGHTS • TRIPS • HIDDEN FACTS", (56, 189, 248, 255)),
    ("sumthing-sports", "sumthingsports-logo.png", "SUMTHING SPORTS",
     "@SumThingSports", "RECORDS • RIVALRIES • BIG NUMBERS", ORANGE),
    ("sumthing-pets", "sumthingpets-logo.png", "SUMTHING PETS",
     "@SumThingPets", "FUNNY PET VIDEOS DAILY", GREEN),
    ("sumthing-asmr", "sumthingasmr-logo.png", "SUMTHING ASMR",
     "@SumThingASMRHQ", "RELAXING SOUNDS DAILY", (45, 212, 191, 255)),
    ("inksprocket", "inksprocket-logo.png", "INKSPROCKET",
     "@InkSprocket", "ANIMATION • ART • STORIES", (34, 211, 238, 255)),
    ("coupler-cockpit", "coupler-cockpit-logo.png", "COUPLER & COCKPIT",
     "@CouplerAndCockpit", "PLANES • TRAINS • BIG NUMBERS", ORANGE),
]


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


def center_text(draw, cx, y, text, f, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(c, font=f) for c in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = cx - total / 2
        for c, wch in zip(text, widths):
            draw.text((x, y), c, font=f, fill=fill)
            x += wch + tracking
        return total
    w = draw.textlength(text, font=f)
    draw.text((cx - w / 2, y), text, font=f, fill=fill)
    return w


def text_h(draw, text, f):
    # bottom offset from the draw y (includes top bearing), so following
    # elements clear the glyphs instead of striking through them
    return draw.textbbox((0, 0), text, font=f)[3]


# ---------------------------------------------------------------- logo prep
def extract_logo(path, tol=42):
    """Edge-connected background removal (connected components): badge
    shapes and interior details stay intact, only border-connected
    background becomes transparent."""
    import numpy as np
    from scipy import ndimage
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    h, w, _ = a.shape
    corners = np.array([a[5, 5], a[5, w - 6], a[h - 6, 5], a[h - 6, w - 6]])
    bg = corners.mean(axis=0)
    cand = np.abs(a - bg).sum(axis=2) <= tol
    labels, _ = ndimage.label(cand)
    border = set(np.unique(np.concatenate(
        [labels[0, :], labels[-1, :], labels[:, 0], labels[:, -1]])))
    border.discard(0)
    removed = np.isin(labels, list(border))
    alpha = np.where(removed, 0, 255).astype(np.uint8)
    alpha[ndimage.binary_dilation(removed) & ~removed] = 170
    out = Image.fromarray(np.dstack([np.asarray(im), alpha]), "RGBA")
    return out.crop(out.getbbox())


def paste_center(canvas, img, cx, top, target_w):
    scale = target_w / img.width
    resized = img.resize((target_w, int(img.height * scale)), Image.LANCZOS)
    canvas.alpha_composite(resized, (int(cx - target_w / 2), int(top)))
    return resized.height


def save(canvas, name):
    path = os.path.join(DESIGNS, name)
    canvas.save(path, dpi=(300, 300), optimize=True)
    print(name, canvas.size, f"{os.path.getsize(path)//1024} KB")
    return path


# ---------------------------------------------------------------- designs
def channel_front(logo, name, tagline, accent):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # logo hero, capped by height too
    target_w = 3100
    if logo.height / logo.width * target_w > 3100:
        target_w = int(3100 * logo.width / logo.height)
    lh = paste_center(c, logo, W // 2, 620, target_w)
    y = 620 + lh + 260
    f = fit_font(d, name, FONT_BLACK, 4000, start=560)
    center_text(d, W // 2, y, name, f, WHITE)
    y += text_h(d, name, f) + 170
    # accent rule
    d.rounded_rectangle([W // 2 - 700, y, W // 2 + 700, y + 36], 18, fill=accent)
    y += 170
    f2 = fit_font(d, tagline, FONT_XBOLD, 3900, start=300)
    center_text(d, W // 2, y, tagline, f2, accent, tracking=14)
    return c


def channel_back(logo, handle, tagline, accent):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    target_w = 1500
    if logo.height / logo.width * target_w > 1500:
        target_w = int(1500 * logo.width / logo.height)
    lh = paste_center(c, logo, W // 2, 900, target_w)
    y = 900 + lh + 300
    # handle with accent @
    f = fit_font(d, handle, FONT_BLACK, 4000, start=470)
    at_w = d.textlength("@", font=f)
    rest = handle[1:]
    rest_w = d.textlength(rest, font=f)
    x = W // 2 - (at_w + rest_w) / 2
    d.text((x, y), "@", font=f, fill=accent)
    d.text((x + at_w, y), rest, font=f, fill=WHITE)
    y += text_h(d, handle, f) + 190
    f2 = fit_font(d, tagline, FONT_XBOLD, 3800, start=250)
    center_text(d, W // 2, y, tagline, f2, accent, tracking=12)
    return c


def fleet_front(logos):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f = fit_font(d, "SUMTHING", FONT_BLACK, 4000, start=760)
    center_text(d, W // 2, 330, "SUMTHING", f, WHITE, tracking=30)
    y = 330 + text_h(d, "SUMTHING", f) + 90
    f2 = font(FONT_XBOLD, 230)
    center_text(d, W // 2, y, "8 CHANNELS • ONE FLEET", f2, GREEN, tracking=16)
    # 4 x 2 logo grid
    cell_w, cell_h = 1020, 1420
    grid_w = cell_w * 4
    x0 = (W - grid_w) // 2
    y0 = y + 430
    labels = ["DATA", "MATH", "TRAVEL", "SPORTS",
              "PETS", "ASMR", "INKSPROCKET", "COUPLER"]
    fl = font(FONT_XBOLD, 150)
    for i, (logo, label) in enumerate(zip(logos, labels)):
        cx = x0 + (i % 4) * cell_w + cell_w // 2
        cy = y0 + (i // 4) * cell_h
        tw = 860
        if logo.height / logo.width * tw > 980:
            tw = int(980 * logo.width / logo.height)
        lh = paste_center(c, logo, cx, cy, tw)
        center_text(d, cx, cy + lh + 60, label, fl, WHITE, tracking=6)
    y = y0 + 2 * cell_h + 120
    f3 = font(FONT_XBOLD, 240)
    center_text(d, W // 2, y, "linktr.ee/sumthingdata", f3, GREEN)
    return c


def fleet_back():
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f = fit_font(d, "SUMTHING", FONT_BLACK, 4000, start=680)
    center_text(d, W // 2, 1100, "SUMTHING", f, WHITE, tracking=26)
    y = 1100 + text_h(d, "SUMTHING", f) + 150
    d.rounded_rectangle([W // 2 - 700, y, W // 2 + 700, y + 36], 18, fill=GREEN)
    y += 220
    f2 = fit_font(d, "linktr.ee/sumthingdata", FONT_BLACK, 4000, start=400)
    center_text(d, W // 2, y, "linktr.ee/sumthingdata", f2, GREEN)
    y += text_h(d, "linktr.ee/sumthingdata", f2) + 260
    f3 = font(FONT_XBOLD, 215)
    for line in ["@SumThingData  •  @SumThingMath",
                 "@SumThingTravel  •  @SumThingSports",
                 "@SumThingPets  •  @SumThingASMRHQ",
                 "@InkSprocket  •  @CouplerAndCockpit"]:
        center_text(d, W // 2, y, line, f3, WHITE)
        y += 320
    return c


def preview(canvas, name):
    """Composite on navy / black / white side by side."""
    thumb = canvas.resize((750, 900), Image.LANCZOS)
    sheet = Image.new("RGB", (2250, 900))
    for i, bg in enumerate([(14, 20, 32), (10, 10, 10), (245, 245, 245)]):
        panel = Image.new("RGBA", (750, 900), bg + (255,))
        panel.alpha_composite(thumb, (0, 0))
        sheet.paste(panel.convert("RGB"), (i * 750, 0))
    sheet.save(os.path.join(PREVIEWS, f"preview-{name}.jpg"), quality=85)


def main():
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(PREVIEWS, exist_ok=True)
    logos = []
    for slug, logo_file, name, handle, tagline, accent in CHANNELS:
        logo = extract_logo(os.path.join(MEDIA, logo_file))
        print(slug, "logo extracted:", logo.size)
        logos.append(logo)
        front = channel_front(logo, name, tagline, accent)
        back = channel_back(logo, handle, tagline, accent)
        save(front, f"{slug}-front.png")
        save(back, f"{slug}-back.png")
        preview(front, f"{slug}-front")
        preview(back, f"{slug}-back")
    ff = fleet_front(logos)
    fb = fleet_back()
    save(ff, "sumthing-fleet-front.png")
    save(fb, "sumthing-fleet-back.png")
    preview(ff, "sumthing-fleet-front")
    preview(fb, "sumthing-fleet-back")
    print("done")


if __name__ == "__main__":
    main()
