#!/usr/bin/env bash
# One-time setup of the ChalChitra prototype on this Mac. Safe to re-run.
# Needs (already on this Mac): node/npm, python3.12, ffmpeg, Google Chrome.
# Everything installed here is free and open source. Nothing paid, no API keys.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "1/3 video-kit npm packages (gsap, puppeteer-core, three, pixi, lottie...)"
cd "$ROOT/toolkit/video-kit" && npm install --no-audit --no-fund

echo "2/3 Python env for voiceover (edge-tts)"
[ -x "$ROOT/.venv/bin/python" ] || python3.12 -m venv "$ROOT/.venv"
"$ROOT/.venv/bin/pip" install -q --upgrade pip edge-tts numpy

if [ "${1:-}" = "--voice" ]; then
  echo "voice extras: ~/.venvs/whisper (speech check, captions) and ~/.venvs/tts (vo.py, English voice, recordings)"
  echo "  exact package versions are pinned in toolkit/requirements/{whisper,tts}.txt (several GB of models download on first use)"
  command -v uv >/dev/null || { echo "  needs uv (https://docs.astral.sh/uv/): install it first, after reading its installer"; exit 1; }
  [ -x "$HOME/.venvs/whisper/bin/python" ] || uv venv "$HOME/.venvs/whisper"
  uv pip install -q --python "$HOME/.venvs/whisper/bin/python" -r "$ROOT/toolkit/requirements/whisper.txt"
  [ -x "$HOME/.venvs/tts/bin/python" ] || uv venv --python 3.11 "$HOME/.venvs/tts"
  uv pip install -q --python "$HOME/.venvs/tts/bin/python" -r "$ROOT/toolkit/requirements/tts.txt"
fi

echo "3/3 checks"
command -v ffmpeg >/dev/null && echo "  ffmpeg ok"
[ -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ] && echo "  chrome ok"
[ -x "$HOME/.venvs/whisper/bin/python" ] && echo "  whisper ok (~/.venvs/whisper)" || echo "  whisper venv missing: words.sh will not work"
chmod +x "$ROOT"/toolkit/video-kit/tools/*.sh
python3 "$ROOT/toolkit/video-kit/tools/doctor.py" || true
echo "Done. Voice extras: ./setup.sh --voice. Process: docs/SOP.md"
