# Review form: brokeriq/carpet-area
Film: `projects/brokeriq/carpet-area/out/film.mp4`  ·  sha 7333f31e53de  ·  2026-11-30
Automatic QA: NOT PASSED for this file  ·  Independent review: NOT PASSED for this file

**Not ready for the user yet: the first two layers have not passed for this exact file.**

## Watch it twice
1. Sound ON, phone in hand, once at normal speed. 2. Sound OFF, once.

## Judge (yes / no; one "no" is enough to send it back)
- [ ] First 3 seconds: would I stop scrolling? The hook: (no CHOSEN line)
- [ ] Voice: every word pronounced right, pauses where a person would pause
- [ ] Captions: spelling right, on time with the voice
- [ ] Looks like our brand in one second; nothing clipped, crowded or hard to read
- [ ] Every number and claim is right
- [ ] Not boring anywhere (note the second where it sags)
- [ ] I would send this to a colleague

## Reviewer's scores
(no review yet)

## Open warnings and what was decided
- [TECH] duration 62.4 s (target 12-60, hard limit 90)
- [BRAND] video is not inside an IP (legacy layout): no brand check possible
- [LAYOUT] text hard to read against what is behind it, 13-13s: "LIVING" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 13-13s: "BEDROOM" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 13-13s: "KITCHEN" (#roomT text) contrast 2.2:1, worst 2.2:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-47s: "LIVING" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-47s: "BEDROOM" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 47-49s: "KITCHEN" (#roomT text) contrast 1.9:1, worst 1.9:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 49-49s: "LIVING" (#roomT text) contrast 1.9:1, worst 1.3:1 (need 3:1 on average and no part below 1.5:1)
- [LAYOUT] text hard to read against what is behind it, 49-49s: "BEDROOM" (#roomT text) contrast 1.9:1, worst 1.3:1 (need 3:1 on average and no part below 1.5:1)
- [SCENE] 21 words on screen at 21-26s (keep to one idea: 16 words or fewer)
- [SCENE] 20 words on screen at 36-36s (keep to one idea: 16 words or fewer)
- [SCENE] 18 words on screen at 42-45s (keep to one idea: 16 words or fewer)
- [SCENE] 17 words on screen at 48-50s (keep to one idea: 16 words or fewer)
- [SCENE] 25 words on screen at 51-58s (keep to one idea: 16 words or fewer)
- [TIMING] captions are timed by text length, not by the spoken words: run tools/captions.py and pass CAPT to IP.captions
- [VOICE] l2: 205 WPM (window 105-195): "क्योंकि फ़्लैट के तीन size होते हैं."
- [SYNC] "rera" shown at 0.5s, said at about 46.5s
- [SYNC] "rera" shown at 48.0s, said at about 46.5s
- [FACTS] no source/facts.md: numbers checked against article.md only
- [FACTS] no script table in source/script.md: on-screen words not traced

Decisions written in NOTES.md:
es PNGs into the current folder; ran it from `out/stills/` with `HTML=../../film.html`.
- Template from motion-media still carries old client comments in `tik.js`/`tik.css` headers (harmless).

## Result (2026-11-29)
- `out/film.mp4`: 1080x1920, 30 fps, H.264 + AAC, 62.4 s, -14.0 LUFS integrated, LRA 2.8, peak -2.6 dBFS. Render + mix took ~13 min.
- Frame sheet `out/framesheet.png` (one frame every 3 s) checked: no clipped text, no empty frames, every number matches the script.
- Weak: ~2.5 s of a dim, empty plan at the start of beat 6 before the bars arrive; end card is plain; logo PNG is small.

## v2 (2026-11-29)
- Re-voiced: Madhur +20% with FX chain, offsets scaled to the new line lengths. `out/film.mp4` 57.4 s, -14.3 LUFS. Old film kept as `out/film_v1.mp4`.
- Later found: `--pitch` has no effect, and "plus" / "Built-up" were mispronounced (fixed in the lexicon since). Needs one more voice pass.

## Final for now (2026-11-29)
- User chose the v1 voice (Edge hi-IN-MadhurNeural +10%) for Hindi. `out/film.mp4` = v1 again; `vo/` = v1 lines; `film.html` = v1 source. Other attempts kept: `vo_v2/`, `vo_v3_chatterbox_partial/`, `source/film_v2.html`, `out/film_v2.mp4` (carpet only).


## Caption text as it will be read
# carpet-area VO v3 (vo.py hindi). One beat per line. " || " = pause before a figure.
बिल्डर बोलता है twelve hundred square feet. पर असली जगह? || सिर्फ़ seven eighty.
क्योंकि फ़्लैट के तीन size होते हैं.
Carpet area. दीवारों के अंदर का floor, जहाँ आप चलते हो.
Built-up. Carpet, plus दीवारों की मोटाई, plus balcony.
Super built-up. ऊपर से lobby, lift और सीढ़ियों का हिस्सा. सबसे बड़ा number, इसलिए builder का favourite.
मान लो एक three BHK flat. Super built-up twelve hundred, built-up लगभग nine sixty, carpet लगभग seven eighty. || यानी सिर्फ़ sixty five percent.
Rate five thousand per square foot, total sixty लाख. पर असली जगह पे rate पड़ता है || seven thousand six hundred ninety two.
Twenty sixteen के RERA के बाद, price carpet area पे बताना ज़रूरी है.
तो हर flat को carpet area के rate पे compare करो. Loading thirty five percent से ज़्यादा हो, तो builder से सवाल पूछो.


## Your answer (say it in chat; it is recorded with review.py)
APPROVE, or FIX with a list: `12s: what is wrong`
