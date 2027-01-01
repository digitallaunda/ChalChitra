# Content Machine: Knowledge Base

Reference material for making short vertical (9:16) reels with our own toolchain (`toolkit/video-kit`: GSAP + Chrome + ffmpeg, Edge/Kokoro TTS, `mix.mjs`).
Skills say WHAT TO DO; these files say WHAT TO USE. Skills should stay short and point here.

## Files
| File | What it holds | Status |
|---|---|---|
| `01-reel-anatomy.md` | Layers every reel is built from, with a breakdown of the 6 sample reels | Audio transcribed; pacing measured |
| `02-hook-patterns.md` | Hook types, opening lines, reuse method, content formats | From transcripts of 14 reels |
| `03-caption-styles.md` | Word-by-word caption styles seen in the samples, mapped to video-kit helpers | Frames only; timing estimated, not measured |
| `04-asset-catalog.md` | Asset types a reel needs (transitions, SFX, backgrounds, fonts...) and how we produce each | Draft from 70 asset-giveaway captions |
| `05-scene-spec.md` | Proposed scene-list JSON that a script can turn into a video-kit `film.html` | Proposal, untested |
| `06-source-queue.md` | What is done and what is still unread | Living list |
| `08-content-strategy.md` | What to make and how to reuse ideas (growth pyramid, formulas, psychology) | From 14 reel transcripts; his claims, untested by us |
| `09-ai-video-tools.md` | AI video tools named in reels (OpenArt, OpusClip) | Paid, so not used; ideas only |
| `10-editing-craft-notes.md` | Editing craft tips (FFmpeg lossless cut, timing, style prompts) | From captions of `video_editing_coach`; his claims |
| `11-repo-audit.md` | Safety and usefulness check of 11 GitHub repos (malware, prompt injection) | Checked 2026-11-29, nothing installed |
| `12-art-direction-and-taste.md` | Insight -> idea -> execution, reference sources, music as world building | From clean English transcripts of `jason_swet`; some sponsored |
| `13-paper-collage-style.md` | Vox-style paper-collage explainer: layers, look, story rules, prompt formulas, a worked 3-beat example with assets | From a user-supplied kit (`sample/vox-collage-kit/`); not built yet |
| `14-voice-and-copy.md` | VO targets (WPM, pauses, tone), 9 free voices measured, a voice FX chain, copy rules | From Brain-Closkar voice/copy notes + our measurements; listening test pending |
| `15-hook-system.md` | Hook gate background: types, banned openings, timing | Older; the `hook-craft` skill (v5) decides where they differ |
| `16-brokeriq-data-and-parallel.md` | What BrokerIQ is, its data sources and traps, how Parallel was used, what that means for us | From the user's BrokerIQ folders, read-only |
| `17-script-system.md` | Beat roles, shapes, retention and voice-writing rules for scripts | Enforced by `script-gate`; untested on a finished video |
| `18-hook-craft.md` | How a hook is built, and the evidence: three blind rounds, a 39-reel backtest (deviation of the top pick 6.2 → 2.7), what became v5 | Method behind the `hook-craft` skill; v5 additions tested once, on price-anchoring |
| `19-contagious-stepps.md` | The book Contagious (STEPPS): why things get passed on, and what it changes for hooks, scripts, IP design, QA | Full read 2026-11-29; chapter notes in `Sources/books/contagious/notes/` |
| `07-script-structures.md` | Script structure, length, words/min and cut pace of the 6 tech reels | Measured from audio and scene detection |

## Rules for adding to this KB
1. Every claim carries a source tag: `[sample:<file>]`, `[ig:<reel id>]`, `[yt:<video id>]`, or `[ours]` for our own video-kit rules.
2. Anything guessed or not verified is marked `UNVERIFIED`. Never fill gaps with invention.
3. Keep other creators' footage out of the repo. Store patterns and our own adaptations only.
4. Client or personal names never go in here.
5. **Free only.** No paid generation, credits, trials, paid apps or paid stock. When a source uses a paid tool, keep the idea and write how to do it with free tools (`video-kit`, Edge/Kokoro TTS, `mix.mjs`, Whisper, free-licence stock). Paid tools are never listed as an option.

## Sources used so far
- Transcripts (Whisper large-v3-turbo, word timestamps) in `Research/transcripts/`: 6 tech-news reels, 28 creator reels, 11 giveaway-group test reels
- Reel files in `Research/sample/` (not for sharing or publishing)
- Captions of 98 reels from one Instagram creator: `Research/sample/peter.visuals/metadata.jsonl`
- `toolkit/video-kit/PLAYBOOK.md` for our own pipeline rules
