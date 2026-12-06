# B-ROLL RECIPE — the fleet's production format (from Dec 5, 2026)

Binding rule (VIRAL_PLAYBOOK.md → "Production format"): every video and Short
on every channel is **real B-roll footage matched to the narration line being
spoken**, with **big on-screen callout text stating what is being talked
about**, plus burned-in captions. The PIL-card/zoompan slideshow
(`build_short.py`) is RETIRED for new builds. Use `shorts/build_broll.py`.

Proven end-to-end Dec 5, 2026 by `shorts/2026-12-05-travel-broll-proof/`
(SumThing Travel, 26.1s, verified below). Read that folder's `spec.json`,
`SOURCES.md` and `meta.json` as the worked example.

---

## 1. Sourcing clips (license-safe, no API key)

### PRIMARY: Coverr — works from this VM with plain curl ✅
Coverr's search pages are server-rendered and expose direct CDN mp4 URLs.
No account, no API key. Stock library is free for commercial use under the
Coverr License (https://coverr.co/license).

```bash
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
# 1) Search (one page returns ~25-35 candidate clips):
curl -sL -A "$UA" "https://coverr.co/s?q=airplane%20window" -o search.html
# 2) Extract direct 720p file URLs (slug tells you the subject):
grep -o 'https://cdn\.coverr\.co/videos/coverr-[a-z0-9-]*/720p\.mp4' search.html | sort -u
# 3) Download the ones whose slugs match your narration lines:
curl -sL -A "$UA" "https://cdn.coverr.co/videos/coverr-the-window-seat-7587/720p.mp4" -o the-window-seat-7587.mp4
```

- URL pattern is stable: `https://cdn.coverr.co/videos/coverr-<slug>-<id>/<360p|720p|1080p|original>.mp4`.
  Use **720p** for Shorts (~4–6 MB per 10–17s clip), **1080p** for long-form.
- One search page per topic keyword is usually enough; try 2–3 phrasings
  ("airplane window", "airport", "runway") — results differ per query.
- **AVOID** slugs starting `coverr-premium-` (paid-plan content) and anything
  from `cdn-staging.coverr.co/videos/user-ai-generation-*` (AI uploads that
  also appear in the page HTML — different license terms, unverified subjects).
  Only use `cdn.coverr.co/videos/coverr-*` URLs.
- Pick clips ≥ (segment duration + clip_start) seconds long; verify subject
  with a probe frame BEFORE building (see §5) — slugs occasionally lie.
- Record every clip's source URL in the build folder's `SOURCES.md`
  (the builder also writes them into `meta.json`).

### What does NOT work from this VM (tested Dec 5, 2026)
- **Pexels / Pixabay web pages**: Cloudflare "Just a moment…" bot wall for
  plain curl — no file URLs obtainable without an API key or a real browser
  session. Their APIs need a (free) key Frank hasn't created. If a key is
  ever added, Pexels becomes an alternative; until then don't waste run time
  retrying the web pages.
- **Openverse** `/v1/videos/`: endpoint gone (404).
- **Mixkit**: connection fails from this VM.

### FALLBACK: Wikimedia Commons API — works, no key ✅
```bash
curl -s "https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrsearch=<terms>%20filetype:video&gsrnamespace=6&gsrlimit=10&prop=imageinfo&iiprop=url|size|mime"
```
Returns direct `upload.wikimedia.org` URLs (WebM/VP9 — ffmpeg reads them
fine). Caveats: files can be huge (100 MB+) and quality/subject vary more
than Coverr; prefer short files, check `size` before downloading, and check
the file's license on its Commons description page (CC-BY / CC-BY-SA / PD —
all usable; keep attribution text in SOURCES.md for CC-BY).

For **SumThing Data** tutorials the "B-roll" is the real spreadsheet/code
screen footage itself (per playbook) — this recipe's stock route covers
Coupler & Cockpit, InkSprocket (animation-style stock is thinner — search
"animation studio", "drawing", "cartoon"), Math, Travel, Sports.

---

## 2. Spec format (input to build_broll.py)

Copy the proof's `spec.json`. Per channel reuse the branding block from the
existing specs in `shorts/specs/` (bg / accent / accent2 / handle / tagline).
Segments (7 is the house pattern; 6–8 works):

```json
{"narration": "The exact spoken line. One line = one clip = one callout.",
 "callout": ["BIG KEYWORD", "SECOND LINE"],
 "clip": "clip-file-name.mp4  (in clips/) OR a full https:// URL",
 "clip_start": 2,
 "crop": "center | left | right",
 "kicker": "OPTIONAL SMALL LABEL"}
```

- Narration budget: **~85–100 words total** across segments at TTS speed 115
  lands at 25–32s. Over ~105 words risks breaking the 35s ceiling.
- The callout is NOT the caption: callout = the term/number/step being talked
  about (2–4 words, the last line renders in the channel accent color);
  the caption is the full spoken line, generated automatically.
- The LAST segment is split automatically: ~60% loop line with its callout,
  ~40% (2.2–4.0s) end card ("Follow @handle" + like/subscribe) over the same
  footage continuing where the loop part stopped. Write the last narration
  line so it loops back into line 1.

## 3. Build

```bash
cd ~/workspace/projects/money-agents/shorts
python3 build_broll.py <slug>/spec.json     # or specs/<name>.json with slug set
```

What it does (build_broll.py, reuses build_short.py's `tts()`):
1. Downloads any URL clips into `<slug>/clips/` (cached; local filenames used as-is).
2. TTS per line: `/opt/hatch/bin/tts speak --voice avocado_v2:History`
   ("Learned Globe") `--speed 115`, with the fleet retry/sentence-split
   fallback. ~4s pause between lines; a 7-line Short takes ~1–2 min.
   Narration mp3s are cached — re-running after a spec tweak is fast.
3. Per segment, one ffmpeg pass (input seek `-ss clip_start` BEFORE `-i`):
   ```
   fps=24, scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,
   crop=720:1280:<X>:0, setsar=1
   ```
   then overlays the PIL callout PNG and caption PNG (`overlay=0:0` ×2),
   encodes libx264 crf 19, `-t <line duration>`. Segments concat with the
   demuxer (`-c copy`), narration muxed as AAC 160k, total trimmed to the
   exact narration length.
4. Writes `caption.txt`, `meta.json` (incl. clip source URLs), and the three
   check stills.

### Crop position — the #1 pitfall
Cover-cropping a 1280×720 clip to 720×1280 keeps only the center **31.6%**
of the width. Where the subject sits in the original frame decides `crop`:
- `center` → original x ≈ 437–843 · `left` → x ≈ 0–405 · `right` → x ≈ 875–1280.
- PROOF LESSON: the window-seat hook clip with `crop:"right"` framed mostly
  the dark window frame (subject was center-left) — the first still was
  unusable. **Always extract a probe frame from each raw clip first**
  (`ffmpeg -ss 3 -i clip.mp4 -frames:v 1 probe.jpg`), look at it, and set
  `crop` per segment so the subject is inside the kept band. When in doubt,
  `center`.
- If the subject straddles bands, pick a different `clip_start` (subjects
  move) or a different clip — never ship a segment whose subject is cropped out.

### Text rendering (PIL, in build_broll.py — don't hand-roll per run)
- Callout PNG (720×1280 transparent): translucent dark rounded panel,
  y≈236; optional kicker in accent2; callout lines DejaVuSans-Bold 64px
  auto-shrunk to fit 640px wide, white with the LAST line in accent; accent
  underline bar. 
- Caption PNG: the spoken line wrapped at 648px, DejaVuSans-Bold 41px white
  with black stroke, on a translucent black band ending at y≈1066; footer
  strip (channel name left, handle right) at y≈1216.
- End-card PNG: channel-navy at ~82% opacity over the footage, FOLLOW /
  @handle / like-&-subscribe / tagline centered.

## 4. Long-form (1920×1080)

Same recipe, two changes:
- Download the **1080p** variant of each clip.
- The crop filter becomes
  `scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080:0:<Y>`
  (crop band is now vertical: choose Y for subject height).
- ⚠️ `build_broll.py` is currently hardcoded to 720×1280 geometry (W/H and
  the overlay layout constants). Parameterize W/H from the spec before the
  first automated long-form B-roll build — overlay font sizes/panel
  positions scale by W/720. Until then, long-form B-roll assembly is a
  manual ffmpeg job using the same filters.

## 5. Verification checklist (builder asserts most of this — eyeball the rest)

- [ ] ffprobe: duration **20–35s** (Shorts), video **720×1280** h264, audio AAC present.
- [ ] `ffmpeg -i final.mp4 -af volumedetect -f null -` → mean_volume ≈ −24 dB (anything > −45 dB = real audio; silence ≈ −inf/−60s).
- [ ] `check-hook.jpg` (t=0.5s): MOVING footage fills the frame (no card, no
      black bars), subject visible inside the crop, callout readable.
- [ ] `check-mid.jpg`: footage matches the line being spoken at that timestamp.
- [ ] `check-end.jpg` (t=duration−0.5): end card over footage, handle correct
      for the channel (six channels share branding blocks — copy-paste errors
      here are the known fleet failure mode).
- [ ] Every segment's footage actually matches its narration line (spot-check
      2–3 segment boundaries against `meta.json` segment_durations).
- [ ] `SOURCES.md` lists every clip's source URL; no `premium-` or
      `user-ai-generation` clips used.

## 6. Operational pitfalls for automated runs

- **TTS refusals are intermittent** (fleet-known): build_short.tts() already
  retries 5× then splits sentence-by-sentence. Budget ~2 min per Short;
  don't parallelize more than ~3 builds (TTS + Coverr both rate-limit by feel).
- **Coverr search results rotate** — the same query doesn't guarantee the
  same clips tomorrow. Download clips into the build folder at spec time;
  never hotlink at assembly time. Cache is keyed by filename in `clips/`.
- **Repo size**: 720p clips are ~4–6 MB each (~30 MB per Short with
  intermediates). The proof folder is committed in full for provenance;
  for daily runs, commit spec.json + meta.json + SOURCES.md + final mp4 +
  stills, and let `clips/` + `seg*.mp4` intermediates stay local if the repo
  grows too fast (they're re-derivable from SOURCES.md URLs).
- **InkSprocket/Math stock is thinner** on Coverr: animation and math
  subjects may need Commons fallback or wider search terms ("drawing",
  "classroom", "chalkboard"). If no honest clip matches a line, rewrite the
  line to footage that exists — never force a mismatched clip.
- Frame 1 rule still applies: segment 0 must open mid-motion on the subject
  (choose clip_start so frame 1 isn't a fade-from-black — several Coverr
  clips fade in; start ≥1s in).
