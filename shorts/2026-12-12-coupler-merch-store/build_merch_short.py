#!/usr/bin/env python3
"""Coupler & Cockpit merch store launch Short — actual Amaze store product pictures."""
import os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "product-images")
WORK = os.path.join(HERE, "work")
os.makedirs(WORK, exist_ok=True)
W, H = 1080, 1920
NAVY = (14, 20, 32); GREEN = (46, 204, 113); ORANGE = (255, 140, 0); WHITE = (255, 255, 255)

def font(size, bold=True):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

# (image, callout lines [(text,color)], narration, caption)
SCENES = [
    ("logo-tee.png", [("OUR MERCH STORE", WHITE), ("IS OPEN!", GREEN)],
     "Our merch store is officially open!",
     "Our merch store is officially OPEN!"),
    ("clear-to-cross-tee.png", [("CLEAR TO CROSS TEE", WHITE), ("$28.03", ORANGE)],
     "Clear to Cross tee, twenty eight dollars and three cents.",
     "Clear to Cross Tee — $28.03"),
    ("plane-vs-train-tee.png", [("PLANE vs TRAIN TEE", WHITE), ("$28.03", ORANGE)],
     "Plane versus Train. Pick a side, or wear both!",
     "Plane vs Train Tee — $28.03"),
    ("126-million-tee.png", [("1.26 MILLION TEE", WHITE), ("$28.03", ORANGE)],
     "The one point two six million Thanksgiving train tee.",
     "1.26 Million Thanksgiving Train Tee — $28.03"),
    ("brake-for-crossings-tee.png", [("I BRAKE FOR", WHITE), ("RUNWAY CROSSINGS", ORANGE), ("$28.03", GREEN)],
     "I brake for runway crossings. Obviously.",
     "I Brake for Runway Crossings Tee — $28.03"),
    ("logo-tee.png", [("@CouplerAndCockpit", GREEN), ("ON THE BACK", WHITE), ("OF EVERY SHIRT", WHITE)],
     "And every shirt has at Coupler and Cockpit on the back.",
     "@CouplerAndCockpit on the back of every shirt"),
    ("logo-hoodie.png", [("LOGO HOODIE", WHITE), ("$41.89", ORANGE)],
     "Hoodies too. Logo hoodie, forty one eighty nine.",
     "Logo Hoodie — $41.89"),
    ("clear-to-cross-hoodie.png", [("CLEAR TO CROSS", WHITE), ("HOODIE $41.89", ORANGE)],
     "Clear to Cross hoodie, same price.",
     "Clear to Cross Hoodie — $41.89"),
    ("clear-to-cross-mug.png", [("CLEAR TO CROSS MUG", WHITE), ("$11.53", ORANGE)],
     "Coffee, cleared for departure. Eleven fifty three.",
     "Clear to Cross Mug — $11.53"),
    ("logo-sticker.png", [("LOGO STICKER", WHITE), ("$8.17", ORANGE)],
     "And the logo sticker, eight seventeen.",
     "Logo Sticker — $8.17"),
    (None, [("LINK IN DESCRIPTION", GREEN), ("+ COMMENTS", WHITE), ("Follow @CouplerAndCockpit", ORANGE)],
     "Link in the description and comments. Follow at Coupler and Cockpit!",
     "Link in description + comments — Follow @CouplerAndCockpit"),
]

def draw_center(d, lines, y, size, spacing=1.12):
    f = font(size)
    for text, color in lines:
        # shrink to fit
        s = size
        while d.textlength(text, font=font(s)) > W - 70 and s > 30:
            s -= 4
        ff = font(s)
        tw = d.textlength(text, font=ff)
        d.text(((W - tw) / 2 + 3, y + 3), text, font=ff, fill=(0, 0, 0))
        d.text(((W - tw) / 2, y), text, font=ff, fill=color)
        y += int(s * spacing)
    return y

def make_frame(i, img_name, callout, caption):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # top brand strip
    d.rectangle([0, 0, W, 86], fill=(8, 12, 20))
    draw_center(d, [("COUPLER & COCKPIT MERCH", ORANGE)], 16, 44)
    y = draw_center(d, callout, 120, 92)
    if img_name:
        pic = Image.open(os.path.join(IMG, img_name)).convert("RGBA")
        # white rounded card behind product
        box_y0, box_y1 = y + 30, 1560
        d.rounded_rectangle([60, box_y0, W - 60, box_y1], radius=36, fill=WHITE)
        avail_w, avail_h = W - 170, box_y1 - box_y0 - 50
        pic.thumbnail((avail_w, avail_h), Image.LANCZOS)
        im.paste(pic, ((W - pic.width) // 2, box_y0 + (box_y1 - box_y0 - pic.height) // 2), pic)
    else:
        logo = Image.open(os.path.join(IMG, "logo-sticker.png")).convert("RGBA")
        logo.thumbnail((760, 760), Image.LANCZOS)
        im.paste(logo, ((W - logo.width) // 2, y + 90), logo)
    # caption bar
    cap_lines = textwrap.wrap(caption, width=34)
    d.rectangle([0, H - 300, W, H], fill=(0, 0, 0))
    draw_center(d, [(l, WHITE) for l in cap_lines], H - 272, 54, spacing=1.18)
    out = os.path.join(WORK, f"frame{i:02d}.png")
    im.save(out)
    return out

def tts(text, out):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return
    for attempt in range(5):
        r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--output", out,
                            "--language", "en", "--voice", "avocado_v2:History",
                            "--speed", "115", "--text-stdin"],
                           input=text, capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 1000:
            return
        print("tts retry", attempt, r.stderr[-200:])
    raise RuntimeError(f"TTS failed: {text}")

def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

segments = []
for i, (img, callout, narration, caption) in enumerate(SCENES):
    frame = make_frame(i, img, callout, caption)
    audio = os.path.join(WORK, f"line{i:02d}.mp3")
    tts(narration, audio)
    d = dur(audio) + 0.45
    seg = os.path.join(WORK, f"seg{i:02d}.mp4")
    # gentle zoom for motion
    frames = int(d * 30)
    vf = (f"scale=1188:2112,zoompan=z='min(1+0.0009*on,1.08)':d={frames}:"
          f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", frame, "-i", audio,
                    "-filter_complex", f"[0:v]{vf}[v];[1:a]apad[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", seg], check=True)
    segments.append(seg)
    print(i, caption, f"{d:.1f}s")

concat = os.path.join(WORK, "concat.txt")
with open(concat, "w") as f:
    for s in segments:
        f.write(f"file '{s}'\n")
out = os.path.join(HERE, "coupler-merch-store-short.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("OUT", out, f"{dur(out):.1f}s")
