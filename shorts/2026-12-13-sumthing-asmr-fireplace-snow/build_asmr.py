#!/usr/bin/env python3
"""SumThing ASMR: fireplace crackle + snowfall (Dec 13, 2026, 7:20 PM ET run).
Adapted from 2026-12-12-sumthing-asmr-first/build_asmr.py.
Video: Coverr Christmas B-roll (see SOURCES.md), vertical 720x1280, 45s, crossfades, loop ending.
Audio: synthesized locally — soft ornament tapping + tinsel crinkles + gift-wrapping
paper crinkles over a faint room bed. No narration, no copyrighted audio.
Gentle loudness: loudnorm I=-18, TP=-3.
"""
import subprocess, os, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

random.seed(12137); np.random.seed(12137)
OUT = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(OUT, "clips")
STAGE = os.path.expanduser("~/broll_stage/asmr-fireplace-snow")
os.makedirs(STAGE, exist_ok=True)
DUR = 45.0
W, H = 720, 1280

# ---------- audio synthesis ----------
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

# faint warm room bed (very low filtered noise, slow swell)
for ch in range(2):
    white = np.random.randn(n)
    bed = lowpass(white, 500, sr)
    bed /= np.max(np.abs(bed)) + 1e-9
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * 0.04 * t + ch * 2.1)
    mix[:, ch] += bed * swell * 0.045

# fireplace crackle: dense tiny pops over low fire rumble, gentle amplitudes
for ch in range(2):
    white=np.random.randn(n)
    rumble=lowpass(white,300,sr); rumble/=np.max(np.abs(rumble))+1e-9
    swell=0.85+0.15*np.sin(2*np.pi*0.03*t+ch*1.7)
    mix[:,ch]+=rumble*swell*0.10
    hiss=bandpass(np.random.randn(n),1200,5000,sr); hiss/=np.max(np.abs(hiss))+1e-9
    mix[:,ch]+=hiss*0.012
pos=0.3
while pos<DUR-0.5:
    # crackle pop: short filtered noise burst, soft attack/decay, random pan
    dur=random.uniform(0.02,0.09); length=int(dur*sr); tt=np.arange(length)/sr
    noise=bandpass(np.random.randn(length),600,6000,sr)
    env=(1-np.exp(-tt*random.uniform(150,400)))*np.exp(-tt*random.uniform(40,110))
    sig=noise*env; sig/=np.max(np.abs(sig))+1e-9
    sig*=random.uniform(0.015,0.075)
    pan_add(mix,sig,int(pos*sr),random.uniform(-0.8,0.8))
    pos+=random.expovariate(1/0.16)  # ~6 pops/sec average, clustered naturally
# occasional soft log settle: low thump, very gentle
pos=4.0
while pos<DUR-3:
    dur=random.uniform(0.25,0.5); length=int(dur*sr); tt=np.arange(length)/sr
    f=random.uniform(70,120)
    sig=np.sin(2*np.pi*f*tt)*np.exp(-tt*random.uniform(8,14))*random.uniform(0.03,0.06)
    pan_add(mix,sig,int(pos*sr),random.uniform(-0.4,0.4))
    pos+=random.uniform(6,11)
# snowfall hush swells: slow filtered-noise breaths in later half
for start_s in [18,27,36]:
    dur=6.0; length=int(dur*sr); tt=np.arange(length)/sr
    noise=bandpass(np.random.randn(length),400,2500,sr); noise/=np.max(np.abs(noise))+1e-9
    sig=noise*(np.sin(np.pi*tt/dur)**2)*0.025
    pan_add(mix,sig,int(start_s*sr),random.uniform(-0.3,0.3))

# gentle fades + soft limit (no sudden peaks)
fi = int(1.5 * sr); fo = int(2.5 * sr)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.1) * 0.75
pcm = (mix * 32767).astype(np.int16)
wav = os.path.join(STAGE, "fireplace-snow.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(pcm.tobytes())
print("audio written", wav)

# ---------- text overlays (minimal) ----------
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
text_png(hook, [("fireplace crackle + snowfall", 40, 200, 235),
                ("sound on · breathe out", 28, 268, 190)])
end = os.path.join(STAGE, "end.png")
text_png(end, [("Follow @SumThingASMRHQ", 38, 1040, 235),
               ("new relaxing sounds every night", 26, 1100, 190)])

# ---------- video assembly ----------
# roaring fire -> lit fire -> snowy forest -> campfire -> roaring fire (loop close)
segs = [
    ("a-roaring-fire-6465.mp4", 13),
    ("a-lit-fire-2170.mp4", 12),
    ("forest-covered-in-snow-6321.mp4", 12),
    ("campfire-5269.mp4", 8),
    ("a-roaring-fire-6465.mp4", 6),
]
inputs, filters = [], []
for i, (clip, d) in enumerate(segs):
    inputs += ["-stream_loop", "-1", "-i", os.path.join(CLIPS, clip)]
    filters.append(
        f"[{i}:v]trim=duration={d},setpts=PTS-STARTPTS,fps=30,"
        f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={W}:{H},setsar=1,eq=brightness=-0.02:saturation=0.95[v{i}]")
filters.append("[v0][v1]xfade=transition=fade:duration=1:offset=12[x1]")
filters.append("[x1][v2]xfade=transition=fade:duration=1:offset=23[x2]")
filters.append("[x2][v3]xfade=transition=fade:duration=1:offset=34[x3]")
filters.append("[x3][v4]xfade=transition=fade:duration=1:offset=41[x4]")
filters.append("[5:v]format=rgba,fade=t=in:st=0:d=0.8:alpha=1,fade=t=out:st=4.2:d=1.2:alpha=1[hook]")
filters.append("[6:v]format=rgba,fade=t=in:st=41.5:d=1.0:alpha=1[endc]")
filters.append("[x4][hook]overlay=0:0[h1]")
filters.append("[h1][endc]overlay=0:0,format=yuv420p[vout]")

final = os.path.join(OUT, "2026-12-13-sumthing-asmr-fireplace-snow.mp4")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
    "-loop", "1", "-t", str(DUR), "-i", hook,
    "-loop", "1", "-t", str(DUR), "-i", end,
    "-i", wav,
    "-filter_complex", ";".join(filters),
    "-map", "[vout]", "-map", "7:a",
    "-af", "loudnorm=I=-18:TP=-3:LRA=7",
    "-t", str(DUR),
    "-c:v", "libx264", "-crf", "19", "-preset", "medium",
    "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
    "-movflags", "+faststart", final]
subprocess.run(cmd, check=True)
print("built", final)
