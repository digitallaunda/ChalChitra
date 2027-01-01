# SOP: what still has to be locked down (v4, 2026-11-30: sections A-E built and tested as far as they can be without the user)

Status: DONE = built and tested (what the test did not cover is said in the same cell) · PARTIAL = exists but weak or untested · DECISION NEEDED = waits for the user · OPEN = nothing yet.
An item is "done" only when it has a rule, a skill or tool, and a guard or check.

## A. Foundation
| # | Item | What must be fixed | Status |
|---|---|---|---|
| A1 | Project + IP branding | Create, proof, lock, inherit | DONE |
| A2 | Brand intake | Pull logo, colours, fonts, tone from a brand's site in a fixed way; vector logo instead of a small PNG | DONE: `brand_intake.py` (tested on the BrokerIQ site: colours, fonts, 8 logo candidates), logo-size warning in `new-project`. The BrokerIQ logo itself is still a 300 px PNG: needs a better file from the user |
| A3 | Preset library | Only 2 looks (paper-collage, dark-data). Process to add a look; candidates: blueprint, whiteboard, caption-news, Swiss (lemo-opuscar notes) | DONE (process): `brand.py new-preset` + `preset-check` (rules and proof image; tested on both looks and on a broken one). Still only 2 looks; each new look needs the user's eye |
| A4 | AI character | The user wants a human-feeling AI character/host. ClaudeAnimationBase was audited as usable but never tested; our own character, per-IP character rules | DONE (decided by the user, 2026-11-30: no character for now; the prototype stays faceless). Rule and guard stay: `ip.json` "character": none, and a film that brings in a host fails the brand check |
| A5 | Model policy | Which model does which step (hooks = Fable 5.2; script, design, QA = ?) | DONE: policy in `docs/SOP.md` §0, enforced by `doctor.py`. Script, film and fixes are written by the main session on whatever model it runs |
| A6 | Setup + backup | ChalChitra is not a git repo; `~/.venvs/tts` and `~/.venvs/whisper` are not in `setup.sh`; restore on a new Mac | DONE: git repository with `.gitignore` (media out), packages of all three Python environments pinned in `toolkit/requirements/`, `setup.sh --voice`, `doctor.py`. `setup.sh --voice` was written from the pinned lists and not run on a clean Mac; no off-machine backup yet (G11) |

## B. Planning + research (before a video)
| # | Item | What must be fixed | Status |
|---|---|---|---|
| B1 | IP content plan | Per IP: pillars, formats it uses (KB 02 F), topic backlog, episode numbering, no repeated topics | DONE (tool): `plan.py` + skill `content-plan` + `new.sh` guard (tested: unplanned topic refused, repeat refused). RealtyIndex has no plan yet; sales-test has a test plan with pillars I chose: both need the user |
| B2 | **IP data spec** | Each IP declares its own data needs in the IP folder (`DATA.md`): which fields an episode must have (e.g. RealtyIndex: rates, connectivity, projects, date of data), allowed sources, how fresh, how many sources per number | DONE (tool): lock refuses an unconfirmed `data.json` (`brand.py confirm-data`). Both existing IPs are still unconfirmed by the user |
| B3 | Source tiers | What counts as a source: brand's own content, government/official data (RERA portals, circle rates), news, research papers, competitor content (ideas only). Reliability tier per type; what is banned | DONE (tiers 1-4 in `research-intake`, enforced by `facts.py`) |
| B4 | Fetch method | How data is collected without Chrome tools: curl / web search / user-supplied files; rate limits; saving the raw page with URL + date | DONE (`fetch.py`; pages that need JavaScript are not handled) |
| B5 | Facts sheet | Per episode `source/facts.md`: every number/claim with exact phrase, source URL, date, tier; unsourced claims flagged; the script may use only this sheet | DONE (`facts.py init/check`, guard, `qa.py`) |
| B6 | Verification | Second-source rule for numbers not from the brand; "as quoted" wording when unverifiable; stale-data check (date on screen for market data) | DONE: two-source rule, as-of dates, dated data must show its date on screen (`qa.py`), `quoted` facts need "according to" in the script (`script.py`); both tested |
| B7 | Data licence | Can we reuse this data/quote/image commercially; attribution rules | DONE: licence note per source (`fetch.py`), gate blocks a source without one and 12+ copied words from a copyrighted source; images through `assets.py` with a closed list of free licences. Open question for the user: the Edge voice's terms for commercial use are not confirmed |
| B8 | Reference collection | 15-20 reels in each IP's exact format, analysed audio-first; per-IP reference board | DONE (tool): `plan.py ref` + `check` (target 15 per IP). No board has been filled yet |
| B9 | Research agent | A fixed research step (agent + prompt) that fills B5 from B2's spec, so research is repeatable per IP | DONE: `researcher` ran twice on price-anchoring (67 facts, then 7 viewer questions with source phrases; check passed) |

## C. Writing
| # | Item | What must be fixed | Status |
|---|---|---|---|
| C1 | Hook gate | Fable-only writer, independent judge, ≥ 5 passing hooks, user picks | DONE up to the user's pick: full run on price-anchoring (writer v5 → judge → second round → judge → timing → judge shortens). 6 hooks passed the judge. The user's pick, `CHOSEN` and `HOOKS.md` are the only untested part |
| C2 | Script | Beat structure, re-hook at 40-50%, payoff, word budget, pattern breaks for retention, approval step | DONE (tool): tested with planted errors, including compliance, CTA, quoted facts and the 15 s class. No real script has been approved by the user yet |
| C3 | CTA | Which CTA per IP (comment keyword, question, follow, none); only promise what we can send | DONE: one CTA per IP in `plan.json`, enforced by `script.py` (tested) |
| C4 | Language versions | Hindi and English versions of the same video ("international content"): translate or rewrite, separate hooks, naming | DONE (tool): `langfork.sh` + language check in `script.py`; rule: hook and script are rewritten, not translated. Not yet used on a real pair |
| C5 | Compliance | Disclaimers (legal, RERA, finance), claims wording, "as quoted" rule, sensitive topics | DONE: `compliance.json` per project (disclaimers by topic type, banned claim words, sensitive list), enforced in `script.py` and `qa.py` (tested). The BrokerIQ wording is my draft: the user should read it |

## D. Production
| # | Item | What must be fixed | Status |
|---|---|---|---|
| D1 | Voice: Hindi | Pronunciation and pauses were rejected; lexicon + pause marks built but not re-judged by the user | PARTIAL: checks are in the gate (every line transcribed; missing, invented or unlike words flagged). The user has not re-judged the Hindi voice by ear |
| D2 | Voice: English + recording | Chatterbox English and the record option never used on a real video; recording guide | DONE (tool): English tested on one line (58 s to make); recording splitter tested with a made-up take (rule: 2 s silence between lines); guide in skill `production`. Neither has been used on a real video |
| D3 | Images + assets | Free-licence sources, licence log per video, background removal tool (unchosen), halftone/keyline treatment, no kit images of unknown origin | DONE: `assets.py` licence log, on-device cut-out (macOS Vision), halftone / duotone / keyline, gate blocks unlogged and remote files (all tested) |
| D4 | Scene design | Beat → scene rules: movement at frame 0, one idea per beat, no empty frames, use and growth of `scenes/` | DONE: rules in skill `production`, checks in `qa.py` (frozen picture, unchanging text, crowding, contrast, empty stretches, on-screen words traced to the script) |
| D5 | Motion quality | Port the DIGEST ease set, timings and shot recipes into `tik.js`; pacing rule (calm vs fast) | DONE: measured ease set, springs, durations and stagger table in `tik.js`; rules in `production`. Shot recipes from the notes are not ported; no automatic check of ease choice |
| D6 | Captions | Word-accurate timing (now by text length), per-IP style, Hinglish spelling | DONE in the presets: `captions.py` (real word times), `cap.txt` for display spelling, text and timing checks in `qa.py`. The two existing IPs still run the old `ip.js` (locked brand files): refresh needs the user's OK |
| D7 | Sound | Music is one of 4 synth styles; SFX rule (one cue per event), levels, silence before the payoff, more variety per IP | DONE (rules + checks): one cue per event, a cue in every beat, density, double triggers, gain. Music is still 4 synth styles |
| D8 | Formats | 9:16 only today; 1:1, 4:5, 16:9 crops; length classes (15 s, 30 s, 60 s) | DONE: `reformat.sh` 4:5, 1:1, 16:9 (approved films only; pictures checked on a test frame); length classes 15 / 30 / 45-60 in `script.py` |
| D9 | Render | One at a time, resume/retry after a crash, file-size cap | DONE: segments, retry and resume (tested with a forced crash and a resume), one-build lock, old versions kept, 50 MB cap |

## E. Quality gate (must be the strongest part)
Three layers, in order. A video cannot be exported or published without a PASS report (to be enforced by a guard like the hook gate).
| # | Item | What must be fixed | Status |
|---|---|---|---|
| E1 | **Automatic checks** (`qa.py`, to build) | Tech: 1080x1920, fps, codec, duration window, file-size cap, loudness -14 LUFS, true peak, no clipping, no dead air · Brand: `brand.py check` · Layout: no text outside the safe zone, no overflowing or overlapping text (measured in the page), no empty or frozen stretch longer than N s · Hook: frames at 0.0/0.5 s not blank, payoff time · Voice: Whisper-hi transcript vs script per line, WPM window · Sync: cue time vs spoken word time · Captions: every VO line captioned, spelling vs script | DONE: 14 areas in `qa.py` + `qa_layout.mjs`; new checks tested on a scratch copy with planted faults (all caught). Cannot see a picture placed over a picture |
| E2 | **Fact check** | Every number and claim on screen and in VO traced to `facts.md`; mismatch = blocker | DONE: numbers, and every word on screen, traced to the approved script, facts sheet or brand; dated data; vo.txt = script. A claim made only in pictures is left to the reviewer |
| E3 | **Independent AI review** | A fresh agent that did not build the video watches the frame sheet + listens to the transcript and scores: hook, clarity, pacing, design, "does it look like a pro studio made it"; must give reasons and timestamps | DONE: `qa-reviewer` ran on a real film (FAIL with timestamps; found a floor plan that contradicts its heading); its five notes on the step were applied |
| E4 | **Novelty check** | Against earlier episodes of the same IP: no repeated opening picture, hook frame or hero object | DONE: four key frames and the hook line against the IP's other episodes (hook-line repeat tested) |
| E5 | Compliance + rights | Disclaimers present where the IP needs them; fonts, music, images, model licences logged per video (Chatterbox adds an invisible watermark) | DONE: compliance checks, asset and source licences, `qa/rights.md` per video. Voice licence question open (B7) |
| E6 | Severity + report | Blockers vs warnings; `qa/report.md` per video with evidence (stills, timings); PASS/FAIL line | DONE |
| E7 | **Human gate** | The user sees only videos that passed E1-E6; a fixed review form (what to judge, how to mark fixes) | DONE: `review.py form / approve / reject / queue`; approval refuses unless layers 1 and 2 passed for the same file. The approve and reject paths have not been exercised with a real answer from the user |
| E8 | Revisions | Versions v1, v2...; each fix re-runs the whole gate; nothing overwritten | DONE: `build.sh` keeps every earlier film and its QA folder; results tied to the film sha256 |
| E9 | Learning loop | Every user rejection becomes a new automatic check or a skill rule (hook, voice and brand guards were born this way) | DONE: `docs/LEARNING.md` + `review.py reject / learned`; `doctor.py` fails on an open entry; 8 past rejections logged with where each became a check or rule |

## F. Publishing (Meta API + Google Cloud / YouTube API, scheduled)  — ON HOLD (user, 2026-11-30): do not work on this section until the user reopens it
| # | Item | What must be fixed | Status |
|---|---|---|---|
| F1 | Accounts + apps | Meta app with Instagram/Facebook publishing permissions (business or creator account linked to a Page, app review); Google Cloud project with YouTube Data API (OAuth consent, verification so uploads are not forced private). One set per project/brand | OPEN |
| F2 | Secrets | Tokens outside the repo (Keychain or `~/.config/chalchitra/`), never in chat, logs, memory or KB; token refresh | OPEN |
| F3 | Export | File naming with project/IP/episode/language/version, per-platform specs (Reels, FB Reels, Shorts), cover frame from the film | DONE: `publish.py prep` (standard file name, cover frame, package folder); other shapes `reformat.sh`. Refusal for an ungated film tested; a full package has not been made (no approved film yet) |
| F4 | Post copy | Caption, hashtags, title, description per platform and language, from the script; CTA from C3 | DONE: `source/post.json` + `publish.py check` (lengths, hashtags, numbers in the facts sheet, banned words, disclaimer, the IP's CTA, credits); tested with planted errors. Limits are ours; re-check platform docs when the upload tool is built |
| F5 | Publish tool | `publish.py`: upload + schedule. YouTube has a publish-at time; Instagram scheduling and video hosting rules must be checked against the current API docs at build time | OPEN |
| F6 | Schedule | A calendar file per project: cadence per IP, slots, time zone; queue fed from QA-passed videos | DONE (tool): `schedule.json` per project, cadence per IP, next free slot, calendar. No cadence set yet: the user decides days and times |
| F7 | Approval rule | Nothing is posted or scheduled without the user's OK for that video (or a standing OK per IP that the user grants in writing); dry-run mode | DONE: nothing is scheduled without `publish.py ok` for the exact package (void if the film or copy changes); `dry-run` shows what would be sent. Refusal tested |
| F8 | Publish log + verify | Post IDs, URLs, time; check the post is live; retry and failure alerts; API quota tracking | OPEN |
| F9 | Performance loop | Pull views, retention, saves via the Insights / Analytics APIs; feed hook scoring, IP plan and the QA learning loop | OPEN |
| F10 | Cost check | APIs are free within quota, but hosting (e.g. cloud storage for the video URL) may cost: must stay inside free tiers or be approved (no-paid policy) | OPEN |

## G. Scale (many projects, many IPs, many videos)  — ON HOLD (user, 2026-11-30): do not work on this section until the user reopens it
| # | Item | What must be fixed | Status |
|---|---|---|---|
| G1 | **Video state machine** | Every video's stage (created → researched → hook chosen → script approved → voiced → built → QA passed → reviewed → approved → delivered), next step, what waits for the user | DONE up to delivery: `status.py` derives stage and next step from the gate files. Scheduled / published stages come with the upload tool |
| G2 | Registry + board | One index of all projects, IPs and videos with IDs; a status board the user can read at a glance | PARTIAL: `brand.py list`, `status.py`, `review.py queue` (plain text); no IDs, no visual board |
| G3 | Capacity maths | Render is the hard limit: ~12 s per film-second, one at a time ≈ 10 min per reel ≈ at most ~100 reels/day on this Mac in theory; real limit is approvals and QA rework. Decide a target (per day/week) | OPEN |
| G4 | Batch runner | A queue that renders overnight one by one, resumes after crashes, never runs heavy jobs in parallel | DONE (tool): `buildq.py` builds one at a time, then `qa.py`, resumes an interrupted build. Adding an unapproved script is refused (tested); a full run has not happened (no approved script yet) |
| G5 | Parallel work | Research, hooks and scripts for many videos can run as parallel agents; voice, render and QA stay serial. Rules for which is which | DONE (rule): parallel agents for research, hooks, scripts; voice, render, QA serial (build lock). In `docs/SOP.md` |
| G6 | **Batched approvals** | The user is the bottleneck: approve 10 hook sets or 10 scripts in one sitting; a single review sheet; trust levels (what can skip the user after N clean passes) | PARTIAL: `review.py sheet` puts every waiting hook set, script and film in one file (tested with one hook set). No trust levels: everything still needs the user |
| G7 | Freshness at scale | Scenes library reuse vs repetition; novelty check (E4); refresh an IP's preset without re-rendering old episodes | OPEN |
| G8 | Language multiplier | One script → Hindi + English (+ more): doubles voice, captions, QA and posts; shared visuals, separate hooks | OPEN |
| G9 | Token + model cost | Cost per video by step; model routing (Fable only where it matters); context hygiene for long sessions | OPEN |
| G10 | Storage | Finals, sources and renders grow fast (one reel was 102 MB): size caps, archive, clean-up of stills and old versions | PARTIAL: `clean.py` reports and removes render leftovers; media is out of git. No archive rule for old finals |
| G11 | Version control + backup | Git for toolkit, skills, presets, IP brand files; media outside git; restore on a new Mac | PARTIAL: local git with two commits; no off-machine backup (needs a remote from the user) |
| G12 | Change propagation | A fix in a skill, preset or tool: which existing videos/IPs are affected, do they need a re-render | DONE: `brand.py drift`, `refresh` (unlocked IPs only), `refresh-video` (no approved film). Found today: both IPs run an older `ip.js` |
| G13 | Metrics | Throughput, QA first-pass rate, rework count, time per stage, hook pass rate: to find the slowest step | OPEN |
| G14 | Onboarding speed | New project + IPs in under an hour: brand intake (A2) + data spec (B2) + content plan (B1) as one flow | OPEN |
| G15 | More machines / people | Later: second Mac or a teammate; who owns which stage | OPEN |
| G16 | KB + memory upkeep | Research intake rules, pending sources, what goes to memory vs KB vs NOTES; session-log hook that missed this session | PARTIAL |
| G17 | Legacy clean-up | 4 old BrokerIQ videos outside any IP; `price-anchoring` parked at the hook gate | DONE: old BrokerIQ tests moved to `projects/brokeriq/_legacy/` with a README; price-anchoring in sales-test waits for the user's hook pick |

## Waiting for the user
Answered on 2026-11-30: hook for price-anchoring (#6), refresh of both IPs' `ip.js` (done, RealtyIndex re-locked), sales-test pillars and CTA (kept), RealtyIndex data spec (confirmed), RealtyIndex pillars (all four) and CTA (question), AI character (not now).
Also answered: BrokerIQ compliance wording (kept as drafted), the voice (Madhur for the prototype; the licence question comes back before anything is published), the logo (the site's BrokerIQ vector logo; a dark-text copy for light backgrounds; proofs shown, lock waits for the user's OK).
Still open: 1. sales-test `data.json` confirmation (later; that IP cannot be locked until then). 2. OK on the new logo proofs, then lock the project and RealtyIndex. 3. Hindi voice re-judged by ear. 4. The Edge voice's terms, before the first publish. On hold with sections F and G: publishing cadence, Meta app and Google Cloud project, a git remote for backup.
