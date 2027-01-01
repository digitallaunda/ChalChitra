# ChalChitra (prototype)

Faceless short-video (9:16 reel) content machine on a free toolchain, driven by Claude Code. Proof of concept: one category (BrokerIQ articles) first, more categories later. Rules for Claude are in `CLAUDE.md`; the step-by-step process is `docs/SOP.md`.

The whole process is here: research and facts, the hook gate, script, voice, branded scenes, render, the quality gate and the publish package, with the guards (Claude Code hooks) that enforce the order. `projects/brokeriq/` is a worked example: real IPs, plans, hooks, scripts, QA reports.

## Needs
- Built and tested on macOS (Apple Silicon). Not tested on Windows or Linux: `setup.sh` looks for Chrome at the macOS path, and the speech check uses mlx-whisper.
- node/npm, python3.12, ffmpeg, Google Chrome, and Claude Code.
- Voice extras (`./setup.sh --voice`) download several GB of models on first use, so keep disk space free. Renders are written per video under `projects/.../out/`.
- Render speed on the Mac it was built on: about 12 s per second of video (a 50 s reel takes about 10 minutes).

## Not in this repo
- `toolkit/skills-library/` (91 third-party reference skills): not ours to redistribute. The process does not load them.
- `Research/sample/`, `Research/transcripts/` and the source scripts of the hook backtest (`Research/hook-backtest/*/idea.md`): other creators' reels and their text. The knowledge base written from them is included.
- `Research/Sources/`: source notes that `Research/KnowledgeBase/14-voice-and-copy.md` was written from.
- Rendered media, voice takes, models, `node_modules`, session logs, keys. Project folders therefore have no `node_modules` link; `tools/new.sh` sets up new ones.
- `toolkit/legacy/`: old sync/restore scripts for a previous layout.

## Folders
```
ChalChitra/
├── CLAUDE.md               rules + map (loaded by Claude automatically)
├── README.md               this file
├── setup.sh                one-time install
├── .claude/
│   ├── settings.json       blocks Claude-in-Chrome tools; Bash guard hook
│   ├── hooks/guard-bash.sh blocks "curl | sh" and paid generation APIs
│   └── skills/make-reel/   article -> reel steps (prototype)
├── toolkit/                was motion-media-main
│   ├── video-kit/          render kit (PLAYBOOK.md, core/, lib/, tools/, templates/)
│   ├── ugc-lab/            AI footage pipeline (not set up)
│   └── docs/               old global video rules
├── Research/               KnowledgeBase/, hook tests, voice-lab (sample/ and transcripts/ are local only)
├── projects/<category>/<name>/   one folder per video
└── LOG_BOOK/               session logs (local only, git-ignored)
```

## Setup
```
./setup.sh
```
Installs the video-kit npm packages (`toolkit/video-kit/node_modules`) and a Python env `.venv` with edge-tts. Word timings use the existing mlx-whisper env at `~/.venvs/whisper`. Kokoro voice weights are not installed (not needed now).

Tested 2026-11-29: a 4 s test film rendered at 1080x1920, 30 fps, -13.7 LUFS in 48 s, and `words.sh` read it back correctly.

## Make a video
Ask Claude: "is article ka reel bana: <url>" (uses `.claude/skills/make-reel`). By hand:
```
toolkit/video-kit/tools/new.sh brokeriq <slug>
cd projects/brokeriq/<slug>
../../../toolkit/video-kit/tools/say.sh vo/l1.wav en-IN-NeerjaNeural "line"
DUR=50 HTML=film.html TIMES=1,5,12 node render.mjs x stills
../../../toolkit/video-kit/tools/build.sh film 50 TECH '[{"file":"vo/l1.wav","t":0.3}]'
```

## Guards
- Brand lock: `brand-guard.sh` (PreToolUse Write|Edit) blocks edits to locked brand files and off-brand colours/fonts in an IP video's `film.html`; `build.sh` runs `tools/brand.py check`; `new.sh` needs `<project> <ip> <video>`.
- Hook gate: `hook-gate-trigger.sh` (UserPromptSubmit + PostToolUse on `tools/new.sh`) reminds Claude to run the `hook-gate` skill; `hook-gate-guard.sh` (PreToolUse Write|Edit) blocks `source/script.md`, `source/vo.txt` and `film.html` in a project until `source/hooks.md` has `CHOSEN:`.
- `permissions.deny: mcp__claude-in-chrome` (project rule).
- `guard-bash.sh` denies any Bash command that pipes a download into a shell or calls paid AI APIs (ElevenLabs, OpenAI, Replicate, Runway, Suno, fal, Stability, Higgsfield). Edit the patterns in that file if it blocks something legitimate.

## What changed from motion-media-main
- Folder renamed to `toolkit/`; `skills/` -> `skills-library/` (no longer installed into `~/.claude/skills`).
- `tools/new.sh` makes projects under `projects/<category>/<name>/` (was `~/videos/`).
- `tools/say.sh` uses `ChalChitra/.venv` (was `~/Developer/ugc-lab/.venv`).
- `tools/words.sh` uses mlx-whisper (was faster-whisper in ugc-lab).
- `sync.sh`, `restore.sh`, the old README moved to `toolkit/legacy/` (not in this repo).
