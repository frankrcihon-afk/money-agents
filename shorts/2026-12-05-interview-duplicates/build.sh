#!/bin/bash
# Assemble SumThing Data Short #7 — Interview Prep Ep 1 (duplicate rows).
# SILENT captioned version: /opt/hatch/bin/tts refused all requests Dec 5
# (worked 14:55 UTC, failing from ~15:10 UTC; gTTS 429 too). Narration
# script kept in make_narration.py for a voiced rebuild when TTS recovers.
# 720x1280 24fps, total 32.5s.
set -e
cd "$(dirname "$0")"
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf

card() { # card <png> <seconds> <out>
  local frames
  frames=$(python3 -c "print(int(round($2*24)))")
  ffmpeg -y -v error -loop 1 -i "$1" -vf \
    "scale=1440:2560,zoompan=z='min(zoom+0.0012,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=24,format=yuv420p" \
    -t "$2" -frames:v "$frames" -c:v libx264 -preset medium -crf 20 -an "$3"
}

clip() { # clip <src> <seconds> <caption_txt> <out>
  printf '%s' "$3" > caption.txt
  ffmpeg -y -v error -i "$1" -vf \
    "scale=720:1280,drawbox=x=0:y=ih-120:w=iw:h=120:color=black@0.6:t=fill,drawtext=fontfile=$FONT:textfile=caption.txt:fontsize=22:fontcolor=white:x=(w-text_w)/2:y=h-88,format=yuv420p" \
    -t "$2" -r 24 -an -c:v libx264 -preset medium -crf 20 "$4"
}

CLIPA=$(ls media-generation-interview-clip-a-*.mp4)
CLIPB=$(ls media-generation-interview-clip-b-*.mp4)

card hook.png      2.5 seg00_hook.mp4
clip "$CLIPA" 8.0 "How do you find duplicate rows?" seg01_clip.mp4
card interrupt.png 2.0 seg02_interrupt.mp4
card formula.png   6.0 seg03_formula.mp4
clip "$CLIPB" 8.0 "GROUP BY + HAVING - every duplicate, found." seg04_clip.mp4
card loop.png      2.5 seg05_loop.mp4
card endcard.png   3.5 seg06_end.mp4

printf "file '%s'\n" seg00_hook.mp4 seg01_clip.mp4 seg02_interrupt.mp4 seg03_formula.mp4 seg04_clip.mp4 seg05_loop.mp4 seg06_end.mp4 > video_list.txt
ffmpeg -y -v error -f concat -safe 0 -i video_list.txt -c copy \
  -metadata title="Every Data Interview Asks THIS — Here's the Answer" \
  2026-12-05-interview-duplicates.mp4

echo "=== final ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of default=noprint_wrappers=1 2026-12-05-interview-duplicates.mp4
ffmpeg -y -v error -ss 1 -i 2026-12-05-interview-duplicates.mp4 -frames:v 1 check-hook.jpg
ffmpeg -y -v error -ss 15 -i 2026-12-05-interview-duplicates.mp4 -frames:v 1 check-formula.jpg
ffmpeg -y -v error -ss 31 -i 2026-12-05-interview-duplicates.mp4 -frames:v 1 check-end.jpg
