#!/bin/bash
# Other shapes from a finished 9:16 film:   reformat.sh <video_dir> 4x5|1x1|16x9
# 4x5  (1080x1350, feed): a straight crop that keeps the whole safe zone (y 185-1535).
# 1x1  (1080x1080) and 16x9 (1920x1080): the same safe-zone crop, scaled to fit, over a blurred copy of the film (no content is cut).
# Only a film that passed the whole gate and was approved by the user may be reformatted (same rule as deliver.sh; there is no way round it).
# Output: out/film_<shape>.mp4, same audio.
set -e
V="$(cd "$1" && pwd)"; S="$2"; F="$V/out/film.mp4"; [ -f "$F" ] || { echo "no out/film.mp4"; exit 1; }
sha=$(shasum -a 256 "$F" | cut -d' ' -f1)
{ [ "$(jq -r .pass "$V/qa/result.json" 2>/dev/null)" = true ] && [ "$(jq -r .film_sha256 "$V/qa/result.json")" = "$sha" ] && grep -q "${sha:0:12}" "$V/qa/APPROVED" 2>/dev/null; } || { echo "BLOCKED: only a film that passed QA and was approved by the user is reformatted"; exit 1; }
C="crop=1080:1350:0:185"
case "$S" in
  4x5)  FC="[0:v]$C[v]";;
  1x1)  FC="[0:v]split[a][b];[a]scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080,boxblur=30:5,eq=brightness=-0.15[bg];[b]$C,scale=864:1080[fg];[bg][fg]overlay=(W-w)/2:0[v]";;
  16x9) FC="[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:5,eq=brightness=-0.15[bg];[b]$C,scale=864:1080[fg];[bg][fg]overlay=(W-w)/2:0[v]";;
  *) echo "shape: 4x5 | 1x1 | 16x9"; exit 1;;
esac
ffmpeg -y -loglevel error -i "$F" -filter_complex "$FC" -map "[v]" -map 0:a -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart "$V/out/film_$S.mp4"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$V/out/film_$S.mp4"
echo "wrote $V/out/film_$S.mp4"
