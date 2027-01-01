---
name: hook-craft
description: How to BUILD a hook for a ChalChitra video, from our own research and tests. Use whenever hooks are written or rewritten (the hook-designer agent must follow it), when the user says a hook is weak, average, clever-but-unclear or "hook banana nahi aaya", and before the hook-gate judging. Covers the two lists (video specifics, viewer questions), choosing the hook shape from the video's body, proven frames, pain → twist for tips, variety rules, the scorecard and the per-IP hook log.
---

# Hook craft (v5, final for the prototype, 2026-11-30)

**Deliver work products only**: the lists and tables in "Output". No explanations of your thinking.

## What the tests proved (why the rules are what they are)
Evidence: `Research/hook-craft-tests/` (three blind rounds), `Research/hook-backtest/` (39 real reels, blind judge: `BACKTEST_JUDGE_blind.md`), KB 18 and 19.
| Finding | Rule it became |
|---|---|
| The old skill made "pain? then fix." rank 1 in 16 of 25 videos; none of the 25 real hooks used it. Deviation of rank 1 from the real hook: 6.2 of 10 | Shape comes from the video's body (section 2) |
| Choosing the shape from the body cut that deviation to 2.7 (3.5 on 14 unseen videos); rank 1 was the closest line 16 times in 25 instead of 5 | Rank 1 = the body-shape frame |
| Where real hooks still beat ours, we had kept the count of tips but dropped the big number ("280 million views", "99%") | Biggest number rule (section 3.2) |
| 27 of 39 sets had a line promising one tip instead of the video | Whole-video rule (3.2) |
| Untrue lines were never wrong numbers; they were invented scenes (a client, a boss, a complaint the source never mentions) | Viewer questions come from sources (section 1) |
| Writers repeated one fact in several picks | Pair rule (section 5) |
| "Don't tell me...", "Stop X, do this", "What if..." filled the sets and were almost never close to a real hook | Caps (section 5) |
| The writer's own scores were useless in every round; the judge's cuts and rewrites produced the best lines | Writer never judges; `hook-judge` decides |
Limits of this evidence: likes not views, English creator reels, one judge. Low deviation means "shaped like hooks that worked", not "good"; the judge and the user decide good. Pain → twist for Hindi broker tips is the user's preference and is not yet tested against real results.

## 1. Two lists before any hook
- **List A, specifics**: what the video has. Names, numbers, years, time limits, quoted phrases, each with its facts-sheet row. Mark the **biggest number**.
- **List B, viewer questions**: what this viewer is already asking or saying in his week, in his words (5-8). Take them from the facts sheet's `viewer_q` rows. If there are none, a question may be taken only from a line in the sources (an objection or situation the source itself describes); give the row. Never invent a scene, a person or a complaint.
- Nothing may sit in both lists in different words. If List B has fewer than 3 real questions, say so in the output; do not pad.
A hook stands on **one item from A and, where the shape needs a viewer side, one from B**.

## 2. Read the body, choose the shape (this decides rank 1)
| The video's body is... | Rank-1 shape | Frames |
|---|---|---|
| a numbered list or steps | the real count + the outcome | F34, F25 |
| a first-person plan or method | "how I'd..." with the count or time limit | F33 |
| one technique shown on screen | point at it, or a plain claim | F30, F27, F21 |
| a case, a brand, a named example | plain opinion or title naming it | F27, F29, F24 |
| a pattern across examples shown on screen | screen-led teaser | F31 |
| one question answered through the video | the bare question (from List B) | F32, F20 |
| a prediction or trend | dated prediction | F28 |
| **one fix for a pain the viewer has every week** (most broker tips) | **pain → twist** (pain from List B) | F01 |
| a myth being corrected | flat contrarian claim | F21, F05 |
| none of these | say so; use the frame nearest the video's main offer | - |

## 3. What every hook must be
1. **About the viewer the IP serves** (BrokerIQ: the broker, not his client), in words he would say aloud. Plain speech, one hearing, nothing to decode.
2. **Carries the body's own specific and promises the whole video.** At least one item from List A. Keep the biggest number (the result, the reach, the size), not only the count of tips. Not the first tip, not one example, not one feature.
3. **Short**: at most 14 spoken words, aim for 6-12, and it must fit the time: two-part ≤ 5.0 s, one-part ≤ 3.5 s at the hook rate. A long number phrase costs as much as it has words ("एक करोड़ बीस लाख" = 5): say the short form or put the figure on screen. As a guide, 9-11 words for two parts, 7-8 for one. Count with `echo "<line>" | wc -w`.
4. **True as spoken**: supported by the facts sheet; advice matches what the source recommends; a needed condition sits inside the line; nothing strengthened ("सिर्फ़", "कभी", "हमेशा") beyond the source. "Not usable" items stay out.
5. **Does not explain itself**: the claim or the move, never the "because". No hiding behind an empty "ये": name the thing or cut the line.
6. **Built from a proven frame** (`templates.md`).
7. **Worth passing on** (KB 19): useful to one specific colleague or makes him look sharp; high-arousal feeling; never "90% brokers ये गलती करते हैं"; "secret" or "limited" only when literally true.

## 4. Extra tests for a pain → twist hook (F01)
- The pain is a List B question he meets every week, in his words.
- **The twist sounds wrong for his job** ("बेचो मत", "हाँ बोलो", "discount बाद में बोलो"). Sensible advice ("calculator खोलो", "लिखकर जवाब माँगो") is not a twist.
- The fix answers the pain asked, and the source's own conclusion agrees with it.
- Model line (the user's): "Customer को flat हमेशा महंगा लगता है? तो पहला flat बेचो मत. सिर्फ़ दिखाओ." Do not reuse its words.

## 5. Build, variety, ranking
1. Write candidates in at least 10 different frames, starting with the body-shape frames (2-3 there), at most 2 per other frame. At most one power word (`power-words.md`). Each gets on-screen text for frame 0 (≤ 5 words) and a frame-0 visual already moving.
2. **Pair rule**: every candidate names its pair (A item, B item or "-"). No two top picks share a pair, and no A item appears in more than 2 top picks. If the body has only one fact, say so and vary the B side or the frame.
3. Rank 1 is in the body-shape frame. F01 is rank 1 only for "one fix for a weekly pain".
4. Top picks: at least 4 frames; at most 2 in F01; at most 1 each of F04 ("Stop X, do this"), F14 ("What if...") and F20 (quiz); F02 ("Don't tell me...") never in the top picks unless the user's HOOKS.md shows it worked for this IP.
5. No more than 2 starting with the same word; at most 2 ending in a negative command; twists of different kinds.

## 6. Score (0-2 each, max 10; a top pick needs ≥ 8 with Clarity 2 and Truth 2, and ≤ 14 words)
| Criterion | 2 | 0 |
|---|---|---|
| Fit | frame matches the body shape; carries a List A item (the biggest number where there is one); promises the whole video | generic, or one tip only |
| Clarity | one hearing, nothing to decode | puzzle, vague, an empty "ये" |
| Pull | he needs to keep watching: a real twist, an open question, or a concrete promise | expected advice, or it answers itself |
| Truth | supported, unstretched, condition inside, no invented scene | stretched, conditional, unsupported |
| Natural speech | he would say this sentence aloud | awkward, translated, missing verb |
Use the whole range. These scores are a filter for the writer only; the judge's are the ones that count.

## 7. Output (into `source/hooks.md`)
1. `Body shape:` one line.
2. `## List A (specifics)`: `A# | item | facts row`, biggest number marked. `## List B (viewer questions)`: `B# | question in his words | facts row or source line`.
3. `## Candidates`: `# | frame id | spoken line | words | pair (A#, B#) | on-screen text | frame-0 visual | Fit | Clarity | Pull | Truth | Speech | total`.
4. `## Top picks`: at least 5: `rank | spoken line | words | frame id | pair | on-screen text | frame-0 visual | score | script note`.
"Script note" = what the script must say right after the hook, not a condition that makes the hook true.

## 8. After the user picks
Append to the IP's `HOOKS.md`: date, video, chosen hook, frame id, pair, the user's words. Read that file first next time; reuse what worked for this IP, avoid what the user rejected. Once videos are published, add their real numbers there: that file, not this skill, is where the rules get corrected.

## Rejected so far (do not repeat)
- Invented paradox or number-puzzle lines; research trivia with no pain ("एक study में...").
- A twist with no pain, a pain with no twist, sensible advice dressed as a twist.
- A promised outcome the facts do not support ("सस्ता अपने आप बिकेगा").
- A buyer's surprise sold as a broker's pain; an invented client, boss or complaint.
- Several wordings of one fact; a line that sells one tip as the video.
- Lines of 16-20 words; lines that state the consequence.
- "Pain? Then fix." as the answer to every video; every line starting with "Client".
