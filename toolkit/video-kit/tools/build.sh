#!/bin/bash
# Render + score + mux one film.  Run inside the project folder.
#   build.sh <name> <seconds> <music: ip|A|B|LUX|TECH> '<vo json array>'   (ip = from the IP's ip.json)
#   optional env MUTE='[[a,b]]': silence the music in those windows (e.g. a dramatic gap before the outro)
#   optional env DROP=<seconds>: when the TECH style's full beat kicks in (default 3.9)
#   e.g. build.sh film 22 A '[{"file":"vo/l1.wav","t":0.3},{"file":"vo/l2.wav","t":4.5}]'
# Output: out/<name>.mp4 (1080x1920, 30 fps, H.264 CRF16, AAC 192k, -14 LUFS), at most 50 MB (re-encoded at a higher CRF if larger).
# Versions: a film that already exists is never overwritten: it moves to out/versions/<name>_v<N>.mp4 with its QA folder (qa_v<N>/).
# Render: the kit's core/render.mjs (segments, retry, resume: run the same command again after a crash). One build at a time.
set -e
v=$1; dur=$2; st=${3:-A}; vo=${4:-[]}
T="$(cd "$(dirname "$0")" && pwd)"
# IP branding: music "ip" = the IP's locked music style; every IP video must pass the brand check before rendering
if [ "$st" = ip ] || [ "$st" = IP ]; then st=$(python3 "$T/brand.py" get . music); [ -n "$st" ] || { echo "no music in ip.json"; exit 1; }; fi
if [ -f ../ip.json ]; then python3 "$T/brand.py" check . || exit 1; fi
mkdir -p out/versions
LOCK=/tmp/chalchitra-render.lock
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK")" 2>/dev/null; then echo "another build is running (pid $(cat "$LOCK")): one render at a time"; exit 1; fi
echo $$ > "$LOCK"; trap 'rm -f "$LOCK"' EXIT
if [ -f out/$v.mp4 ]; then n=1; while [ -e out/versions/${v}_v$n.mp4 ]; do n=$((n+1)); done
  mv out/$v.mp4 out/versions/${v}_v$n.mp4; [ -d qa ] && mv qa out/versions/qa_v$n; echo "kept the previous film as out/versions/${v}_v$n.mp4"; fi
DUR=$dur HTML=$v.html node "$T/../core/render.mjs" out/${v}_silent.mp4
drop=${DROP:+\"drop\":$DROP,}${MUTE:+\"mute\":$MUTE,}
echo "{$drop\"dur\":$dur,\"style\":\"$st\",\"cues\":\"out/${v}_silent.mp4.cues.json\",\"out\":\"out/$v.f32\",\"vo\":$vo}" > out/$v.mix.json
node "$T/../core/mix.mjs" out/$v.mix.json
ffmpeg -y -loglevel error -f f32le -ar 44100 -ac 2 -i out/$v.f32 -af "alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.72:level=disabled" -ar 44100 out/$v.wav
ffmpeg -y -loglevel error -i out/${v}_silent.mp4 -i out/$v.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/$v.mp4
rm -f out/$v.f32
for crf in 21 24 27; do
  [ "$(stat -f%z out/$v.mp4)" -le 50000000 ] && break
  echo "film is over 50 MB: re-encoding the picture at CRF $crf"
  ffmpeg -y -loglevel error -i out/${v}_silent.mp4 -i out/$v.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf $crf -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/$v.mp4
done
ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration -of compact out/$v.mp4
echo "DONE out/$v.mp4"
