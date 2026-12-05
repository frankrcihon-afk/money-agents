#!/usr/bin/env python3
"""Generic Shorts builder for the new-channels fleet.

Usage: python3 build_short.py <spec.json>
Reads a spec (channel branding + 7 narration segments + card copy),
generates TTS narration, PIL cards, assembles a 720x1280 24fps mp4,
verifies duration 20-35s, and writes caption.txt + meta.json next to it.

Segment/card mapping (mirrors the Dec 5 Coupler & Cockpit #2 build):
  seg 0 -> hook card      (frame 1 = payoff, also the thumbnail)
  seg 1 -> content card
  seg 2 -> interrupt card (mid-video pattern interrupt)
  seg 3 -> content card
  seg 4 -> content card
  seg 5 -> content card
  seg 6 -> loop card + end card share this narration (loop ~55%, end ~45%)
"""
import json
import os
import subprocess
import sys
import time

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
WHITE = (255, 255, 255)
LIGHT = (200, 214, 226)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(p, s):
    return ImageFont.truetype(p, s)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def ffprobe_duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path])
    return float(r.stdout.strip())


SPEED = os.environ.get("SHORT_SPEED", "115")
# Dec 5: narration at speed 100 runs ~38s for a ~100-word script (voice
# pace ~2.5 w/s); 115 keeps every Short inside the 20-35s formula band.


def tts(text, out_path):
    """One TTS segment, up to 5 attempts with backoff (refusals are
    intermittent; retry clears them — Dec 5 lesson from the parallel builds).
    If the whole segment keeps failing, fall back to sentence-by-sentence
    synthesis and concat, which the parallel C&C Ep 3 build showed works."""
    for attempt in range(5):
        r = subprocess.run(
            ["/opt/hatch/bin/tts", "speak", "--output", out_path,
             "--language", "en", "--voice", "avocado_v2:History",
             "--speed", SPEED, "--text-stdin"],
            input=text, text=True, capture_output=True)
        if r.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
            return
        print(f"  tts attempt {attempt + 1} failed rc={r.returncode}: {r.stderr.strip()[:160]}",
              flush=True)
        time.sleep(15)
    # Sentence-by-sentence fallback.
    import re
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if len(sentences) > 1:
        print(f"  falling back to sentence-by-sentence ({len(sentences)} sentences)", flush=True)
        parts = []
        for j, sent in enumerate(sentences):
            part = out_path.replace(".mp3", f"-part{j}.mp3")
            ok = False
            for attempt in range(3):
                r = subprocess.run(
                    ["/opt/hatch/bin/tts", "speak", "--output", part,
                     "--language", "en", "--voice", "avocado_v2:History",
                     "--speed", SPEED, "--text-stdin"],
                    input=sent, text=True, capture_output=True)
                if r.returncode == 0 and os.path.exists(part) and os.path.getsize(part) > 1000:
                    ok = True
                    break
                time.sleep(15)
            if not ok:
                raise RuntimeError(f"TTS failed for sentence: {sent[:60]}")
            parts.append(part)
            time.sleep(8)
        with open(out_path.replace(".mp3", "-parts.txt"), "w") as f:
            for p in parts:
                f.write(f"file '{os.path.basename(p)}'\n")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                        "-i", out_path.replace(".mp3", "-parts.txt"), "-c", "copy",
                        out_path], check=True)
        return
    raise RuntimeError(f"TTS failed 5x for: {text[:60]}")


def main():
    spec_path = sys.argv[1]
    with open(spec_path) as f:
        spec = json.load(f)

    shorts_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(shorts_dir, spec["slug"])
    os.makedirs(out_dir, exist_ok=True)

    bg = tuple(spec["bg"])
    bg2 = tuple(spec.get("bg2", spec["bg"]))
    accent = tuple(spec["accent"])
    accent2 = tuple(spec.get("accent2", spec["accent"]))
    handle = spec["handle"]

    def base(hook=False):
        img = Image.new("RGB", (W, H), bg)
        d = ImageDraw.Draw(img)
        if hook:
            for yy in range(H):
                t = yy / H
                d.line([(0, yy), (W, yy)], fill=tuple(
                    int(bg[i] + (bg2[i] - bg[i]) * t) for i in range(3)))
            bar = accent2
        else:
            bar = accent
        d.rectangle([0, 0, W, 12], fill=bar)
        d.rectangle([0, H - 12, W, H], fill=bar)
        return img, d

    def centered(d, y, text, fnt, fill=WHITE, max_w=660):
        # Auto-shrink so the line always fits the frame.
        size = fnt.size
        while d.textlength(text, font=fnt) > max_w and size > 28:
            size -= 4
            fnt = ImageFont.truetype(fnt.path, size)
        w = d.textlength(text, font=fnt)
        d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
        return y + fnt.size + 10

    def footer(d):
        d.text((36, H - 70), spec["channel"], font=font(BOLD, 24), fill=LIGHT)
        t = spec["footer_right"]
        d.text((W - 36 - d.textlength(t, font=font(REG, 24)), H - 70),
               t, font=font(REG, 24), fill=LIGHT)

    def card(name, seg, hook=False, title_size=72, highlight_last=False):
        img, d = base(hook=hook)
        y = 430
        y = centered(d, y, seg["kicker"], font(BOLD, 30),
                     accent2 if hook else accent)
        y += 36
        lines = seg["lines"]
        for i, line in enumerate(lines):
            fill = accent2 if (highlight_last and i == len(lines) - 1) else WHITE
            y = centered(d, y, line, font(BOLD, title_size), fill)
        y += 36
        for line in seg.get("sub", []):
            y = centered(d, y, line, font(REG, 32), LIGHT)
        if seg.get("mono_lines"):
            y += 10
            for line in seg["mono_lines"]:
                y = centered(d, y, line, font(MONO, 34), WHITE)
        footer(d)
        img.save(os.path.join(out_dir, name))

    def endcard():
        img, d = base()
        y = 470
        y = centered(d, y, "FOLLOW", font(BOLD, 36), accent)
        y += 12
        y = centered(d, y, handle, font(BOLD, 48))
        y += 36
        y = centered(d, y, "Like & subscribe for", font(REG, 34), LIGHT)
        y = centered(d, y, spec["tagline"], font(REG, 34), LIGHT)
        y += 16
        centered(d, y, "New Shorts every day.", font(BOLD, 28), accent)
        footer(d)
        img.save(os.path.join(out_dir, "endcard.png"))

    segments = spec["segments"]
    assert len(segments) == 7, f"expected 7 segments, got {len(segments)}"

    # ---- Narration ----
    print(f"[{spec['slug']}] TTS ({len(segments)} segments)...", flush=True)
    seg_durs = []
    for i, seg in enumerate(segments):
        out = os.path.join(out_dir, f"narration-{i:02d}.mp3")
        if not (os.path.exists(out) and os.path.getsize(out) > 1000):
            tts(seg["narration"], out)
        else:
            print(f"  segment {i}: reusing existing mp3", flush=True)
        seg_durs.append(ffprobe_duration(out))
        print(f"  segment {i}: {seg_durs[i]:.3f}s", flush=True)
        time.sleep(8)
    with open(os.path.join(out_dir, "audio_list.txt"), "w") as f:
        for i in range(len(segments)):
            f.write(f"file 'narration-{i:02d}.mp3'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", os.path.join(out_dir, "audio_list.txt"), "-c", "copy",
         os.path.join(out_dir, "narration.mp3")], check=True)
    total = sum(seg_durs)
    print(f"[{spec['slug']}] total narration: {total:.3f}s", flush=True)

    # ---- Cards ----
    print(f"[{spec['slug']}] cards...", flush=True)
    card("hook.png", segments[0], hook=True, highlight_last=True)
    card("seg1.png", segments[1])
    card("interrupt.png", segments[2], highlight_last=True)
    card("seg3.png", segments[3])
    card("seg4.png", segments[4])
    card("seg5.png", segments[5])
    card("loop.png", segments[6], title_size=64)
    endcard()

    # ---- Assemble ----
    def card_seg(png, seconds, out):
        frames = int(round(seconds * 24))
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i",
             os.path.join(out_dir, png), "-vf",
             "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':"
             "y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p",
             "-t", str(seconds), "-frames:v", str(frames),
             "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-an",
             os.path.join(out_dir, out)], check=True)

    last = seg_durs[6]
    end_dur = min(4.0, last * 0.45)
    loop_dur = last - end_dur
    plan = [
        ("hook.png", seg_durs[0], "seg00_hook.mp4"),
        ("seg1.png", seg_durs[1], "seg01.mp4"),
        ("interrupt.png", seg_durs[2], "seg02_interrupt.mp4"),
        ("seg3.png", seg_durs[3], "seg03.mp4"),
        ("seg4.png", seg_durs[4], "seg04.mp4"),
        ("seg5.png", seg_durs[5], "seg05.mp4"),
        ("loop.png", loop_dur, "seg06_loop.mp4"),
        ("endcard.png", end_dur, "seg07_end.mp4"),
    ]
    for png, dur, out in plan:
        card_seg(png, dur, out)
    with open(os.path.join(out_dir, "video_list.txt"), "w") as f:
        for _, _, out in plan:
            f.write(f"file '{out}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", os.path.join(out_dir, "video_list.txt"), "-c", "copy",
         os.path.join(out_dir, "video_novoice.mp4")], check=True)
    final = os.path.join(out_dir, spec["slug"] + ".mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(out_dir, "video_novoice.mp4"),
         "-i", os.path.join(out_dir, "narration.mp3"),
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "160k", "-t", str(total),
         "-metadata", f"title={spec['title']}", final], check=True)

    # ---- Verify + check frames ----
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration,size", "-show_entries",
             "stream=codec_type,codec_name,width,height",
             "-of", "default=noprint_wrappers=1", final])
    print(r.stdout)
    dur = ffprobe_duration(final)
    assert 20.0 <= dur <= 35.0, f"DURATION OUT OF RANGE: {dur:.2f}s"
    with open(os.path.join(out_dir, "caption.txt"), "w") as f:
        f.write(spec["caption"])
    meta = {"slug": spec["slug"], "title": spec["title"], "channel": spec["channel"],
            "handle": handle, "duration": round(dur, 3), "file": final,
            "caption": spec["caption"], "pin_comment": spec["pin_comment"],
            "segment_durations": [round(x, 3) for x in seg_durs]}
    with open(os.path.join(out_dir, "meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
    for label, t in [("check-hook", 0.5), ("check-mid", dur / 2), ("check-end", dur - 0.5)]:
        run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", final,
             "-frames:v", "1", os.path.join(out_dir, label + ".jpg")], check=True)
    print(f"[{spec['slug']}] DONE: {dur:.2f}s  {final}", flush=True)


if __name__ == "__main__":
    main()
