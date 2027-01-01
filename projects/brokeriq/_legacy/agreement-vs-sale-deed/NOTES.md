# agreement-vs-sale-deed: notes (prototype video 3 of 3)

Source: https://mzzi.in/brokeriq/agreement-to-sell-vs-sale-deed/ (`source/article.md`). Script `source/script.md`, approved 2026-11-29.

## Decisions
- VO: `hi-IN-MadhurNeural` +10%. 8 lines, 49 s speech; film 54.4 s.
- Look: paper collage from KB `13-paper-collage-style.md`, built with **no outside images**: paper fibre and grain from SVG `feTurbulence`, torn edges from a seeded jagged `clip-path`, tape strips, halftone people from an SVG dot pattern, rubber stamps in CSS. The `vox-collage-kit` PNGs were not used (origin and licence unknown).
- KB "finish layer" tested: the whole timeline is stepped to 12 fps (`__seek` floors t to 1/12 s) and the grain is re-seeded on every step. Audio cues stay exact.
- Fonts: DM Serif Display, Special Elite, Space Grotesk (Google Fonts).
- Music style `B` (calm) instead of `TECH`, to compare.
- On-screen disclaimer at the end, as the article itself says "educational, lawyer consult karo".

## Issues found in stills (fixed before the build)
- "REGISTER KARWAO" stamp overlapped the buyer labels; moved the buyers up.

## Render crash (fixed)
- First render died at 17.4 s: "Attempted to use detached Frame" (the Chrome page crashed). Cause (likely): a full-screen SVG `feTurbulence` grain re-seeded every frame, while a second render ran in parallel. The partial file was 104 MB for 17 s because the grain changed every frame.
- Fix: the grain is now static, and only its position shifts on each 1/12 s step; opacity lowered to .13. Re-rendered alone.

## Result (2026-11-29)
- `out/film.mp4`: 1080x1920, 30 fps, H.264 + AAC, 54.4 s, -14.2 LUFS, LRA 5.9, peak -2.7 dBFS. Music style B.
- Frame sheet checked: torn paper, tape, stamps, signatures and captions all render; no clipped text.
- Weak: file is 104 MB (about 15 Mbit/s) because the moving grain is hard to compress; for upload, re-encode at a higher CRF or make the grain lighter. End card plain.

## v2 render (re-voice) failed, 2026-11-29
- Chrome died mid-render (`Target closed` / `Page.captureScreenshot timed out`) while Whisper and voice tests ran on the same Mac. Not re-run: the voice is being redone (KB 14 section 2c). `out/film_v1.mp4` is still the last good film.
- Kit fix to consider: make `render.mjs` resume from the last frame or retry on a dead page.

## Final for now (2026-11-29)
- User chose the v1 voice (Edge hi-IN-MadhurNeural +10%) for Hindi. `out/film.mp4` = v1 again; `vo/` = v1 lines; `film.html` = v1 source. Other attempts kept: `vo_v2/`, `vo_v3_chatterbox_partial/`, `source/film_v2.html`, `out/film_v2.mp4` (carpet only).
