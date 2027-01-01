# carpet-area: notes (prototype video 1 of 3)

Source: https://mzzi.in/brokeriq/carpet-area-built-up-super-built-up/ (saved in `source/article.md`). Script: `source/script.md`, approved by the user 2026-11-29.

## Decisions
- VO: Hinglish, `hi-IN-MadhurNeural`, rate +10%, Hindi words in Devanagari, numbers in English words ("twelve hundred"). 9 lines, 56.3 s of speech, 0.25 s gaps; film 62.4 s.
- Look: blueprint on the brand's colours from mzzi.in CSS (`#0a0a0a`, green `#1ed760`, red `#ff6b6b`, `#f7f6f3`). Fonts Space Grotesk + JetBrains Mono (Google Fonts, free).
- The three outlines are drawn to true scale: rectangle areas are in the ratio 1200 : 960 : 780.
- Logo: official `mzzi.in/images/mzzi-logo.png` (300x71, black, inverted in CSS). Small; a vector logo would be sharper.
- Music `TECH` (synthesised by mix.mjs), SFX per reveal.

## What did not work / to fix in the kit
- Hook VO is 6.3 s. The first visual hit lands at 0.4 s, but the spoken payoff ("seven eighty") only at 5.7 s. A shorter hook line would be better.
- `words.sh` in English mode translates Hindi words ("The biggest number is the year for the Builder"). Number timings are still usable. Added `WLANG=hi` to the script; untested.
- Captions are line-level phrase chunks timed by text length, not by the real word times. Good enough for a test; word-timed captions need a Hinglish-capable aligner.
- `render.mjs` stills mode writes PNGs into the current folder; ran it from `out/stills/` with `HTML=../../film.html`.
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
