#!/bin/bash
# Assemble Coupler & Cockpit Short #2 — Where do airplane seats go to die?
# 720x1280 24fps, total 32.196s (matches narration segments).
set -e
cd "$(dirname "$0")"

card() { # card <png> <seconds> <out>
  local frames
  frames=$(python3 -c "print(int(round($2*24)))")
  ffmpeg -y -v error -loop 1 -i "$1" -vf \
    "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p" \
    -t "$2" -frames:v "$frames" -c:v libx264 -preset medium -crf 20 -an "$3"
}

# Segment lengths follow the narration chunks:
# hook 2.328 | rescued 7.200 | interrupt 2.160 | home 4.640 | sim 1.848
# shredded 1.560+4.560=6.120 | loop+end share the 7.848 closing line.
card hook.png      2.328 seg00_hook.mp4
card rescued.png   7.200 seg01_rescued.mp4
card interrupt.png 2.160 seg02_interrupt.mp4
card home.png      4.640 seg03_home.mp4
card sim.png       1.848 seg04_sim.mp4
card shredded.png  6.120 seg05_shredded.mp4
card loop.png      3.900 seg06_loop.mp4
card endcard.png   4.000 seg07_end.mp4

printf "file '%s'\n" seg00_hook.mp4 seg01_rescued.mp4 seg02_interrupt.mp4 seg03_home.mp4 seg04_sim.mp4 seg05_shredded.mp4 seg06_loop.mp4 seg07_end.mp4 > video_list.txt
ffmpeg -y -v error -f concat -safe 0 -i video_list.txt -c copy video_novoice.mp4

ffmpeg -y -v error -i video_novoice.mp4 -i narration.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -t 32.196 \
  -metadata title="Where Do Airplane Seats Go to Die?" \
  2026-12-05-coupler-cockpit-02-old-seats.mp4

echo "=== final ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of default=noprint_wrappers=1 2026-12-05-coupler-cockpit-02-old-seats.mp4
