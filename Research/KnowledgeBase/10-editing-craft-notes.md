# 10 Editing craft notes

Source: Instagram captions of the `video_editing_coach` account (written text, which is much cleaner than the Hinglish audio; see "Source quality" below). Tag `[claim]` = his opinion.

| Note | Detail | Use for us |
|---|---|---|
| Cutting with FFmpeg is lossless [Dap00m2j-cB] | Pure cuts are not re-encoded, so no quality drop; vertical conversion does re-encode and is slightly lossy | Our `render.mjs` pipe re-encodes anyway (CRF 16). For trimming source clips use stream copy. Caveat [ours, general knowledge]: stream-copy cuts snap to keyframes, so frame-exact cuts need re-encode |
| Timing: let the moment breathe [DaVaYwKAY6p] [claim] | Watch stand-up comedians; cutting too fast stops a beat from landing; "good timing is knowing when not to cut" | Hold the key number or claim on screen 0.5 to 1 s before cutting |
| Rules can be broken if you know why they exist [Da5LDeICZsi] [claim] | Example: eye-line continuity; break it deliberately to move the viewer's eyes | Applies to our caption/zoom choices: decide intent first |
| What counts as motion graphics [Darx_epiHQ5] [claim] | Animation, movement and text work in a normal edit is already motion graphics | - |
| Learn 3 After Effects expressions [DZ9_v67D5bY] [claim] | wiggle, loopOut, "a couple of basics"; many are already built into Premiere | In GSAP the equivalents are `repeat`, `yoyo`, and `rough`/`random` easing |
| One Premiere project per client using Productions [DarYP0oEhsB] | Keep one project, one sequence per reel, instead of many .prproj files | Only relevant if we edit in Premiere (we render from HTML) |
| AI can capture a style as a prompt [Da7QfDBD-ed] [claim] | Have AI describe a style, save it as a "style guideline", reuse it to generate assets in that style | Good idea for us: write a `style-guide` prompt per channel so b-roll/image generation stays consistent |
| AI raises the floor of "basic" [DbAoB1DgH_8] [claim] | Cheap AI tools make simple motion graphics common; demand for high-quality editors rises | Our edge has to be craft, not the basic template |


## More notes from the same creator (Hindi-mode Whisper; only the parts that came out readable)
| Note | Detail | Use for us |
|---|---|---|
| Risers vs impacts [DZJo7Wyj2iZ] (clear English audio) | A riser builds tension; an impact is the moment something happens (comedic beat, physical hit, punch). Comedy reels use very simple sounds but time them exactly, e.g. a laugh track right on the joke. Sound accentuates the emotion; the next level is using sound to change the emotion | `mix.mjs` has `riser`, `boom`, `thud`, `pop`: riser before a reveal, impact on the reveal frame |
| Style from a viral reel [DYydwchAE5E] (partly garbled) | Take a screenshot of a popular reel, describe its style, then generate any asset (e.g. a 3D stack-of-money asset) in that same style; he mentions Freepik as an asset source | Same as the "style as a prompt" idea: one style-guide prompt per channel |
| Style guideline from ~50 inspirations [DZLCMeZEdYb] (partly garbled) | Collect around 50 inspiration videos, have the AI turn them into a style guideline, then for each new client pick a style and make all assets from it | Build `style-guide.md` for our channel before generating b-roll/images |
| Matching stock/3D assets to the reel [DYwUcC-jdng] (partly garbled; caption: "fix it with tint + Tritone") | Imported 3D/stock assets clash in colour; in After Effects use Tint / Tritone (he also names Colorama) to map the asset to three tones of the reel | In our HTML pipeline: CSS `filter` / a duotone SVG filter on assets |
| Finding clips with ChatGPT [DYR9cazCBbG] (partly garbled) | Give ChatGPT the transcript and say what kind of hook you want ("curiosity driven"); it returns sections; combine sections into the clip | Same flow works on our Whisper transcripts with timestamps |

Unusable: the audio of DZH7F8FgYKT, DYy5TshApSP, DYv49qBCPJ4, DYzUv6GCo3i came out as repeated nonsense (likely Hinglish over music). Moved to `Research/transcripts/hinglish/_garbage/`. Their captions are one-liners only (e.g. DYy5TshApSP: "She makes 100% AI videos using ChatGPT, Whisk & Grok. Here's the workflow."), so their content is still unknown.

## Source quality: Hinglish audio is unreliable
This creator speaks Hinglish. Whisper in auto mode (English) produced garbage (repeated words, invented terms). In Hindi mode it was better but still looped on one reel. We therefore use the written caption as the source and moved the 8 bad English-mode transcripts to `Research/transcripts/_unreliable_hinglish/`. Rule for the KB: for Hinglish creators, caption text first; audio only to double-check.
