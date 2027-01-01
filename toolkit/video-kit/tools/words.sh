#!/bin/bash
# Word-level timings of any audio/video.  words.sh <file> [offset_seconds]
# Uses mlx-whisper (Apple Silicon) from ~/.venvs/whisper; override with WHISPER_PY.
# WLANG=hi for Hindi/Hinglish audio (default en; en mode TRANSLATES Hindi words, but number timings stay usable).
# Use it to (1) transcribe a reference reel's voiceover, (2) sync visual hits to the exact spoken word,
# (3) verify a finished render says what the script says.
set -e
f=$1; off=${2:-0}
PY="${WHISPER_PY:-$HOME/.venvs/whisper/bin/python}"
"$PY" -I - "$f" "$off" "${WLANG:-en}" <<'PY' 2>&1 | grep -v -i warning
import sys, mlx_whisper
f, off, lang = sys.argv[1], float(sys.argv[2]), sys.argv[3]
r = mlx_whisper.transcribe(f, path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                           word_timestamps=True, language=lang, condition_on_previous_text=False)
for s in r["segments"]:
    print(f"[{s['start']+off:6.2f}-{s['end']+off:6.2f}] {s['text'].strip()}")
    print("    " + " ".join(f"{w['word'].strip()}@{w['start']+off:.2f}" for w in s.get("words", [])))
PY
