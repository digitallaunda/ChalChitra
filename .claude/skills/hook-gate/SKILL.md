---
name: hook-gate
description: Mandatory hook gate for every ChalChitra video. Use whenever a new video/reel is started (tools/new.sh, "video bana", "reel bana", "naya video"), before any script, vo.txt or film.html is written, or when the user says a hook is weak. Runs the writer (hook-designer, Fable 5.2), the independent judge (hook-judge), a second round if fewer than 5 survive, and the timing test; the user then picks from at least 5 and CHOSEN is recorded.
---

# Hook gate

## Two hard rules (user, 2026-11-29)
1. **Hooks are designed only by Fable 5.2**: spawn the `hook-designer` agent (`.claude/agents/hook-designer.md`, `model: fable`) with the Agent tool, `subagent_type: "hook-designer"`, passing the project path. Do not design or score hooks in the main session, whatever model it runs on.
2. **Show the user at least 5 hooks** that survived the independent `hook-judge` and the timing test. Never pad with failing hooks.
3. **The writer never judges its own work.** In blind tests the writer's self-scores were worthless; the judge's verdicts and rewrites are what reach the user. First full run (price-anchoring, 2026-11-30): 6 written, 4 survived, second round added 2, timing sent 4 back to be shortened, 6 reached the user.
The guard hook checks that `source/hooks.md` starts with `DESIGNED-BY: hook-designer` and has a `CHOSEN:` line.

The user's rule: **no video ever ships with an average hook.** How a hook is built and scored: the `hook-craft` skill (v5, score out of 10, evidence in KB 18). KB 15 is the older background; where they differ, `hook-craft` wins. A project hook (`.claude/hooks/hook-gate-guard.sh`) blocks writing `source/script.md`, `source/vo.txt` or `film.html` until `source/hooks.md` has a `CHOSEN:` line.

## Steps
1. Research is done (`source/facts.md` passed `facts.py check`) and the sheet has `viewer_q` rows (viewer questions). If it has none, send it back to the `researcher` for them first.
2. **Write**: spawn `hook-designer` (Fable 5.2) with the video folder. It follows the `hook-craft` skill and writes `source/hooks.md`.
3. **Judge**: spawn `hook-judge` (independent, did not write them) with the video folder. It writes `source/hooks_judge.md`: USE / FIX (with its rewritten line) / DROP for every pick. The writer's scores are ignored.
4. If fewer than 5 survive (USE + FIX), send the judge's notes back to `hook-designer` for a second round (new candidates only), then judge those. At most two rounds; if still fewer than 5, show what survived and say so.
5. **Measure** the survivors (the judge's final wording), payoff word in `*asterisks*`:
   `python3 toolkit/video-kit/tools/hook_measure.py <video>/source/hooks_test.txt <video>/source/hook_tests`
   Limits (the tool applies them): one-part ≤ 3.5 s with the payoff word by 2.0 s; two-part ≤ 5.0 s with the first part finished by 3.0 s. Over the limit: send the line back to `hook-judge` to shorten (never shorten it yourself), then measure again. In the first full run of this gate (2026-11-30), 3 of 6 judged hooks at exactly 14 words ran 5.3-5.9 s: the word limit alone does not guarantee the time.
6. **Show the user** at least 5 survivors: line, on-screen text, frame-0 visual, the judge's scores, measured timing, wav path, script note. The user picks. Do not pick for them.
7. **Record** at the end of `source/hooks.md`: `CHOSEN: #<n> "<spoken line>" | on screen: <text> | frame 0: <visual> | (user, YYYY-MM-DD)`, and append the pick and the user's words to the IP's `HOOKS.md`.
8. In the build: stills at t=0.0 and t=0.5: text readable, something moving, no blank frame.
