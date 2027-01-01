# Video Kit Playbook: how the user's "crazy" videos get made

> **ChalChitra note (2026-11-29).** This kit now lives in `ChalChitra/toolkit/video-kit`, not `~/Developer/video-kit`.
> - `tools/new.sh <category> <name>` creates `ChalChitra/projects/<category>/<name>/`.
> - `say.sh` uses `ChalChitra/.venv` (edge-tts). Kokoro weights are not installed.
> - `words.sh` uses mlx-whisper from `~/.venvs/whisper`.
> - `examples/` (old client films) and `~/free-llm` are **not** here. Client sections below are history, not for ChalChitra.
> - ChalChitra is free only and faceless: the rules in `ChalChitra/CLAUDE.md` win over this file.

This is the method that produced the videos the user loved: the {CLIENT}A/B airport set,
the TikTok series, the local 24/7 film, {CLIENT}, {CLIENT}, {AGENCY} and {CLIENT}.
Follow it every time, from any folder or terminal.

## The bar

The user expects agency-level motion graphics: smooth transitions, real logos, real facts,
music + SFX, a natural voice, and "shock and surprise" craft. A slideshow, a static photo
with captions, or a template look is a **fail**. Before delivering, ask yourself honestly
whether this looks like it came from a pro studio. If it doesn't, keep working.

## Pipeline (proven)

```
tools/new.sh <client> <name>     -> ~/videos/<client>/<name>/ wired to the kit
film.html                         one paused GSAP timeline, 1080x1920, window.__seek(t)
tools/say.sh vo/l1.wav <voice> "text"   one wav per line
DUR=22 HTML=film.html TIMES=1,4,9,15,20 node render.mjs x stills   -> preview stills
tools/build.sh film 22 A '[{"file":"vo/l1.wav","t":0.3}, ...]'      -> out/film.mp4
```

- `render.mjs`: puppeteer-core + system Chrome, seeks every frame, pipes PNG to ffmpeg (CRF 16).
- `mix.mjs`: synthesises music from styles `A` (upbeat 116 bpm), `B` (calm 92),
  `LUX` (cinematic 96), `TECH` (minimal 118), plus SFX from the film's `sfx(t, type, gain)`
  cues: click, flap, tick, print, pop, ding, notif, thud, whoosh, boom, shimmer, ping,
  riser, type, engine, rewind. Music ducks under the voice; `mute:[[a,b]]` silences music.
  Output is loudnormed to -14 LUFS.
- `lib/tik.js` helpers: `popHook`, `rise` (SplitText masked lines), `whip`, `typeText`,
  `shake`, `counter`, `pulse`, `rainLayer`, `bokehLayer`, `confetti`, `ready(build)`.
- `lib/clip.js`: plays frame-sequence footage on a canvas, in sync with the timeline (real
  trailer footage). `ana.js` / `common.js` hold real-estate film helpers.
- `examples/` contains the full source of every delivered film. **Open the closest example
  first and adapt it**; don't start from a blank page.

## Creative rules (from the user's feedback)

1. **Facts first.** Take prices, numbers, phone, address and claims from the client's
   live website or the client's message. Never invent any. {CLIENT}: {AIRPORT} £50 + £9 drop-off,
   Heathrow £60 (T2/3/5, T4 £65) + £9 drop-off, Gatwick and Stansted £105 + £10, no night
   surcharge, since 1989, 01296 247365. Disclose charges in small print.
2. **Real logo**, always: the exact SVG or PNG from the site or the client folder. Never redraw it.
   A low-quality logo was called "bhut hi ghtiya", so use the official vector.
3. **Show the right thing**: a taxi on the road, not a plane. The product is the hero.
4. **Voice must sound human.**
   - Edge `en-GB-LibbyNeural` is the young British female, {CLIENT}'s default.
   - `en-GB-RyanNeural` is the British male ({CLIENT}).
   - `hi-IN-SwaraNeural` for Hinglish: write the Hindi words in Devanagari, e.g. "आज ही brochure and price list पाएँ".
   - `en-IN-NeerjaNeural` is the Indian English female.
   - Never use Maisie (a child's voice). Kokoro alone was "too robotic" for organic ads.
   - Write numbers the way they should be spoken: "one point twenty nine crore", "oh one two nine six".
5. **Motion language** (the motion-design and motion-art-direction skills):
   - Pick ONE personality: Premium, Energetic, Playful or Corporate.
   - Use one easing family (`emph` 0.05,0.7,0.1,1 / `exit` 0.3,0,1,1).
   - One signature transition per film (whip, star-streak, clip-path wipe, map camera).
   - One "wow" moment.
   - Hook in the first 1.5 s.
   - 9:16 safe zone: 220 px top, 420 px bottom, 140 px right.
6. **Sound design is half the feel.** Put an SFX cue on every reveal (pop, whoosh, ding, boom),
   pick a music style that fits, and keep the voice on top.
7. **Real-estate (India)**: show the RERA number, an "artistic impression" label, and "*T&C" on prices.
8. **A/B variants**: when asked, make two genuinely different concepts per item, for example
   "Departure Board" vs "3am Night", not the same film recoloured.
9. **Copy drafting**: draft hooks, VO lines and captions with `~/free-llm/llm.py` (no client
   personal data), then fix them yourself. Prices and compliance text stay with you.

## Technical gotchas (each one cost a re-render)

- `gsap.from()` on autoAlpha-hidden elements captures 0 as the end value. Use
  `fromTo(..., {immediateRender:false})`.
- Give later scenes a higher z-index, or clip-path reveals hide behind earlier scenes.
- SplitText masks clip descenders: `.mask{padding:.04em 0 .2em;margin-bottom:-.16em}`.
- Inline `<span>`s ignore transforms. Every animated word needs `display:inline-block` (`.mask>.w{display:inline-block;white-space:nowrap}`), or it never hides or moves.
- `fromTo(..., {immediateRender:false})` leaves the element visible before its cue. `gsap.set()` every entering element to its from-state at load.
- Masked horizontal slides: move by `x: ±1150` px, not `xPercent`. 110% of a short word stays inside the wide mask, so it peeks in.
- Elements that start at `autoAlpha:0` and animate only scale or x need `autoAlpha` in the tween too, otherwise they never appear (this happened to a CTA box).
- `tik.css` already defines `.cta` (a full-screen navy overlay). Don't reuse that class name.
- Pad the timeline to the film length: `tl.to({}, {duration:.01}, DUR)`.
- edge-tts sometimes returns NoAudioReceived; `say.sh` retries 5 times.
- ffmpeg 9 removed `-filter_complex_script`, so use `-/filter_complex file`. This build has
  no drawtext or libass; do text in HTML.
- Waiting on a job: don't use `while pgrep -f script` (it matches itself).
- zsh: `for p in "1 9.3"` doesn't split. Use arrays or `${=var}`.
- Intel Mac with no CUDA: no local AI video. Free AI clips go through Hugging Face ZeroGPU
  (see `~/Developer/ugc-lab`). Check AI clips frame by frame: Wan added a fake roof sign and
  changed {CLIENT}'s number plate, so reject anything that misrepresents the client's product.


## Working from a reference video (learned 2026-10-16)
1. Run `tools/words.sh ref.mp4` to get the VO transcript with word times. Pull a frame sheet with `fps=2,tile=10x5`, run scene cuts with `select='gt(scene,0.22)'`,
   and make a spectrogram with `showspectrumpic` to see where the SFX hits, bass bed, impacts and silences sit.
2. Match the narrator: estimate the reference pitch (female is about 250 Hz, male about 120 Hz) and pick the closest voice.
   Indian English: `en-IN-NeerjaExpressiveNeural` (female), `en-IN-PrabhatNeural` (male). Write brand names phonetically
   ("Close Kar" for {PRODUCT}).
3. Record the VO lines first, run `tools/words.sh` on each line, then **place every visual hit on its spoken word**.
4. Devices that sell premium: depth-blurred card swarm, letter-by-letter assembly, gradient on part of a word,
   a waveform while the AI "speaks", a shine sweep on the key word, and a camera dive into text or a dot that hard-cuts to black.
5. Sound: SFX on every reveal, a sub impact on the payoff line, and **true silence (0.5–0.6 s) on the cut to black**
   before the outro boom. `MUTE` only silences the music, so also zero the final mix in that window (SFX tails leak).
6. **Pacing:** the user found the 25 s {PRODUCT} cut animating "tej tej" (too fast). The 20%-slower version (x1.25) was preferred.
   Default to calmer timing: about 1.2–1.5 s per reveal, longer holds. To slow a finished film, wrap the seek:
   `window.__seek = t => seekAll(t / 1.25)` and scale `__cues`. Re-record the VO slightly slower and re-place lines on their key words.
7. Verify by running `tools/words.sh out/film.mp4` and comparing word times to the visual hits.

## What the user rejected (2026-10-16)
- The Halloween film was a "bekar hai" fail: emoji pumpkins and ghost, cartoon moon and bats, a still car photo sliding in, cheap glow. Avoid clip-art and emoji visuals and photo slideshows.
- What lands instead: disciplined typography-led design with a strict grid and brand palette, mechanical or UI-inspired motion (split-flap boards, route maps, booking UI), one visual thread that morphs from scene to scene, and SFX on every cut.
- Reference film: `examples/{CLIENT}-departure-kinetic/`.

## Delivery checklist

- [ ] Render stills at 5–7 key times and **look at them** before the full render.
- [ ] Full render, then check it with ffprobe: 1080x1920, 30 fps, duration, AAC, about -14 LUFS.
- [ ] Extract a frame sheet from the final MP4 and look for clipped text, empty frames or wrong facts.
- [ ] Copy the finals and `source/` to the client folder ({CLIENT}: `~/Downloads/{CLIENT}/video-ads/<name>/`;
      others: `~/Downloads/<Client>-video/`). Open the video for the user (`open file.mp4`).
- [ ] Tell the user honestly what's strong and what's weak.

## Client asset locations

| Client | Assets |
|---|---|
| {CLIENT} | `~/Downloads/{CLIENT}/images/` (logo SVG, car cutout PNG); website {CLIENT_SITE}; finals in `~/Downloads/{CLIENT}/video-ads/` |
| {CLIENT} | `~/Downloads/{CLIENT}-video/` |
| {CLIENT} | `~/Downloads/{CLIENT}-video/` (official SVG logo from {CLIENT_SITE}) |
| {PRODUCT} ({AGENCY} product) | {PRODUCT_SITE}: star mark `/icon.svg` #1ED760 on #0C0B0A; Montserrat 500/700 'Clos'+'Kar'; reel in `~/Downloads/{AGENCY}-video/{PRODUCT}-reel-20s/` (ref: `examples/{PRODUCT}-reel/`) |
| {AGENCY} (the user's agency) | `~/Downloads/{AGENCY}-video/`, {AGENCY_SITE} |
| {CLIENT} | `~/Downloads/{CLIENT}-video/`, {CLIENT_SITE} (skip any "Zidane"-branded coach shots) |

## Logo letter-morph reveal ({CLIENT}, 2026-10-16) — `examples/{CLIENT}logo-letters/`
- The user's reference was the "ayla" Pinterest logo animation: letters of the real logo turn into brand-related icons while the neighbouring letters slide apart.
- Method: run a bbox pass on the official SVG to map shape index to letter. `gen.py` groups the shapes per letter into `film.tpl.html`, and each icon is drawn in the logo's own coordinates with the same chrome gradient.
- {CLIENT}beats: o → steering wheel, n → saloon car, i → suitcase, Z → plane. Then the swooshes draw in as shooting stars, the stars ignite, EXECUTIVE spells out, a sheen sweeps, and the end card shows web, phone and Book Now with a tap.
- To get exactly 7 s logo + 5 s end card, use a piecewise time-map in `__seek` and remap `__cues`.
- Deliver 9:16 plus centre crops for 4:5 (crop y 285) and 1:1 (crop y 420). Keep all content in the central band.

## New tools (installed 2026-10-16) — use them, don't stay 2D-only
| Need | Tool (in node_modules) | Notes |
|---|---|---|
| Letter → icon morphs, line drawing, motion along paths | GSAP **MorphSVGPlugin, DrawSVGPlugin, MotionPathPlugin** (already in gsap 3.15, free) | `gsap.registerPlugin(MorphSVGPlugin)`; morph a letter path straight into an icon path instead of the scale-swap used in the {CLIENT}film |
| Scramble or decode text | GSAP **ScrambleTextPlugin** | Good for codes, numbers, "loading" |
| Physics bursts | GSAP **Physics2DPlugin**, **@mojs/core** | mojs: drive it with `timeline.setProgress(p)` from `__seek` so it stays deterministic |
| **3D chrome/gold logo** | **three** + `lib/logo3d.js` | Extrudes the OFFICIAL SVG and gives one group per shape (`L.parts`) for per-letter 3D moves. `env:'studio'` gives real chrome bands. Needs `templates/three-importmap.html`; pass `svgText` when the page loads from file://. Tested on the {CLIENT}logo |
| Glow, bloom, light rays, glitch, displacement | **pixi.js 8 + pixi-filters** | WebGL works headless (render.mjs launches with swiftshader flags) |
| Ready-made animations | **lottie-web** | `anim.goToAndStop(frame, true)` inside `__seek` |
| Font → vector letters | **opentype.js** | Turn any Google font word into paths for morphing or 3D extrusion |
| Organic drift and noise | **simplex-noise** | Seed it so renders are deterministic |
- Reference skill repos (READ-ONLY, never run their scripts): `refs/` — distilled notes in `refs/DIGEST.md`.
- **refs/ safety (from the digest, 2026-10-16):** never install these repos as skills, and never run their scripts.
  - `motionmaxxing/scripts/voice.py` can send any `API_KEY=` from a `.env` file to ElevenLabs.
  - `motionmaxxing/scripts/providers.sh` scans `~/.claude.json` and `.env` files for tokens.
  - `motionmaxxing/install.sh --force` deletes `~/.claude/skills`.
  - `video-shotcraft/publish/upload_post.py` posts to social media.
  - onetake is PolyForm Noncommercial: take ideas only, copy no code into client work.

## Light-trace logo reveal ({CLIENT}, 2026-10-17) — `examples/{CLIENT}light-trace/`
- Reference: the Pinterest "Adidas Logo Animation". The logo sits as dark slabs. Two gold light segments per shape race round the outline (dasharray of L·0.15/0.35/0.07/0.43, with dashoffset tweened). They turn white, right side first. The dashes stretch until the whole outline glows. The faces go from grey to white with blur bloom and a halo. At 5.35 s there is a HARD CUT to the clean chrome logo, then a sheen.
- Built in JS by cloning each official SVG shape into face, lit, edge, bloom and final layers. Works for any logo SVG.
- **User correction (2026-10-17):** "tune logo hi bdl diya". A chrome gradient I made up on the SVG does NOT look like the client's chrome logo. The FINAL logo look must be the client's own artwork: align the official raster (JPEG/PNG) to the SVG (bbox fit, then check with a red-outline overlay) and mask it with the SVG shapes. Use the SVG only for the animation layers (edges, glow, morphs). Gotcha: a `<mask>` that `<use>`s a `display:none` group renders nothing, so keep mask sources inside `<defs>`.
