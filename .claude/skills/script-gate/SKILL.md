---
name: script-gate
description: Script step for every ChalChitra video. Use after the user has chosen a hook and before any voiceover or film work: writing source/script.md around the chosen hook, checking it with script.py, getting the user's approval, and generating vo.txt. Also use when the user says a script is weak, too long, boring or unclear.
---

> Added 2026-11-30 (enforced by `script.py`): header `topic_type: sales|legal|finance|market|other` (decides the on-screen disclaimer from the project's `compliance.json`; its banned claim words fail the check) · length classes by `target_seconds`: 15 (12-22 s, 3-6 beats, re-hook optional), 30 (24-36 s, 4-8 beats), 45-60 (30-58 s, 5-10 beats) · the CTA must be the IP's CTA from `plan.json` (a comment keyword needs that keyword and that asset; any other type promises nothing) · a beat that cites a `quoted` fact must say whose claim it is (के अनुसार / according to) · in a language version (`<slug>.en`) the header language must match.

# Script gate

Order: research → hook gate → **script** → voice → film → quality gate. The hook decides the script. Method and reasoning: `Research/KnowledgeBase/17-script-system.md`.

## Steps
1. `python3 toolkit/video-kit/tools/script.py init <video_dir>` → `source/script.md` with the CHOSEN hook as beat 1.
2. Write the beats (KB 17). Header: `language`, `target_seconds`, `answers_hook_at` (the payoff beat), `cta_asset` (what we really send, or `none`).
   Table: `| # | role | VO | on screen | visual | facts |`; roles `hook, setup, point, proof, rehook, payoff, cta`.
   - Beat 1 is the chosen hook, word for word. Do not "improve" it.
   - Every beat: one idea, VO ≤ 28 words in short spoken sentences, on-screen text 1-6 words that adds to the VO instead of repeating it, a concrete visual that can move.
   - Exactly one `rehook` between 30 % and 65 % of the words; the `payoff` that answers the hook sits in the last 40 %; the last beat is the `cta`.
   - Numbers and claims only from `source/facts.md`; cite the F ids. Hindi voice: Hindi words in Devanagari, numbers as spoken words in the VO, digits on screen.
   - Total 30-58 s at 145 WPM (about 75-140 words).
   - **Built to be passed on (KB 19, from Contagious):** header `trigger:` = the everyday moment in the viewer's week that should bring this video back to mind; the payoff names that moment ("agli baar jab client bole..."). Header `retell:` = the one sentence he would say to a colleague afterwards; if it works without the lesson, rewrite the script. One topic, a few points. A share CTA names one person ("us dost ko bhejo jo..."), right after the payoff.
3. `python3 toolkit/video-kit/tools/script.py check <video_dir>` until `script ok`. Fix the script, not the tool. Read the `~` notes and act on them.
4. Read the VO column aloud in your head once: any line you would not say to a broker across a table gets rewritten.
5. Show the user the table (VO, on screen, visual) with the estimated length. **Wait for the user's OK.** Then `script.py approve <video_dir>`. Never approve on your own judgement.
6. `python3 toolkit/video-kit/tools/script.py vo <video_dir>` → `source/vo.txt` (generated; do not hand-edit). Then the voice step.
A change to the script after approval means check, user OK and approve again.

## Enforcement
`hook-gate-guard.sh`: in an IP video, `source/vo.txt` and `film.html` cannot be written until the script has passed the check, is unchanged since, and carries the user's approval. `script.py vo` refuses the same way.

## What the check cannot judge
Whether the script is interesting, whether the payoff truly answers the hook, whether the Hindi sounds natural, and numbers written as Hindi words. The user and the qa-reviewer judge those.
