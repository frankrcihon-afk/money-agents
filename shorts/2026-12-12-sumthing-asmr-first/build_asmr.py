#!/usr/bin/env python3
"""SumThing ASMR first Short: rain on the window.
Video: Coverr rain B-roll (see SOURCES.md), vertical 1080x1920, 45s, crossfades, loop ending.
Audio: synthesized locally (filtered noise rain bed + soft droplet taps) — no copyrighted audio.
"""
import subprocess, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

random.seed(1212); np.random.seed(1212)
STAGE = os.path.expanduser("~/broll_stage/asmr-first")
OUT = os.path.dirname(os.path.abspath(__file__))
DUR = 45.0

# ---------- audio synthesis ----------
sr = 48000
n = int(DUR * sr)
t = np.arange(n) / sr

def lowpass(x, cutoff, sr):
    # FFT brick-wall-ish lowpass with smooth rolloff (fast, vectorized)
    X = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / sr)
    gain = 1.0 / (1.0 + (freqs / cutoff) ** 4)
    return np.fft.irfft(X * gain, len(x))

# rain bed: stereo decorrelated filtered noise, slow swells
bed = np.zeros((n, 2))
for ch in range(2):
    white = np.random.randn(n)
    rain = lowpass(white, 900, sr) * 2.2 + lowpass(white, 3500, sr) * 0.55
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * 0.05 * t + ch * 1.7)
    bed[:, ch] = rain * swell
bed /= np.max(np.abs(bed)) + 1e-9
bed *= 0.42

# droplet taps: soft sine pings + tiny noise tick, random pan (coconut-rain feel)
taps = np.zeros((n, 2))
pos = 0.3
while pos < DUR - 0.5:
    pos += random.expovariate(7.0)  # ~7 taps/sec
    if pos >= DUR - 0.5: break
    start = int(pos * sr)
    f = random.uniform(1100, 2800)
    length = int(random.uniform(0.03, 0.09) * sr)
    tt = np.arange(length) / sr
    env = np.exp(-tt * random.uniform(60, 110))
    ping = np.sin(2 * np.pi * f * tt) * env
    tick = np.random.randn(length) * np.exp(-tt * 220) * 0.35
    sig = (ping + tick) * random.uniform(0.05, 0.16)
    pan = random.uniform(-0.85, 0.85)
    gl = np.sqrt((1 - pan) / 2); gr = np.sqrt((1 + pan) / 2)
    end = min(n, start + length)
    taps[start:end, 0] += sig[:end-start] * gl
    taps[start:end, 1] += sig[:end-start] * gr

mix = bed + taps
# gentle fades
fi = int(1.5 * sr); fo = int(2.5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
# soft limit
mix = np.tanh(mix * 1.15) * 0.8
pcm = (mix * 32767).astype(np.int16)
wav = os.path.join(STAGE, "rain.wav")
import wave
with wave.open(wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(pcm.tobytes())
print("audio written", wav)

# ---------- text overlays ----------
W, H = 1080, 1920
def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def text_png(path, lines):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = lines[0][2]
    for text, sz, yy, alpha in lines:
        f = font(sz)
        bbox = d.textbbox((0, 0), text, font=f)
        tw = bbox[2] - bbox[0]
        x = (W - tw) // 2
        d.text((x+2, yy+2), text, font=f, fill=(0, 0, 0, int(alpha*0.55)))
        d.text((x, yy), text, font=f, fill=(255, 255, 255, alpha))
    img.save(path)

hook = os.path.join(STAGE, "hook.png")
text_png(hook, [("rain on the window", 64, 300, 235),
                ("sound on · breathe out", 40, 392, 190)])
end = os.path.join(STAGE, "end.png")
text_png(end, [("Follow @SumThingASMRHQ", 54, 1560, 235),
               ("new relaxing sounds every night", 38, 1640, 190)])

# ---------- video assembly ----------
# segments: window 0-13 (looped), puddle 12-26, branches 25-38, window 37-45 (loop back)
segs = [
    ("raindrops-on-the-window-7102.mp4", 13),
    ("rain-on-a-puddle-4247.mp4", 14),
    ("raindrops-on-tree-branches-7585.mp4", 13),
    ("raindrops-on-the-window-7102.mp4", 8),
]
inputs, filters = [], []
for i, (clip, d) in enumerate(segs):
    inputs += ["-stream_loop", "-1", "-i", os.path.join(STAGE, clip)]
    filters.append(
        f"[{i}:v]trim=duration={d},setpts=PTS-STARTPTS,fps=30,"
        f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop=1080:1920,setsar=1,eq=brightness=-0.03:saturation=0.92[v{i}]")
# crossfades 1s: offsets 12, 25, 37
filters.append("[v0][v1]xfade=transition=fade:duration=1:offset=12[x1]")
filters.append("[x1][v2]xfade=transition=fade:duration=1:offset=25[x2]")
filters.append("[x2][v3]xfade=transition=fade:duration=1:offset=37[x3]")
filters.append(f"[4:v]format=rgba,fade=t=in:st=0:d=0.8:alpha=1,fade=t=out:st=4.2:d=1.2:alpha=1[hook]")
filters.append(f"[5:v]format=rgba,fade=t=in:st=41.5:d=1.0:alpha=1[endc]")
filters.append("[x3][hook]overlay=0:0[h1]")
filters.append("[h1][endc]overlay=0:0,format=yuv420p[vout]")

final = os.path.join(OUT, "sumthing-asmr-first.mp4")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
    "-loop", "1", "-t", str(DUR), "-i", hook,
    "-loop", "1", "-t", str(DUR), "-i", end,
    "-i", wav,
    "-filter_complex", ";".join(filters),
    "-map", "[vout]", "-map", "6:a",
    "-af", "loudnorm=I=-16:TP=-2:LRA=7",
    "-t", str(DUR),
    "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
    "-movflags", "+faststart", final]
subprocess.run(cmd, check=True)
print("built", final)
