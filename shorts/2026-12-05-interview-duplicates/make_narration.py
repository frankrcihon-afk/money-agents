#!/usr/bin/env python3
import subprocess, os, sys, time
OUT = os.path.dirname(os.path.abspath(__file__))
segments = [
    "They will ask you this in a data analyst interview.",
    "How do you find duplicate rows in a table?",
    "But here's the catch — most candidates overcomplicate it.",
    "GROUP BY the columns, then HAVING COUNT star greater than one. That's it — every duplicate, in one query.",
    "Say it out loud, walk through it calmly, and you sound like someone who's done this before… which is why they will ask you this in a data analyst interview.",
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
