# 13 Paper-collage explainer style (Vox look)

Source: a kit the user supplied in `Downloads/Assets` (2026-11-29), copied to `Research/sample/vox-collage-kit/`. Where the kit came from is not recorded. Everything below is what the kit's files say or what we measured from them. Nothing here has been built or tested in `video-kit` yet.

## What is in the kit
| File | What it is |
|---|---|
| `skill-vox-explainer-SKILL.md` | Claude skill "vox-explainer": a paper-collage ad built as layered After Effects comps through the Higgsfield MCP bridge. It names 4 reference files (`beat-layer.md`, `prompt-guide.md`, `motion-collage.md`, `models-and-gotchas.md`) that are **not in the kit** |
| `Vox Motion Graphics Claude Skill.skill` (zip, unpacked in `skill-vox-motion-graphics/`) | Second skill "vox-motion-graphics": a fully AI-generated explainer (Higgsfield clips + TTS + server-side assembly). Includes `vox-prompts.md` and `diorama-doc.md` |
| `Vox-Style Motion Graphics-video-prompts.md` | "Paper Diorama Prompt System": a prompt formula for AI video clips (STYLE, SHOT, AUDIO, AVOID) |
| 10 PNGs | Cut-out pieces for one worked example (below) |
| 2 MP3s | Voiceover takes for that example, file names start "Calm-Explainer" (probably a TTS voice name, `UNVERIFIED`) |

Safety check (same method as `11-repo-audit.md`): no hidden or zero-width characters, no HTML comments, no URLs, no scripts. The skills do instruct Claude, so they are data for us, not installed skills. Points to note before anyone installs them:
- Both skills run on paid tools (Higgsfield credits, and After Effects for `vox-explainer`). **We are free only, so neither skill is used.** We keep only the ideas: the look, the layer structure, the story rules and the audio mix. Every paid step is replaced by a free one in "Free build route" below.
- Job ids and preset ids inside them belong to someone else's account and are useless to us.
- `vox-motion-graphics` also tells Claude to start generations without waiting for the user, and `vox-explainer` has a TikTok publish step. Another reason not to install them.

## The worked example in the kit (measured)
Transcript of the main VO (Whisper, 11.3 s, 31 words, about 2.7 words per second; loudness -20.7 LUFS, LRA 1.5):
> "You've heard it, your attention span is shorter than a goldfish's. Except nobody can find where that number came from. Your viewers don't have short attention spans, they're just bored."

The second MP3 (4.2 s, -23.5 LUFS) is the last line alone ("So your viewers don't have short attention spans. They're just bored."), probably a re-take.

This matches the `vox-explainer` rule for an "intro sample": 3 beats, short, a myth-buster on a topic the audience (editors) cares about. The PNG names map to the beats:

| Beat | Line | Pieces (name = depth + shot) |
|---|---|---|
| 1 | goldfish claim | `MID_01a_fishbowl`, `MID_01a_goldfish`, `MID_01b_goldfish_close` |
| 2 | nobody can find the source | `MID_02a_news_clipping`, `MID_02b_clipping_close`, `FG_02b_magnifier` |
| 3 | they're just bored | `MID_03a_couch_viewers`, `FG_03a_old_tv`, `MID_03b_yawning_viewer` |
| all | | `PAPER_BG` (2752x1536, opaque, cream newsprint) |

Measured facts about the images:
- All cut-outs are RGBA PNG with a transparent background and a cream paper keyline around the subject.
- `MID_01a_goldfish` and `MID_01b_goldfish_close` are the **same file** (same md5). The same is true of the two news clippings. So the "close" shot is made by scaling the same piece, not with a new image.
- The look: halftone black-and-white photo cut-outs, one colour accent (the orange goldfish), aged cream paper, newspaper text that is unreadable filler.
- `PAPER_BG` is landscape. For 9:16 it must be rotated or cropped.

## The look (from the skill files)
- Torn-paper cut-outs, tape, halftone dots, newspaper clippings, big cut-out headlines.
- Default theme "newsprint editorial": one aged cream paper for the whole video, black heavy serif headlines, yellow highlighter swipe behind the key word, **one** red accent, black-and-white cut-outs with one spot colour on the hero.
- Never fill the whole frame with a flat saturated colour (it "reads cheap").
- Finish layer on top of everything: noise at about 6% plus **posterize time to 12 fps**. Motion stays smooth underneath; the finish steps it, which gives the hand-animated paper feel. 8 fps is choppier, 15 fps smoother.
- Each piece gets torn edges and a soft, short drop shadow (opacity about 90/255, distance 12-22, softness 20-28). A real product photo gets only a contact shadow and stays photoreal.
- Headlines are live text, 2-3 bold words, never baked into an image.

## Story rules (from the skill files)
- Beat 1 hooks in under 3 seconds and carries the payoff promise.
- Two shots per beat: a wide shot with the headline, then a detail cut-in without it. The narration runs across both, so the cut lands mid-sentence.
- Shot length: 4-6 s for ads, never past 7 s. For short intros: 1.2-2.6 s shots, 3 beats, about 25 words. Our own tech samples cut every 1.8-5.0 s (`07`), closer to the intro numbers.
- Narration: about 2.5-3 words per second. Our samples run 170-230 wpm (2.8-3.8 per second), a little faster.
- No two neighbouring beats use the same camera move; a static shot is kept for the payoff.
- Each element moves on its own (bob, flutter, slide, hinge), with overshoot and settle, offset in time. "Element motion is where the energy lives." Big moves (assemble from empty, confetti, impact shake, torn reveal, whip) only once or twice per video.
- Drift starts gently after a piece lands, so nothing pops.
- `vox-motion-graphics` adds a "story engine": one physical object that travels through every beat and escalates (a burning fuse, a balloon being pumped), a question hook answered at the end, an impact every ~3 s, one memorable reveal shot.
- Vox script shape for 6 blocks: cold-open fact, stakes, evidence, evidence, the turn, a kicker that reframes the opening. About 20-24 words per block, numbers spelled out, no greeting.
- Research rule in the skill: every number checked against a second source; "a vague true line beats a specific false one".

## Audio (from the skill files)
- VO at full level, music 18-20 dB under it, SFX 10-12 dB under VO.
- SFX are paper foley on the punches: slides, snaps, settle thunks, a tear on reveals.
- The diorama style's music brief: about 46 BPM heartbeat pulse, sub-bass drone and low cello, almost no highs, single climax at 80% of the runtime.
- Note for us: the kit's raw VO is -20.7 LUFS; our measured samples are delivered at about -14 LUFS (`01`), so it must be normalised.

## Two AI-video prompt formulas (paid video models, so not used)
Kept only because the shot-writing ideas (one camera move per shot, end on a settled frame, one big colour flood per video) also apply to our own GSAP scenes.
1. **Mixed Media block** (`vox-prompts.md`): STYLE REFERENCE, SCENE, MOTION, AUDIO, NEGATIVE. Bans all readable text inside the clip; captions are added afterwards.
2. **Paper Diorama** (`Vox-Style ... prompts.md` and `diorama-doc.md`): style block (flat parallax, deep diorama or locked stage), then Background, MG, FG, ONE camera move, and always end on "Settle on ...". Text in the clip is limited to one 1-2 word label, tagged `(headline)`, `(counter)` etc. "ALERT WASH" (whole frame floods to the accent colour) only once per video.
3. Lessons the author recorded: AI lettering garbles; named politicians fail on some models; a 9:16 style image did not force 9:16 output, so pass the aspect ratio explicitly. All from their runs, `UNVERIFIED` by us.

## Free build route in our `video-kit` (proposal, untested)
The `vox-explainer` structure (paper plate, BG/MID/FG cut-out layers, live headline, finish layer) maps closely to an HTML/GSAP scene. All free:
- Paper plate: `PAPER_BG` as a full-frame `<img>`, tinted per beat with a CSS multiply layer.
- Cut-outs: transparent PNGs in three depth layers, moved with GSAP for parallax; drop shadow with CSS `filter: drop-shadow`.
- Torn edges: already in these PNGs; for new pieces an SVG turbulence filter could be tried.
- Finish layer: a grain overlay, and either GSAP `steps()` easing or rendering the motion at 12 fps into a 30 fps file.
- Headline: HTML text on a torn banner, highlighter swipe with a scale-X animation from the left edge.
- Voiceover: Edge TTS or Kokoro (already in the kit). Music: `mix.mjs` styles. SFX (paper slide, snap, tear): synthesised in `mix.mjs` or free-licence libraries, licence checked per file.
- New cut-outs: free-licence or public-domain photos (for example Wikimedia Commons public domain, Pexels, Unsplash; check each licence), background removed with a free local tool, then a halftone + cream keyline look made with a CSS/SVG filter or ffmpeg. Which background-removal tool: not decided, it must be checked (`11` rules) before installing.
- Captions: our own HTML captions, not a paid captioning app.

This kit is the first material that matches a **faceless explainer** format closely, so it is a good candidate for the first test reel.
