# ChalChitra

A content machine for faceless vertical reels (9:16), built on our own free toolchain.

**Status: prototype / proof of concept.** We are testing whether article → reel works, starting with one content category (BrokerIQ articles). Many more categories will come later, so:
- Do not build a final, generic workflow yet. Keep things simple, per-project and easy to change.
- Prefer a working video over a framework. Copy and adapt; generalise only after 2-3 videos prove a pattern.
- Write down what we learn (what worked, what didn't) in the project's `NOTES.md`.

## Hard rules
0a. **Branding is locked per IP.** Every video lives in `projects/<project>/<ip>/<video>/` and inherits the IP's look, fonts, voice, music, captions and the project's logo/end card (`ip-brand` skill). The branding is consistent, the video is not: never restyle inside `film.html`, never make an IP a fixed template.
0b. **Quality gate.** After every build run the `qa-gate` skill: `qa.py` (automatic), the `qa-reviewer` agent (independent), then the user. A video is never called ready, delivered or published before that; `deliver.sh` is the only way out.
0. **No average hooks.** Every video passes the `hook-gate` skill first (10 candidates, scored, measured, the user picks).
1. **Free only.** No paid generation, credits, trials, paid apps or paid stock. Paid ideas get mapped to free tools.
2. **No Claude in Chrome tools** in this directory (blocked in `.claude/settings.json`). Fetch pages with other tools.
3. **Facts only from the facts sheet.** Research comes first (`research-intake` skill): sources saved with `fetch.py`, facts in `source/facts.md` with the exact source phrase, verified by `facts.py check`. Every number, claim and name in a hook, script, VO or on screen is a row in that sheet. Never invent.
4. Downloaded reels in `Research/sample/` are for study only, never for publishing.
5. Before running any third-party repo, installer or skill, review it (method in `Research/KnowledgeBase/11-repo-audit.md`). Never `curl | sh`.
6. No client or personal names in `Research/KnowledgeBase/`.

## Process
The full step-by-step SOP (project → IP → video, with commands and guards) is `docs/SOP.md`. Follow it.

## Map
| Path | What |
|---|---|
| `setup.sh` | One-time install (npm packages, `.venv` with edge-tts). Re-runnable |
| `toolkit/video-kit/` | The render kit: `PLAYBOOK.md` (read first), `core/render.mjs` + `core/mix.mjs`, `lib/tik.js`, `tools/` |
| `toolkit/skills-library/` | 91 third-party reference skills. Not in this repo (local only, not auto-loaded) |
| `toolkit/ugc-lab/` | AI footage pipeline. Not set up, not used in the prototype |
| `toolkit/legacy/` | Old sync/restore scripts. Not in this repo |
| `Research/KnowledgeBase/` | What we learned from reels and repos (`README.md` is the index) |
| `Research/sample/`, `Research/transcripts/` | Study material. Local only, not in this repo |
| `projects/<project>/brand.json` + `<ip>/` | Project branding, and each IP's locked style kit (`ip.json`, `style.css`, `ip.js`, `starter.html`, `STYLE.md`, `scenes/`) |
| `projects/<project>/<ip>/<video>/` | One folder per video (older BrokerIQ tests are in `projects/brokeriq/_legacy/`: reference and tool-test material only) |
| `toolkit/video-kit/ip-presets/` | Style presets an IP is created from (`paper-collage`, `dark-data`) |
| `.claude/skills/ip-brand/` | How to create a project / IP and how videos inherit it. Enforced by `.claude/hooks/brand-guard.sh` and `tools/brand.py` |
| `~/.venvs/tts` | Local TTS models (Chatterbox, Kokoro, goonj), outside the repo |
| `.claude/skills/make-reel/` | How to turn one article into one reel (prototype skill) |
| `.claude/skills/research-intake/` | Sources, tiers, per-IP `data.json`, facts sheet; `tools/fetch.py`, `tools/facts.py`, `.claude/agents/researcher.md` |
| `.claude/skills/script-gate/` | Script format, rules and check (`tools/script.py`, KB 17); the user approves every script |
| `.claude/skills/qa-gate/` | Three-layer quality gate: `tools/qa.py` + `qa_layout.mjs`, `.claude/agents/qa-reviewer.md`, user approval; `tools/deliver.sh` |
| `.claude/skills/hook-craft/` | How a hook is built (v5): two lists, shape from the video's body, frames, tests behind each rule (KB 18); agents `hook-designer` (Fable) and `hook-judge` |
| `toolkit/video-kit/tools/status.py` | Stage and next step of every video, read from the gate files |
| `.claude/skills/content-plan/` | Per-IP plan (`plan.py`): pillars, CTA, topic backlog, reference board; no video without a planned topic |
| `.claude/skills/production/` | Voice, captions (`captions.py`), assets and licences (`assets.py`), scene, motion, sound, render, other shapes (`reformat.sh`) |
| `toolkit/video-kit/tools/review.py`, `docs/LEARNING.md` | The user's review form, approval / rejection, and the learning log |
| `.claude/skills/publish/` | After approval: post copy, export package, the user's OK, calendar, dry run (`publish.py`). Uploading is not built |
| `toolkit/video-kit/tools/buildq.py`, `clean.py` | Build queue (one film at a time, then `qa.py`); disk report and clean-up of render leftovers |
| `toolkit/video-kit/tools/doctor.py` | Health check of the whole setup (tools, environments, model policy, guards, projects) |
| `.claude/skills/hook-gate/` | Mandatory hook gate (KB 15). Enforced by `.claude/hooks/hook-gate-*.sh`: no script/VO/film until a hook is CHOSEN |

## Pipeline (tested 2026-11-29)
```
toolkit/video-kit/tools/new.sh <project> <ip> <video>   # branded starter; then `vo.py ip ...` and `build.sh film <s> ip ...`
~/.venvs/tts/bin/python toolkit/video-kit/tools/vo.py hindi|english|record source/vo.txt vo/ [--take take.m4a]   # 3 voice options (KB 14)
DUR=50 HTML=film.html TIMES=1,5,12 node render.mjs x stills  # inside the project, look at stills
toolkit/video-kit/tools/build.sh film 50 TECH '[{"file":"vo/l1.wav","t":0.3}]'
toolkit/video-kit/tools/words.sh out/film.mp4         # check words vs visuals
```
Render speed on this Mac: about 12 s per second of video (a 50 s reel takes about 10 minutes).
Paths in `PLAYBOOK.md` that say `~/Developer/...` or `examples/` are from the old setup; see the note at its top.
