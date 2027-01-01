# 04 Asset catalog

A reel needs more than footage. This list comes from the captions of ~70 asset-giveaway reels by one creator [ig, 2024]. The packs themselves are NOT available to us (they are sent by DM). Column 3 is how WE can produce each type with our own tools.

| Asset type | Seen as | How we make it [ours] |
|---|---|---|
| Transitions | film burn, light leak, paper torn, liquid, shape, glitch, "viral" | GSAP/CSS: clip-path wipes, whip (`tik.js`), generated flash/leak overlays; real film-burn needs licensed footage, UNVERIFIED sources |
| Sound effects | whoosh, camera shutter, pop, "viral SFX" | `mix.mjs` already synthesises: click, flap, tick, print, pop, ding, notif, thud, whoosh, boom, shimmer, ping, riser, type, engine, rewind |
| Animated backgrounds | particles, textures, paper, gradients | CSS/canvas layers (`rainLayer`, `bokehLayer` in tik.js) |
| Fonts | minimal fonts, title fonts | Google Fonts (check each licence) |
| Doodles, arrows, cursor animations | dotted arrows, animated arrows, cursor clicks | inline SVG + GSAP |
| 3D/animated emoji, subscribe button | 3D emojis, 3D subscribe | emoji sets with open licence, UNVERIFIED; or simple SVG |
| Outros / intros | YouTube outros, brand intro | built per brand in HTML |
| Stock footage | "like Iman Gadzhi style" stock | free stock sites, check licence per clip |

## Verification note
Caption reading suggested most of the 98 reels are asset giveaways. We tested this on 12 reels by transcribing their audio: 8 are pure giveaways (7 to 40 spoken words: "comment X to get these for free"), 3 have motivational voice-over under an edit showcase (`C0_m3QYLlHu`, `C2CrIxSLIiD`, `C3pyCMaBfiE`), 1 has no audio. So the giveaway guess is mostly right but NOT verified for the other ~58 of that group; the catalog above is built from captions plus these 12.
