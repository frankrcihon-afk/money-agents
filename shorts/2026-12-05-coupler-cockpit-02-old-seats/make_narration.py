#!/usr/bin/env python3
import subprocess, os, sys, time
OUT = os.path.dirname(os.path.abspath(__file__))
segments = [
    "Your airplane seat doesn't die with the plane.",
    "The good ones get rescued — airlines and refurbishers buy them cheap, re-skin them, and fly them again on smaller carriers.",
    "But here's the weird part.",
    "First-class seats end up in home theaters, offices, even restaurants.",
    "Flight simulators use real ones.",
    "And the worn-out rest? Shredded — leather, foam, and aluminum, all recycled.",
    "So the seat you flew in last summer might be someone's couch right now… which is why your airplane seat never really dies.",
]
for i, text in enumerate(segments):
    out = os.path.join(OUT, f"narration-{i:02d}.mp3")
    result = subprocess.run(
        ["/opt/hatch/bin/tts", "speak", "--output", out, "--language", "en", "--voice", "avocado_v2:History", "--text-stdin"],
        input=text, text=True, capture_output=True,
    )
    print(i, result.returncode, result.stdout.strip(), result.stderr.strip())
    if result.returncode != 0:
        sys.exit(result.returncode)
    time.sleep(8)
with open(os.path.join(OUT, "audio_list.txt"), "w") as f:
    for i in range(len(segments)):
        f.write(f"file 'narration-{i:02d}.mp3'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "audio_list.txt"), "-c", "copy", os.path.join(OUT, "narration.mp3")], check=True)
print("narration.mp3 assembled")
