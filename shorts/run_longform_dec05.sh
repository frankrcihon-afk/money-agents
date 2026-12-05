#!/bin/bash
cd ~/workspace/projects/money-agents/shorts
LOG=2026-12-05-longform-build.log
for i in $(seq 1 40); do
  echo "=== relaunch $i $(date -u +%H:%M:%S) ===" >> "$LOG"
  python3 build_longform_dec05.py >> "$LOG" 2>&1
  if [ -f 2026-12-05-longform-manifest.json ] && python3 -c "import json; m=json.load(open('2026-12-05-longform-manifest.json')); assert len(m)==5, len(m)" 2>/dev/null; then
    echo "ALL 5 DONE $(date -u +%H:%M:%S)" >> "$LOG"
    break
  fi
  sleep 20
done
echo "wrapper finished $(date -u +%H:%M:%S)" >> "$LOG"
