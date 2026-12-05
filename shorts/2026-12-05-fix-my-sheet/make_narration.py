#!/usr/bin/env python3
import subprocess, os, sys, time
OUT = os.path.dirname(os.path.abspath(__file__))
segments = [
    "This spreadsheet is a mess.",
    "Same customer, three spellings. Extra spaces, random capitals, duplicate rows — and your totals are wrong because of it.",
    "But here's the catch — don't fix it by hand.",
    "TRIM kills the extra spaces. PROPER fixes the capitals. Then Data, Remove Duplicates, and the duplicates are gone.",
    "Three clicks. Thirty seconds. And your numbers finally add up… which is why this spreadsheet was a mess.",
    "Like this video and follow SumThing Data for a new tip every day.",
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
