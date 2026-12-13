#!/usr/bin/env python3
"""Banner-design Coupler & Cockpit merch (added Dec 12, 2026 evening).

Frank: "finally make one with the banner design." Extracts the channel
banner artwork (orange line-art plane + train, COUPLER & COCKPIT text, on
navy; 2048x339 crop) to transparency and builds banner-front.png /
banner-back.png (4500x5400, 300 DPI, <1 MB) matching the rest of the line.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from build_designs import (W, H, NAVY, ORANGE, GREEN, WHITE, FONT_BLACK,
                           FONT_XBOLD, fit_font, center_text, text_h,
                           paste_center, preview_sheet, DESIGNS, PREVIEWS)
from build_newlogo_designs import save_print_png

BANNER_SRC = os.path.expanduser("~/workspace/imagine_media/coupler-cockpit-banner.jpg")


def extract_banner():
    """Navy bg -> transparency. Thin line art: no median filter (would eat
    the lines); light posterize only, then smooth upscale + sharpen."""
    im = Image.open(BANNER_SRC).convert("RGB")
    im = ImageOps.posterize(im, 6)
    arr = np.asarray(im).astype(np.float32)
    corners = np.array([arr[5, 5], arr[5, -6], arr[-6, 5], arr[-6, -6]])
    bg = corners.mean(axis=0)
    print("banner bg sampled:", bg)
    dist = np.sqrt(((arr - bg) ** 2).sum(axis=2))
    lo, hi = 35.0, 130.0
    alpha = np.clip((dist - lo) / (hi - lo), 0.0, 1.0)
    t = np.maximum(alpha, 0.15)[..., None]
    rgb = np.clip(bg + (arr - bg) / t, 0, 255)
    rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    out = Image.fromarray(rgba, "RGBA")
    out = out.crop(out.getbbox())
    print("cropped banner artwork:", out.size)
    # ~590px-wide source -> 6x Lanczos upscale, sharpen to keep lines crisp.
    out = out.resize((out.width * 6, out.height * 6), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=5, percent=80, threshold=2))
    path = os.path.join(DESIGNS, "coupler-cockpit-banner-transparent.png")
    save_print_png(out, path, colors=128)
    print("transparent banner:", out.size, "->", path)
    return out


def front_banner(art):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, art, W // 2, 1250, 4050)
    y = 1250 + h + 340
    d.rectangle([W // 2 - 1300, y, W // 2 + 1300, y + 26], fill=GREEN)
    y += 110
    f = fit_font(d, "PLANES • TRAINS • BIG NUMBERS", FONT_XBOLD, 3800, start=330)
    center_text(d, W // 2, y, "PLANES • TRAINS • BIG NUMBERS", f, GREEN, tracking=26)
    print("banner front content ends at y =", y + text_h(d, "PLANES • TRAINS • BIG NUMBERS", f))
    return c


def back_banner(art):
    """Matching back: banner artwork above @CouplerAndCockpit, like other backs."""
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    h = paste_center(c, art, W // 2, 850, 3200)
    y = 850 + h + 300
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


def main():
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(PREVIEWS, exist_ok=True)
    art = extract_banner()
    backgrounds = [("navy", NAVY), ("black", (10, 10, 10, 255)),
                   ("charcoal", (54, 57, 63, 255))]
    for name, img in {"banner-front": front_banner(art),
                      "banner-back": back_banner(art)}.items():
        path = os.path.join(DESIGNS, f"{name}.png")
        save_print_png(img, path, colors=128)
        preview_sheet(name, img, backgrounds)
        print("saved", path, img.size, f"{os.path.getsize(path) / 1024:.0f} KB")
    print("done")


if __name__ == "__main__":
    main()
