# 15 Hook system (mandatory gate for every video)

Why: the user's verdict on the first BrokerIQ reels (2026-11-29): "sabse badi problem hai hook ki, bohot khrab hook hai ... kabhi bhi kisi video ka hook avg na ho." Our hooks opened with slow scene-setting ("Builder bolta hai 1200 sq ft...", "Lead aaya..."), the payoff came 5-6 s in, and the first frame had nothing moving.
Built from `02-hook-patterns.md` (types A, lines B, reuse C, visual E, question chain I), `14-voice-and-copy.md` (7-second window, relevance first) and `07` (our samples hook in 1.5-3 s).

## 1. What a hook is (three layers, all in the first 1.5 s)
| Layer | Rule |
|---|---|
| Spoken line | ≤ 12 words, ≤ 3 s spoken; the **payoff word** (number, twist, "never") lands by 1.5-2.0 s |
| On-screen text | ≤ 5 words, readable in 0.5 s, on screen at frame 0 (no fade-in from black) |
| Visual | something already moving at frame 0: a slam, a drop, a swing, a counter running. Never an empty frame |
The three must say the same thing. The hook must open a question that the video answers **later** (around 60-80% of the runtime), plus one re-hook at ~40-50% ("par asli baat ye hai...").

## 2. Write 10 candidates, one per type
1. **Mistake warning**: "X kabhi mat karna", "Ye galti..." (02 A6/A5)
2. **Contrarian / myth bust**: says the opposite of what the viewer believes (02 A, sample 6)
3. **Open loop question**: a question they can't answer yet (02 A3)
4. **Specific number shock**: one concrete number that surprises (02 sample 2/3)
5. **Result first**: show the outcome, then how (02 A2)
6. **Authority / science**: a credible source in plain words (02 A)
7. **Direct callout**: names the viewer ("Broker ho?", "Flat le rahe ho?") (14: relevance first)
8. **Cold-open scene**: a tense moment mid-action, no context (02 I, question chain)
9. **Reframe / "not X, it's Y"**: "Price ki wajah se nahi..."
10. **Proven frame, new topic**: reuse a line frame from 02 B/C ("Do not buy a house until you know this", "I was today years old...")

## 3. Score each candidate (0-2 each, max 14)
| Criterion | 2 = | 0 = |
|---|---|---|
| Specific | a number, name or concrete scene | vague ("ek trick", "important baat") |
| Stakes | money, deals, status of THIS audience | nothing to lose or gain |
| Curiosity gap | raises a question the video answers later | answers itself or no question |
| Speed | payoff word ≤ 1.5 s, ≤ 12 words, no filler start | payoff after 3 s, or starts with filler |
| Pattern break | contrarian, surprising, or a reversal | expected / textbook |
| Visual in frame 0 | there is an obvious moving image for it | needs explaining before it can be shown |
| **Truth** | fully backed by the source article | not in the source → **reject, whatever the score** |
Pass mark: **≥ 11/14 and Truth = 2**. Below that the hook is "average" and is not used.

## 4. Banned openings
"Aaj hum baat karenge", "Is video mein", "Hello doston", "Kya aap jaante hain" (overused), greeting or brand name first, a definition first ("X kya hota hai"), the article title read aloud, slow scene-setting before the point, invented stats ("90% brokers...") that the source does not give, empty clickbait ("ye trick sab badal degi") with no concrete payoff.

## 5. Gate steps (skill `.claude/skills/hook-gate`, enforced by project hooks; tool `tools/hook_measure.py`)
1. Write the 10 candidates in `source/hooks.md` with the scorecard.
2. Keep those ≥ 11 with Truth 2. Rewrite weak ones once; never lower the bar.
3. Voice the top 3 with the chosen VO engine and measure: total length and when the payoff word lands (`words.sh`). Over 3 s or payoff after 2 s → shorten.
4. Show the user the top 3 (line + on-screen text + frame-0 visual + score). The user picks. Only then write the rest of the script around it.
5. In the build: render a still at t=0.0 and t=0.5 and look: text readable, something moving, no blank frame.

## 6. Calibration: our first hooks scored
| Video | Hook | Score | Why it failed |
|---|---|---|---|
| carpet-area | "Builder bolta hai 1200 sq ft. Par asli jagah? Sirf 780." | 9 | payoff "780" at 5.7 s; scene-setting first |
| lead-5-minute | "Lead aaya. Aap sochte ho baad mein call karunga. Yahi galti deal le jaati hai." | 7 | starts with filler scene, generic stakes, no number |
| agreement | "Token de diya, agreement sign ho gaya. Toh flat aapka ho gaya? Nahi." | 10 | good question, but the answer "Nahi" lands at 5 s |

## 7. Voice lesson (measured on price-anchoring)
With the Hindi voice (Edge Madhur +10%) a hook loses its punch: Edge pauses ~1.4 s between sentences and the payoff slips past 3 s. For the hook line only: rate +25% and " | " pause marks (0.22 s) instead of full stops. Result: 3.1-3.4 s total, payoff at ~1.1 s.

## 8. Rules added by the user (2026-11-29)
- Hook design is done **only by Fable 5.2** (`hook-designer` agent); the user judged the earlier reasoning weak.
- The user always sees **at least 5** passing hooks (score + timing) and picks one.
- The designer must write its reasoning (audience, tension, strongest true surprise, payoff, "what the average hook would be") and red-team its top 8.

## 9. The two-part hook: pain question + twist (user's correction, 2026-11-29)
The user rejected Fable's first 6 picks for price-anchoring ("abhi bhi hook banana nahi aaya") and gave the shape he wants:
**"Customer को flat हमेशा महंगा लगता है? तो पहला flat बेचो मत. सिर्फ़ दिखाओ."**
1. **Pain question**: the viewer's own recurring problem, in the words he uses himself, as a yes/no question he answers "haan" to in his head. Not a clever paradox, not a number puzzle.
2. **Twist**: a short command that sounds wrong for his job ("बेचो मत"), which only the video can explain.
What the first picks got wrong: each had only one half. The pain-only lines ("अस्सी लाख का flat महंगा लगा, budget भी अस्सी लाख") made the viewer decode a puzzle; the twist-only line ("पहला flat बेचो मत") had no reason to care. Plain and relatable beats clever.
Timing for a two-part hook (measured on the user's line: 5.0 s, pain word at 1.3 s): pain word by 1.5 s, twist finished by 5.0 s, on-screen text shows the pain at frame 0 and the twist when it is spoken. The 3.5 s limit stays for one-part hooks.
Default from now on: the hook-designer must include two-part hooks, and at least 3 of the top picks must be in this shape.
