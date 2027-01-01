# ChalChitra SOP: project → IP → plan → video

Prototype stage. Each step names its skill, its command, and the guard that stops it being skipped. Rules: `CLAUDE.md`.
Tools are in `toolkit/video-kit/tools/` (`brand.py` = `python3 toolkit/video-kit/tools/brand.py`, and so on).
**Where is everything:** `status.py` (stage 0-9 and next step of every video, read from the gate files) · `review.py queue` (what waits for the user) · `doctor.py` (is the setup healthy).

## 0. Machine (once) — `setup.sh`, `setup.sh --voice`, `doctor.py`
Git holds code, skills, rules, presets, brand files and research notes; media and models stay out (`.gitignore`). On a new Mac: clone or copy the folder, `./setup.sh`, `./setup.sh --voice` (pinned packages in `toolkit/requirements/`), `doctor.py`.
Models: hooks are written by `hook-designer` (Fable 5.2); `hook-judge`, `qa-reviewer` and `researcher` run on Opus; `doctor.py` fails if an agent file says otherwise.

## 1. Project (once per brand) — skill `ip-brand`
| Do | Command | Guard |
|---|---|---|
| Draft the brand from its site | `brand_intake.py <url> <out_dir>` → `intake.md`, logo candidates | a draft only; the user confirms every line |
| Create | `brand.py new-project <slug> --name ... --logo <real file> ...` | warns on a logo under 512 px; writes `compliance.json` |
| Compliance | edit `compliance.json` with the user (disclaimers per topic type, banned claim words) | `script.py`, `qa.py` |
| Approve and lock | `brand.py lock <slug>` | `brand-guard.sh` blocks edits to locked files |

## 2. IP (2-3 per project, any time) — skills `ip-brand`, `content-plan`
| Do | Command | Guard |
|---|---|---|
| Choose a look | `brand.py presets` (new look: `new-preset`, then `preset-check`) | preset rules + proof image |
| Create | `brand.py new-ip <project> <ip> --name ... --preset ... --about ...` | |
| Data spec | edit `<ip>/data.json` with the user, then `brand.py confirm-data` | an IP cannot be locked without it |
| Content plan | `plan.py init <project> <ip> --pillars "..." --cta ...`, then `plan.py add ...` per topic | `new.sh` refuses a topic that is not planned |
| Reference board | `plan.py ref ...` (target 15) | `plan.py check` |
| Proof, approve, lock | `brand.py proof`, user OK, `brand.py lock <project> <ip>` | `brand-guard.sh` |

## 3. Video (every episode)
| # | Step (skill) | Command / file | Guard |
|---|---|---|---|
| 1 | Create in its IP | `new.sh <project> <ip> <slug>` (second language: `langfork.sh <video> en`) | refuses without an IP or a planned topic |
| 2 | **Research** (`research-intake`) | `researcher` agent → `fetch.py` → `source/facts.md` with facts and 5-8 viewer questions (`viewer_q`) → `facts.py check` | script / VO / film blocked until `facts.ok` matches |
| 3 | **Hook gate** (`hook-gate`, `hook-craft`) | `hook-designer` → `hook-judge` (second round if fewer than 5) → `hook_measure.py` (judge shortens what is too long) → the user sees at least 5 and picks → `CHOSEN:` → IP `HOOKS.md` | script / VO / film blocked until `CHOSEN:` |
| 4 | **Script gate** (`script-gate`) | `script.py init` → beats → `script.py check` (structure, length class, facts, compliance, the IP's CTA) → user approves → `script.py approve` → `script.py vo` | `vo.txt` and `film.html` blocked until checked + approved |
| 5 | Voice (`production`) | `vo.py ip source/vo.txt vo/` | voice comes from the IP |
| 6 | Captions | `captions.py <video>` → `CAP`, `CAPT`; optional `source/cap.txt` for display spelling | `qa.py` CAPTIONS, TIMING |
| 7 | Assets | `assets.py add / cutout / treat` | `qa.py` RIGHTS blocks an unlogged or remote file |
| 8 | Film | `film.html`: this episode's beats only (scene, motion and sound rules in `production`) | `brand-guard.sh` |
| 9 | Stills, then build | `build.sh film <s> ip '<vo json>'` (one at a time; resumes after a crash; keeps old versions) | brand check; render lock |
| 10 | **Quality gate** (`qa-gate`) | `qa.py` → fix blockers, decide warnings in `NOTES.md` → `qa-reviewer` agent → `review.py form` → the user → `review.py approve` or `reject` | every result tied to the film's sha256 |
| 11 | Deliver | `deliver.sh <video>`; other shapes `reformat.sh <video> 4x5` | refuse without all three layers |
| 12 | **Publish prep** (`publish`) | `publish.py post-init` → `check` → `prep` (named film, cover, post copy) → the user's OK → `publish.py ok` → `slot` → `dry-run` | refuses a film that did not pass the gate; nothing is uploaded (no upload tool yet) |
| 13 | Learn | a rejection is closed with `review.py learned` once it has become a check or rule; reusable pieces → IP `scenes/` | `doctor.py` fails on an open entry |

## Many videos at once
`review.py sheet` (one file with everything that waits for the user) · `buildq.py add ... && buildq.py run` (builds one after another, then `qa.py`) · `brand.py drift` (what is older than the toolkit) · `clean.py` (disk).
Research, hooks and scripts for several videos may run as parallel agents; voice, render and the automatic gate stay one at a time.

## 4. Changing a locked brand
Only on the user's explicit request: `brand.py unlock`, change, `brand.py proof`, user OK, `brand.py lock`, note it in the IP's `STYLE.md` change log. This includes refreshing an IP's `ip.js` from its preset.
