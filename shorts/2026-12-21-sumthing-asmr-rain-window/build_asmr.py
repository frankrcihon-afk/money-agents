#!/usr/bin/env python3
"""SumThing ASMR: rain on window (Dec 21, 2026, 1:20 AM ET run).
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
STAGE = os.path.expanduser("~/broll_stage/asmr-rain-window")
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

# faint room bed
for ch in range(2):
    bed = lowpass(np.random.randn(n), 350, sr); bed /= np.max(np.abs(bed))+1e-9
    mix[:,ch] += bed*0.018
# gentle rain: filtered noise bed with slow swells + soft droplet plinks
for ch in range(2):
    rain = bandpass(np.random.randn(n), 400, 5200, sr)
    rain /= np.max(np.abs(rain))+1e-9
    swell = 0.75 + 0.25*np.sin(2*np.pi*t/17 + ch*0.7) * np.sin(2*np.pi*t/29)
    mix[:,ch] += rain*0.14*swell
    patter = bandpass(np.random.randn(n), 1800, 7500, sr)
    patter /= np.max(np.abs(patter))+1e-9
    mix[:,ch] += patter*0.035
def plink(pos,pan):
    dur=random.uniform(0.18,0.35); length=int(dur*sr); tt=np.arange(length)/sr
    f=random.uniform(900,2400)
    sig=np.sin(2*np.pi*f*tt + 2.5*np.exp(-tt*30))*np.exp(-tt*22)*0.5
    sig+=np.sin(2*np.pi*f*1.5*tt)*np.exp(-tt*35)*0.15
    pan_add(mix,sig*random.uniform(0.03,0.07),int(pos*sr),pan)
pos=0.8
while pos<DUR-1.5:
    plink(pos,random.uniform(-0.7,0.7)); pos+=random.uniform(0.6,2.2)
fi = int(1.2 * sr); fo = int(2.5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.05) * 0.72
pcm = (mix * 32767).astype(np.int16)
wav = os.path.join(STAGE, "rain-window.wav")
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
text_png(hook, [("rain on the window", 40, 200, 235),
                ("no talking · sound on", 28, 268, 190)])
end = os.path.join(STAGE, "end.png")
text_png(end, [("Follow @SumThingASMRHQ", 38, 1040, 235),
               ("new relaxing sounds every night", 26, 1100, 190)])

# ornament close-ups, loop back to the opening clip; crop band per probe frames
segs = [
    ("coverr-raindrops-on-the-window-7102.mp4", 0.5, 12, "(iw-ow)/2"),
    ("coverr-raindrops-falling-on-a-hand-5811.mp4", 0.5, 11, "(iw-ow)/2"),
    ("coverr-rain-on-a-puddle-4247.mp4", 0.5, 11, "(iw-ow)/2"),
    ("coverr-rain-falling-on-windshield-6625.mp4", 0.5, 8, "(iw-ow)/2"),
    ("coverr-raindrops-on-the-window-7102.mp4", 3.5, 7, "(iw-ow)/2"),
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

final = os.path.join(OUT, "2026-12-21-sumthing-asmr-rain-window.mp4")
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
