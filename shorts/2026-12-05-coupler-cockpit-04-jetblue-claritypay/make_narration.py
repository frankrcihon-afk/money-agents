#!/usr/bin/env python3
"""Narration for Coupler & Cockpit Ep 4 — JetBlue ClarityPay pay-later.
Voice: avocado_v2:History ("Learned Globe") — same voice as Ep 2/Ep 3, sentence-by-sentence.
Script REVISED Dec 5, 2026 (Frank): adds the "why it took so long — worth the wait" beat;
the TrueBlue-points line moved into that beat. Existing chunk files are reused."""
import subprocess, os, sys, time

OUT = os.path.dirname(os.path.abspath(__file__))
SPEED = os.environ.get("TTS_SPEED", "100")
# (chunk_id, text) — wording is the revised script verbatim; long sentences split
# at natural breaks into sub-chunks exactly as Ep 2/Ep 3 did.
segments = [
    ("00", "JetBlue will now let you FINANCE a plane ticket."),
    ("01a", "At checkout, a company called ClarityPay splits your fare into payments"),
    ("01b", "anywhere from six weeks to four years."),
    ("03", "But here's the catch."),
    ("04a", "The launch deal — zero percent interest for a year"),
    ("04b", "expired in August."),
    ("05", "Today's rates run from zero… all the way to thirty-six percent."),
    ("09", "So why did JetBlue launch YEARS after its rivals?"),
    ("10", "Southwest has rented pay-later since 2021."),
    ("11", "JetBlue refused to bolt on somebody else's brand."),
    ("12", "They waited until financing could live inside TrueBlue itself."),
    ("13", "Points on every financed flight."),
    ("14", "Offers personalized while you shop."),
    ("15a", "Last to launch…"),
    ("15b", "but the only one that's truly theirs."),
    ("08", "Which is how JetBlue ended up letting you finance a plane ticket."),
]
for cid, text in segments:
    out = os.path.join(OUT, f"narration-{cid}.mp3")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        print(cid, "exists, skipping")
        continue
    rc = 1
    for attempt in range(4):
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
with open(os.path.join(OUT, "audio_list.txt"), "w") as f:
    for cid, _ in segments:
        f.write(f"file 'narration-{cid}.mp3'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
                os.path.join(OUT, "audio_list.txt"), "-c", "copy",
                os.path.join(OUT, "narration.mp3")], check=True)
print("narration.mp3 assembled")
