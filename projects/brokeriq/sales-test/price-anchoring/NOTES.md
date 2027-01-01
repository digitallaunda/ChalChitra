# Notes: price-anchoring (Sales Tactics test IP), first video through the whole process

## What it is
Hook (picked by the user, 2026-11-30): "जो flat दिलाना है, पहले मत दिखाओ. दूसरे number पर रखो." Script approved by the user on 2026-12-06 (9 beats, about 54 s). Voice: the IP's Hindi voice, hook line at the faster hook rate. One picture throughout: a site-visit route with two slots; flat cards move in and out of them.
The rupee scenes (1.2 / 1.5 / 2.2 Cr) are the article's examples, said as "सोचो" scenes, never as results. No unsourced figures ("3x", "10x", "20-30%").

## Builds
- v1 (`out/versions/film_v1.mp4`): AUTO FAIL, one blocker: prices written "₹1.5Cr" where the approved script says "₹1.5 Cr". Also seen in the frames: the slot-1 glow grew too large, six tape ticks inside one second.
- v2 (`out/film.mp4`, sha 21c15bf76d3c): those three fixed. AUTO PASS, 5 warnings.

## QA decisions 21c15bf76d3c
- VOICE l3 199 WPM: kept. It is one short sentence (9 words in 3.0 s), 4 WPM over the window, and Whisper heard every word of it correctly.
- SYNC "नंबर" shown at 0.1 s, said at 19 s: kept. The word is in the hook headline ("नंबर 2 पर"), which is the script's on-screen text for beat 1; the voice says "number" in English there. The check only matched the Devanagari spelling used in beat 4.
- SYNC "anchor" shown at 42.5 s, said at 49 s: kept. It is the headline of beat 7 ("नकली anchor नहीं"), the script's on-screen text for that beat; the word is spoken in the next beat.
- SYNC "नहीं" shown at 42.5 s, said at 14 s: kept. Same headline; "नहीं" there belongs to beat 7's own on-screen text, not to "नहीं होगा" in beat 2.
- RIGHTS no NOTES.md: fixed by this file.

## Review of v2 and the redesign (v3)
The independent reviewer failed v2 (sha 21c15bf76d3c): Design 2 of 5 (every beat the same two equal boxes, the lower third empty, the 2.2 Cr and 1.5 Cr cards the same size so the anchoring contrast was never shown), average 3.33. Truth 5, Brand 4.
v3 (`out/film.mp4`, sha 87b61280032a) changes, in the reviewer's order: a bigger route; the penthouse card is bigger and the same 1.5 Cr flat lands smaller beside it and turns green; the hook's star stays on the 1.5 Cr flat in every beat; slot 2 holds only the target flat (the client's line and the stamp sit inside the card); the beat-6 headline no longer gives the answer away (the card steps down first); the payoff uses the real cards with ANCHOR / TARGET tags and a tick; the dead stretches got a picture each ("Push" struck out, the route redrawn, the two stops in the CTA); push-ins on the hook, on "affordable" and on the payoff.
Not changed, because they need the user: the 0.9 s gap inside the hook line (a pause mark in the script means approving the script again), and three IP-level points (a Devanagari font for this look, caption size, the gold logo next to the green accent).

## QA decisions 87b61280032a
- VOICE l3 199 WPM: kept. One short sentence, 4 WPM over the window; Whisper heard every word.
- SYNC "नंबर" shown at 0.1 s, said at 19 s: kept. It is the hook headline, the script's on-screen text for beat 1; the voice says "number" there.
- SYNC "anchor" shown at 42.5 s, said at 49 s: kept. It is beat 7's headline from the script; the word is spoken in the next beat.
- SYNC "नहीं" shown at 42.5 s, said at 14 s: kept. Same headline; it belongs to beat 7's own text.

## What the first real run taught the process (fixed in the tools, not in the video)
- `vo.py ip` could not read the IP voice: it ran `brand.py` on the voice environment's Python 3.11, and `brand.py` needs 3.12+. Now calls the system Python.
- The brand's `hook_rate` was never applied: the hook was measured at +25 % but voiced at +10 % (4.9 s instead of 4.3 s). `vo.py` now voices line 1 at the hook rate.
- `captions.py` split phrases every 5 words, across sentence ends. It now breaks at sentence ends, then commas, then evenly.
- Writing a price without a space ("₹1.5Cr") makes the facts check see an unknown word ("5cr"): prices on screen are written as in the script.
- Space Grotesk has no Devanagari letters, so Hindi headlines and captions fall back to the system's Devanagari font. It reads well, but it is not the IP font: a Devanagari font for this look is a branding question for the user.
- For the user's ear: Whisper heard "पिंट हाउस" for "penthouse" in line 6 and "अंकर" for "anchor" in line 8.
