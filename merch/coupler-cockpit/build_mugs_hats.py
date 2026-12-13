#!/usr/bin/env python3
"""Mug + hat variants (Frank, Dec 12, 2026: "do hoodies and mugs and hats
too if it allows").

Mug wraps (4500x2025, 300 DPI, white glossy) matching
mug-clear-to-cross-wrap.png style: newlogo-mug-wrap.png, banner-mug-wrap.png.
Hat fronts (3000x2000 transparent, logo/art centered for the hat print
area): newlogo-hat.png, banner-hat.png, oglogo-hat.png.
NOTE: hat availability on Amaze Commerce is UNCONFIRMED -- prepared anyway;
parent/browser confirms in the catalog before listing.
"""
import os

from PIL import Image, ImageDraw

from build_designs import (NAVY, ORANGE, GREEN, WHITE, FONT_BLACK,
                           FONT_XBOLD, fit_font, center_text, text_h,
                           paste_center, preview_sheet, DESIGNS, PREVIEWS)
from build_newlogo_designs import save_print_png

NEW_LOGO = os.path.join(DESIGNS, "coupler-cockpit-logo-new-transparent.png")
BANNER = os.path.join(DESIGNS, "coupler-cockpit-banner-transparent.png")
OG_LOGO = os.path.join(DESIGNS, "coupler-cockpit-logo-transparent.png")


def handle_block(c, cx, y):
    """@Coupler / AndCockpit + tagline, navy for white mug (mug_wrap style)."""
    d = ImageDraw.Draw(c)
    f3 = fit_font(d, "@Coupler", FONT_BLACK, 1120, start=320)
    center_text(d, cx, y, "@Coupler", f3, NAVY)
    f4 = fit_font(d, "AndCockpit", FONT_BLACK, 1120, start=320)
    y2 = y + text_h(d, "@Coupler", f3) + 26
    center_text(d, cx, y2, "AndCockpit", f4, NAVY)
    f5 = fit_font(d, "PLANES • TRAINS", FONT_XBOLD, 1100, start=200)
    center_text(d, cx, y2 + text_h(d, "AndCockpit", f4) + 90,
                "PLANES • TRAINS", f5, GREEN, tracking=8)


def mug_newlogo(logo):
    mw, mh = 4500, 2025
    c = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    # left/center: new logo hero (white C&C in logo -> add navy backing disc
    # is wrong for wrap; instead place logo on navy rounded panel like badge)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([180, 180, 2980, 1845], radius=140, fill=NAVY)
    d.rounded_rectangle([180, 180, 2980, 1845], radius=140, outline=GREEN, width=14)
    paste_center(c, logo, 1580, 290, 2050)
    d = ImageDraw.Draw(c)
    f = fit_font(d, "COUPLER & COCKPIT", FONT_BLACK, 2500, start=300)
    center_text(d, 1580, 1580, "COUPLER & COCKPIT", f, WHITE, tracking=6)
    handle_block(c, 3840, 560)
    return c


def mug_banner(art):
    mw, mh = 4500, 2025
    c = Image.new("RGBA", (mw, mh), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # banner art is orange-on-navy line art -> navy panel across the wrap
    d.rounded_rectangle([180, 300, 4320, 1500], radius=140, fill=NAVY)
    d.rounded_rectangle([180, 300, 4320, 1500], radius=140, outline=GREEN, width=14)
    paste_center(c, art, 2250, 560, 3600)
    f = fit_font(d, "@CouplerAndCockpit", FONT_BLACK, 2200, start=300)
    center_text(d, 2250, 1620, "@CouplerAndCockpit", f, NAVY)
    return c


def hat_front(img, target_w):
    """3000x2000 transparent canvas, artwork centered (hat print area)."""
    c = Image.new("RGBA", (3000, 2000), (0, 0, 0, 0))
    scale = target_w / img.width
    h = int(img.height * scale)
    paste_center(c, img, 1500, (2000 - h) // 2, target_w)
    return c


def main():
    os.makedirs(DESIGNS, exist_ok=True)
    os.makedirs(PREVIEWS, exist_ok=True)
    new_logo = Image.open(NEW_LOGO).convert("RGBA")
    banner = Image.open(BANNER).convert("RGBA")
    og_logo = Image.open(OG_LOGO).convert("RGBA")

    outputs = {
        "newlogo-mug-wrap": (mug_newlogo(new_logo), 256),
        "banner-mug-wrap": (mug_banner(banner), 128),
        "newlogo-hat": (hat_front(new_logo, 2600), 256),
        "banner-hat": (hat_front(banner, 2800), 128),
        "oglogo-hat": (hat_front(og_logo, 1500), 256),
    }
    mug_bgs = [("white mug", WHITE), ("navy", NAVY), ("black", (10, 10, 10, 255))]
    hat_bgs = [("navy", NAVY), ("black", (10, 10, 10, 255)),
               ("charcoal", (54, 57, 63, 255))]
    for name, (img, colors) in outputs.items():
        path = os.path.join(DESIGNS, f"{name}.png")
        save_print_png(img, path, colors=colors)
        preview_sheet(name, img, mug_bgs if "mug" in name else hat_bgs)
        print("saved", path, img.size, f"{os.path.getsize(path) / 1024:.0f} KB")
    print("done")


if __name__ == "__main__":
    main()
