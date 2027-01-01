---
name: qa-gate
description: Mandatory quality gate for every ChalChitra video. Use right after any build (build.sh produced out/film.mp4), before telling the user a video is ready, before showing, exporting, delivering or publishing it, and again after every fix. Runs the automatic checks, the independent reviewer, then the user's approval.
---

# Quality gate: three layers, in order

The user wants this to be the strongest part of the pipeline. A video is "ready" only after all three. Never present a video as finished, and never deliver or publish it, before then.

## Layer 1: automatic (`qa.py`)
```
python3 toolkit/video-kit/tools/qa.py <video_dir>        # writes qa/report.md + qa/result.json
```
Blockers must be fixed and the film rebuilt; then run it again (a result is tied to the exact film file). Warnings: judge each one and write the decision in `NOTES.md` under `## QA decisions <first 12 of the film sha>`, one `- ` line per warning (fixed, or why it is fine). Approval and delivery are refused while a warning has no decision. Do not edit `qa.py` to make a video pass.
Areas (each is a list of checks in the tool's header): TECH · HOOK · BRAND · LAYOUT (off-frame, safe zone, text on text, text hard to read on its background, empty) · SCENE (frozen picture, unchanging text, more than 16 words) · TIMING (VO files, measured caption times) · CAPTIONS (text = script or `cap.txt`, phrase length) · SYNC · SOUND · VOICE (vo.txt = script, speed, what Whisper heard) · FACTS (facts sheet unchanged, script approved, every number and every word on screen traced to the script or the facts sheet, dated data shows its date) · COMPLIANCE (banned claim words, disclaimer for the topic type) · RIGHTS (asset licences, source licences, no copied passage; writes `qa/rights.md`) · NOVELTY (key frames and hook line against the IP's other episodes).

## Layer 2: independent review (`qa-reviewer` agent)
Only after AUTO: PASS. Spawn the `qa-reviewer` agent (Agent tool, `subagent_type: "qa-reviewer"`) with the video path. It did not build the video; do not argue with it or pre-explain the video to it. It writes `qa/review.md` (`REVIEW: PASS/FAIL`, scores, ordered fixes). On FAIL: fix, rebuild, layer 1 again, then a fresh review.

## Layer 3: the user
1. `python3 toolkit/video-kit/tools/review.py form <video_dir>` writes `qa/REVIEW_FORM.md`: how to watch, seven yes/no questions, the reviewer's scores, every open warning with the decision from `NOTES.md`, and the caption text. Show the user the film path and that form.
2. The user says APPROVE or FIX. Record it with the user's own words, never on your own judgement:
   `review.py approve <video_dir> "<their words>"` (refuses unless layers 1 and 2 passed for this exact file), or
   `review.py reject <video_dir> "<what they said>"` (removes any approval, logs the rejection).
3. `review.py queue` lists everything waiting for the user across all videos; `review.py sheet` writes `deliver/REVIEW_SHEET.md` with every hook set, script and film that waits, in full, for one sitting.

## Delivery
`toolkit/video-kit/tools/deliver.sh <video_dir>` is the only way out; it refuses without all three layers for the exact film file. Publishing tools must call the same check.

## Versions and learning
- `build.sh` never overwrites a film: the previous one moves to `out/versions/film_v<N>.mp4` with its QA folder (`qa_v<N>/`). A new build needs the whole gate again, because every result is tied to the film file's sha256.
- **Learning loop**: `review.py reject` adds an open entry to `docs/LEARNING.md`. It is closed only with `review.py learned <n> "<what now prevents it>" <file>`, pointing at the tool or skill that holds the new check or rule. `doctor.py` fails while any entry is open. Say to the user which check or rule you added.

## What the automatic layer cannot do
Taste, whether the voice sounds human, whether a claim (as opposed to a number or a word) is fair, and pictures placed over pictures. The reviewer and the user cover those. Tested 2026-11-30 on a scratch copy with planted faults: wrong caption word, changed vo.txt, on-screen words not in the script, undated data, banned claim word, missing disclaimer, source without licence, copied passage, repeated hook line, frozen picture, silent film: each was caught.
