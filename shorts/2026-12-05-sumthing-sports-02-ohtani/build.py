#!/usr/bin/env python3
"""Assemble SumThing Sports Ep 2 — Ohtani's $700M contract (fleet pipeline).
Paces raw narration chunks with atempo (pitch preserved) to fit the 20-35s
window, times each card segment to its chunk(s), zoompan -> concat -> mux."""
import subprocess, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))
FINAL = "2026-12-05-sumthing-sports-02-ohtani.mp4"
TITLE = "Ohtani's $700M Contract Pays Him $2M a Year"
TARGET_NARR = 32.0   # paced narration seconds; +2.0s end card -> ~34s total
END_TAIL = 2.0

# (card_png, [chunk_ids]) in play order; endcard appended with fixed tail
MAP = [
    ("hook.png",      ["00"]),
    ("paycheck.png",  ["01"]),
    ("interrupt.png", ["02"]),
    ("deferred.png",  ["03"]),
    ("later.png",     ["04a", "04b"]),
    ("dodgers.png",   ["05", "06"]),
    ("math.png",      ["07"]),
    ("perday.png",    ["08"]),
    ("perhour.png",   ["09", "10"]),
    ("laterday.png",  ["11", "12"]),
    ("loop.png",      ["13"]),
]
CHUNKS = [c for _, cs in MAP for c in cs]

def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)

def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

def atempo_chain(f):
    parts = []
    while f > 2.0:
        parts.append("atempo=2.0"); f /= 2.0
    while f < 0.5:
        parts.append("atempo=0.5"); f /= 0.5
    parts.append(f"atempo={f:.4f}")
    return ",".join(parts)

os.chdir(OUT)
raw = {c: dur(f"narration-{c}.mp3") for c in CHUNKS}
raw_total = sum(raw.values())
factor = raw_total / TARGET_NARR
if factor < 1.05:
    factor = 1.0
print(f"raw narration {raw_total:.2f}s, atempo factor {factor:.3f}", flush=True)

paced = {}
for c in CHUNKS:
    out = f"fast-narration-{c}.mp3"
    if factor == 1.0:
        run(["ffmpeg", "-y", "-v", "error", "-i", f"narration-{c}.mp3", "-c", "copy", out])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", f"narration-{c}.mp3",
             "-af", atempo_chain(factor), out])
    paced[c] = dur(out)
    print(c, f"raw {raw[c]:.2f} -> paced {paced[c]:.2f}", flush=True)

with open("audio_list.txt", "w") as f:
    for c in CHUNKS:
        f.write(f"file 'fast-narration-{c}.mp3'\n")
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     "audio_list.txt", "-c", "copy", "narration.mp3"])
narr_total = dur("narration.mp3")
print(f"paced narration total {narr_total:.2f}s", flush=True)

segs = []
total = 0.0
for i, (png, cs) in enumerate(MAP):
    d = sum(paced[c] for c in cs)
    out = f"seg{i:02d}_{os.path.splitext(png)[0]}.mp4"
    frames = int(round(d * 24))
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-vf",
         "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p",
         "-t", f"{d:.3f}", "-frames:v", str(frames), "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-an", out])
    segs.append(out); total += d
    print(out, f"{d:.2f}s", flush=True)

out = f"seg{len(MAP):02d}_end.mp4"
frames = int(round(END_TAIL * 24))
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", "endcard.png", "-vf",
     "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p",
     "-t", f"{END_TAIL:.3f}", "-frames:v", str(frames), "-c:v", "libx264",
     "-preset", "medium", "-crf", "20", "-an", out])
segs.append(out); total += END_TAIL

with open("video_list.txt", "w") as f:
    for s in segs:
        f.write(f"file '{s}'\n")
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     "video_list.txt", "-c", "copy", "video_novoice.mp4"])
run(["ffmpeg", "-y", "-v", "error", "-i", "video_novoice.mp4", "-i", "narration.mp3",
     "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-t", f"{total:.3f}", "-metadata", f"title={TITLE}", FINAL])
print(f"=== final total {total:.2f}s ===")
run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
     "-show_entries", "stream=codec_type,codec_name,width,height", "-of",
     "default=noprint_wrappers=1", FINAL])
