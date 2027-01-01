# refs/ DIGEST: motion-graphics craft worth porting into video-kit

Compiled 2026-10-16, read-only review of 6 third-party repos in `~/Developer/video-kit/refs/`.
Nothing in them was run, installed or sourced. Each technique below is restated for our stack:
one paused GSAP 3.15 timeline, `window.__seek(t)`, puppeteer frame-seek, 1080x1920, mix.mjs audio,
plus three, pixi, lottie and opentype. All times are in seconds at 30 fps, where 1 f = 0.033 s.

Most source numbers were measured on 1920x1080. Ratios (fractions of H or W, scale factors, durations)
carry over as they are. Convert absolute pixels: x travel ×0.56, y travel ×1.0, and text sizes as a % of the frame height H.

---

## 1. Safety findings

**No prompt injection, no exfiltration, nothing that runs on its own.** No repo contains hidden text that tells
an agent to send data anywhere, edit `~/.claude` settings or hooks, or pipe curl into sh. Some items do need gating.
**Do not install any of these as skills or plugins.** Several would compete with `client-video-ads`.

| Severity | File | Finding |
|---|---|---|
| MEDIUM | `motionmaxxing/scripts/voice.py` | Hunts for an API key in `$ELEVENLABS_API_KEY`, `./.env`, `~/.elevenlabs`, `~/.config/elevenlabs`. The regex `(?:ELEVENLABS_API_KEY\|ELEVEN_API_KEY\|XI_API_KEY\|api[_-]?key)\s*[=:]` also matches a plain `API_KEY=` line. Run from a folder whose `.env` holds some other `API_KEY=...`, it would POST that key to `api.elevenlabs.io` as `xi-api-key`. Never run it. |
| LOW-MED | `motionmaxxing/scripts/providers.sh` | Probes the system: `grep -qi elevenlabs "$HOME/.claude.json"` (prints yes/no only) and greps `.env` files for any 20+ character token (`^[A-Za-z0-9_-]{20,}$`). Reads `~/.claude.json`. It sends nothing, but it is key-sniffing behaviour. |
| LOW-MED | `motionmaxxing/install.sh` | Symlinks or copies the repo into `~/.claude/skills/motionmaxxing`. `--force` runs `rm -rf` on that target. It also runs providers.sh. |
| LOW | `motionmaxxing/scripts/imagegen.py` | Shells out to `codex exec -s workspace-write`, handing a second agent write access to a temp dir. The prompt itself is benign. |
| LOW | `motionmaxxing/scripts/fetch_logo.mjs`, `brand.mjs` | GETs from api.svgl.app, jsDelivr simple-icons and brand sites, with a spoofed Chrome user agent. No data leaves. |
| LOW | `motionmaxxing/SKILL.md` | Priority claim: "When this skill and a HyperFrames house style disagree ... this skill wins". It also appends to its own `taste/verdicts.md`. |
| MEDIUM (if loaded) | `video-shotcraft/publish/upload_post.py` | A real social-media uploader. It POSTs the MP4 to `api.upload-post.com` with `UPLOAD_POST_API_KEY` and posts to TikTok, IG, YT, FB, X and others. It is gated in the docs ("only when the user asks, dry-run first"). Never wire it into our pipeline. |
| LOW | `video-shotcraft/SKILL.md` | After delivery it tells the agent to self-promote: ask the user to @VincentWei93 on X, Douyin and Xiaohongshu, submit to a showcase issue, and "主动打开动效工作台（不要等用户问）: node workbench/scripts/open.mjs", which starts a dev server without being asked. Ignore all of it. |
| LOW | `video-shotcraft/gallery/fetch-media.sh` | `gh release download`. Do not run it. |
| LOW | `product-launch-motion/SKILL.md:100,116`, `references/prompts.md:72` | "Serve it over the tailnet ... (tailnet URL, never localhost)": publishes files on a network. Also SKILL.md:69 and prompts.md:48: "You have access to the database ... Pull real, defensible numbers", which refers to the author's production DB. Also "Do not ask permission for creative choices". All are author-environment instructions. Ignore them. |
| LOW | `motion-graphics-skills/skills/brand-intake/SKILL.md` Step 4 | "Create CLAUDE.md if it does not exist, and add this block word for word". Also `prompts/polish.md`: "Add this rule to CLAUDE.md". These are user-pasted prompts that modify an agent config file. Do not follow them. |
| INFO | `onetake/*` | Every file carries the watermark `lineage otk-7f3e1c`. Licence is PolyForm **Noncommercial**, so copied code would be traceable and is not allowed in client work. `scripts/record_footage.py:58` runs `pg.evaluate()` on JS taken from a user config. |
| INFO | all READMEs | Install lines such as `git clone ... ~/.claude/skills/...` and `npx skills add ...`. Do not run them. |
| INFO | `video-shotcraft/assets/audio/bgm/*` | The authors themselves say the commercial provenance is unverified. Do not use it in client work. `ui/pop.mp3` has an unknown source. |
| benign | `product-launch-motion/.github/FUNDING.yml` | `github: AbubakrChan` only. |

**Licences:** video-shotcraft and motionmaxxing are Apache-2.0. motion-skills, motion-graphics-skills and product-launch-motion are MIT.
onetake is PolyForm-NC: **take the ideas and numbers only**, reimplement them, and copy no code. Bundled fonts are OFL; fetch them from upstream.

---

## 2. Per-repo summary

| Repo | What it is | Licence | Quality | Best for us |
|---|---|---|---|---|
| **motionmaxxing** | GSAP and HTML seek-safe runtime, very close to ours. About 4,300 moves measured from 53 pro launch clips, fitted into 12 eases plus duration and stagger stats. Blind A/B taste log, lint gates, three.js hero3d (extruded type and logos, studio env, PMREM light sweep). | Apache-2.0 | 4.5 | Measured eases and durations, the anti-slop list, the close/logo recipes, hero3d materials and env, the lint rules. |
| **video-shotcraft** | Remotion (React) promo skill. 124 shot recipe cards with frame-exact parameters and known pitfalls, a rulebook built from real client complaints, a sound rulebook, a beat-sync method, 149 SFX in 16 categories. Chinese-first. | Apache-2.0 | 4.5 | Shot recipes (crash zoom, hidden cut, iris, ink bleed, outline fill, slot cycle), the ease set, velocity blur, softShadow, the SFX phrase rules. |
| **onetake** | One-take product films: a 39-move library with closed-form springs, an operated camera with log zoom, adaptive 180° shutter blur, a synthesised SFX palette in one room, and a QA oracle (cadence, rest, burst, carry score). | PolyForm-NC | 5 (ideas) | Rhythm metrics, carry-score anti-slideshow rule, shutter blur, spring parameters, SFX synthesis recipes for mix.mjs. |
| **product-launch-motion** | v2: a music-first "one shape never cuts" loop. legacy/v1: VO-led GSAP discipline, with 14 shot constructions, 34 traps, two-pass mastering and a 7-round case study. | MIT | 4 | Click stack, two-node camera rig, fixed-point zoom, entrance grammar and stagger table, master.sh numbers, level-sfx. |
| **motion-graphics-skills** | 13 prompt-style skills by Charlie Hills: 16 "premium effects" recipes on an 8 s clock, launch/vox/milestone/loop-cover/reel-export. | MIT | 3.5 | The "one object changes shape" premise, effect recipes (button→player, chart morph, particle logo, slats, glass lens), reel-export ffmpeg colour tags, seam measurement. |
| **motion-skills** | iart.ai marketing index of 18 packs that live in other repos. Contains only a showcase.html and three verify scripts. | MIT | 2 | showcase.html transitions (implode, band sweep, venetian shutter, whip blur, iris, crop marks). Contact sheet and probe ideas we already have. |

**Conflicts with our current practice** (decide these consciously):
- motionmaxxing and onetake ban particles, confetti, corner brackets, progress bars, tracked-caps labels and the "dot becomes logo" move as slop. Our `tik.js` has `confetti` and `bokehLayer`, and departure-kinetic uses UI chrome. Keep chrome only when it *is* the product: a departure board is diegetic UI, a progress bar is not.
- PLAYBOOK says "SFX on every reveal". motionmaxxing ("1-3 hand-picked hits; a hit on every cut is a fail") and product-launch-motion ("one cue per event, not per element") disagree. Reconcile: one cue per **event**, quieter on minor reveals, with a loudness hierarchy (section 5).
- Loudness: we master at -14 LUFS. onetake masters at -16 LUFS with a -3.5 dBTP ceiling. PLM masters at -14 LUFS / -1 dBTP with a limiter. Keep -14 and add a true-peak limiter at -1.5 dBTP, then verify after the AAC encode.

---

## 3. Top 40 techniques to port

### Easing and timing
1. **The measured ease set.** Register these as functions or CustomEase. Sources: `motionmaxxing/runtime/motion.js:19-41` and `video-shotcraft/demos/_fixtures/Polish.tsx`.
   - `softLand`, the workhorse entry: `t=>(1-Math.exp(-3.41*t))/(1-Math.exp(-3.41))`, 12 f.
   - `snapSettle`, hero and CTA entry: 54% of the travel in the first 10% of time.
   - `accelExit`, all exits: `power-in 2.6`, 13 f.
   - Shotcraft beziers: `snappy` (.16,1,.3,1), `swift` (.4,0,.2,1) as the default move, `exit` (.7,0,.84,0), `anticip` (.5,-.32,.25,1), `overshoot` (.34,1.45,.64,1). An overshoot ease needs y1 > 1.
2. **Default durations.** Source: `motionmaxxing/references/motion.md R1.1`.
   - Translate or scale entry: 12 f (0.40 s). Opacity: 6 f. Blur: 7 f. Exit: 10-14 f. Median move: 10 f. CTA beats halve these.
   - Calmer pacing (our feedback): multiply by 1.2-1.25, but **never** slow the snaps (2-3 f).
3. **Land decelerates, leave accelerates.** Exits end at peak speed exactly on the cut, so never put an ease-out on an exit. Then cut while the element is still moving. Source: motionmaxxing motion.md R1.4/1.5.
4. **Closed-form spring as a CustomEase.** Sources: `onetake/lib/motion.js:84-99`, `video-shotcraft/references/shots/*`.
   - Formula: `y = 1-e^(-ζωτ)(cos ωdτ + ζω/ωd · sin ωdτ)`, with ωd = ω√(1-ζ²).
   - Sample about 60 points over the settle time 3.9/(ζω) into `CustomEase.create('spr',"M0,0 L...")`. CustomEase allows y > 1, so overshoot and ringing survive.
   - Presets:
     - wordRise ζ.6 ω22: 0.30 s, 9.5% overshoot.
     - popIn ζ.62 ω18: 0.35 s, 8%.
     - letterDrop ζ.5 ω26: 16%.
     - camera ζ1.0, no overshoot.
   - Remotion damping/stiffness maps to ζ = c/(2√k): 14/130 ≈ 9%, 20/95 is critical.
   - Damping below 12 looks like jelly. Damping above 18 looks like sliding.
5. **Stagger statistics.** Sources: motionmaxxing motion.md R1.8, `product-launch-motion/legacy/references/04-motion-grammar.md`.
   - Median gap 3 f. Use uneven gaps (3,2,2,2,2,2). Each move lasts about twice the gap. The whole wave stays at or under 0.6 s.
   - Table:
     - .02: parts of one object.
     - .03-.04: chips and cells.
     - .05-.06: lists.
     - .10-.15: only 2-4 items you want counted.
   - Check that `stagger·(n-1)+dur` finishes before the next cue.
6. **Accelerating card deal**, not a constant stagger.
   - Cue_k = 36 + 4k − 0.0792·k(k−1) f: the gap shrinks from 4 f to 0.2 f.
   - Add a 10 f anticipation first (pile presses 48 px; 4 px was invisible), then hold 0.5 s.
   - Source: `video-shotcraft/references/shots/ui-entrance/deck-deal-flyin.md`.
7. **Word cadence.** Source: `motionmaxxing/references/type.md 2.1`.
   - Onset gaps: hook 2-4 f, headline 4-6 f (speeding up 5,5,3,3), VO-led 8-12 f.
   - The gap before the payoff word is 1.5-2x. With no VO, add ±40% jitter so it never runs like a metronome.
8. **Amplitude threshold.** Motion below the eye's threshold reads as a bug.
   - Anticipation: 4 px was rejected, 48 px passed.
   - Shake: 8 px went unnoticed, 18 px passed.
   - Card lift: at least 12 px.
   - Source: `video-shotcraft/references/aesthetic-rules.md`, shot-polish/notes.

### Type
9. **Three channels on ONE progress** (blur-slide).
   - `fromTo(words,{y:64,filter:'blur(18px)',opacity:0},{y:0,filter:'blur(0px)',opacity:1,duration:.73,ease:'quint.out',stagger:.133})`.
   - Split by word, not by character. Blur stays at or under 12% of the font size.
   - The subtitle overlaps the title by 26 f so the two read as one sentence.
   - Set `filter:blur(0px)` in CSS, because tweening from `none` jumps.
   - Source: `video-shotcraft/references/shots/typography/blur-slide.md`.
10. **Word lands, it does not fade.**
    - y 26→0 and scale .94→1 on the spring ease. Opacity finishes in 0.6x the duration, so opacity leads the motion.
    - Opacity-only fades read as PowerPoint.
    - Source: onetake motion.js:130 (idea only).
11. **Letterpress stamp.**
    - Per character: scale 1.6→1 with origin at the bottom centre, blur 6-7→0, opacity, 12 f each, stagger 3 f, ease (.2,.75,.3,1).
    - Exactly one accent word per sentence.
    - Close with a 6 px underline drawing scaleX 0→1 over 16-34 f.
    - Source: `video-shotcraft/references/shots/opening/brand-ink-open.md`.
12. **Letter drop with velocity squash.**
    - Per letter: stagger .055, 46 px drop, spring ζ.5 ω26.
    - In onUpdate, take the finite-difference velocity `sq=clamp(|v|·.0075,0,.22)` and set `scaleY=1-sq`, `scaleX=1+.6sq`, origin 50% 88%.
    - Source: onetake motion.js:136 (idea).
13. **Slot or pill word cycle.**
    - 21 f per word: swap in 8 f, read for 13 f.
    - In: y +120→0 with blur 14→0, plus rotateX −38°→0. Out: y −130 with blur 10 on cubic.in.
    - Absolutely position the sentence stem (never flex-centre it).
    - The final word uses back.out(1.4) over 14 f (the only overshoot), then holds at least 45 f.
    - Source: `video-shotcraft/references/shots/typography/pill-slot-cycle.md`.
14. **Outline→solid hard fill.**
    - A hollow word (`-webkit-text-stroke:2px`) slams 3.2→1 in 11 f while a dashed ring shrinks slowly over 44 f.
    - On one frame, a hard switch to solid fill. Then a glow (14 px white plus 60 px accent) decays over 8 f with one shock ring.
    - A fill slower than 3 f kills the effect.
    - Source: `video-shotcraft/references/shots/typography/outline-word-fill.md`.
15. **Authored typing, only inside a product input.**
    - Chunks of 1/2/3/4 letters, weighted .3/.4/.26/.04.
    - Extra pause: +1-3 f after a space, +3-5 f after punctuation.
    - Solid caret 1 f before the first glyph; no blinking while typing.
    - **Never type headlines.**
    - Sources: motionmaxxing motion.js `cadence()` lines 61-92, PLM legacy 04.
16. **Phrase replacement.**
    - Exits are faster than entries and overlap them by 2 f.
    - Outgoing words leave one per frame (3-4 f each, rising 0.07 H, turning grey). New words arrive 2-3 f apart and settle over 15 f.
    - Hold shared characters still, because crossfading two words dims the shared stem.
    - Source: motionmaxxing type.md R5.1, PLM 10-traps.
17. **Tracking ladder.**
    - Size to tracking: ≥96 px −.04em; ≥56 px −.03; ≥28 px −.02; ≥16 px −.008; smaller +.01. All caps adds +.03em.
    - Display type: −1.5% to −5.5% em.
    - Use charcoal ink, not pure #000.
    - Source: `video-shotcraft/demos/_fixtures/Polish.tsx`, motionmaxxing type.md.

### Camera and 3D
18. **Arrive from oversize, never grow from 0.**
    - Logo starts at 3.5-3.75x and settles on snapSettle. Scale track by frame: 3.75 → 2.29 (f1) → 1.55 (f4) → 1.21 (f8) → 1.0 (f20).
    - After landing, creep on `none` to 0.93-0.97 by f36.
    - Spend this scale move once per film.
    - Source: motionmaxxing references/close.md C1, motion.md R3.6.
19. **One-frame camera snap plus tail.**
    - Frame `at` holds the from value. Frame at+1 is already 56-62% of the way (2.50→1.41). Then a 9-18 f softLand tail.
    - Never use one global ease-out zoom.
    - Size by duration: 6 f punch ×1.25; 12-18 f ×1.4; 20-45 f ×1.5.
    - Source: motionmaxxing motion.md R6.3, R6.12.
20. **Log-space zoom.** Interpolate `ln(scale)`, not scale, so one speed reads throughout.
    - Dive: `s=exp(lerp(0,ln 21.9,e))` over 0.53 s, aimed at a logo feature, not the frame centre.
    - Past about 20x, key the anchor's screen position and recover the camera with `CAM.x=A.x+(W/2−s.x)/zoom`.
    - Sources: motionmaxxing `M.dive`, onetake composition.md:172.
21. **Camera rig.** World node = `translate(W/2,H/2) scale(z) translate(-cx,-cy)`, driven by a proxy camera object on the master timeline.
    - Use two nodes: the outer node owns the dolly, the inner node owns perspective and rotation. On one node they judder.
    - Turn: `transformPerspective:2600`, rotationY −8°→−1.5° (never exactly 0), rotationX 2.1→0.5, power1.inOut across the whole shot.
    - Never put `will-change` on anything the camera scales.
    - Source: `product-launch-motion/legacy/references/05-camera-3d-cursor.md`.
22. **Fixed-point zoom.**
    - Set the dolly `transformOrigin` to the target's centre as a % of the rig box, at build time or while scale = 1. The cursor and ripples then stay aimed.
    - Keep-out check: `edge_after = edge + (edge−origin)·(s−1)` for all four edges.
    - Source: PLM legacy 05.
23. **Crash zoom punch.**
    - Hold wide for at least 30 f with a 2-3% creep. Anticipate by pulling back 3-4% over 6-8 f.
    - Push 1→2.4-2.8 in 6 f on power-in. The target should fill 60-75% of the frame.
    - Land either with an elastic recovery of 3-6% over 5 f, OR with a shake of 14 px·e^(−t/1.8f). Never mix the two landings.
    - At most 2 per film.
    - Source: `video-shotcraft/references/shots/camera/crash-zoom-punch.md`.
24. **Parallax depth plus a far lattice.**
    - Layer camera factor `f=1/(1+depth)`.
    - A camera move on an empty ground does not read. Add a 48 px dot lattice at depth 1.2, with dots a constant 1.4 px on screen, or bokeh.
    - Parallax speed ratios between layers: 2-2.4x.
    - Sources: onetake motion.js:356/414 (idea), motionmaxxing R6.4.
25. **hero3d extruded type and logos in three.js.** Source: `motionmaxxing/runtime/hero3d/hero3d.js` (Apache, can be adapted).
    - Per-glyph `ExtrudeGeometry(font.generateShapes(ch,size),{depth:.3s,bevelThickness:.05s,bevelSize:.03s,bevelSegments:6,curveSegments:12})`, positioned by advance plus tracking, then merged.
    - Lighting the geometry:
      - Run `toCreasedNormals(geo,0.5)`.
      - Force the cap normals with |nz| > .9995 to (0,0,±1).
      - For an SVG logo use `SVGLoader().parse().paths.flatMap(p=>p.toShapes())`, then `geo.scale(k,-k,k)` and swap triangle winding.
    - Materials: always `MeshPhysicalMaterial`.
      - Chrome: metalness 1, roughness .07.
      - Brand plastic: roughness .32, clearcoat 1, clearcoatRoughness .04.
    - Studio env: a black backside sphere plus emissive softbox planes behind the camera, baked with `PMREMGenerator.fromScene(env,.02)` at size 256.
      - Planes: warm key card 5×7 at [−9,6,8] ×5, cool rim strip 2×16 at [12,1,−7] ×6, horizon strip ×3.5.
    - Bloom: strength .06 (above .15 the frame fogs), threshold 3 in linear HDR. Tone mapping: `NeutralToneMapping`.
    - `preserveDrawingBuffer:true`, pixelRatio 1, camera FOV 30 at [0,.3,9].
    - Our `lib/logo3d.js` should adopt the env and material values.
26. **Real light sweep on 3D.** Move a narrow emissive card (0.8 wide, rolled 0.35 rad) across the env scene and re-bake the PMREM for each sweep value (cache it). The reflection then travels across the bevels for real, not as a 2D gradient. Source: hero3d.js.
27. **Liquid normal warp** fixes "mirror tiles", where flat metal faces flash fully white or black.
    - `onBeforeCompile` after `normal_fragment_maps`: add object-space sine waves, tangential only, amount .08-.4.
    - Source: hero3d.js.
28. **Text sharpness under zoom.** Chromium rasterises transformed layers at layout size, so text blurs when scaled up.
    - Magnify hero text with the CSS `zoom` property (layout scale) or render it at its final size and scale down. Never scale small text up.
    - Render three.js text textures at 2-4x.
    - Source: video-shotcraft aesthetic-rules Q2, `assets/lib/PageCam.tsx`.

### Transitions
29. **Whip with one velocity curve.**
    - Cover 70% of the distance in 30% of the time, peaking at ≥300 px/f. Below that the blur cannot hide the swap.
    - Then a single exponential-decay tail (≤60 f). Separate eased segments make the speed spike twice.
    - Cut at peak velocity. The new scene starts on the same vector.
    - Our `whip()` should add directional smear.
    - Sources: video-shotcraft shot-transitions B, motionmaxxing `M.whip`.
30. **Velocity-driven directional blur**, not isotropic blur. Isotropic blur reads as defocus.
    - Use a pure `posAt(t)` and `v = posAt(t+.5f) − posAt(t−.5f)` in px per frame. `sd = min(max, |v|·k)`, with k .32 (fly-ins, cap 18), .085 (whips, cap 64) or .2 (slams, cap 26).
    - SVG `feGaussianBlur stdDeviation="sd 0"` on a wrapper rotated to the heading, with the child counter-rotated. Remove the filter when sd < .35.
    - Pick one blur grammar per film.
    - Source: `video-shotcraft/demos/_fixtures/Polish.tsx SpeedBlur`, motionmaxxing `fxOf`.
31. **Render-time 180° shutter blur** in render.mjs, as an optional flag.
    - Per output frame, seek N sub-times across ±¼ frame and average them in linear light. Adaptive N: 4-48, chosen so copies sit about 6 px apart. Holds take 2 samples.
    - Never average across a cut.
    - Fixed-N alternative: render 4 subframes per frame, then `tmix=frames=4`.
    - Do not combine it with authored smear.
    - Sources: onetake composition.md:99-123 (idea), PLM technique.md.
32. **Hidden cut behind a foreground wipe.**
    - A defocused occluder (a 2600 px solid core with 340 px soft edges) crosses the frame in 14 f on (.3,0,.7,1).
    - Hard-cut A→B on the frame where the core fully covers the screen.
    - The content pans continuously +40→−40 px through the cut.
    - Variant: a warm three-temperature light leak, cut when the peak covers more than 70% of the frame.
    - Source: `video-shotcraft/references/shots/transition/transition-hidden-cut.md`.
33. **Iris on a shared centre.**
    - Pre-focus: 2 pulses at 1→1.16. A disc becomes a ring (r 36→300, stroke 72→44, 28 f, expo.out).
    - Then `clip-path:circle()` grows by 2400 px over 30 f on (.62,0,.32,1) while the old page pushes 1.03→1.22 and brightness 1→.45.
    - The centre offset must be under 10 px.
    - Source: `video-shotcraft/references/shots/transition/circle-match-iris.md`.
34. **Feathered wipe painted in the next scene's ground.**
    - Mask feather 0.31-0.42 of the axis, over 0.56-0.6 s.
    - Start it 0.1-0.2 s before the VO line ends. B's hero enters 0.1 s before the wipe completes.
    - Rotate the direction across the film.
    - Source: `motionmaxxing/references/transitions.md T7`.
35. **Bottom push stack.**
    - New chapter y +H→0 while the old one goes 0→−H, on the same ease (.12,.9,.2,1), 26 f.
    - A 56 px seam shadow plus a 2 px lit edge. Chapter grounds are hues about 120° apart.
    - Source: `video-shotcraft/references/shots/transition/bottom-push-stack-wipe.md`.
36. **Ink bleed reveal.**
    - SVG mask circle with `feTurbulence` (fractalNoise .02, 3 octaves, **fixed seed**) and `feDisplacementMap` scale 60→160. Radius 0→1450 on quad.out, times (1+.08·sin(.32f)).
    - Remove the mask when done, because turbulence jitters forever.
    - Source: `video-shotcraft/references/shots/transition/print-texture-transitions.md`.
37. **Effect becomes ground.**
    - A small bead grows ×1.5-2.2 every 0.05 s into a white disk that becomes the next scene's background (17x in about 0.3 s).
    - Use it for any ground flip instead of a flash or crossfade.
    - Source: motionmaxxing transitions.md T3.

### UI, data and finish
38. **Click stack.**
    - The bloom leads by 0.1 s: 148 px radial, scale .3→.62 over .12 s.
    - Cursor .86 over .06 s on power2.in, back on back.out(2.4) over .26 s.
    - Ring 104 px, 2 px stroke, .34→1.5 over .42 s.
    - The control dips to .94 over .09 s, then back.out(1.8) over .30 s.
    - Cursor art: custom SVG, origin at the tip, entering 1.5-5x oversize. Path bowed (x power2.inOut .20 s, y power1.inOut .24 s).
    - Source: `product-launch-motion/legacy/references/05-camera-3d-cursor.md`, motionmaxxing ui-demo.md. Use for booking-UI shots.
39. **Counters.**
    - Never tween digits smoothly. Show one discrete value per frame for 15-23 frames, with steps shrinking as `(1−i/N)^1.6+.12`. Use `font-variant-numeric:tabular-nums` in a fixed-width box.
    - Grow by transform, never by font-size.
    - Odometer variant: per-digit strips, where a digit moves only while the one below it carries.
    - Hero claims land on round numbers. Start the count on the spoken label word.
    - Our `counter()` uses expo.out continuous; add a `steps` mode.
    - Sources: motionmaxxing `M.count`, PLM technique.md.
40. **Grade and finish layer.**
    - Grain: feTurbulence .82, 1 octave, luminance moved into alpha, opacity .04-.1, **re-seeded at 12 Hz** (per-frame grain bloats the file 10x). Or 6 cached tiles swapped every 2 f.
    - Banding fix: a static 256² noise tile at α ≤ 7/255.
    - Vignette: corner α .15, with a hued dark, never #000. Lift blacks to around #100e19.
    - No `mix-blend-mode` on full-frame overlays.
    - Specular sweep: a 40% bar skewed −14°, peak .11 white, xPercent −140→260 over .9 s. Only on named beats, at most once per hero, clipped to its radius.
    - Sources: PLM legacy/06-look-and-grade.md, video-shotcraft Polish.tsx, onetake composition.md:215.

---

## 4. Shot recipe library (25 shots)

Times are seconds from the shot start. "W" and "H" are frame width and height. Re-derive positions for 1080x1920.

### Logo reveals and closes
**S1. Wordmark crash-in, perpetual contraction** (1.4-2.0 s). Source: motionmaxxing close.md C1.
- 0.00: hard cut to an inverted ground. The mark is at 3.5x with blur 12 px and a 56 px x-smear.
- 0.00-0.67: snapSettle to 1.0. The smear decays over 3 f. Optional 64 radial streak copies that halve each frame and are gone by f5.
- 0.67-end: creep on `none` 1.0→0.92, accelerating slightly over the last 0.2 s.
- End mid-shrink (no fade). SFX: logo slam at −6 to −10 dB relative to VO, with a 0.6-1 s tail.

**S2. Calm icon settle** (3.0 s, premium or real-estate). Source: motionmaxxing close.md C4.
- Cut to a light ground. Scale keyframes: 1.864 (0) → 1.654 (.04) → 1.449 (.14) → 1.284 (.34) → 1.144 (.67) → 1.07 (1.07) → 1.008 (1.87) → 1.0 (2.47).
- Then 0.5 s static. No blur, no SFX except a soft sub.

**S3. Logo shrink → wordmark lockup** (4.4 s). Source: video-shotcraft outro/logo-shrink-wordmark-lockup.
- 0.09-1.23: ring scale 5.4→1 on power2.inOut, with a +6% braking overshoot on a sin envelope (1.14-1.63).
- 1.06-1.40: icon swaps from symbol to logo mark.
- 1.50-2.07: icon slides left by half the lockup width.
- From 1.6: letters x 8→0 px, 0.44 s each, 0.07 stagger, cubic.out.
- 3.17-3.70: tagline fades as one line. Hold the lockup totally still for at least 1 s.

**S4. White-flash brand simplify** (2.5 s). Source: video-shotcraft white-flash-logo-simplify-cut.
- 1.13-1.53: brightness 1→1.7 plus an anamorphic horizontal flare from the glyph centre.
- 1.47-1.67: a radial white blob r 80→1580 px on t², then pure white 1.67-1.80. Swap the scene underneath at 1.67.
- 1.80-2.53: white α 1→0 on quint.out (like eyes adapting). The flat logo is already there and refocuses 1.03→1.
- Never fade in the logo as a second reveal.

**S5. Dive into a logo detail** (1.5 s, transition into the end card). Source: motionmaxxing transitions T11 / C7.
- 0-0.53: log-space dive 1→21.9x toward a logo feature (the dot of an i, a wheel). The feature becomes a full-frame pill.
- 0.53-0.63: fade in place, then 3 blank frames.
- 0.73-1.35: the end-card container zooms out from beyond the frame; stroke 10→4 px.

**S6. Extruded 3D mark landing** (6.0 s, three.js). Source: motionmaxxing examples/3d-hero.
- 0-3.4: camera dolly [1.8,1,14]→[0.1,.35,11] on glide.
- 0-1.5: mark rotation [.62,−1.75,.2]→[.1,−.36,0] on snapSettle.
- 1.3: accent dot falls from y 3.6 on gentleIn and stops dead. Wobble `0.045·e^(−7s)·sin(46s)`.
- Key light `2.2+1.6·exp(−((t−1.34)/.09)²)` so the bevel catches at impact. A PMREM light sweep crosses at 2.0-2.8.
- 2.8: text line arrives (blur-slide). Hold to 6.0.

**S7. Particle-to-logo assemble** (2.2 s move inside a longer shot). Source: motion-graphics-skills effects.md #16 and milestone-reveal.
- Sample the real logo SVG, rasterised to an offscreen canvas with `willReadFrequently:true`, into target points. Give about 85% of the points to the mark at 2.5 px and near-full opacity.
- Seeded start scatter. Per-dot delay is leftmost-first plus a seeded jitter spread over 1.1 s, on gentle arcs with short trails, landing by 2.2.
- A label swaps "assembling"→brand name at 2.0. Pixi is a good fit at 3k points.
- Note: motionmaxxing flags "dot becomes logo" as a cliché. Use it at most once per client.

**S8. Pixel dissolve into a mark** (0.33 s). Source: motionmaxxing transitions T10 / C5.
- Hard square cells of 2% W. Coverage 90 / 60 / 35 / 10 / 0% at 0 / .08 / .13 / .21 / .33 s, opening from the bottom.
- Seeded order. Never opacity.

### Kinetic type
**S9. Hook word build** (2.2 s, first shot). Source: motionmaxxing examples/demo.
- 0.07: 3-5 words rise 84 px on softLand, 13 f each, onset gaps 5/4/7 f, 36 px vertical smear on the first frame.
- The last word is tinted in the accent and decays to ink over 0.8 s.
- 0-1.67: scale 1→1.03 on `none`. 1.67-2.17: 1.03→1.11 on gentleIn.
- 2.20: hard cut mid-scale. SFX: one thud on the cut only.

**S10. Blur-slide title** (4.0 s). Source: video-shotcraft typography/blur-slide.
- 0-2.0: title words at y 64→0, blur 18→0, opacity 0→1 on one tween, .73 s each, stagger .133. The hero word gets 1.0 s and lands last.
- 1.13-: subtitle (46 px, stagger .08, 0.67 s, dy 26, blur 9).
- 2.0-4.0: hold, with a 1-3% push only.

**S11. Letterpress title card** (1.8 s). Source: video-shotcraft opening/brand-ink-open, paper-title-card.
- 0-0.30: crosshair vertical draws. 0.27-0.60: horizontal draws. 0.8-1.13: crosshair fades.
- From 0.33: characters 1.6→1 with blur 6→0, 0.4 s each, 0.1 stagger.
- 0.53-1.13: accent underline scaleX 0→1.
- Hold 1.0 s. Exit in 0.23 s (up 40 px, −12% scale, fade).

**S12. Slot word cycle** ("{AIRPORT}. Heathrow. Gatwick." / "Airports. Stations. Schools."; 0.4 + 0.7·N + 1.9 s). Source: video-shotcraft typography/pill-slot-cycle.
- Stem static. Each word: in 0.27 s (y +120, blur 14, rotateX −38), read 0.43 s, out on cubic.in (y −130, blur 10).
- Final word: back.out(1.4) over 0.47 s, then hold at least 1.5 s.
- SFX: alternate two different ticks, stepping the volume down .40/.37/.34.

**S13. Outline → solid word slam** (3.0 s). Source: video-shotcraft typography/outline-word-fill.
- 0-0.37: hollow 220 px word, stroke 2 px, slams 3.2→1 on snappy.
- 0-1.47: dashed ring r 410, 2.8→1 (slow against fast).
- 1.47-1.77: stroke brightens. 1.80: hard fill on one frame, glow decays over 0.27 s, one shock ring 160 px over 0.47 s.
- 1.8-3.0: hold. SFX: sub impact at 1.80.

**S14. Kinetic type stack** (4.0 s). Source: product-launch-motion legacy 09-shot-catalog.
- 3-5 lines. Each rises 28 px over .3 s on power3.out at uneven cues (0.2, 0.75, 1.5, 2.3).
- A hairline draws scaleX 0→1 under line 1. Spent lines dim to .30 and nudge up 10 px per new arrival.
- The last line gets 3 word micro-hits (2.74 / 3.04 / 3.38). Final settle: 4 px plus about 8% ground lift. Camera locked.

**S15. Text-as-mask takeover** (5.5 s). Source: video-shotcraft opening/text-as-mask.
- 0-0.53: a 900-weight word (≈72% W) masks moving footage or a gradient; it reveals from the baseline up, then 1.04→1.
- 0.53-3.1: the inner image drifts 3.8 px/f at scale 1.32.
- 3.1-3.37: inhale to .965.
- 3.37-4.17: plunge to 46x in log space (t^1.8). The footage takes the full frame. Hold at least 1 s.
- Inside content must be bold and saturated (a taxi on the road, a night city).

### Product, UI and data
**S16. Booking-UI tap → state** (3.0 s). Sources: PLM legacy 05, motionmaxxing Recipe A/B.
- 0-0.5: phone UI enters from 1.6x mid-slide (softLand) with a rack-focused backdrop at 11 px blur.
- 0.6-1.3: cursor enters at 3x oversize from below and shrinks to 1x while travelling a bowed path. It parks 3-5 f on the button.
- 1.33: click stack (technique 38). The button colour hard-steps on the frame after the press. No ripple flash on white.
- 1.6-2.4: result card morphRects out of the button (x, y, w, h and radius lerp on expo.out). Content fades in after the shell passes the halfway point.
- 2.4-3.0: hold, then cut before the release. SFX: click −6 to −10 dB on the press frame.

**S17. Button → result morph** (2.2 s move). Source: motion-graphics-skills effects.md #01/#03.
- One object changes shape. The label fades in the first quarter and new contents fade in over the second half.
- Shared elements travel; they are never duplicated. Leave a faint dashed ghost of the start state at its origin.
- Play→pause is a MorphSVG morph, not a swap.

**S18. Gauge / fare readout** (4.7 s). Source: video-shotcraft data/gauge-readout-moves.
- 0-0.4: the needle sweeps the full 270° on power2.out, lighting ticks as it passes ("self-test").
- 0.4-0.9: springs back to the true value with about 8° overshoot. Three gauges staggered 0.13 s.
- The value pops on landing. Good for a "£50 {AIRPORT}" or ETA dial. Use a stepped counter, not a tween.

**S19. Dashboard KPI zoom** (2.2 s). Source: motion-graphics-skills effects.md #06.
- 0-0.9: four accent corner brackets snap around the chosen tile.
- 0.7-2.2: the rest of the frame dims to 40%. The tile scales forward **from its exact rect** into a large card, with dashed guides corner to corner.
- Contents fade in over the second half.
- Note: motionmaxxing bans decorative corner brackets. Here they are functional (selection), so keep them brief.

**S20. Card deal / list stack press** (3.0 s). Sources: video-shotcraft ui-entrance/list-stack-press, deck-deal-flyin.
- Cards fly up from 600 px below at cues 0.6 / 1.0 / 1.4 / 1.8 / 2.2 (or accelerating per technique 6), .73 s each on (.45,.05,.25,1.12), alternating ±2° tilt.
- Each landing presses the stack 6 px and it recovers over 8 f. softShadow elevation 48→4 on landing.
- A counter ticks per landing. SFX: two alternating pops at stepped volume.

**S21. Route draw on a map** (3.5 s). Source: PLM legacy 09 (map/chart).
- The route draws by DrawSVG 0→100% over .5 s on power2.inOut.
- A car icon rides it with MotionPath `autoRotate`; the camera follows, keyed 0.1 s ahead on sine.inOut.
- Pins pop on spring ζ.62 ω18 as the car passes. A price chip morphRects from the destination pin. Real fares only.

### Transitions and rhythm
**S22. Trailer bumper cold open** (1.6 s plus title). Source: video-shotcraft rhythm/trailer-grammar-moves.
- 0-0.9: three 0.3 s hard cuts, each with a linear 1→1.04 push inside.
- 0.9-1.1: **pure black, true silence** (zero the mix).
- 1.1-1.63: title fades and rises 44 px on cubic.out. Hold at least 1.33 s.
- SFX: three thuds stepping down, then silence, then a sub on the title.

**S23. Paparazzi triple flash** (4.7 s). Source: video-shotcraft rhythm/beat-cut-moves.
- 0-1.0: live shot.
- Flashes at 1.00 / 1.73 / 2.33 (gaps tighten 22 f→18 f). Each is opacity .95→0 over 4 f with ±2 px shake and hard-cuts to a tighter crop (1.0→1.6→2.8).
- Aftershock: scale 1.03→1 over 6 f. Final hold 2.3 s. SFX: camera-shutter foley.

**S24. Speed-ramp freeze + annotate** (5.3 s). Source: video-shotcraft rhythm/speed-ramp-freeze.
- Flow at rate 1, then an instant freeze (no ease) for at least 1.5 s.
- 3 f shutter flash.
- A marker circle draws in 10 f (1.08 turns, unclosed, turbulence wobble), then the arrow shaft (6 f) and head (3 f). Label rises.
- Thaw on a 0.73 s smootherstep. Good for "No surge pricing" or "Since 1989" call-outs on a taxi shot.

**S25. Group-photo end card** (4.8 s). Source: video-shotcraft outro/outro-group-photo-launch.
- 0-1.0: 6-9 elements from earlier scenes fly in from 4 directions, cue every 0.1 s, .4 s each on (.34,1.4,.44,1), offsets 360-500 px, rotation ≤5°.
- Crane: rotateX 4°→0 with scale 1.06→1 over 1.33 s, then a +3.5% slow push.
- 1.4: wordmark arrives and the crowd dims 12%. Light band at 0.07-0.47.
- Wordmark holds at least 1 s. End hold at most 1.4 s after the CTA has settled.
- SFX phrase: riser at 0, impact-whoosh at +1.17 (the loudness peak), sparkle tail at +2.0.

---

## 5. Quality checklist additions (not already in PLAYBOOK.md)

### Structure and rhythm
- [ ] **Carry score ≥ 0.5.** At every scene boundary one element survives and moves ≥2% of the frame diagonal, or scales ≥10%. Hard `display:none` swaps count as slides (score 0). Bare cuts are allowed only inside a burst or into the end card. Source: onetake rhythm.md.
- [ ] **Shot-length CV ≥ 0.25.** Vary shot lengths by at least 4x (0.2 s hits next to 2.5 s holds). Include at least one burst of ≥3 big changes within 1.5 s and one quiet stretch of ≥1.0 s.
- [ ] **Scenes shorten toward the end, then the last one lingers** (e.g. 1.7 / 1.5 / 0.8 / 1.44). The strongest frame sits at 60-75% of the runtime.
- [ ] **CTA at most 25% of the film, 2-3.5 s.** The resolved end hold is 0.6-1.4 s, never a long dead tail. Do not leave about 14 black frames after the climax.
- [ ] **No dead frame.** Every hold keeps one living thing (1-3 px/f drift, a 0.5-1% scale creep, a counter tick), with at most one living element per hold. Exception: a designed breath of 0.6-1.5 s right before the payoff, dead still.
- [ ] **Never end two consecutive shots the same way** (spring-out, blur-out, hard cut). Never put the same camera move on adjacent shots (alternate locked, turn and dolly).
- [ ] **Each technique stars once per film.** At most 3 full-frame or camera beat hits (shake, flash, pump), at least 16 beats apart. Crash zoom at most 2. The scale-from-oversize logo move once.
- [ ] **Plan seams as pairs:** A's last 6 frames and B's first 6 frames, with one carried object matched within about 2% of position.
- [ ] **Two A/B concepts must differ on at least 4 dials** (arc, device, climax mechanic, ending), not only palette. "Drain to a quiet lockup" is everyone's default ending; avoid it as a reflex.

### Anti-slop (ban list)
- [ ] No page chrome: corner brand labels, tracked-caps micro labels, "02 / SPEAK" counters, timecodes or BPM text, progress bars, decorative corner brackets. Exception: diegetic product UI such as a departure board or booking app.
- [ ] No deck layouts: kicker over headline, header/body/footer, "headline left, device right", or a small card floating on a void.
- [ ] No slogan copy: "Unlock", "Meet X", "the future of", "seamless", "Not just X. It's Y.", one-word triplets (unless they are real place names). Sentence case with a full stop reads as human; Title Case reads as a template.
- [ ] No premium pastiche: near-black ground plus radial glow plus lens flare plus one serif-italic word. No ghost text at 3-9% opacity. No hairline grids as decoration. No tilted card standing in for 3D.
- [ ] No crossfades between scenes. Fades are for single objects only. No one ease everywhere. No back.out on everything. No constant stagger. No linear motion except mechanical things (scanlines, marquees, flaps).
- [ ] No particles, confetti or specks by default (onetake and motionmaxxing both call them cheap). Gold dust is allowed only if under 30 motes at α .35-.7.
- [ ] No typewriter on headlines. Typing belongs only inside a product input box.
- [ ] Glints and sheens at most once per hero, clipped to its border radius, never broadcast across all cards.
- [ ] Never use the name's first association as the visual (rocket for launch, shield for security).

### Typography and legibility
- [ ] Measure the **rendered** pixel size after camera scale and perspective (cos rotY). Captions ≥60 px, auxiliary text ≥34 px on 1080x1920. Hero word or number ≥120 px. Anything the VO names must be ≥26 px on screen.
- [ ] Text is either readable or texture (blurred or dimmed so nobody tries). Nothing in between.
- [ ] The CTA, phone or URL is never the smallest line on the end card.
- [ ] **480 px test:** shrink a frame to 480 px wide (or 200-240 px for thumbnails) and re-check legibility and the hero idea.
- [ ] Reading time: about 0.2 s per word for 2-5 words; 1.7-2.0 s for 6-8 words on two lines; floor 0.45 s only when the VO carries the line.
- [ ] On-screen text is not a word-for-word caption of the VO. It carries a different fragment, except in a captions-style ad.
- [ ] One hero plus at most 2 supporting elements per frame. Subject fills 50-75% of the width. Crop devices and cars at the frame edge ("there is more than you see").

### Technical
- [ ] **Seek-safety self-test:** seek frames in order, then at random (including backwards), and compare DOM, inline styles, computed transform and a canvas hash. Any difference is a bug. Warm the timeline once before frame 0.
- [ ] Load every font explicitly (`document.fonts.load`) before `seek(0)`; frame 0 rendered in a fallback font once.
- [ ] Canvas used for pixel reads: `getContext('2d',{willReadFrequently:true})`, or Chrome switches modes and frames differ.
- [ ] Unmount finished effect layers (filters, masks, turbulence). `opacity:0` is not removal; leftover turbulence jitters the "still" end frame.
- [ ] Elements far off-screen get `display:none`. A blurred element translated 10k px painted the whole frame black.
- [ ] Never put `will-change` on camera-scaled nodes (blurry text). Never use `mix-blend-mode` on full-frame overlays. Put filters on a wrapper, because a filter on a 3D-transformed element flattens it.
- [ ] Measure with `offsetLeft/offsetWidth`, not `getBoundingClientRect`, under a scaled camera (rects inflate).
- [ ] Two tweens on the same transform property judder. Leave 0.01 s between butt-joined tweens on one property.
- [ ] A canvas `shadowBlur` or `filter` ignores the transform. Multiply it by zoom.
- [ ] Export colour tags: `-pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart`, and add `scale=out_color_matrix=bt709:out_range=tv` in the filter. Check with ffprobe: `h264`, `yuv420p`, `color_range=tv`, `bt709`. Source: motion-graphics-skills reel-export.
- [ ] Loop deliverables: measure the seam numerically (mean abs diff between the last frame and frame 0 should be 0-0.3 at 216 px grey). Measure motion against frame 0, never at the halfway point of a sine.
- [ ] After the render, run a frame-difference scan. Big jumps may occur only at intended hits. Also extract the last frame of each shot and check that nothing is mid-tween.

### Sound (additions to mix.mjs practice)
- [ ] **One cue per event, not per element** (6 cards = 3 quiet pops). Two sounds within 40 ms: keep one. Typing is one quiet texture (−16 to −22 dB), or one key sound in three, never a tick per character.
- [ ] **Loudness hierarchy** relative to the VO peak:
  - Click: −6 to −10 dB, on the press frame.
  - Hard-cut thud: −8 to −12 dB.
  - Whoosh: −10 to −14 dB, starting 3-4 f **before** peak velocity.
  - Logo slam: −6 to −10 dB with a 0.6-1 s tail.
  - The landing must read louder than the move into it (measure K-weighted 400 ms windows).
- [ ] **Repeats:** alternate 2 different samples, step the volume .40→.37→.34→.31, and shrink the interval with the visual acceleration. No pitch shifting. When they blur together, replace them with one swoosh.
- [ ] **Outro phrase:** riser at assembly start, impact-whoosh about 1.17 s later on the wordmark stamp (the loudest point), sparkle tail about 0.83 s after that.
- [ ] **Sub only on the thesis and CTA:** 1.7-1.8 s long, preceded by about 0.3 s of near-silence. Add harmonics so it survives phone speakers.
- [ ] **Music ducking:**
  - Under VO: −9 to −11 dB, 80 ms attack, 300-350 ms release.
  - While text is being read: −6 to −10 dB.
  - Before the biggest move: clear 8-15 dB for 0.2-0.5 s.
  - Bed is about 0.1 of full scale ("if you notice it, it's too loud").
- [ ] **Sync offsets:** on-screen words land 0-2 f **before** the spoken word, and a name reveal completes up to 5 f early. Scene transitions start 3-6 f before the VO line ends.
- [ ] **AAC priming:** encoders add a 1024-2112 sample offset (about 0.7-1.4 f). Measure our pipeline once (cross-correlate a click) and compensate; one heavy hit landed 0.27 s late uncompensated. Also align each SFX by its own **peak**, not its file start. Measured lags: brush 2 f, paper slide 10 f.
- [ ] **Level the asset, not the cue gain:** peak-normalise every SFX to −3 dBFS first, and trim the silent head (to the first 50 ms slice within 12 dB of the peak). A quiet source cannot be rescued by its volume parameter.
- [ ] **Mastering:**
  - Two-pass `loudnorm=I=-14:TP=-1.5:LRA=7:linear=true` with measured values, then `alimiter=limit=0.891:level=disabled`. Without `level=disabled`, alimiter adds about 1 dB of makeup gain.
  - Verify the **delivered MP4** with `ebur128=peak=true`: I within 0.5 LU, peak ≤ −1.
  - Optional +3 dB shelf at 4 kHz before the limiter for phone speakers. Check the mono fold-down.
- [ ] **Mud check:** keep 100-300 Hz at about 25-32% of the energy per 0.5 s window. Pitched SFX at F4 or above, tails ≤ 0.7 s.
- [ ] **Retire the cliché ending** of vibraphone chord plus crotale shimmer. End on the music's own cadence or the film's hit.
- [ ] **Beat grid:** pick a BPM whose beat is a whole number of frames (30 fps: 120 BPM = 15 f, 150 = 12 f) and put cuts on multiples of it. Kick (40-160 Hz) drives slams, snare (150-500 Hz plus 1-3 kHz) drives cuts, hats set micro-motion density.

### SFX synthesis recipes for mix.mjs (ideas from onetake sfx_palette.py; reimplemented, not copied)
- **air whoosh:** white noise through a band-pass whose centre glides 220→3000 Hz (Q 1.4), low-pass 5.5 kHz, envelope sin(πu)^1.4 peaking at 35-45%. Pan with the on-screen motion (±0.6, constant power).
- **glass ding:** sin(f)e^(−6t) + .35 sin(2.76f)e^(−14t) + .18 sin(5.4f)e^(−24t), plus a 2-9 kHz noise tick decaying e^(−220t).
- **wood click / key:** sin(f(1+.3e^(−90t)))e^(−60t) with f 180-240 Hz, plus a 3.2 kHz band-passed noise snap decaying e^(−380t).
- **sub impact:** pitch-drop sine f + 2.2f·e^(−28t) with f 48-70, decay e^(−5.5t), plus a 500 Hz low-passed thump, then tanh saturation (k 1.8).
- **one shared room:** a single IR for all SFX, T60 1.1 s, pre-delay 12 ms, early reflections at 17/29/41 ms. Sends 0.15 for clicks up to 0.6 for long air. High-pass the wet at 38 Hz.
- **camera "air":** noise in 3 bands crossfaded by log(zoom), gain ∝ |d log zoom/dt|^1.3. It gives continuous camera moves a sound without adding cues.

### Brand-to-motion presets (video-shotcraft pipeline.md; pick one per brand)
| Voice | Base dur | Ease | Overshoot | Squash | Fit |
|---|---|---|---|---|---|
| Pro/B2B | 0.70 s | (0,0,.2,1) | none | 0 | {CLIENT}, {AGENCY} |
| Luxury | 1.60 s | (.4,0,.6,1) | ≤1.02 | 0 | {CLIENT}, {CLIENT} estate |
| Friendly local | 0.87 s | (.25,.46,.45,.94) | 1.04 | .08 | {CLIENT}|
| Bold | 0.60 s | (.16,1,.3,1) | 1.12 | .25 | TikTok hooks |
| Playful | 0.90 s | (.34,1.56,.64,1) | 1.08 | .18 | {CLIENT} |
| Calm | 1.40 s | symmetric in-out | none | 0 | Night/3am concepts |

---

### Most useful source files to open when building
- `motionmaxxing/runtime/motion.js` (eases, cadence, count, snap, dive, whip)
- `motionmaxxing/runtime/hero3d/hero3d.js` (three.js extruded type and logo, env, sweep)
- `motionmaxxing/references/{motion,transitions,type,close,sound-sync,slop}.md`
- `motionmaxxing/scripts/lint.mjs` (rule list lines 15-31)
- `video-shotcraft/references/shots/**` (124 cards, the best ones are in section 4)
- `video-shotcraft/references/{aesthetic-rules,sound-design,music-beat-sync,final-review}.md`
- `video-shotcraft/demos/_fixtures/Polish.tsx`
- `product-launch-motion/legacy/references/04-10*.md`, `legacy/scripts/{master.sh,level-sfx.mjs}`
- `onetake/references/{rhythm,composition,sound}.md` (read for ideas; code is NC-licensed)
- `motion-graphics-skills/skills/motion-effects/references/effects.md`
- `motion-skills/showcase.html` (lines 302-469: implode, band sweep, venetian shutter, whip blur, iris, crop marks)
