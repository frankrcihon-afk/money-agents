#!/usr/bin/env python3
"""Build SumThing Sports long-form #1 (Dec 5, 2026) — athlete money breakdown.
Reuses build_longform_dec05.py pipeline (TTS narration + PIL cards + ffmpeg),
but tries the Sports channel voice (avocado_v2:History, "Learned Globe") first,
falling back to the default voice per segment. Resumable: skips existing mp3s/cards.
"""
import json, os, subprocess, sys, time

sys.path.insert(0, os.path.expanduser("~/workspace/projects/money-agents/shorts"))
import build_longform_dec05 as B

def tts(text, out):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return B.probe_dur(out)
    for attempt, wait in enumerate([8, 12, 16, 20, 25, 30]):
        for voice_args in (["--voice", "avocado_v2:History"], []):
            r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--output", out, "--language", "en",
                                *voice_args, "--text-stdin"],
                               input=text, text=True, capture_output=True)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 1000:
                time.sleep(8)
                return B.probe_dur(out)
            if os.path.exists(out):
                os.remove(out)
        print(f"TTS attempt {attempt+1} failed for {out}; waiting {wait}s", flush=True)
        time.sleep(wait)
    print("TTS FAILED after retries", out, flush=True)
    sys.exit(1)

B.tts = tts

VIDEO = {
 "slug": "sports-athlete-money", "dir": "2026-12-05-longform-sports-athlete-money",
 "channel": "SumThing Sports", "handle": "@SumThingSports",
 "theme": ((10, 30, 68), (255, 140, 40)),
 "title": "Where a $200M Contract ACTUALLY Goes",
 "question": "Which athlete's contract blows your mind most — Bonilla's or Ohtani's?",
 "thumbs": {"A": ["PAID TO", "NOT PLAY"], "B": ["$1.19M", "EVERY JULY"],
            "C": ["SIGNED $700M", "GOT $2M"], "D": ["HE GETS", "WHAT?!"]},
 "segments": [
  ("THE RESULT", ["$200M Contract.", "Not $200M in the Bank."],
   "Here's the result before we start: a two-hundred-million-dollar contract does not mean two hundred million in the bank. By the end you'll know exactly where every dollar goes — and the last stop turns millions into tens of millions.",
   "$200M on paper. Far less in the bank."),
  ("1 OF 6  •  TAXES", ["Taxes Take", "the First Bite"],
   "Stop one: taxes — the biggest bite, and it comes first. The top federal rate is thirty-seven percent, and a California team adds another thirteen-point-three on top. Play a game in another state, and that state wants a cut too. Add it up, and close to half the headline number can be gone before the player sees a dollar.",
   "Top rates: 37% federal, 13.3% California."),
  ("2 OF 6  •  THE AGENT", ["The Agent's", "Cut: About 3%"],
   "Stop two: the agent. A typical agent takes about three percent — that's six million dollars on a two-hundred-million deal, before the player buys a single thing. And that's before managers, lawyers and trainers take their pieces too.",
   "About 3% to the agent. Millions, before anything else."),
  ("3 OF 6  •  THE DEFERRAL", ["Bonilla: Paid", "$1.19M a Year to NOT Play"],
   "Stop three: the deferral trick — and nobody does it like Bobby Bonilla. In 2000 the Mets owed him 5.9 million. Instead of paying, they deferred it at eight percent interest. Twenty-five years of compounding turned 5.9 million into almost thirty million — and he still gets one-point-one-nine million dollars every July first, until 2035.",
   "$5.9M deferred at 8% became almost $30M."),
  ("4 OF 6  •  OHTANI", ["Ohtani: $700M Deal.", "$2M Paycheck."],
   "Stop four: the wildest contract in sports. Shohei Ohtani signed for seven hundred million dollars — and deferred six hundred and eighty of it. His paycheck right now is two million a year. The other sixty-eight million a year starts in 2034, and runs to 2043, when he may not even be playing.",
   "$680M of $700M deferred. $2M a year now."),
  ("5 OF 6  •  THE TEAM", ["Why Teams LOVE", "Deferring"],
   "Stop five: why teams love this. Deferring Ohtani's money frees the Dodgers to sign other stars today — the contract looks huge, but the yearly cost stays small. And the player gets paid later, with the money growing in the meantime. Everybody wins — as long as the team can actually pay later.",
   "Deferred money today buys stars today."),
  ("6 OF 6  •  THE REAL PAYCHECK", ["$228 an Hour.", "Even While He Sleeps."],
   "And the finale, the number that breaks brains: even at two million a year, Ohtani makes about five-thousand-four-hundred-seventy-nine dollars a day — two hundred twenty-eight dollars an hour, every hour, even while he sleeps. And when the deferred money starts? Sixty-eight million a year is a hundred eighty-six thousand dollars a day. One contract, two different careers.",
   "$5,479 a day now. $186,000 a day later."),
  ("RECAP", ["Taxes. Agent.", "Defer. Repeat."],
   "Recap: taxes take the first bite, the agent takes about three percent, deferrals turn millions into tens of millions, and the real paycheck is measured per day — not per contract.",
   "The headline number is never the paycheck."),
  ("", ["Follow @SumThingSports"],
   "If this changed how you see athlete money, like and subscribe — the numbers behind the athletes, every single day. Follow at SumThing Sports.",
   "Like + subscribe for daily athlete numbers."),
 ],
}

if __name__ == "__main__":
    final, total = B.build(VIDEO)
    manifest_path = os.path.join(B.BASE, "2026-12-05-longform-manifest.json")
    manifest = json.load(open(manifest_path))
    manifest["sports-athlete-money"] = {
        "file": final, "duration": round(total, 2), "title": VIDEO["title"],
        "channel": VIDEO["channel"], "handle": VIDEO["handle"],
        "question": VIDEO["question"], "dir": VIDEO["dir"]}
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)
    print(json.dumps(manifest["sports-athlete-money"], indent=2))
