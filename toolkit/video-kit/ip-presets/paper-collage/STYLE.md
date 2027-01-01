# {{IP_NAME}} style guide ({{BRAND}} IP) — preset: paper-collage

{{ABOUT}}
**The branding is fixed; the video is not.** Every episode tells its own story with its own scenes, inside these rules, so a viewer knows in one second it is {{BRAND}}'s {{IP_NAME}}.

## Always the same (comes from the files, do not rebuild)
| What | Where it is set |
|---|---|
| Paper background, fibre, grain, 12 fps finish | `starter.html`, `ip.js` `IP.finish` |
| Colours: paper, card, ink, ONE accent (`--red`), highlighter | `style.css` variables |
| Fonts: DM Serif Display (headlines, big numbers), Special Elite (labels, notes), Space Grotesk (captions, stamps) | `style.css` |
| Brand tag top-left "{{TAG}}", headline position, caption style and position | `style.css`, `starter.html` |
| End card (tagline, logo, URL) | `starter.html`, `IP.endcard`; values from `../brand.json` |
| Voice | `../brand.json`; `ip.json` `voice` may override |
| Music | `ip.json` `music` |
| Moves: paper drops in, stamps slam, highlighter swipes, torn edges | `ip.js` |

## Free in every episode
Which cut-outs, maps, numbers and scenes; their layout and order; the hook; the story; the length (40-60 s).
Keep it un-repetitive: no two episodes open with the same picture; vary the hero object.

## Rules
- Colours only through `var(--...)`. No hex codes, no new fonts, no font links in `film.html` (the guard blocks them).
- One accent element is the loudest thing on screen at a time. Never a full-screen flat colour.
- Headlines 2-4 words with one `.hl` highlighter word. Big numbers use `.big`.
- Images: our own SVG/CSS drawings, or free-licence photos noted in the episode's NOTES.md, with the halftone + keyline look. No clip-art, no emoji.
- A reusable new piece goes into `scenes/`.
- Changing a locked file needs the user's explicit OK (`brand.py unlock`, change, proof, `brand.py lock`). Log changes below.

## Change log
- {{DATE}}: created from preset paper-collage.
