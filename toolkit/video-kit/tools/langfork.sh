#!/bin/bash
# A second-language version of a video:   langfork.sh <video_dir> <lang: hi|en|...>
# Creates the sibling folder <video>.<lang> in the same IP with the SAME research (sources + facts sheet) and nothing else.
# The hook and the script are written fresh for that language (hook gate and script gate run again); they are never translated line by line.
set -e
V="$(cd "$1" && pwd)"; L="$2"; T="$(cd "$(dirname "$0")" && pwd)"
[ -n "$L" ] || { echo "usage: langfork.sh <video_dir> <lang>"; exit 1; }
IP="$(dirname "$V")"; PR="$(dirname "$IP")"; base="$(basename "$V")"; base="${base%%.*}"
"$T/new.sh" "$(basename "$PR")" "$(basename "$IP")" "$base.$L" >/dev/null
N="$IP/$base.$L"
cp "$V"/source/S*.md "$V"/source/sources.json "$V"/source/facts.md "$N/source/" 2>/dev/null || true
[ -d "$V/source/raw" ] && cp -R "$V/source/raw" "$N/source/raw"
echo "$base ($(date +%F))" > "$N/source/version_of"
python3 "$T/facts.py" check "$N" || true
echo "created $N (language $L). Next: hook gate in that language, then script.py init with 'language: $L'."
