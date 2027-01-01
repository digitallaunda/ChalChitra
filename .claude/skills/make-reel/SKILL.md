---
name: make-reel
description: Turn one source article (or page) into one faceless 9:16 reel. Use in ChalChitra when the user says "is article ka video bana", "make a reel from this", or gives an article URL for a video. This skill is only the map: each step has its own skill and guard.
---

# One article → one reel (the map)

Follow `docs/SOP.md` §3; do the steps in order and do not skip a gate. `python3 toolkit/video-kit/tools/status.py <video>` always says where a video stands and what comes next.

| Step | Skill | Stops for the user |
|---|---|---|
| The article becomes a planned topic in an IP | `content-plan` (`plan.py add`) | order of the backlog |
| `new.sh <project> <ip> <slug>` | `ip-brand` | |
| Research: sources, facts, viewer questions | `research-intake` | |
| Hook | `hook-gate` (+ `hook-craft`) | **picks the hook** |
| Script | `script-gate` | **approves the script** |
| Voice, captions, assets, film, build | `production` | |
| Quality gate, delivery | `qa-gate` | **approves the film** |

Rules that always apply (`CLAUDE.md`): free only, no Chrome tools, facts only from the facts sheet, branding only from the IP.
After each video write `NOTES.md`: decisions, what went wrong, what to reuse. If a step of the process itself was unclear or failed, fix the skill or the tool and say so.
