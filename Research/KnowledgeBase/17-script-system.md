# 17 Script system (what happens after the hook)

Built from `07-script-structures.md` (our 6 measured reels), `02-hook-patterns.md` §I (question chains), `08-content-strategy.md`, `14-voice-and-copy.md` §1 and §4 (pace, PAS / BAB / 4Ps, copy rules), `15-hook-system.md`, and the faults in the first BrokerIQ reels (62-64 s long, hook payoff at 5-6 s, scripts that followed the article's order). Enforced by the `script-gate` skill and `tools/script.py`. Untested on a finished video as of 2026-11-29.

## 1. The script serves the hook
The hook opens one question. The script's job is to make the viewer wait for the answer and then give it. So: do not summarise the article in its own order. Pick the one path from the hook to its answer and cut everything else.

## 2. Beat roles
| Role | Job | Typical length |
|---|---|---|
| hook | The chosen hook, unchanged | ≤ 12 words |
| setup | Make it the viewer's own situation in one picture (a buyer, a site visit, a phone call) | 12-20 words |
| point | One idea that moves toward the answer | 12-25 words |
| proof | The number, experiment or example from the facts sheet | 12-25 words |
| rehook | A second hook at 30-65 %: raise the stakes or open a new question ("par asli baat ye hai...") | 8-15 words |
| payoff | The answer to the hook, as an action the viewer can take tomorrow | 15-28 words |
| cta | One low-friction ask; promise only what `cta_asset` says we deliver | 6-12 words |
5-10 beats, 30-58 s at 145 WPM. Our measured samples ran 150-320 words at 170-230 WPM; our Hindi voice is slower, so the word budget is smaller (75-140).

## 3. Shapes that fit (choose one, do not mix)
- **Mistake → reason → fix** (PAS): hook names the mistake; setup shows it; point explains why it fails; proof; payoff = the fix.
- **Before → after → bridge** (BAB): the bad outcome, the good outcome, the one change between them.
- **Claim → proof → use**: contrarian hook; the evidence; how to use it on Monday.
- **Question chain** (02 §I): the hook raises 2-3 questions, each beat answers one and opens the next.

## 4. Retention rules
- One idea per beat. If a beat needs "aur" to join two ideas, split or cut.
- Something new at least every 4-6 s: a new picture, number or turn.
- The rehook is not a summary. It adds a reason to stay.
- The payoff comes late (last 40 %) and is concrete: a sentence the viewer could say or an action they could take.
- End on the takeaway, then the CTA. No "toh dosto", no recap of everything.

## 5. Writing for the voice
- Spoken sentences: short, under ~14 words, one breath each. Questions and fragments are fine ("Jawab mila? Bahut mehenga.").
- Hindi voice: Hindi words in Devanagari, English terms the audience uses stay in English (flat, budget, site visit, EMI). Numbers as words in the VO, digits on screen.
- Put the number at the end of its sentence, with a ` || ` pause before it when it is the proof.
- Peer tone (14 §4): talk like a broker to a broker. No begging, no hype words, no empty superlatives.

## 6. On-screen text and visual, written with the VO
- On-screen text adds, it does not repeat: the number, the label, the verdict. 1-6 words.
- Every beat names a visual that moves and that could only belong to this beat. "Text on background" is not a visual.
- Beat 1's visual is the frame-0 visual from the chosen hook.

## 7. CTA
Default for a knowledge IP: an action to try ("agli site visit pe ye karke dekho") or a question to answer in the comments. "Comment X and I'll send..." only when the asset exists and delivery is set up (`cta_asset`).

## 8. Built to be passed on (from Contagious, KB 19)
- **Retell test**: one sentence the viewer would say to a colleague afterwards; it must contain the lesson (and survive losing ~70% of the details). Header `retell:`.
- **Trigger**: the everyday cue in his week that should bring the video back; the payoff names it. Header `trigger:`.
- **Three Whys**: ask "why does this matter" three times to reach the feeling under the tip; touch it once in the setup.
- **Practical value packaging**: one topic, a few points, usable tomorrow, aimed at one kind of person.
- **Share CTA**: name the one person to send it to; place it at the emotional peak, right after the payoff.
- A real person's case is strong proof, but it is one case: say so.
