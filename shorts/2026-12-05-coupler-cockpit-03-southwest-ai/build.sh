#!/bin/bash
# Assemble Coupler & Cockpit Ep 3 — Southwest AI plans + trademark filings.
# 720x1280 24fps, total 34.564s. Narration rendered sentence-by-sentence with
# avocado_v2:History ("Learned Globe"), then paced x1.25 (atempo) to fit 20-35s.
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
# 00 2.559 | 01 5.227 | 02 1.313 | 03 4.335 | 04a 4.670 | 04b 3.566
# 05a 2.956 | 05b 1.988 | 06 3.850 | 07 3.040 (loop+end share it)
card hook.png       2.559 seg00_hook.mp4
card first.png      5.227 seg01_first.mp4
card interrupt.png  1.313 seg02_interrupt.mp4
card cloud.png      4.335 seg03_cloud.mp4
card devs.png       4.670 seg04_devs.mp4
card meltdown.png   3.566 seg05_meltdown.mp4
card tm_pending.png 2.956 seg06_tm_pending.mp4
card tm_zero.png    1.988 seg07_tm_zero.mp4
card tm_names.png   3.850 seg08_tm_names.mp4
card loop.png       1.900 seg09_loop.mp4
card endcard.png    2.200 seg10_end.mp4

printf "file '%s'\n" seg00_hook.mp4 seg01_first.mp4 seg02_interrupt.mp4 seg03_cloud.mp4 seg04_devs.mp4 seg05_meltdown.mp4 seg06_tm_pending.mp4 seg07_tm_zero.mp4 seg08_tm_names.mp4 seg09_loop.mp4 seg10_end.mp4 > video_list.txt
ffmpeg -y -v error -f concat -safe 0 -i video_list.txt -c copy video_novoice.mp4

ffmpeg -y -v error -i video_novoice.mp4 -i narration.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -t 34.564 \
  -metadata title="Southwest Put an Airline Inside ChatGPT" \
  2026-12-05-coupler-cockpit-03-southwest-ai.mp4

echo "=== final ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of default=noprint_wrappers=1 2026-12-05-coupler-cockpit-03-southwest-ai.mp4
