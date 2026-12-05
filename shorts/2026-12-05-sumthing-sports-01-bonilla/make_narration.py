#!/usr/bin/env python3
"""Narration for SumThing Sports Ep 1 — Bobby Bonilla Day.
Voice: avocado_v2:History ("Learned Globe"), sentence-by-sentence, fleet pipeline.
Renders RAW chunks only; build.py paces them (atempo) and assembles narration.mp3."""
import subprocess, os, sys, time

OUT = os.path.dirname(os.path.abspath(__file__))
SPEED = os.environ.get("TTS_SPEED", "100")
segments = [
    ("00", "A team pays this man 1.19 million dollars every single year… to NOT play baseball."),
    ("01", "Bobby Bonilla retired in 2001."),
    ("02a", "But every July 1st, the Mets wire him $1,193,248"),
    ("02b", "and they will until 2035."),
    ("03", "Here's how."),
    ("04", "In 2000, the Mets owed him 5.9 million."),
    ("05", "Instead of paying it, they deferred it — at 8 percent interest."),
    ("06", "Twenty-five years of compounding turned 5.9 million into almost 30 million."),
    ("07", "The owners figured they'd earn even more investing that money elsewhere."),
    ("08", "That fund was with Bernie Madoff."),
    ("09", "Which is why a man retired for two decades still gets paid like a star every July 1st."),
]
for cid, text in segments:
    out = os.path.join(OUT, f"narration-{cid}.mp3")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        print(cid, "exists, skipping", flush=True)
        continue
    rc = 1
    for attempt in range(5):
        result = subprocess.run(
            ["/opt/hatch/bin/tts", "speak", "--output", out, "--language", "en",
             "--voice", "avocado_v2:History", "--speed", SPEED, "--text-stdin"],
            input=text, text=True, capture_output=True,
        )
        print(cid, "attempt", attempt, result.returncode, result.stdout.strip(), result.stderr.strip(), flush=True)
        rc = result.returncode
        if rc == 0:
            break
        time.sleep(10)  # refusals are intermittent; retry clears them
    if rc != 0:
        sys.exit(rc)
    time.sleep(8)
print("raw chunks done")
