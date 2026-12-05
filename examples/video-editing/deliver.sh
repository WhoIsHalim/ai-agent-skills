#!/usr/bin/env bash
# One edit, three deliverables, captions burned in, audio normalised.
#
#   ./deliver.sh master.mp4 captions.srt out/
#
# Outputs out/vertical.mp4 (1080x1920), out/square.mp4 (1080x1080) and
# out/wide.mp4 (1920x1080). Captions sit inside the safe area of each aspect,
# because a caption placed for a widescreen frame is cut off on a phone.
set -euo pipefail

in="${1:?input video}"
srt="${2:?subtitle file}"
out="${3:-out}"
mkdir -p "$out"

command -v ffmpeg >/dev/null || { echo "ffmpeg not found" >&2; exit 1; }

sub() {  # $1 = font size for this aspect
  printf "subtitles=%s:force_style='FontName=Inter,FontSize=%s,Bold=1,Outline=2,Shadow=0,MarginV=90'" "$srt" "$1"
}

# Vertical: crop the centre, keep the subject inside 1080x1920 minus the UI bands.
ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -vf "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,$(sub 18)" \
  -af "loudnorm=I=-14:TP=-1:LRA=11" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k \
  -movflags +faststart "$out/vertical.mp4"

ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -vf "crop=ih:ih,scale=1080:1080:flags=lanczos,$(sub 16)" \
  -af "loudnorm=I=-14:TP=-1:LRA=11" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k \
  -movflags +faststart "$out/square.mp4"

ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,$(sub 14)" \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k \
  -movflags +faststart "$out/wide.mp4"

for f in "$out"/*.mp4; do
  echo "== $f"
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$f"
  ffmpeg -hide_banner -nostats -i "$f" -af loudnorm=print_format=json -f null - 2>&1 \
    | sed -n 's/.*"output_i" : "\([^"]*\)".*/loudness: \1 LUFS/p'
done
