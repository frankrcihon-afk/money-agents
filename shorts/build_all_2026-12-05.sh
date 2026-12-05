#!/bin/bash
# Build all 8 Dec 5 new-channel Shorts, sequentially (TTS refuses
# intermittently under concurrent load — Dec 5 lesson). Continues past
# a single failure; summary at the end + in build_all.log.
cd "$(dirname "$0")"
LOG="$PWD/build_all_2026-12-05.log"
: > "$LOG"
SPECS=(
  specs/2026-12-05-coupler-cockpit-04-round-windows.json
  specs/2026-12-05-coupler-cockpit-05-mallard-126.json
  specs/2026-12-05-inksprocket-02-traffic-light-disco.json
  specs/2026-12-05-inksprocket-03-paper-plane-school.json
  specs/2026-12-05-sumthing-math-01-times-11.json
  specs/2026-12-05-sumthing-math-02-six-div-two.json
  specs/2026-12-05-sumthing-travel-01-cheapest-day.json
  specs/2026-12-05-sumthing-travel-02-window-aisle.json
)
for spec in "${SPECS[@]}"; do
  echo "=== $(date -u +%H:%M:%S) START $spec" | tee -a "$LOG"
  if python3 build_short.py "$spec" >> "$LOG" 2>&1; then
    echo "=== OK $spec" | tee -a "$LOG"
  else
    echo "=== FAILED $spec (see log)" | tee -a "$LOG"
  fi
done
echo "=== SUMMARY $(date -u +%H:%M:%S)" | tee -a "$LOG"
for spec in "${SPECS[@]}"; do
  slug=$(python3 -c "import json;print(json.load(open('$spec'))['slug'])")
  mp4="$slug/$slug.mp4"
  if [ -f "$mp4" ]; then
    dur=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$mp4")
    echo "BUILT $slug ${dur}s" | tee -a "$LOG"
  else
    echo "MISSING $slug" | tee -a "$LOG"
  fi
done
