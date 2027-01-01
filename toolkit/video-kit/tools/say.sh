#!/bin/bash
# Voiceover line -> wav.   say.sh <out.wav> <voice> "<text>" [rate]
#   edge voices (natural, drafts/organic): en-GB-LibbyNeural (young British female, {CLIENT} default),
#     en-GB-RyanNeural (British male), hi-IN-SwaraNeural (Hinglish, mixed Devanagari+English text),
#     en-IN-NeerjaNeural (Indian English). rate like +5% / -5%.
#   kokoro voices (local, Apache-2.0, safest for paid ads): bf_emma, bf_isabella, bm_george, bm_lewis
# Write numbers as words when they read oddly ("one point twenty nine crore", "oh one two nine six").
# env PITCH=-6Hz lowers/raises the edge voice. env FX=0 skips the voice finishing chain (default on, see KB 14).
# ChalChitra picks (2026-11-29, KB 14): hi-IN-MadhurNeural +20% PITCH=-6Hz, hi-IN-SwaraNeural +27%,
#   en-IN-NeerjaExpressiveNeural +21% (Roman Hinglish). All land near 145 WPM.
set -e
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"   # ChalChitra
out=$1; voice=$2; text=$3; rate=${4:-+0%}; pitch=${PITCH:-+0Hz}
VFX="highpass=f=80,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,deesser=i=0.3,acompressor=threshold=-18dB:ratio=3.2:attack=15:release=120:makeup=3.5dB,loudnorm=I=-16:TP=-1.5:LRA=7"
if [ "${FX:-1}" = 0 ]; then VFX="anull"; fi
PY="${VB_PY:-$ROOT/.venv/bin/python}"   # created by ChalChitra/setup.sh
KOKORO="$ROOT/toolkit/ugc-lab/models/kokoro"
if [[ "$voice" == *Neural ]]; then
  # lexicon respellings + pause marks (" | " 0.22 s, " || " 0.55 s): each chunk is synthesised, trimmed, then joined with exact silence
  TMP=$(mktemp -d); n=0; list="$TMP/list.txt"; : > "$list"
  TRIM="silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0.08,areverse"   # keep 60-80 ms so plosives (प, ट) are not clipped
  while IFS=$'\t' read -r chunk pause; do
    n=$((n+1))
    for i in 1 2 3 4 5; do
      "$PY" -m edge_tts --voice "$voice" --rate="$rate" --pitch="$pitch" --text "$chunk" --write-media "$TMP/c$n.mp3" 2>/dev/null && break
      echo "edge-tts retry $i" >&2; sleep 2
    done
    ffmpeg -y -loglevel error -i "$TMP/c$n.mp3" -af "$TRIM" -ar 44100 -ac 1 "$TMP/c$n.wav"
    echo "file '$TMP/c$n.wav'" >> "$list"
    if [ "$pause" != "0.0" ]; then ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=44100:cl=mono -t "$pause" "$TMP/p$n.wav"; echo "file '$TMP/p$n.wav'" >> "$list"; fi
  done < <("$PY" "$(dirname "$0")/vo_prep.py" "$text" | "$PY" -c 'import json,sys; [print(c["text"]+"\t"+str(c["pause_after"])) for c in json.load(sys.stdin)]')
  ffmpeg -y -loglevel error -f concat -safe 0 -i "$list" -af "$VFX" -ar 44100 "$out"
  rm -rf "$TMP"
else
  KOKORO="$KOKORO" "$PY" - "$out" "$voice" "$text" <<'PYEOF'
import sys, wave, numpy as np
from kokoro_onnx import Kokoro
out, voice, text = sys.argv[1:4]
import os; K=os.environ["KOKORO"]
k = Kokoro(K+"/kokoro.onnx", K+"/voices.bin")   # weights not installed by default (see README)
s, sr = k.create(text, voice=voice, speed=1.0, lang="en-gb" if voice[0] == "b" else "en-us")
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(s,-1,1)*32767).astype("<i2").tobytes())
PYEOF
fi
printf "%s  %.2fs\n" "$out" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
