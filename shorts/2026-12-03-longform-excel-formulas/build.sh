#!/bin/bash
# Assemble SumThing Data long-form #1: Excel Formulas Field Guide walkthrough.
# 1280x720 24fps, total 161.64s (sum of narration sections).
set -e
cd "$(dirname "$0")"
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf

card() { # card <png> <seconds> <out>
  local frames
  frames=$(python3 -c "print(int(round($2*24)))")
  ffmpeg -y -v error -loop 1 -i "$1" -vf \
    "scale=2560:1440,zoompan=z='min(zoom+0.0012,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24,format=yuv420p" \
    -t "$2" -frames:v "$frames" -c:v libx264 -preset medium -crf 20 -an "$3"
}

clip() { # clip <src> <slow_factor> <seconds> <formula_txt> <out>
  ffmpeg -y -v error -i "$1" -vf \
    "setpts=$2*PTS,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,drawbox=x=0:y=ih-84:w=iw:h=84:color=black@0.55:t=fill,drawtext=fontfile=$FONT:textfile=$4:fontsize=27:fontcolor=white:x=(w-text_w)/2:y=h-58,format=yuv420p" \
    -t "$3" -r 24 -an -c:v libx264 -preset medium -crf 20 "$5"
}

CLIP1=$(ls media-generation-longform-excel-1-lookups-*.mp4)
CLIP2=$(ls media-generation-longform-excel-2-sumifs-*.mp4)
CLIP3=$(ls media-generation-longform-excel-3-text-*.mp4)
CLIP5=$(ls media-generation-longform-excel-5-logic-*.mp4)
CLIP6=$(ls media-generation-longform-excel-6-arrays-*.mp4)

card hook.png     13.16 seg00_hook.mp4
card card1.png     3.00 seg01_title.mp4
clip "$CLIP1" 1.64  16.40 f1.txt seg01_clip.mp4
card card2.png     3.00 seg02_title.mp4
clip "$CLIP2" 1.528 15.28 f2.txt seg02_clip.mp4
card card3.png     3.00 seg03_title.mp4
clip "$CLIP3" 1.504 15.04 f3.txt seg03_clip.mp4
card card4.png     3.00 seg04_title.mp4
card formula4.png 12.24 seg04_formula.mp4
card card5.png     3.00 seg05_title.mp4
clip "$CLIP5" 1.512 15.12 f5.txt seg05_clip.mp4
card card6.png     3.00 seg06_title.mp4
clip "$CLIP6" 1.484 14.84 f6.txt seg06_clip.mp4
card recap.png    20.78 seg07_recap.mp4
card endcard.png  20.78 seg07_end.mp4

printf "file '%s'\n" seg00_hook.mp4 seg01_title.mp4 seg01_clip.mp4 seg02_title.mp4 seg02_clip.mp4 \
  seg03_title.mp4 seg03_clip.mp4 seg04_title.mp4 seg04_formula.mp4 seg05_title.mp4 seg05_clip.mp4 \
  seg06_title.mp4 seg06_clip.mp4 seg07_recap.mp4 seg07_end.mp4 > video_list.txt
ffmpeg -y -v error -f concat -safe 0 -i video_list.txt -c copy video_novoice.mp4

printf "file '%s'\n" narration-hook.mp3 narration-1-lookups.mp3 narration-2-sumifs.mp3 \
  narration-3-text.mp3 narration-4-dates.mp3 narration-5-logic.mp3 narration-6-arrays.mp3 \
  narration-7-recap.mp3 > audio_list.txt
ffmpeg -y -v error -f concat -safe 0 -i audio_list.txt -c copy narration-full.mp3

ffmpeg -y -v error -i video_novoice.mp4 -i narration-full.mp3 \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -t 161.64 \
  -metadata title="Stop Wasting HOURS in Excel - 6 Formulas That Do 90% of the Work" \
  sumthing-data-longform-01-excel-formulas.mp4

echo "=== final ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,codec_name,width,height -of default=noprint_wrappers=1 sumthing-data-longform-01-excel-formulas.mp4
