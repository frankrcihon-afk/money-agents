#!/usr/bin/env python3
"""SumThing Store expansion: mug wraps + hat-front designs.

Frank (Dec 12, 2026): "do hoodies and mugs and hats too if it allows."
Hoodies reuse the tee front/back files (copy entries only, in STORE_COPY.md).
This script builds:
  designs/<channel>-mug-wrap.png  4500x2025, for WHITE glossy mug (dark text)
  designs/sumthing-fleet-mug-wrap.png
  designs/<channel>-hat.png       3000x1500 transparent, logo only, centered
  designs/sumthing-fleet-hat.png  SUMTHING wordmark
Hat availability on Amaze is unconfirmed — parent/browser checks the catalog.
"""
import os

from PIL import Image, ImageDraw, ImageFont

from build_designs import (CHANNELS, DESIGNS, PREVIEWS, MEDIA, NAVY, GREEN,
                           WHITE, FONT_BLACK, FONT_XBOLD, fit_font,
                           center_text, text_h, paste_center, save,
                           extract_logo as extract_logo_fast)

DARK = (14, 20, 32, 255)


def darken(color, f=0.62):
    return tuple(int(c * f) for c in color[:3]) + (255,)


def mug_wrap(logo, name, handle, accent):
    """4500x2025 wrap for a white glossy mug: logo + name + handle, dark text."""
    W, H = 4500, 2025
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    # logo centered upper
    tw = 850
    if logo.height / logo.width * tw > 850:
        tw = int(850 * logo.width / logo.height)
    lh = paste_center(c, logo, W // 2, 110, tw)
    y = 110 + lh + 70
    f = fit_font(d, name, FONT_BLACK, 3600, start=300)
    center_text(d, W // 2, y, name, f, DARK)
    y += text_h(d, name, f) + 60
    d.rounded_rectangle([W // 2 - 520, y, W // 2 + 520, y + 26], 13,
                        fill=darken(accent))
    y += 90
    f2 = fit_font(d, handle, FONT_XBOLD, 3400, start=230)
    center_text(d, W // 2, y, handle, f2, darken(accent))
    return c


def fleet_mug_wrap(logos):
    W, H = 4500, 2025
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f = fit_font(d, "SUMTHING", FONT_BLACK, 3600, start=420)
    center_text(d, W // 2, 150, "SUMTHING", f, DARK, tracking=20)
    # row of 8 logos
    cell = 500
    x0 = (W - cell * 8) // 2
    y0 = 150 + text_h(d, "SUMTHING", f) + 190
    for i, logo in enumerate(logos):
        cx = x0 + i * cell + cell // 2
        tw = 440
        if logo.height / logo.width * tw > 560:
            tw = int(560 * logo.width / logo.height)
        paste_center(c, logo, cx, y0, tw)
    y = y0 + 700
    f2 = font_xbold(240)
    center_text(d, W // 2, y, "linktr.ee/sumthingdata", f2, darken(GREEN))
    return c


def font_xbold(size):
    return ImageFont.truetype(FONT_XBOLD, size)


def hat_design(logo):
    """3000x1500 transparent, logo only, centered (cap front print area)."""
    W, H = 3000, 1500
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tw = 1250
    if logo.height / logo.width * tw > 1250:
        tw = int(1250 * logo.width / logo.height)
    lh = int(logo.height * tw / logo.width)
    paste_center(c, logo, W // 2, (H - lh) // 2, tw)
    return c


def fleet_hat():
    W, H = 3000, 1500
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f = fit_font(d, "SUMTHING", FONT_BLACK, 2800, start=520)
    th = text_h(d, "SUMTHING", f)
    center_text(d, W // 2, (H - th) // 2 - 90, "SUMTHING", f, WHITE, tracking=18)
    y = (H - th) // 2 - 90 + th + 110
    d.rounded_rectangle([W // 2 - 620, y, W // 2 + 620, y + 34], 17, fill=GREEN)
    return c


def preview_mug(canvas, name):
    thumb = canvas.resize((1500, 675), Image.LANCZOS)
    panel = Image.new("RGBA", (1500, 675), (250, 250, 250, 255))
    panel.alpha_composite(thumb, (0, 0))
    panel.convert("RGB").save(os.path.join(PREVIEWS, f"preview-{name}.jpg"),
                              quality=85)


def preview_hat(canvas, name):
    thumb = canvas.resize((1500, 750), Image.LANCZOS)
    sheet = Image.new("RGB", (3000, 750))
    for i, bg in enumerate([(14, 20, 32), (10, 10, 10)]):
        panel = Image.new("RGBA", (1500, 750), bg + (255,))
        panel.alpha_composite(thumb, (0, 0))
        sheet.paste(panel.convert("RGB"), (i * 1500, 0))
    sheet.save(os.path.join(PREVIEWS, f"preview-{name}.jpg"), quality=85)


def main():
    logos = []
    for slug, logo_file, name, handle, tagline, accent in CHANNELS:
        logo = extract_logo_fast(os.path.join(MEDIA, logo_file))
        logos.append(logo)
        mug = mug_wrap(logo, name, handle, accent)
        save(mug, f"{slug}-mug-wrap.png")
        preview_mug(mug, f"{slug}-mug-wrap")
        hat = hat_design(logo)
        save(hat, f"{slug}-hat.png")
        preview_hat(hat, f"{slug}-hat")
    fm = fleet_mug_wrap(logos)
    save(fm, "sumthing-fleet-mug-wrap.png")
    preview_mug(fm, "sumthing-fleet-mug-wrap")
    fh = fleet_hat()
    save(fh, "sumthing-fleet-hat.png")
    preview_hat(fh, "sumthing-fleet-hat")
    print("expansion done")


if __name__ == "__main__":
    main()
