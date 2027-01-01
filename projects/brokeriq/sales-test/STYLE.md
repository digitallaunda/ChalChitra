# Sales Tactics (test) style guide (BrokerIQ IP) — preset: dark-data

TEST IP for the first end-to-end SOP run. One sales tactic per episode for brokers. Name and look to be decided by the user.
**The branding is fixed; the video is not.** Every episode tells its own story with its own scenes, inside these rules, so a viewer knows in one second it is BrokerIQ's Sales Tactics (test).

## Always the same (comes from the files, do not rebuild)
| What | Where it is set |
|---|---|
| Dark canvas, drifting grid, vignette | `starter.html`, `ip.js` `IP.finish` |
| Colours: canvas, ink, accent (`--accent`), alert (`--alert`), panels | `style.css` variables |
| Fonts: Space Grotesk (headlines, numbers, captions), JetBrains Mono (labels, data) | `style.css` |
| Brand tag top-left "BROKERIQ · SALES", headline position, caption style and position | `style.css`, `starter.html` |
| End card (tagline, logo, URL) | `starter.html`, `IP.endcard`; values from `../brand.json` |
| Voice | `../brand.json`; `ip.json` `voice` may override |
| Music | `ip.json` `music` |
| Moves: head rise, pop, slide-in, slam, counters | `ip.js` |

## Free in every episode
Which diagrams, cards, counters and scenes; their layout and order; the hook; the story; the length (40-60 s).
Keep it un-repetitive: no two episodes open with the same picture; vary the hero object.

## Rules
- Colours only through `var(--...)`. No hex codes, no new fonts, no font links in `film.html` (the guard blocks them).
- One accent element is the loudest thing on screen at a time. Never a full-screen flat colour.
- Headlines 2-4 words with one `<em>` accent word. Big numbers use `.big` / `.num`.
- Images: our own SVG/CSS drawings, or free-licence photos noted in the episode's NOTES.md, No clip-art, no emoji, no photo slideshows.
- A reusable new piece goes into `scenes/`.
- Changing a locked file needs the user's explicit OK (`brand.py unlock`, change, proof, `brand.py lock`). Log changes below.

## Change log
- 2026-11-29: created from preset dark-data.
