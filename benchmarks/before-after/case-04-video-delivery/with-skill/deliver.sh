#!/usr/bin/env bash
# Deliver the master to three placements, each measured after it is written.
set -euo pipefail
IN="${1:-master.mp4}"; SRT="${2:-captions.srt}"; OUT="${3:-out}"
mkdir -p "$OUT"

# One pass per placement: the caption style is chosen for that frame, not scaled from the master.
ffmpeg -y -i "$IN" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=${SRT}:force_style='Fontsize=15,MarginV=180,Outline=2',format=yuv420p" \
  -af "loudnorm=I=-14:TP=-1:LRA=11" -c:v libx264 -crf 20 -c:a aac -movflags +faststart "$OUT/vertical.mp4"

ffmpeg -y -i "$IN" -vf "scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080,subtitles=${SRT}:force_style='Fontsize=17,MarginV=120,Outline=2',format=yuv420p" \
  -af "loudnorm=I=-14:TP=-1:LRA=11" -c:v libx264 -crf 20 -c:a aac -movflags +faststart "$OUT/square.mp4"

# Widescreen embeds are quieter than phone playback: -16 LUFS, not -14.
ffmpeg -y -i "$IN" -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,subtitles=${SRT}:force_style='Fontsize=20,MarginV=60,Outline=2',format=yuv420p" \
  -af "loudnorm=I=-16:TP=-1:LRA=11" -c:v libx264 -crf 20 -c:a aac -movflags +faststart "$OUT/wide.mp4"

# Print the measured result so a bad export is caught here, not in review.
for f in "$OUT"/vertical.mp4 "$OUT"/square.mp4 "$OUT"/wide.mp4; do
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$f"
  ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$f"
done
