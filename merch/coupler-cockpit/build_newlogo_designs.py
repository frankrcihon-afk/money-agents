#!/usr/bin/env python3
"""New-logo Coupler & Cockpit merch designs (added Dec 12, 2026 evening).

Frank: "new logo from the channel but also keep the og logo." Builds three
print-ready transparent PNGs from the NEW channel logo (orange coupler
merging into a blue airplane nose + C&C on navy, 900x900 JPEG avatar pull)
alongside the OG-logo line from build_designs.py. OG products stay.

Outputs (designs/): newlogo-front.png + newlogo-back.png (4500x5400,
300 DPI), newlogo-sticker.png (3000x3000, 300 DPI), plus the extracted
coupler-cockpit-logo-new-transparent.png asset.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from build_designs import (W, H, NAVY, ORANGE, GREEN, WHITE, FONT_BLACK,
                           FONT_XBOLD, font, fit_font, center_text, text_h,
                           paste_center, preview_sheet, DESIGNS, PREVIEWS)

NEW_LOGO_SRC = os.path.expanduser(
    "~/workspace/imagine_media/coupler-cockpit-logo-new.jpg")


def extract_new_logo():
    """Navy bg -> transparency; clean JPEG noise; smooth 4x upscale.

    Interior navy details (cockpit-window outlines, the gap between coupler
    and plane) become transparent negative space, so the garment/badge
    color shows through -- intended for dark garments and the navy badge.
    """
    im = Image.open(NEW_LOGO_SRC).convert("RGB")
    # Flatten JPEG mottling inside the flat color shapes before upscaling.
    im = im.filter(ImageFilter.MedianFilter(3))
    im = ImageOps.posterize(im, 6)
    arr = np.asarray(im).astype(np.float32)
    corners = np.array([arr[5, 5], arr[5, -6], arr[-6, 5], arr[-6, -6]])
    bg = corners.mean(axis=0)
    print("new logo bg sampled:", bg)
    dist = np.sqrt(((arr - bg) ** 2).sum(axis=2))
    lo, hi = 30.0, 110.0  # distance ramp for alpha
    alpha = np.clip((dist - lo) / (hi - lo), 0.0, 1.0)
    # Decontaminate fringe: push semi-transparent pixels away from bg color.
    t = np.maximum(alpha, 0.15)[..., None]
    rgb = np.clip(bg + (arr - bg) / t, 0, 255)
    rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    out = Image.fromarray(rgba, "RGBA")
    out = out.crop(out.getbbox())
    print("cropped new logo:", out.size)
    # 900px source -> 4x Lanczos upscale for print smoothness, light sharpen.
    out = out.resize((out.width * 4, out.height * 4), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=6, percent=60, threshold=2))
    path = os.path.join(DESIGNS, "coupler-cockpit-logo-new-transparent.png")
    save_print_png(out, path)
    print("transparent new logo:", out.size, "->", path)
    return out


def save_print_png(img, path, colors=256):
    """Save RGBA PNG at 300 DPI, palette-quantized first to stay <1 MB
    (flat-color artwork; quantization is visually lossless here)."""
    img.quantize(colors=colors, method=Image.FASTOCTREE).convert("RGBA").save(
        path, dpi=(300, 300), optimize=True)


def front_newlogo(logo):
    """Same treatment as logo-front.png; wider hero for the wide new logo."""
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, logo, W // 2, 320, 3400)
    y = 320 + h + 200
    f1 = fit_font(d, "COUPLER", FONT_BLACK, 4000, start=860)
    center_text(d, W // 2, y, "COUPLER", f1, WHITE, tracking=10)
    y += text_h(d, "COUPLER", f1) + 60
    f2 = fit_font(d, "& COCKPIT", FONT_BLACK, 4000, start=860)
    center_text(d, W // 2, y, "& COCKPIT", f2, ORANGE, tracking=10)
    y += text_h(d, "& COCKPIT", f2) + 300
    d.rectangle([W // 2 - 1300, y, W // 2 + 1300, y + 26], fill=GREEN)
    y += 110
    f3 = fit_font(d, "PLANES • TRAINS • BIG NUMBERS", FONT_XBOLD, 3800, start=330)
    center_text(d, W // 2, y, "PLANES • TRAINS • BIG NUMBERS", f3, GREEN, tracking=26)
    print("front content ends at y =", y + text_h(d, "PLANES • TRAINS • BIG NUMBERS", f3))
    return c


def back_newlogo(logo):
    """Same layout as logo-back.png; wider logo to match visual weight."""
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, logo, W // 2, 700, 2600)
    y = 700 + h + 240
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


def sticker_newlogo(logo):
    """Same die-cut badge as sticker-logo-badge.png, new logo inside."""
    s = 3000
    c = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.ellipse([30, 30, s - 30, s - 30], fill=WHITE)          # die-cut border
    d.ellipse([150, 150, s - 150, s - 150], fill=NAVY)       # badge
    d.ellipse([150, 150, s - 150, s - 150], outline=GREEN, width=18)
    h = paste_center(c, logo, s // 2, 500, 2000)
    d = ImageDraw.Draw(c)
    y = 500 + h + 130
    f1 = fit_font(d, "COUPLER & COCKPIT", FONT_BLACK, 2250, start=330)
    center_text(d, s // 2, y, "COUPLER & COCKPIT", f1, WHITE, tracking=6)
    f2 = fit_font(d, "@CouplerAndCockpit", FONT_XBOLD, 2050, start=250)
    center_text(d, s // 2, y + text_h(d, "COUPLER & COCKPIT", f1) + 55,
                "@CouplerAndCockpit", f2, ORANGE)
    return c


def main():
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(PREVIEWS, exist_ok=True)
    logo = extract_new_logo()
    backgrounds = [("navy", NAVY), ("black", (10, 10, 10, 255)), ("white", WHITE)]
    outputs = {
        "newlogo-front": front_newlogo(logo),
        "newlogo-back": back_newlogo(logo),
        "newlogo-sticker": sticker_newlogo(logo),
    }
    for name, img in outputs.items():
        path = os.path.join(DESIGNS, f"{name}.png")
        save_print_png(img, path)
        preview_sheet(name, img, backgrounds)
        print("saved", path, img.size, f"{os.path.getsize(path) / 1024:.0f} KB")
    print("done")


if __name__ == "__main__":
    main()
