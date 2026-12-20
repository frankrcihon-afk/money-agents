#!/usr/bin/env python3
"""SumThing ASMR: glass Christmas ornament tapping + scratching (Dec 19, 2026, 10:20 PM ET run).
Adapted from 2026-12-13-sumthing-asmr-fireplace-snow/build_asmr.py.
Video: Coverr Christmas ornament B-roll (see SOURCES.md), vertical 720x1280, 45s, crossfades, loop ending.
Audio: synthesized locally — resonant glass-ornament taps (sine partials + nail clicks)
and soft fingernail scratching strokes over a faint room bed.
No talking/narration, no copyrighted audio. Gentle loudness: loudnorm I=-18, TP=-4.
"""
import subprocess, os, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

random.seed(121922); np.random.seed(121922)
OUT = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(OUT, "clips")
STAGE = os.path.expanduser("~/broll_stage/asmr-ornament-tapping")
os.makedirs(STAGE, exist_ok=True)
DUR = 45.0
W, H = 720, 1280

sr = 48000
n = int(DUR * sr)
t = np.arange(n) / sr

def lowpass(x, cutoff, sr):
    X = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / sr)
    gain = 1.0 / (1.0 + (freqs / cutoff) ** 4)
    return np.fft.irfft(X * gain, len(x))

def bandpass(x, lo, hi, sr):
    return lowpass(x, hi, sr) - lowpass(x, lo, sr)

def pan_add(buf, sig, start, pan):
    gl = np.sqrt((1 - pan) / 2); gr = np.sqrt((1 + pan) / 2)
    end = min(len(buf), start + len(sig))
    if end <= start: return
    buf[start:end, 0] += sig[:end-start] * gl
    buf[start:end, 1] += sig[:end-start] * gr

mix = np.zeros((n, 2))

# faint warm room bed
for ch in range(2):
    bed = lowpass(np.random.randn(n), 450, sr)
    bed /= np.max(np.abs(bed)) + 1e-9
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * 0.035 * t + ch * 2.1)
    mix[:, ch] += bed * swell * 0.030

def glass_tap(pos, pan, amp=None, base=None):
    """One fingernail tap on a glass ornament: nail click + resonant partials."""
    amp = amp or random.uniform(0.05, 0.11)
    base = base or random.uniform(1700, 3800)
    dur = random.uniform(0.35, 0.75); length = int(dur * sr); tt = np.arange(length) / sr
    sig = np.zeros(length)
    for mult, gain, decay in [(1.0, 1.0, 9), (2.76, 0.45, 14), (5.40, 0.18, 22), (8.93, 0.06, 30)]:
        f = base * mult
        if f < 16000:
            sig += gain * np.sin(2 * np.pi * f * tt + random.uniform(0, 6.28)) * np.exp(-tt * decay * random.uniform(0.85, 1.2))
    # soft nail click at the attack
    cl = int(0.025 * sr); ct = np.arange(cl) / sr
    click = bandpass(np.random.randn(cl), 2800, 8500, sr)
    click /= np.max(np.abs(click)) + 1e-9
    sig[:cl] += click * np.exp(-ct * 160) * 0.55
    sig *= (1 - np.exp(-tt * 900))  # near-instant but click-free attack
    sig /= np.max(np.abs(sig)) + 1e-9
    pan_add(mix, sig * amp, int(pos * sr), pan)

def scratch(pos, pan):
    """Slow fingernail scratching stroke across glass: modulated band noise."""
    dur = random.uniform(1.2, 2.3); length = int(dur * sr); tt = np.arange(length) / sr
    noise = bandpass(np.random.randn(length), 2400, 7200, sr)
    noise /= np.max(np.abs(noise)) + 1e-9
    env = (np.sin(np.pi * tt / dur) ** 1.5) * (0.65 + 0.35 * np.sin(2 * np.pi * random.uniform(9, 15) * tt))
    pan_add(mix, noise * env * random.uniform(0.020, 0.032), int(pos * sr), pan)

# tapping pattern: clusters of taps alternating sides, pauses for scratching
pos = 0.6
while pos < DUR - 2.0:
    pan = random.uniform(-0.75, 0.75)
    base = random.uniform(1700, 3600)  # same ornament within a cluster
    for _ in range(random.randint(3, 7)):
        if pos >= DUR - 1.2: break
        glass_tap(pos, pan + random.uniform(-0.12, 0.12), base=base * random.uniform(0.97, 1.03))
        if random.random() < 0.22:  # occasional soft double-clink
            glass_tap(pos + random.uniform(0.09, 0.16), -pan * 0.6, amp=random.uniform(0.025, 0.05),
                      base=base * random.uniform(1.15, 1.35))
        pos += random.uniform(0.34, 0.85)
    if pos < DUR - 3.0 and random.random() < 0.8:
        scratch(pos + 0.15, random.uniform(-0.6, 0.6))
        pos += random.uniform(1.6, 2.6)
    pos += random.uniform(0.4, 1.1)

fi = int(1.2 * sr); fo = int(2.5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.05) * 0.72
pcm = (mix * 32767).astype(np.int16)
wav = os.path.join(STAGE, "ornament-tapping.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(pcm.tobytes())
print("audio written", wav)

def font(sz):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def text_png(path, lines):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for text, sz, yy, alpha in lines:
        f = font(sz)
        bbox = d.textbbox((0, 0), text, font=f)
        tw = bbox[2] - bbox[0]
        x = (W - tw) // 2
        d.text((x+2, yy+2), text, font=f, fill=(0, 0, 0, int(alpha*0.55)))
        d.text((x, yy), text, font=f, fill=(255, 255, 255, alpha))
    img.save(path)

hook = os.path.join(STAGE, "hook.png")
text_png(hook, [("glass ornament tapping", 40, 200, 235),
                ("no talking · sound on", 28, 268, 190)])
end = os.path.join(STAGE, "end.png")
text_png(end, [("Follow @SumThingASMRHQ", 38, 1040, 235),
               ("new relaxing sounds every night", 26, 1100, 190)])

# ornament close-ups, loop back to the opening clip; crop band per probe frames
segs = [
    ("coverr-close-up-of-christmas-ornaments-6520.mp4", 1, 12, "(iw-ow)/2"),
    ("coverr-ornaments-on-a-christmas-tree-604.mp4", 1, 11, "iw-ow"),
    ("coverr-christmas-tree-ornaments-3644.mp4", 1, 11, "0"),
    ("coverr-baubles-on-a-christmas-tree-4931.mp4", 1, 8, "iw-ow"),
    ("coverr-close-up-of-christmas-ornaments-6520.mp4", 14, 7, "(iw-ow)/2"),
]
inputs, filters = [], []
for i, (clip, start, d, cx) in enumerate(segs):
    inputs += ["-stream_loop", "-1", "-i", os.path.join(CLIPS, clip)]
    filters.append(
        f"[{i}:v]trim=start={start}:duration={d},setpts=PTS-STARTPTS,fps=30,"
        f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={W}:{H}:{cx}:0,setsar=1,eq=brightness=-0.02:saturation=0.98[v{i}]")
filters.append("[v0][v1]xfade=transition=fade:duration=1:offset=11[x1]")
filters.append("[x1][v2]xfade=transition=fade:duration=1:offset=21[x2]")
filters.append("[x2][v3]xfade=transition=fade:duration=1:offset=31[x3]")
filters.append("[x3][v4]xfade=transition=fade:duration=1:offset=38[x4]")
filters.append("[5:v]format=rgba,fade=t=in:st=0:d=0.8:alpha=1,fade=t=out:st=4.2:d=1.2:alpha=1[hook]")
filters.append("[6:v]format=rgba,fade=t=in:st=41.5:d=1.0:alpha=1[endc]")
filters.append("[x4][hook]overlay=0:0[h1]")
filters.append("[h1][endc]overlay=0:0,format=yuv420p[vout]")

final = os.path.join(OUT, "2026-12-19-sumthing-asmr-ornament-tapping.mp4")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
    "-loop", "1", "-t", str(DUR), "-i", hook,
    "-loop", "1", "-t", str(DUR), "-i", end,
    "-i", wav,
    "-filter_complex", ";".join(filters),
    "-map", "[vout]", "-map", "7:a",
    "-af", "loudnorm=I=-18:TP=-4:LRA=7",
    "-t", str(DUR),
    "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
    "-movflags", "+faststart", final]
subprocess.run(cmd, check=True)
print("built", final)
