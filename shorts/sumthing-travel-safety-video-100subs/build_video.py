#!/usr/bin/env python3
"""B-roll builder for the fleet (replaces the retired card slideshow).

Usage: python3 build_broll.py <spec.json>

Spec: channel branding + segments. Geometry comes from the spec:
  "width"/"height" (default 720x1280 Shorts; use 1920x1080 for long-form),
  "duration_range": [min, max] seconds (default [20, 35]; long-form
  [120, 300]), "endcard_line" (default "New Shorts every day."),
  "longform": true (longer end-card split on the last segment).

Each segment =
  {narration, callout: [lines], kicker?,
   clip: "<file in clips/> or http(s) URL", clip_start, crop, crop_y}
or, for long segments, a list of sub-clips cycled evenly under the same
callout/caption:
  {narration, callout: [...], clips: [{clip, clip_start, crop, crop_y}, ...]}
crop   = horizontal band kept: "left" | "center" | "right"
crop_y = vertical band kept: "top" | "center" | "bottom"
         (portrait default "top" = y 0, matching the original builder;
          landscape default "center")

The LAST segment is split: ~60% loop line, ~40% end-card overlay
("Follow @<handle>") over the same footage continuing.

Pipeline (see BROLL_RECIPE.md):
  TTS per narration line (avocado_v2:History "Learned Globe", speed 115;
  narration mp3s are cached in the output folder, so pre-seeding
  narration-<i>.mp3 files reuses existing audio)
  -> per (sub-)segment: clip trimmed, scaled/cropped to spec geometry
     (cover-crop), PIL callout + caption overlays burned in
  -> concat -> mux narration -> ffprobe/volume verify -> check stills.
Output lands in shorts/<slug>/ next to the spec's clips/.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_short import tts, ffprobe_duration, run  # fleet TTS + helpers

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
WHITE = (255, 255, 255)
LIGHT = (205, 218, 230)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def SX(v):
    """Horizontal scale: layout constants were authored at W=720."""
    return int(round(v * W / 720.0))


def SY(v):
    """Vertical scale: layout constants were authored at H=1280."""
    return int(round(v * H / 1280.0))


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
    if W > H:  # landscape: compact top banner so diagrams stay visible
        base = 84
        fnt = font(BOLD, base); sized = []
        for ln in lines:
            f = fnt; size = base
            while d.textlength(ln, font=f) > 1180 and size > 40:
                size -= 4; f = ImageFont.truetype(BOLD, size)
            sized.append((ln, f))
        line_h = [f.size + 12 for _, f in sized]
        total = sum(line_h) + (52 if kicker else 0) + 40
        pw = max(d.textlength(ln, font=f) for ln, f in sized) + 110
        if kicker:
            pw = max(pw, d.textlength(kicker, font=font(BOLD, 34)) + 110)
        x0 = (W - pw) / 2; y0 = 56
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + total], radius=28,
                            fill=(5, 12, 20, 165))
        y = y0 + 20
        if kicker:
            kf = font(BOLD, 34); kw = d.textlength(kicker, font=kf)
            d.text(((W - kw) / 2, y), kicker, font=kf, fill=accent2 + (255,))
            y += 52
        for i, (ln, f) in enumerate(sized):
            w_ = d.textlength(ln, font=f)
            fill = accent if i == len(sized) - 1 else WHITE
            d.text(((W - w_) / 2, y), ln, font=f, fill=fill + (255,),
                   stroke_width=2, stroke_fill=(0, 0, 0, 255))
            y += line_h[i]
        d.rectangle([W/2-90, y0+total-14, W/2+90, y0+total-7], fill=accent+(255,))
        img.save(path); return
    base = SX(64)
    fnt = font(BOLD, base)
    sized = []
    for ln in lines:
        f = fnt
        size = base
        while d.textlength(ln, font=f) > SX(640) and size > SX(30):
            size -= 4
            f = ImageFont.truetype(BOLD, size)
        sized.append((ln, f))
    line_h = [f.size + SX(14) for _, f in sized]
    total = sum(line_h) + (SX(54) if kicker else 0) + SX(44)
    y0 = SY(236)
    d.rounded_rectangle([SX(28), y0, W - SX(28), y0 + total], radius=SX(26),
                        fill=(5, 12, 20, 168))
    y = y0 + SX(22)
    if kicker:
        kf = font(BOLD, SX(27))
        kw = d.textlength(kicker, font=kf)
        d.text(((W - kw) / 2, y), kicker, font=kf, fill=accent2 + (255,))
        y += SX(54)
    for i, (ln, f) in enumerate(sized):
        w_ = d.textlength(ln, font=f)
        fill = accent if i == len(sized) - 1 else WHITE
        d.text(((W - w_) / 2, y), ln, font=f, fill=fill + (255,),
               stroke_width=max(1, SX(2)), stroke_fill=(0, 0, 0, 255))
        y += line_h[i]
    bar_y = y0 + total - SX(16)
    d.rectangle([W / 2 - SX(90), bar_y, W / 2 + SX(90), bar_y + SX(7)],
                fill=accent + (255,))
    img.save(path)


def caption_png(path, text, channel, handle):
    """Burned-in caption low on frame + footer strip.

    Portrait: the full spoken line at the Shorts scale. Landscape: the
    text (long-form specs pass a short summary via "caption_text" — a
    full paragraph at landscape scale would wall off the frame) at a
    broadcast size, wrapped near full width."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if W > H:  # landscape
        fsize = int(round(41 * H / 720.0))
        wrap_w = W - SX(120)
        foot_f = int(round(23 * H / 720.0))
        foot_y = H - foot_f - SY(16)
        band_bot = foot_y - SY(12)
    else:
        fsize = SX(41)
        wrap_w = SX(648)
        foot_f = SX(23)
        foot_y = SY(1216)
        band_bot = SY(1052)
    f = font(BOLD, fsize)
    lines = wrap(d, text, f, wrap_w)
    line_h = int(round(fsize * 1.27))
    band_h = len(lines) * line_h + SX(30)
    y0 = band_bot - band_h
    d.rectangle([0, y0, W, band_bot + SY(14)], fill=(0, 0, 0, 150))
    y = y0 + SX(15)
    for ln in lines:
        w_ = d.textlength(ln, font=f)
        d.text(((W - w_) / 2, y), ln, font=f, fill=WHITE + (255,),
               stroke_width=max(1, SX(2)), stroke_fill=(0, 0, 0, 255))
        y += line_h
    d.text((SX(30), foot_y), channel, font=font(BOLD, foot_f),
           fill=LIGHT + (255,))
    hr = handle
    d.text((W - SX(30) - d.textlength(hr, font=font(REG, foot_f)), foot_y),
           hr, font=font(REG, foot_f), fill=LIGHT + (255,))
    img.save(path)


def endcard_png(path, handle, tagline, accent, bg, endcard_line):
    img = Image.new("RGBA", (W, H), bg + (208,))
    d = ImageDraw.Draw(img)

    def centered(y, text, fnt, fill):
        w_ = d.textlength(text, font=fnt)
        d.text(((W - w_) / 2, y), text, font=fnt, fill=fill + (255,))
        return y + fnt.size + SX(14)

    y = SY(452)
    y = centered(y, "FOLLOW", font(BOLD, SX(38)), accent)
    y += SY(8)
    y = centered(y, handle, font(BOLD, SX(52)), WHITE)
    y += SY(30)
    y = centered(y, "Like & subscribe for", font(REG, SX(34)), LIGHT)
    y = centered(y, tagline, font(REG, SX(34)), LIGHT)
    y += SY(18)
    centered(y, endcard_line, font(BOLD, SX(28)), accent)
    img.save(path)


def subclips_of(seg):
    """Normalize a segment to a list of clip dicts (memoized on the segment
    so fetch results like _clip_path persist across calls)."""
    if "_subs" not in seg:
        if "clips" in seg:
            seg["_subs"] = seg["clips"]
        else:
            seg["_subs"] = [{"clip": seg["clip"],
                             "clip_start": seg.get("clip_start", 1),
                             "crop": seg.get("crop", "center"),
                             "crop_y": seg.get("crop_y")}]
    return seg["_subs"]


def main():
    global W, H
    spec_path = os.path.abspath(sys.argv[1])
    with open(spec_path) as f:
        spec = json.load(f)
    W = int(spec.get("width", 720))
    H = int(spec.get("height", 1280))
    dur_lo, dur_hi = spec.get("duration_range", [20.0, 35.0])
    endcard_line = spec.get("endcard_line", "New Shorts every day.")
    shorts_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
        for j, sub in enumerate(subclips_of(seg)):
            src = sub["clip"]
            if src.startswith("http"):
                parts = src.rstrip("/").split("/")
                if src.endswith((".mp4", ".webm", ".mov")) and len(parts) >= 2:
                    name = parts[-2] + os.path.splitext(parts[-1])[1]
                else:
                    name = f"clip-{i:02d}-{j:02d}.mp4"
                dest = os.path.join(clips_dir, name)
                if not (os.path.exists(dest) and os.path.getsize(dest) > 100000):
                    req = urllib.request.Request(src, headers={
                        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) "
                                      "AppleWebKit/537.36 Chrome/120.0"})
                    with urllib.request.urlopen(req, timeout=180) as r, \
                            open(dest, "wb") as out:
                        out.write(r.read())
                sub["_clip_path"] = dest
            else:
                sub["_clip_path"] = os.path.join(clips_dir, src)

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
    crop_y = {"top": "0", "center": "(ih-oh)/2", "bottom": "ih-oh"}
    default_cy = "top" if H >= W else "center"
    plan = []  # dicts: clip_path, start, dur, crop, crop_y, top_png, cap_png, out

    def add_items(seg, dur, top_png, cap_png, tag):
        """Split `dur` evenly across the segment's sub-clips."""
        subs = subclips_of(seg)
        each = dur / len(subs)
        for k, sub in enumerate(subs):
            plan.append({
                "clip_path": sub["_clip_path"],
                "start": sub.get("clip_start", 1),
                "dur": each,
                "crop": sub.get("crop", "center"),
                "crop_y": sub.get("crop_y") or default_cy,
                "top_png": top_png, "cap_png": cap_png,
                "out": f"seg{tag}_{k}.mp4" if len(subs) > 1 else f"seg{tag}.mp4",
            })
        return subs

    for i, seg in enumerate(segments):
        co = os.path.join(out_dir, f"callout-{i:02d}.png")
        callout_png(co, seg["callout"], accent, accent2,
                    kicker=seg.get("kicker"))
        cap = os.path.join(out_dir, f"caption-{i:02d}.png")
        caption_png(cap, seg.get("caption_text", seg["narration"]),
                    spec["channel"], handle)
        if i < len(segments) - 1:
            add_items(seg, seg_durs[i], co, cap, f"{i:02d}")
        else:  # last segment: loop part + end-card part over same footage
            if spec.get("longform"):
                end_dur = min(6.0, max(3.0, seg_durs[i] * 0.35))
            else:
                end_dur = min(4.0, max(2.2, seg_durs[i] * 0.40))
            loop_dur = seg_durs[i] - end_dur
            subs = add_items(seg, loop_dur, co, cap, f"{i:02d}_loop")
            ec = os.path.join(out_dir, "endcard.png")
            endcard_png(ec, handle, spec["tagline"], accent, bg, endcard_line)
            last = subs[-1]
            each = loop_dur / len(subs)
            plan.append({
                "clip_path": last["_clip_path"],
                "start": last.get("clip_start", 1) + each * len(subs),
                "dur": end_dur,
                "crop": last.get("crop", "center"),
                "crop_y": last.get("crop_y") or default_cy,
                "top_png": ec, "cap_png": None,
                "out": f"seg{i:02d}_end.mp4",
            })

    for item in plan:
        vf = (f"fps=24,scale={W}:{H}:force_original_aspect_ratio=increase:"
              "flags=lanczos,"
              f"crop={W}:{H}:{crop_x[item['crop']]}:{crop_y[item['crop_y']]},"
              "setsar=1")
        if item["cap_png"]:
            fc = (f"[0:v]{vf}[base];[base][1:v]overlay=0:0[v1];"
                  f"[v1][2:v]overlay=0:0[out]")
            inputs = ["-ss", str(item["start"]), "-i", item["clip_path"],
                      "-i", item["top_png"], "-i", item["cap_png"]]
        else:
            fc = f"[0:v]{vf}[base];[base][1:v]overlay=0:0[out]"
            inputs = ["-ss", str(item["start"]), "-i", item["clip_path"],
                      "-i", item["top_png"]]
        run(["ffmpeg", "-y", "-v", "error", *inputs,
             "-filter_complex", fc, "-map", "[out]",
             "-t", f"{item['dur']:.3f}", "-c:v", "libx264", "-preset", "medium",
             "-crf", "19", "-pix_fmt", "yuv420p", "-an",
             os.path.join(out_dir, item["out"])], check=True)
        print(f"  built {item['out']} ({item['dur']:.2f}s)", flush=True)

    with open(os.path.join(out_dir, "video_list.txt"), "w") as f:
        for item in plan:
            f.write(f"file '{item['out']}'\n")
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
    assert dur_lo <= dur <= dur_hi, f"DURATION OUT OF RANGE: {dur:.2f}s"
    vol = run(["ffmpeg", "-i", final, "-af", "volumedetect", "-f", "null", "-"])
    mean = [ln for ln in vol.stderr.splitlines() if "mean_volume" in ln]
    print(" ", mean[0].strip() if mean else "volume unknown")
    with open(os.path.join(out_dir, "caption.txt"), "w") as f:
        f.write(spec["caption"])
    clip_log = []
    for seg in segments:
        for sub in subclips_of(seg):
            clip_log.append({"file": os.path.basename(sub["_clip_path"]),
                             "source": sub["clip"]})
    meta = {"slug": spec["slug"], "title": spec["title"],
            "channel": spec["channel"], "handle": handle,
            "duration": round(dur, 3), "file": final,
            "width": W, "height": H,
            "caption": spec["caption"], "pin_comment": spec["pin_comment"],
            "format": "broll-v2",
            "segment_durations": [round(x, 3) for x in seg_durs],
            "clips": clip_log}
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
