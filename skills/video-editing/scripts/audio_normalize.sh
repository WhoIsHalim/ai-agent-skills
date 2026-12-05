#!/usr/bin/env bash
# Normalise a file to a delivery loudness target and report what changed.
#
#   ./audio_normalize.sh input.mp4 output.mp4            # -14 LUFS, social
#   ./audio_normalize.sh input.mov out.mov -16 -1.5      # podcast, stricter peak
#
# Two passes: measure, then apply the measured gain with a limiter, so the
# result is not a guess. Phone speakers compress hard, so the true peak target
# matters more than the loudness number.
set -euo pipefail

in="${1:?input file}"
out="${2:?output file}"
target="${3:--14}"
peak="${4:--1}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "ffmpeg not found: install it first" >&2
  exit 1
fi

json=$(ffmpeg -hide_banner -nostats -i "$in" -af loudnorm=I="$target":TP="$peak":print_format=json -f null - 2>&1 | tail -c 2000)
measured_i=$(printf '%s' "$json" | sed -n 's/.*"input_i" : "\([^"]*\)".*/\1/p')
measured_tp=$(printf '%s' "$json" | sed -n 's/.*"input_tp" : "\([^"]*\)".*/\1/p')
measured_lra=$(printf '%s' "$json" | sed -n 's/.*"input_lra" : "\([^"]*\)".*/\1/p')

echo "measured: I=${measured_i:-?} LUFS  TP=${measured_tp:-?} dBTP  LRA=${measured_lra:-?}"

ffmpeg -hide_banner -nostats -i "$in" \
  -af "loudnorm=I=${target}:TP=${peak}:LRA=11:measured_I=${measured_i}:measured_TP=${measured_tp}:measured_LRA=${measured_lra}:linear=true" \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart "$out"

ffmpeg -hide_banner -nostats -i "$out" -af loudnorm=print_format=json -f null - 2>&1 \
  | sed -n 's/.*"output_i" : "\([^"]*\)".*/result: \1 LUFS/p'
echo "wrote $out"
