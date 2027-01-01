# Review form: brokeriq/sales-test/price-anchoring
Film: `projects/brokeriq/sales-test/price-anchoring/out/film.mp4`  ·  sha 87b61280032a  ·  2026-12-06
Automatic QA: PASS  ·  Independent review: PASS

## Watch it twice
1. Sound ON, phone in hand, once at normal speed. 2. Sound OFF, once.

## Judge (yes / no; one "no" is enough to send it back)
- [ ] First 3 seconds: would I stop scrolling? The hook: CHOSEN: #6 "जो flat दिलाना है, पहले मत दिखाओ. दूसरे number पर रखो." | on screen: जो दिलाना है: नंबर 2 पर | frame 0: a starred flat card in slot 1 of a site-visit route slides back to slot 2 while slot 1 pulses empty | (user, 2026-11-30)
- [ ] Voice: every word pronounced right, pauses where a person would pause
- [ ] Captions: spelling right, on time with the voice
- [ ] Looks like our brand in one second; nothing clipped, crowded or hard to read
- [ ] Every number and claim is right
- [ ] Not boring anywhere (note the second where it sags)
- [ ] I would send this to a colleague

## Reviewer's scores
| # | Criterion | Score | Evidence |
|---|---|---|---|
| 1 | Hook | 3 | 0.0 s: the headline "जो दिलाना है: नंबर 2 पर" is big and readable, and the starred ₹1.5 Cr card is in slot 1. It slides to slot 2 by 0.5 s, which matches the chosen frame-0 design. Against that: the spoken payoff "दूसरे number पर रखो" lands at 3.3 s, after a 0.9 s silence (2.4-3.3 s). From 0.6 s to 4.9 s the picture only blinks the slot-1 outline (4.3 s with no new event). The hook visual is two dark boxes, plain rather than arresting. |
| 2 | Clarity | 4 | One idea per beat, and each beat has a headline. With the sound off the story works: card in slot 1 → rejected; 2.2 Cr first → 1.5 Cr turns green and AFFORDABLE; ANCHOR/TARGET at 50 s. Weak spots: 4.9-7.7 s "Budget ₹1.2 Cr" sits over two empty slots, so the budget is never drawn. 30.5-33.8 s has no headline, so "उल्टे order" is carried only by the caption. At 22-28 s the premium card says "असली unit" with no price. |
| 3 | Pacing | 3 | Re-hook "पहले नंबर पर?" at 18.4 s (31%), with the answer at 21 s; the proof follows at 31-42 s. Dead stretches: 0.6-4.9 s (outline pulse only), 4.9-7.7 s (empty slots, only captions change), 46.0-48.9 s (the payoff headline over two empty slots; the cards arrive only at 49.0 s and 50.3 s). The same two-slot frame stays up from 0 to 56 s with no change of scale or scene. |
| 4 | Design | 3 | Better than v2: the 2.2 Cr card is visibly larger than the 1.5 Cr card (38 s), the target turns green, and ANCHOR/TARGET tags appear

## Open warnings and what was decided
- [VOICE] l3: 199 WPM (window 105-195): "Client हर price को पहले सुने price से नापता है."
- [SYNC] "नंबर" shown at 0.1s, said at about 19.0s
- [SYNC] "anchor" shown at 42.5s, said at about 49.1s
- [SYNC] "नहीं" shown at 42.5s, said at about 14.0s

Decisions (NOTES.md must hold `## QA decisions 87b61280032a` with one `- ` line per warning; approval is refused without it):
: kept. It is beat 7's headline from the script; the word is spoken in the next beat.
- SYNC "नहीं" shown at 42.5 s, said at 14 s: kept. Same headline; it belongs to beat 7's own text.

## What the first real run taught the process (fixed in the tools, not in the video)
- `vo.py ip` could not read the IP voice: it ran `brand.py` on the voice environment's Python 3.11, and `brand.py` needs 3.12+. Now calls the system Python.
- The brand's `hook_rate` was never applied: the hook was measured at +25 % but voiced at +10 % (4.9 s instead of 4.3 s). `vo.py` now voices line 1 at the hook rate.
- `captions.py` split phrases every 5 words, across sentence ends. It now breaks at sentence ends, then commas, then evenly.
- Writing a price without a space ("₹1.5Cr") makes the facts check see an unknown word ("5cr"): prices on screen are written as in the script.
- Space Grotesk has no Devanagari letters, so Hindi headlines and captions fall back to the system's Devanagari font. It reads well, but it is not the IP font: a Devanagari font for this look is a branding question for the user.
- For the user's ear: Whisper heard "पिंट हाउस" for "penthouse" in line 6 and "अंकर" for "anchor" in line 8.


## Caption text as it will be read
# VO for price-anchoring, generated from script.md by script.py (do not edit by hand)
जो flat दिलाना है, पहले मत दिखाओ. दूसरे number पर रखो.
सोचो, budget एक करोड़ बीस लाख. आप सीधे डेढ़ करोड़ का flat दिखाते हो. Client बोलता है, तीस लाख ज़्यादा है. नहीं होगा.
Client हर price को पहले सुने price से नापता है.
तो पहले नंबर पर कौन सा flat दिखाएँ?
एक असली premium unit. उसी area में, तीस से पचास percent महंगा. बोलो: just for reference. Push मत करो.
सोचो वही visit, उल्टे order में. पहले दो करोड़ बीस लाख का penthouse. फिर डेढ़ करोड़ वाला flat. अब वही flat affordable लगता है.
पर unit असली हो. नकली price बताओगे, तो भरोसा गया.
तो अगली site visit पर order बदलो. पहले anchor, फिर वो flat जो दिलाना है.
आप पहले कौन सा flat दिखाते हो? Comment में बताओ.


## Your answer (say it in chat; it is recorded with review.py)
APPROVE, or FIX with a list: `12s: what is wrong`
