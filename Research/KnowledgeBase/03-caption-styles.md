# 03 Caption styles

Seen in sample frames [sample]. Exact fonts UNVERIFIED.

## Timing
OCR on the burned-in captions failed (busy video behind the text, yellow/white text on varying boxes), so caption chunk timing was NOT measured. From the frames we looked at, a caption shows 1 to 3 words. Speech runs at 3 to 4 words per second (170 to 230 wpm, see 07), so each chunk lasts roughly 0.4 to 0.9 s. This is an estimate, not a measurement. Next step if needed: render the captions ourselves from Whisper word timestamps (`Research/transcripts/*.json`) and compare by eye.

| Style | Look | Where seen | Use for |
|---|---|---|---|
| A. Boxed word-by-word | white or yellow text in a dark rounded box, 1-3 words, centred low | all 6 tech reels | body narration |
| B. Heavy caps + colour word | very bold caps, one key word in green/red, other words white | hooks reel [ig:DF-Y9O5Pk6J] | the hook line |
| C. Serif italic big title | large white italic serif, tight line height, sits mid-screen | hooks reel | story or "title card" moments |
| D. Tag label | small red rounded rectangle with a short claim ("Best time for MEN to make money") | hooks reel | the topic tag at the top |
| E. Source highlight | black rectangle over a line of the screenshot | tech reels 1, 4, 5 | pointing at proof |

## Mapping to video-kit [ours]
- A and B: build from word timings (`tools/words.sh`, UNVERIFIED how it outputs) and `lib/tik.js` helpers `popHook`, `rise`, `typeText`.
- C: `rise` (SplitText masked lines).
- E: a clip-path or box animated over the screenshot, with zoom (`whip` or scale tween).
- Safe zone for 9:16: 220 px top, 420 px bottom, 140 px right, so captions sit above the bottom UI. [ours, PLAYBOOK]
