#!/usr/bin/env python3
"""B-roll Shorts builder for the fleet (replaces the retired card slideshow).

Usage: python3 build_broll.py <spec.json>

Spec: channel branding + segments, each segment =
  {narration, callout: [lines], clip: "<file in clips/> or http(s) URL",
   clip_start: seconds (default 1), crop: "center"|"left"|"right"}
The LAST segment is split: ~60% loop line, ~40% end-card overlay
("Follow @<handle>") over the same footage.

Pipeline (see BROLL_RECIPE.md):
  TTS per narration line (avocado_v2:History "Learned Globe", speed 115)
  -> per segment: clip trimmed to the line's duration, scaled/cropped to
     720x1280 (cover-crop), PIL callout + caption overlays burned in
  -> concat -> mux narration -> ffprobe/volume verify -> check stills.
Output lands in shorts/<slug>/ next to the spec's clips/.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_short import tts, ffprobe_duration, run  # fleet TTS + helpers

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
WHITE = (255, 255, 255)
LIGHT = (205, 218, 230)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def callout_png(path, lines, accent, accent2, kicker=None):
    """Big keyword text, upper third, on a translucent dark panel."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fnt = font(BOLD, 64)
    sized = []
    for ln in lines:
        f = fnt
        size = 64
        while d.textlength(ln, font=f) > 640 and size > 30:
            size -= 4
            f = ImageFont.truetype(BOLD, size)
        sized.append((ln, f))
    line_h = [f.size + 14 for _, f in sized]
    total = sum(line_h) + (54 if kicker else 0) + 44
    y0 = 236
    d.rounded_rectangle([28, y0, W - 28, y0 + total], radius=26,
                        fill=(5, 12, 20, 168))
    y = y0 + 22
    if kicker:
        kf = font(BOLD, 27)
        kw = d.textlength(kicker, font=kf)
        d.text(((W - kw) / 2, y), kicker, font=kf, fill=accent2 + (255,))
        y += 54
    for i, (ln, f) in enumerate(sized):
        w_ = d.textlength(ln, font=f)
        fill = accent if i == len(sized) - 1 else WHITE
        d.text(((W - w_) / 2, y), ln, font=f, fill=fill + (255,),
               stroke_width=2, stroke_fill=(0, 0, 0, 255))
        y += line_h[i]
    bar_y = y0 + total - 16
    d.rectangle([W / 2 - 90, bar_y, W / 2 + 90, bar_y + 7], fill=accent + (255,))
    img.save(path)


def caption_png(path, text, channel, handle):
    """Burned-in caption (the spoken line) low on frame + footer strip."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(BOLD, 41)
    lines = wrap(d, text, f, 648)
    line_h = 52
    band_h = len(lines) * line_h + 30
    y0 = 1052 - band_h
    d.rectangle([0, y0, W, 1052 + 14], fill=(0, 0, 0, 150))
    y = y0 + 15
    for ln in lines:
        w_ = d.textlength(ln, font=f)
        d.text(((W - w_) / 2, y), ln, font=f, fill=WHITE + (255,),
               stroke_width=2, stroke_fill=(0, 0, 0, 255))
        y += line_h
    d.text((30, 1216), channel, font=font(BOLD, 23), fill=LIGHT + (255,))
    hr = handle
    d.text((W - 30 - d.textlength(hr, font=font(REG, 23)), 1216), hr,
           font=font(REG, 23), fill=LIGHT + (255,))
    img.save(path)


def endcard_png(path, handle, tagline, accent, bg):
    img = Image.new("RGBA", (W, H), bg + (208,))
    d = ImageDraw.Draw(img)

    def centered(y, text, fnt, fill):
        w_ = d.textlength(text, font=fnt)
        d.text(((W - w_) / 2, y), text, font=fnt, fill=fill + (255,))
        return y + fnt.size + 14

    y = 452
    y = centered(y, "FOLLOW", font(BOLD, 38), accent)
    y += 8
    y = centered(y, handle, font(BOLD, 52), WHITE)
    y += 30
    y = centered(y, "Like & subscribe for", font(REG, 34), LIGHT)
    y = centered(y, tagline, font(REG, 34), LIGHT)
    y += 18
    centered(y, "New Shorts every day.", font(BOLD, 28), accent)
    img.save(path)


def main():
    spec_path = os.path.abspath(sys.argv[1])
    with open(spec_path) as f:
        spec = json.load(f)
    shorts_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(shorts_dir, spec["slug"])
    clips_dir = os.path.join(out_dir, "clips")
    os.makedirs(clips_dir, exist_ok=True)
    accent = tuple(spec["accent"])
    accent2 = tuple(spec.get("accent2", spec["accent"]))
    bg = tuple(spec["bg"])
    handle = spec["handle"]
    segments = spec["segments"]

    # ---- Fetch clips (URL -> clips/, cached) ----
    for i, seg in enumerate(segments):
        src = seg["clip"]
        if src.startswith("http"):
            name = src.rstrip("/").split("/")[-2] + ".mp4" \
                if src.endswith(".mp4") else f"clip-{i:02d}.mp4"
            dest = os.path.join(clips_dir, name)
            if not (os.path.exists(dest) and os.path.getsize(dest) > 100000):
                req = urllib.request.Request(src, headers={
                    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) "
                                  "AppleWebKit/537.36 Chrome/120.0"})
                with urllib.request.urlopen(req, timeout=120) as r, \
                        open(dest, "wb") as out:
                    out.write(r.read())
            seg["_clip_path"] = dest
        else:
            seg["_clip_path"] = os.path.join(clips_dir, src)

    # ---- Narration ----
    print(f"[{spec['slug']}] TTS ({len(segments)} segments)...", flush=True)
    seg_durs = []
    for i, seg in enumerate(segments):
        out = os.path.join(out_dir, f"narration-{i:02d}.mp3")
        if not (os.path.exists(out) and os.path.getsize(out) > 1000):
            tts(seg["narration"], out)
        seg_durs.append(ffprobe_duration(out))
        print(f"  segment {i}: {seg_durs[i]:.3f}s", flush=True)
        time.sleep(4)
    with open(os.path.join(out_dir, "audio_list.txt"), "w") as f:
        for i in range(len(segments)):
            f.write(f"file 'narration-{i:02d}.mp3'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", os.path.join(out_dir, "audio_list.txt"), "-c", "copy",
         os.path.join(out_dir, "narration.mp3")], check=True)
    total = sum(seg_durs)
    print(f"[{spec['slug']}] total narration: {total:.3f}s", flush=True)

    # ---- Per-segment B-roll + overlays ----
    crop_x = {"left": "0", "center": "(iw-ow)/2", "right": "iw-ow"}
    plan = []  # (clip, start, dur, callout_png|None, caption_png|None, out)
    for i, seg in enumerate(segments):
        co = os.path.join(out_dir, f"callout-{i:02d}.png")
        callout_png(co, seg["callout"], accent, accent2,
                    kicker=seg.get("kicker"))
        cap = os.path.join(out_dir, f"caption-{i:02d}.png")
        caption_png(cap, seg["narration"], spec["channel"], handle)
        if i < len(segments) - 1:
            plan.append((seg, seg_durs[i], co, cap, f"seg{i:02d}.mp4"))
        else:  # last segment: loop part + end-card part over same footage
            end_dur = min(4.0, max(2.2, seg_durs[i] * 0.40))
            loop_dur = seg_durs[i] - end_dur
            plan.append((seg, loop_dur, co, cap, f"seg{i:02d}_loop.mp4"))
            ec = os.path.join(out_dir, "endcard.png")
            endcard_png(ec, handle, spec["tagline"], accent, bg)
            plan.append((seg, end_dur, ec, None, f"seg{i:02d}_end.mp4",
                         seg.get("clip_start", 1) + loop_dur))

    for item in plan:
        seg, dur, top_png, cap_png, out_name = item[:5]
        start = item[5] if len(item) > 5 else seg.get("clip_start", 1)
        vf = ("fps=24,scale=720:1280:force_original_aspect_ratio=increase:"
              "flags=lanczos,"
              f"crop=720:1280:{crop_x[seg.get('crop', 'center')]}:0,setsar=1")
        if cap_png:
            fc = (f"[0:v]{vf}[base];[base][1:v]overlay=0:0[v1];"
                  f"[v1][2:v]overlay=0:0[out]")
            inputs = ["-ss", str(start), "-i", seg["_clip_path"],
                      "-i", top_png, "-i", cap_png]
        else:
            fc = f"[0:v]{vf}[base];[base][1:v]overlay=0:0[out]"
            inputs = ["-ss", str(start), "-i", seg["_clip_path"],
                      "-i", top_png]
        run(["ffmpeg", "-y", "-v", "error", *inputs,
             "-filter_complex", fc, "-map", "[out]",
             "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "medium",
             "-crf", "19", "-pix_fmt", "yuv420p", "-an",
             os.path.join(out_dir, out_name)], check=True)
        print(f"  built {out_name} ({dur:.2f}s)", flush=True)

    with open(os.path.join(out_dir, "video_list.txt"), "w") as f:
        for item in plan:
            f.write(f"file '{item[4]}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", os.path.join(out_dir, "video_list.txt"), "-c", "copy",
         os.path.join(out_dir, "video_novoice.mp4")], check=True)
    final = os.path.join(out_dir, spec["slug"] + ".mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i",
         os.path.join(out_dir, "video_novoice.mp4"),
         "-i", os.path.join(out_dir, "narration.mp3"),
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "160k", "-t", f"{total:.3f}",
         "-metadata", f"title={spec['title']}", final], check=True)

    # ---- Verify ----
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
             "-show_entries", "stream=codec_type,codec_name,width,height",
             "-of", "default=noprint_wrappers=1", final])
    print(r.stdout)
    dur = ffprobe_duration(final)
    assert 20.0 <= dur <= 35.0, f"DURATION OUT OF RANGE: {dur:.2f}s"
    vol = run(["ffmpeg", "-i", final, "-af", "volumedetect", "-f", "null", "-"])
    mean = [ln for ln in vol.stderr.splitlines() if "mean_volume" in ln]
    print(" ", mean[0].strip() if mean else "volume unknown")
    with open(os.path.join(out_dir, "caption.txt"), "w") as f:
        f.write(spec["caption"])
    meta = {"slug": spec["slug"], "title": spec["title"],
            "channel": spec["channel"], "handle": handle,
            "duration": round(dur, 3), "file": final,
            "caption": spec["caption"], "pin_comment": spec["pin_comment"],
            "format": "broll-v1",
            "segment_durations": [round(x, 3) for x in seg_durs],
            "clips": [{"file": os.path.basename(s["_clip_path"]),
                       "source": s["clip"]} for s in segments]}
    with open(os.path.join(out_dir, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
    for label, t in [("check-hook", 0.5), ("check-mid", dur / 2),
                     ("check-end", dur - 0.5)]:
        run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", final,
             "-frames:v", "1", os.path.join(out_dir, label + ".jpg")],
            check=True)
    print(f"[{spec['slug']}] DONE: {dur:.2f}s  {final}", flush=True)


if __name__ == "__main__":
    main()
