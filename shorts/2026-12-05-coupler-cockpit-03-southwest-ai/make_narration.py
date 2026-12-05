#!/usr/bin/env python3
"""Narration for Coupler & Cockpit Ep 3 — Southwest AI plans + trademark filings.
Voice: avocado_v2:History ("Learned Globe") — same voice as Ep 2, sentence-by-sentence."""
import subprocess, os, sys, time

OUT = os.path.dirname(os.path.abspath(__file__))
SPEED = os.environ.get("TTS_SPEED", "100")
# (chunk_id, text) — wording is Frank's script verbatim; long sentences split
# at the em dash into sub-chunks exactly as Ep 2 did (05a/05b).
segments = [
    ("00", "Southwest just put an airline inside ChatGPT."),
    ("01", "First U.S. carrier to do it: the AI finds your flights — then hands you to Southwest dot com to actually pay."),
    ("02", "But here's the bigger plan."),
    ("03", "By 2028, Southwest moves its entire tech stack to Amazon's cloud."),
    ("04a", "Over 2,700 developers already use AI coding agents to rebuild the site"),
    ("04b", "after the 2022 meltdown cancelled 16,500 flights."),
    ("05a", "And their newest trademark filings? All still pending"),
    ("05b", "and zero are AI names."),
    ("06", "HEART STANDARD. ENTER AIRPLANE MODE. LOVE IN THE AIR."),
    ("07", "The AI is the engine… but the brand is still the product."),
]
for cid, text in segments:
    out = os.path.join(OUT, f"narration-{cid}.mp3")
    rc = 1
    for attempt in range(4):
        result = subprocess.run(
            ["/opt/hatch/bin/tts", "speak", "--output", out, "--language", "en",
             "--voice", "avocado_v2:History", "--speed", SPEED, "--text-stdin"],
            input=text, text=True, capture_output=True,
        )
        print(cid, "attempt", attempt, result.returncode, result.stdout.strip(), result.stderr.strip())
        rc = result.returncode
        if rc == 0:
            break
        time.sleep(10)  # refusals are intermittent; retry clears them
    if rc != 0:
        sys.exit(rc)
    time.sleep(8)
with open(os.path.join(OUT, "audio_list.txt"), "w") as f:
    for cid, _ in segments:
        f.write(f"file 'narration-{cid}.mp3'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
                os.path.join(OUT, "audio_list.txt"), "-c", "copy",
                os.path.join(OUT, "narration.mp3")], check=True)
print("narration.mp3 assembled")
