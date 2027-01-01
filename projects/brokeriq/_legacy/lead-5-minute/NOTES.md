# lead-5-minute: notes (prototype video 2 of 3)

Source: https://mzzi.in/brokeriq/lead-response-5-minute-power-move/ (`source/article.md`). Script `source/script.md`, approved 2026-11-29.

## Decisions
- VO: `hi-IN-MadhurNeural` +10%, same voice as video 1 so the series sounds the same. 8 lines, 58.3 s speech; film 63.6 s (a bit over the 60 s target).
- Look: kinetic type + data on the brand palette, same header/tag/caption system as `carpet-area`.
- The 5:00 timer is keyed to the spoken words: 0:30, 2:00, 3:30 land when the VO says them, 5:00 lands on "site visit".
- "MIT study" and "78%" kept as the article states them; on screen the sub-line says "MIT study, as quoted in the article". The article gives no link.
- Portals shown as plain text cards (no third-party logos).
- Music `TECH`.

## Issues found in stills (fixed before the build)
- Strike-through on "Baad mein call karunga" showed from the start: CSS colour wins until the tween runs. Fix: `gsap.set` the from-state at load (PLAYBOOK gotcha, again).
- The 100-dot grid overlapped the "78% COLD" text; made the grid smaller.

## Result (2026-11-29)
- `out/film.mp4`: 1080x1920, 30 fps, H.264 + AAC, 63.6 s, -14.4 LUFS, LRA 2.9, peak -2.7 dBFS.
- Frame sheet checked: timer, counters and captions in sync; no clipped text.
- Weak: 63.6 s is over the 60 s target; the Gurgaon beat starts with ~2 s of only the heading; the end card is the same plain card as video 1.

## v2 render (re-voice) failed, 2026-11-29
- Chrome died mid-render (`Target closed` / `Page.captureScreenshot timed out`) while Whisper and voice tests ran on the same Mac. Not re-run: the voice is being redone (KB 14 section 2c). `out/film_v1.mp4` is still the last good film.
- Kit fix to consider: make `render.mjs` resume from the last frame or retry on a dead page.

## Final for now (2026-11-29)
- User chose the v1 voice (Edge hi-IN-MadhurNeural +10%) for Hindi. `out/film.mp4` = v1 again; `vo/` = v1 lines; `film.html` = v1 source. Other attempts kept: `vo_v2/`, `vo_v3_chatterbox_partial/`, `source/film_v2.html`, `out/film_v2.mp4` (carpet only).
