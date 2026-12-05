#!/usr/bin/env python3
"""Narration for SumThing Sports Ep 2 — Ohtani's $700M contract.
Voice: avocado_v2:History ("Learned Globe"), sentence-by-sentence, fleet pipeline.
Renders RAW chunks only; build.py paces them (atempo) and assembles narration.mp3."""
import subprocess, os, sys, time

OUT = os.path.dirname(os.path.abspath(__file__))
SPEED = os.environ.get("TTS_SPEED", "100")
segments = [
    ("00", "Shohei Ohtani signed for 700 million dollars."),
    ("01", "His actual paycheck this year? Two million."),
    ("02", "Here's the wildest contract structure in sports."),
    ("03", "Ohtani deferred 680 of the 700 million."),
    ("04a", "He takes 2 million a year now"),
    ("04b", "then 68 million a year from 2034 to 2043, when he may not even be playing."),
    ("05", "Why?"),
    ("06", "It frees the Dodgers to spend on other stars TODAY."),
    ("07", "But even at 2 million, do the math."),
    ("08", "That's about $5,479 a day."),
    ("09", "$228 an hour."),
    ("10", "Every hour — even while he sleeps."),
    ("11", "And when the deferred money starts?"),
    ("12", "$68 million a year is $186,000 a day."),
    ("13", "Which is how one contract pays like two different careers."),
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
