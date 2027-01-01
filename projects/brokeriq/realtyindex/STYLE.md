# RealtyIndex style guide (BrokerIQ IP) — LOCKED

One location or micro-market per episode. Source look: KB `13-paper-collage-style.md`; first built in `brokeriq/agreement-vs-sale-deed`.
**The branding is fixed; the video is not.** Every episode tells its own story with its own scenes, inside these rules, so a viewer knows in one second it is BrokerIQ's RealtyIndex.

## Always the same (comes from the files, do not rebuild)
| What | Where it is set |
|---|---|
| Paper background, fibre, grain, 12 fps finish | `starter.html`, `ip.js` `IP.finish` |
| Colours: cream paper, card, ink, ONE red accent, yellow highlighter | `style.css` variables |
| Fonts: DM Serif Display (headlines, big numbers), Special Elite (labels, notes), Space Grotesk (captions, stamps) | `style.css` |
| Brand tag top-left "BROKERIQ · REALTYINDEX", headline position, caption style and position | `style.css`, `starter.html` |
| End card (tagline, logo, URL) | `starter.html`, `IP.endcard`; values from `../brand.json` |
| Voice | `../brand.json` (hi-IN-MadhurNeural +10%, hook line +25%); `ip.json` may override |
| Music | `ip.json` `music` (style B) |
| Moves: paper drops in, stamps slam, highlighter swipes, torn edges | `ip.js` |

## Free in every episode
Which cut-outs, maps, numbers and scenes; their layout and order; the hook; the story; the length (40-60 s).
Keep it un-repetitive: no two episodes open with the same picture; vary the hero object (map, route, rate card, skyline, signboard).

## Rules
- Colours only through `var(--...)`. No hex codes, no new fonts, no font links in `film.html` (the guard blocks them).
- One red element is the loudest thing on screen at a time. Never a full-screen flat colour.
- Headlines 2-4 words with one `.hl` highlighter word. Big numbers use `.big`.
- Images: our own SVG/CSS drawings, or free-licence photos noted in the episode's NOTES.md, given the halftone + cream keyline look. No stock clip-art, no emoji.
- A reusable new piece goes into `scenes/`.
- Changing anything in this IP's locked files needs the user's explicit OK (set `"locked": false` in `ip.json` first).
