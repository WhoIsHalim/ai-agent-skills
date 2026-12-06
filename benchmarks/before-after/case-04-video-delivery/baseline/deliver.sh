#!/usr/bin/env bash
# Deliver the master to the placements.
set -euo pipefail
IN="${1:-master.mp4}"
ffmpeg -y -i "$IN" -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2" \
  -c:v libx264 -crf 23 -c:a aac vertical.mp4
ffmpeg -y -i "$IN" -vf "scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2" \
  -c:v libx264 -crf 23 -c:a aac square.mp4
echo "done"
