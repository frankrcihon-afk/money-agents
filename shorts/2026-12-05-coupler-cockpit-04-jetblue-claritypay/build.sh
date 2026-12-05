#!/bin/bash
# Assemble Coupler & Cockpit Ep 4 — JetBlue ClarityPay pay-later (revised script:
# adds the "why it took so long — worth the wait" beat).
# 720x1280 24fps, total 34.587s. Narration rendered sentence-by-sentence with
# avocado_v2:History ("Learned Globe"), then paced x1.412 (atempo) to fit 20-35s.
set -e
cd "$(dirname "$0")"

card() { # card <png> <seconds> <out>
  local frames
  frames=$(python3 -c "print(int(round($2*24)))")
  ffmpeg -y -v error -loop 1 -i "$1" -vf \
    "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p" \
    -t "$2" -frames:v "$frames" -c:v libx264 -preset medium -crf 20 -an "$3"
}

# Segment lengths follow the paced narration chunks:
# 00 1.829 | 01a 3.060 | 01b 1.916 | 03 1.004 | 04a+04b 3.386 | 05 3.072
# 09 2.930 | 10 2.225 | 11 2.173 | 12 3.033 | 13 1.582 | 14 1.586
# 15a+15b 2.839 | 08 2.894 (loop+end share it)
card hook.png       1.829 seg00_hook.mp4
card checkout.png   3.060 seg01_checkout.mp4
card terms.png      1.916 seg02_terms.mp4
card interrupt.png  1.004 seg03_interrupt.mp4
card expired.png    3.386 seg04_expired.mp4
card rates.png      3.072 seg05_rates.mp4
card whyslow.png    2.930 seg06_whyslow.mp4
card rivals2021.png 2.225 seg07_rivals2021.mp4
card refused.png    2.173 seg08_refused.mp4
card inside.png     3.033 seg09_inside.mp4
card points2.png    1.582 seg10_points2.mp4
card offers.png     1.586 seg11_offers.mp4
card last.png       2.839 seg12_last.mp4
card loop.png       1.800 seg13_loop.mp4
card endcard.png    2.154 seg14_end.mp4

printf "file '%s'\n" seg00_hook.mp4 seg01_checkout.mp4 seg02_terms.mp4 seg03_interrupt.mp4 seg04_expired.mp4 seg05_rates.mp4 seg06_whyslow.mp4 seg07_rivals2021.mp4 seg08_refused.mp4 seg09_inside.mp4 seg10_points2.mp4 seg11_offers.mp4 seg12_last.mp4 seg13_loop.mp4 seg14_end.mp4 > video_list.txt
ffmpeg -y -v error -f concat -safe 0 -i video_list.txt -c copy video_novoice.mp4

ffmpeg -y -v error -i video_novoice.mp4 -i narration.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -t 34.587 \
  -metadata title="JetBlue Lets You Finance a Plane Ticket" \
  2026-12-05-coupler-cockpit-04-jetblue-claritypay.mp4

echo "=== final ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of default=noprint_wrappers=1 2026-12-05-coupler-cockpit-04-jetblue-claritypay.mp4
