#!/usr/bin/env python3
"""Build all 5 daily long-form videos (Dec 5, 2026) — narration + cards + assembly + thumbnails.
Pipeline: /opt/hatch/bin/tts -> PIL cards (captions burned in) -> ffmpeg zoompan + concat.
Resumable: skips TTS/cards that already exist.
"""
import json, os, subprocess, sys, textwrap, time

BASE = os.path.expanduser("~/workspace/projects/money-agents/shorts")
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT = BOLD
SHOCKED = os.path.join(BASE, "thumbs",
    "media-generation-shocked-face-generic-0-a7f4a57e-84fb-440b-a077-a8f7ba63bc59.png")

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720

def font(path, size):
    return ImageFont.truetype(path, size)

def probe_dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())

def tts(text, out):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return probe_dur(out)
    for attempt, wait in enumerate([8, 12, 16, 20, 25, 30]):
        r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--output", out, "--language", "en",
                            "--text-stdin"],
                           input=text, text=True, capture_output=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 1000:
            time.sleep(8)
            return probe_dur(out)
        print(f"TTS attempt {attempt+1} failed for {out}; waiting {wait}s")
        if os.path.exists(out):
            os.remove(out)
        time.sleep(wait)
    print("TTS FAILED after retries", out)
    sys.exit(1)

def wrap(d, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def card(out, theme, kicker, title_lines, caption, channel, title_size=76):
    bg, accent = theme
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=accent)
    d.rectangle([0, H - 10, W, H], fill=accent)
    d.text((40, 28), channel, font=font(BOLD, 26), fill=accent)
    y = 108
    if kicker:
        w = d.textlength(kicker, font=font(BOLD, 30))
        d.text(((W - w) / 2, y), kicker, font=font(BOLD, 30), fill=accent)
        y += 52
    for line in title_lines:
        f = font(BOLD, title_size)
        w = d.textlength(line, font=f)
        d.text(((W - w) / 2, y), line, font=f, fill=(255, 255, 255))
        y += title_size + 10
    # caption band at bottom
    cap_f = font(REG, 28)
    lines = wrap(d, caption, cap_f, W - 120)
    band_h = len(lines) * 40 + 36
    band_y = H - 10 - band_h
    d.rectangle([0, band_y, W, H - 10], fill=(0, 0, 0))
    cy = band_y + 18
    for line in lines:
        w = d.textlength(line, font=cap_f)
        d.text(((W - w) / 2, cy), line, font=cap_f, fill=(255, 255, 255))
        cy += 40
    img.save(out)

def ffmpeg_card(png, seconds, out):
    frames = int(round(seconds * 24))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-vf",
        "scale=2560:1440,zoompan=z='min(zoom+0.0012,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,format=yuv420p",
        "-t", str(seconds), "-frames:v", str(frames), "-c:v", "libx264",
        "-preset", "medium", "-crf", "20", "-an", out], check=True)

def thumb(out, theme, lines, accent_words=(), big=110):
    bg, accent = theme
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=accent)
    d.rectangle([0, H - 14, W, H], fill=accent)
    y = 200
    for line in lines:
        f = font(BOLD, big)
        w = d.textlength(line, font=f)
        d.text(((W - w) / 2, y), line, font=f, fill=(255, 255, 255))
        y += big + 12
    img.save(out)

def thumb_shocked(out, theme, lines):
    bg, accent = theme
    base = Image.open(SHOCKED).convert("RGB").resize((W, H))
    d = ImageDraw.Draw(base)
    d.rectangle([0, 0, W, 150], fill=(0, 0, 0))
    y = 30
    for line in lines:
        f = font(BOLD, 64)
        w = d.textlength(line, font=f)
        d.text(((W - w) / 2, y), line, font=f, fill=(255, 255, 255))
        y += 74
    base.save(out)

VIDEOS = [
{
 "slug": "data-sql-interview", "dir": "2026-12-05-longform-data-sql-interview",
 "channel": "SumThing Data", "handle": "@SumThingData",
 "theme": ((11, 42, 74), (46, 204, 113)),
 "title": "6 SQL Patterns That ACE Your Next Interview",
 "question": "Which SQL pattern trips YOU up most in interviews?",
 "thumbs": {"A": ["LAND THAT", "JOB"], "B": ["90% OF", "QUESTIONS"], "C": ["STOP BLANKING", "OUT"], "D": ["WAIT... WHAT?!"]},
 "segments": [
  ("THE RESULT", ["6 Patterns Answer", "90% of SQL Questions"],
   "Here's the finished result: six SQL patterns answer ninety percent of interview questions. And pattern one starts in five seconds — filtering, the one every interview opens with.",
   "Six patterns. Ninety percent of SQL interview questions."),
  ("1 OF 6  •  FILTERING", ["WHERE + AND / OR"],
   "Pattern one: filtering. WHERE, AND, OR, and NOT. Interviewers start here because sloppy filters return wrong rows. Filter first, aggregate later — never the other way around.",
   "Filter first. Aggregate later."),
  ("2 OF 6  •  JOINS", ["JOINs: Who's Missing?"],
   "Pattern two: JOINs. INNER JOIN keeps only matches. LEFT JOIN keeps everyone on the left — and WHERE the right side IS NULL finds the customers with zero orders. That missing-rows trick is an interview classic.",
   "LEFT JOIN + IS NULL finds the missing rows."),
  ("3 OF 6  •  GROUPING", ["GROUP BY + HAVING"],
   "Pattern three: GROUP BY with HAVING. GROUP BY slices the data, HAVING filters the groups. WHERE filters rows before grouping; HAVING filters groups after. Mix them up and the query is wrong.",
   "WHERE filters rows. HAVING filters groups."),
  ("4 OF 6  •  WINDOWS", ["Window Functions"],
   "Pattern four: window functions. ROW_NUMBER, RANK, and running totals with OVER and PARTITION BY. Need the top two salespeople per region? ROW_NUMBER does it in one pass — no self-join needed.",
   "ROW_NUMBER: top N per group, one pass."),
  ("5 OF 6  •  CTEs", ["CTEs + Subqueries"],
   "Pattern five: CTEs and subqueries. A WITH clause names a step so the query reads top to bottom. Interviewers love CTEs because they show you can break a hard problem into clean, named pieces.",
   "WITH names each step. Clean beats clever."),
  ("6 OF 6  •  THE TRAP", ["NULLs + Date Math"],
   "And pattern six — the one interviewers save to trip you up: NULLs and date math. NULL is never equal to anything, not even itself, so use IS NULL, never equals NULL. And date differences hide off-by-one errors everywhere.",
   "NULL equals nothing — not even itself."),
  ("RECAP", ["Six Patterns.", "One Interview."],
   "Recap: filter first, JOIN for the missing rows, GROUP BY with HAVING, window functions for rankings, CTEs for clarity, and respect the NULLs. Practice these six and walk in ready.",
   "Filter. Join. Group. Rank. Name it. Respect NULL."),
  ("", ["Follow @SumThingData"],
   "If this helped, like the video and subscribe — new data tips every single day. Follow at SumThing Data for daily data tips.",
   "Like + subscribe for daily data tips."),
 ],
},
{
 "slug": "coupler-plane-vs-train", "dir": "2026-12-05-longform-coupler-plane-vs-train",
 "channel": "Coupler & Cockpit", "handle": "@CouplerAndCockpit",
 "theme": ((18, 38, 66), (255, 176, 32)),
 "title": "NYC to Boston: Plane vs Train — Who ACTUALLY Wins?",
 "question": "Plane or train — what would YOU pick for NYC to Boston?",
 "thumbs": {"A": ["DOOR", "TO DOOR"], "B": ["3H 30M", "FLAT"], "C": ["AIRPORTS STEAL", "HOURS"], "D": ["NO WAY?!"]},
 "segments": [
  ("THE RESULT", ["The Train Wins", "Door to Door"],
   "Here's the result before we start: door to door, the train beats the plane from New York to Boston. And the reason is step one — the clock doesn't start at the runway, it starts at your front door.",
   "Door to door, the train beats the plane."),
  ("1 OF 6  •  THE CLOCK", ["The Clock Starts", "at Your Door"],
   "Step one: the real clock. A flight is about an hour in the air — but add getting to the airport, security, boarding, and getting out of Logan, and it's three-plus hours of your day. The train leaves from the middle of Manhattan.",
   "The flight is 1 hour. The trip is 3+."),
  ("2 OF 6  •  THE TRAIN", ["Acela: 3.5 Hours", "City Center to Center"],
   "Step two: the train. Amtrak's Acela runs Penn Station to South Station in about three and a half hours, downtown to downtown. You walk on minutes before departure, and there's real legroom and Wi-Fi the whole way.",
   "Downtown to downtown. Walk on, sit down."),
  ("3 OF 6  •  THE PLANE", ["The Shuttle: Fast", "in the Air, Slow Everywhere Else"],
   "Step three: the plane. The shuttle is genuinely fast once you're airborne — but the airport is the tax. Security lines, boarding queues, taxiing, and the ride back into Boston eat the entire time advantage.",
   "Fast in the air. Slow everywhere else."),
  ("4 OF 6  •  THE COST", ["Price: It's Closer", "Than You Think"],
   "Step four: the cost. Booked early, the train is often the cheaper ticket. Booked late, both hurt — but the train never charges you for a bag, a seat choice, or a bottle of water.",
   "Booked early, the train usually wins on price."),
  ("5 OF 6  •  THE RIDE", ["Comfort: Work", "the Whole Way"],
   "Step five: the ride itself. On the train you can open a laptop at your seat from minute one and work for three straight hours. On the plane, you're folded into a middle seat with your tray table up.",
   "Three hours of real work — or none."),
  ("6 OF 6  •  THE VERDICT", ["The Twist: When", "the Plane Wins"],
   "And the twist, saved for last: the plane does win — when you're connecting onward. If Boston is just a layover to somewhere else, fly. But city center to city center, the train takes the crown.",
   "Connecting onward? Fly. Otherwise, ride the rails."),
  ("RECAP", ["Train Wins", "Door to Door"],
   "Recap: the flight wins the air, the train wins the day. Downtown to downtown, with no security line and room to work, Acela takes New York to Boston.",
   "The flight wins the air. The train wins the day."),
  ("", ["Follow @CouplerAndCockpit"],
   "If you love machines that move, like and subscribe — new plane and train stories every day. Follow at Coupler and Cockpit.",
   "Like + subscribe for daily machine stories."),
 ],
},
{
 "slug": "inksprocket-pip-finale", "dir": "2026-12-05-longform-inksprocket-pip-finale",
 "channel": "InkSprocket", "handle": "@InkSprocket",
 "theme": ((58, 28, 92), (255, 120, 200)),
 "title": "Pip's Lost Key Led to a SECRET Train",
 "question": "What do you think is behind Pip's secret door?",
 "thumbs": {"A": ["ONE LAST", "DOOR"], "B": ["6 EPISODES,", "1 ENDING"], "C": ["HE WAS", "LOCKED OUT"], "D": ["IT WAS REAL?!"]},
 "segments": [
  ("THE RESULT", ["Pip's Key Opens", "a Secret Train"],
   "Here's how it ends: Pip's lost key doesn't open his front door — it opens a secret train. And it all starts in five seconds, with the key that wouldn't fit.",
   "The key didn't fit his door. It fit a train."),
  ("1 OF 6  •  EPISODE 1", ["The Key That", "Wouldn't Fit"],
   "Episode one: Pip the Sprocket Bot loses his key, then finds one that looks exactly right — except it won't turn. He tries every door in town. Nothing opens. So he does what any good robot would do: he follows the key instead.",
   "He stopped forcing it — and followed it."),
  ("2 OF 6  •  THE LIGHT", ["The Traffic Light", "That Wanted Disco"],
   "Along the way, Pip meets the traffic light that wanted to be a disco ball. It blinks red, yellow, green — then, just for Pip, it flashes a secret rhythm. Three greens, one red. It's not a malfunction. It's a map.",
   "Three greens, one red. A map, not a glitch."),
  ("3 OF 6  •  THE PLANE", ["A Paper Plane's", "First Day of School"],
   "Next, a paper plane on its first day of school folds itself wrong on purpose, just to see what happens. It loops, it stalls, it lands — right on Pip's shoulder — carrying a message: the train leaves at midnight.",
   "The message: the train leaves at midnight."),
  ("4 OF 6  •  THE MOON", ["The Moon Forgot", "Its Alarm"],
   "Then the moon forgets to set its alarm, so the whole town stays dark a little longer — long enough for Pip to follow the light's rhythm to the old station, where the tracks end at a wall that isn't a wall.",
   "The tracks end at a wall that isn't a wall."),
  ("5 OF 6  •  EPISODE 2", ["Pip Meets a Train", "With a Secret"],
   "Episode two: Pip meets a train with a secret. It's been waiting at the old station for years, with one locked door and one keyhole — shaped exactly like Pip's key. The train has been waiting for him all along.",
   "One keyhole. Shaped exactly like Pip's key."),
  ("6 OF 6  •  THE FINALE", ["The Door Opens —", "NEW!"],
   "And now, the brand-new finale. Pip turns the key. The door swings open — and inside is every lost thing the town ever misplaced: one red balloon, a left sock, and a tiny golden sprocket with Pip's name on it. The train wasn't lost. It was the lost-and-found.",
   "The train was the lost-and-found all along."),
  ("RECAP", ["One Key.", "One Train. One Ending."],
   "Recap: a key that wouldn't fit, a disco traffic light, a paper plane, a sleepy moon, and a train that waited years for the right robot. Pip found his key — and his place.",
   "Pip found his key — and his place."),
  ("", ["Follow @InkSprocket"],
   "If you loved Pip's adventure, like and subscribe — a new animated story every day. Follow at InkSprocket.",
   "Like + subscribe for a new story daily."),
 ],
},
{
 "slug": "math-10-tricks", "dir": "2026-12-05-longform-math-10-tricks",
 "channel": "SumThing Math", "handle": "@SumThingMath",
 "theme": ((74, 28, 110), (255, 140, 40)),
 "title": "10 Mental Math Tricks School NEVER Taught You",
 "question": "Which trick are you trying first?",
 "thumbs": {"A": ["DO IT IN", "YOUR HEAD"], "B": ["3 SECOND", "MULTIPLY"], "C": ["TEACHERS HIDE", "THIS"], "D": ["THAT'S", "IMPOSSIBLE?!"]},
 "segments": [
  ("THE RESULT", ["10 Tricks.", "Zero Calculator."],
   "Here's the result: by the end of this video you'll multiply two-digit numbers in your head, in seconds, with no calculator. And trick one starts right now — multiply anything by eleven.",
   "Ten tricks. Zero calculator. Trick one starts now."),
  ("1 OF 6  •  TIMES 11", ["Multiply by 11", "in 3 Seconds"],
   "Trick one: multiply any two-digit number by eleven. Take 23 times 11. Split the digits: 2 and 3. Add them: 5. Put the sum in the middle: 253. That's it — 23 times 11 is 253, in three seconds.",
   "Split the digits. Add them. Put the sum in the middle."),
  ("2 OF 6  •  SQUARES", ["Square Numbers", "Ending in 5"],
   "Trick two: square any number ending in 5. Take 35 squared. Multiply 3 by the next number up, 4 — that's 12. Then stick 25 on the end: 1225. 35 squared is 1225. Works every single time.",
   "Multiply by the next number up. Then add 25."),
  ("3 OF 6  •  PERCENTS", ["Percents: The", "10% Trick"],
   "Tricks three and four: percents. Ten percent of anything is just move the decimal one place: 10% of 240 is 24. And 15% is 10% plus half of 10% — 24 plus 12 is 36. Tips and discounts, done in your head.",
   "10% is one decimal shift. 15% is 10% plus half."),
  ("4 OF 6  •  TIMES 9", ["Multiply by 9", "on Your Fingers"],
   "Trick five: multiply by 9 on your fingers. Hold up ten fingers. For 9 times 4, fold down finger four. Three fingers on the left, six on the right: 36. Nine times four is 36 — and it works for any single digit.",
   "Fold a finger. Left is tens, right is ones."),
  ("5 OF 6  •  HALVE & DOUBLE", ["Halve and Double", "to Multiply Faster"],
   "Tricks six, seven and eight: halve and double. 16 times 25 looks hard — halve 16 to 8, double 25 to 50, now it's 8 times 50: 400. And splitting numbers works for addition too: 47 plus 38 is 47 plus 40 minus 2 — 85.",
   "Halve one side, double the other. Same answer."),
  ("6 OF 6  •  THE MAGIC ONE", ["97 x 96 in Your Head", "— the Finale Trick"],
   "And the finale, the one that looks like magic: 97 times 96. Both are near 100. 97 is 3 below, 96 is 4 below. Subtract crosswise: 97 minus 4 is 93. Multiply the small numbers: 3 times 4 is 12. Answer: 9312. Ninety-seven times ninety-six is 9312 — in your head.",
   "Cross-subtract, multiply the gaps. 97 x 96 = 9312."),
  ("RECAP", ["Ten Tricks.", "One Brain."],
   "Recap: times eleven, squares ending in five, the ten-percent trick, nines on your fingers, halve and double — and the near-a-hundred finale. Practice one a day and your calculator gets lonely.",
   "Ten tricks, and your calculator gets lonely."),
  ("", ["Follow @SumThingMath"],
   "If your brain feels faster already, like and subscribe — a new math trick every day. Follow at SumThing Math.",
   "Like + subscribe for a new trick daily."),
 ],
},
{
 "slug": "travel-10-mistakes", "dir": "2026-12-05-longform-travel-10-mistakes",
 "channel": "SumThing Travel", "handle": "@SumThingTravel",
 "theme": ((10, 70, 80), (255, 150, 50)),
 "title": "10 Flight Mistakes That Cost You $100+ EVERY Trip",
 "question": "Which of these mistakes has cost YOU the most?",
 "thumbs": {"A": ["KEEP YOUR", "CASH"], "B": ["FLY FOR", "LESS"], "C": ["STOP", "OVERPAYING"], "D": ["I PAID WHAT?!"]},
 "segments": [
  ("THE RESULT", ["Save $100+ on", "Every Single Trip"],
   "Here's the result: fix these ten mistakes and you'll save a hundred dollars or more on every trip you take. And mistake one starts in five seconds — the Tuesday myth.",
   "Fix these ten mistakes. Save $100+ every trip."),
  ("1 OF 6  •  THE MYTH", ["The Cheapest Day", "Is NOT Tuesday"],
   "Mistake one: believing Tuesday is the cheapest day to book. It isn't — not anymore. Airlines change fares constantly, and the real trick is comparing across days and being flexible by even one day, which can cut the fare by a third.",
   "Flex by one day. That beats any weekday myth."),
  ("2 OF 6  •  THE AIRPORT", ["Check the Airport", "Next Door"],
   "Mistake two: only checking your nearest airport. A nearby airport an hour away can be a hundred dollars cheaper — and smaller airports often mean shorter lines and cheaper parking too. Always compare two or three airports.",
   "The airport an hour away can save $100."),
  ("3 OF 6  •  BASIC ECONOMY", ["Basic Economy", "Is a Trap"],
   "Mistakes three and four: basic economy traps. That cheap fare often bans changes, charges for a carry-on, and boards you last — so one checked bag can cost more than the upgrade would have. And never pay for a seat you don't need on a short flight.",
   "One bag fee can erase the whole 'deal'."),
  ("4 OF 6  •  THE LAYOVER", ["The Layover", "Sweet Spot"],
   "Mistakes five and six: layovers. A 45-minute connection looks efficient until one delay strands you overnight. And the opposite mistake — booking a needlessly long layover when a direct flight costs only a little more. Aim for ninety minutes to two hours.",
   "Ninety minutes to two hours. That's the sweet spot."),
  ("5 OF 6  •  THE EXTRAS", ["Stop Paying for", "Things You Don't Need"],
   "Mistakes seven and eight: paying for extras you don't need. Seat selection on a two-hour flight, priority boarding when you travel light, and travel insurance on a cheap refundable ticket. Skip them — and check whether your credit card already covers the trip.",
   "Your card may already cover what you're buying twice."),
  ("6 OF 6  •  THE TIMING", ["Book Too Early", "or Too Late — the $100 Mistake"],
   "And the biggest mistake, saved for last: booking at the wrong time. Book too early and you pay the premium; book too late and the cheap seats are gone. For domestic trips, the sweet spot is usually one to three months out — set a fare alert and pounce when it dips.",
   "One to three months out. Set an alert. Pounce."),
  ("RECAP", ["Ten Mistakes.", "$100+ Saved."],
   "Recap: ignore the weekday myths, compare nearby airports, read the basic-economy fine print, pick smart layovers, skip extras you already have, and book in the one-to-three-month window.",
   "Book smart, fly cheap, keep the $100."),
  ("", ["Follow @SumThingTravel"],
   "If this saves you money on your next trip, like and subscribe — a new travel smarter tip every day. Follow at SumThing Travel.",
   "Like + subscribe for a new travel tip daily."),
 ],
},
]

def build(v):
    d = os.path.join(BASE, v["dir"])
    os.makedirs(d, exist_ok=True)
    thumbs_dir = os.path.join(d, "thumbs")
    os.makedirs(thumbs_dir, exist_ok=True)
    theme = v["theme"]
    segs, durs = [], []
    for i, (kicker, titles, narr, cap) in enumerate(v["segments"]):
        mp3 = os.path.join(d, f"narration-{i:02d}.mp3")
        dur = tts(narr, mp3)
        durs.append(dur)
        png = os.path.join(d, f"card-{i:02d}.png")
        if not os.path.exists(png):
            card(png, theme, kicker, titles, cap, v["channel"])
        seg = os.path.join(d, f"seg-{i:02d}.mp4")
        if not os.path.exists(seg):
            ffmpeg_card(png, dur, seg)
        segs.append(seg)
    total = sum(durs)
    with open(os.path.join(d, "video_list.txt"), "w") as f:
        for s in segs:
            f.write(f"file '{s}'\n")
    with open(os.path.join(d, "audio_list.txt"), "w") as f:
        for i in range(len(v["segments"])):
            f.write(f"file 'narration-{i:02d}.mp3'\n")
    novoice = os.path.join(d, "video_novoice.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", os.path.join(d, "video_list.txt"), "-c", "copy", novoice], check=True)
    full_audio = os.path.join(d, "narration-full.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", os.path.join(d, "audio_list.txt"), "-c", "copy", full_audio], check=True)
    final = os.path.join(d, f"2026-12-05-longform-{v['slug']}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", novoice, "-i", full_audio,
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "160k", "-t", str(total), "-metadata", f"title={v['title']}", final],
                   check=True)
    info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                           "-show_entries", "stream=codec_type,codec_name,width,height",
                           "-of", "default=noprint_wrappers=1", final],
                          capture_output=True, text=True, check=True)
    print(f"=== {v['channel']}: {final} ===")
    print(info.stdout)
    # thumbnails
    for variant, lines in v["thumbs"].items():
        out = os.path.join(thumbs_dir, f"thumb-{variant}.png")
        if variant == "D":
            thumb_shocked(out, theme, lines)
        else:
            thumb(out, theme, lines)
        print("thumb", variant, out)
    return final, total

if __name__ == "__main__":
    only = sys.argv[1:] or None
    results = {}
    for v in VIDEOS:
        if only and v["slug"] not in only:
            continue
        final, total = build(v)
        results[v["slug"]] = {"file": final, "duration": round(total, 2), "title": v["title"],
                              "channel": v["channel"], "handle": v["handle"],
                              "question": v["question"], "dir": v["dir"]}
    with open(os.path.join(BASE, "2026-12-05-longform-manifest.json"), "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
