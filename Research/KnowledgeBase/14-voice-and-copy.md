# 14 Voice (VO) and copy for reels

Sources (read-only, copied to `Research/Sources/brain-closkar/` on 2026-11-29):
- `Brain-Closkar/01-voice-calling-engine/` (3 notes on AI phone-call voice: tone, pace, openings) `[closkar:voice]`
- `Brain-Closkar/04-sales-and-copywriting/` (4 notes: copy frameworks, delight-first, maverick posture, objection scripts) `[closkar:copy]`
- `MZZI-Opps/platform/ElevenLabs-Voice/01_agent_setup.md` (ElevenLabs agent settings) `[mzzi:11labs]`. The rest of that folder is web-widget SDK, UI and GA4 code: not relevant to video, not copied.

These notes were written for **live phone calls** (8 kHz telephony, turn-taking, latency). Only the parts that carry over to a recorded reel voiceover are used here. Several statistics in them have no source given (for example "68% of calls disconnected in 7 seconds", "tone carries 38% of meaning", ">300% belief increase"): treat as `UNVERIFIED`, never put them in a video.

ElevenLabs is paid, so we do not use it (free-only rule). We keep only its settings as a reference point.

## 1. Voice targets that carry over to reels
| Parameter | Their target `[closkar:voice]` | For our reels |
|---|---|---|
| Speech rate | Conversational 135-155 WPM; technical/financial 115-125 WPM; >160 = overload, <110 = sluggish | Aim ~145 WPM; slow a little (~125) only on the line that quotes a big number |
| Pitch movement | ±3.5-5 semitones across clauses; flat pitch = "IVR/spam" in 2.5 s | Pick voices that move; measured below |
| Micro-pauses | Clause 180-260 ms; reflective 450-650 ms; pause ~500 ms **before quoting a figure** | Use punctuation (comma, full stop, "...") so the TTS pauses; pause before the payoff number |
| Tone profile | "Reassuring advisor" for price talk: lower pitch, steady, pause before figures. "Urgent concierge": crisp, ~148 WPM | Legal/price topics = reassuring; lead/urgency topics = concierge |
| Compression | -18 dBFS threshold, 3.2:1, attack 15 ms, release 120 ms, +3.5 dB makeup (for noisy listening) | Same chain on the VO before mixing (phones in noisy places) |
| Speed setting `[mzzi:11labs]` | "Speed 1.0, don't slow down, sounds unnatural"; stability 0.5-0.6 | Do not slow TTS below its natural rate |

Language rules `[closkar:voice]`: match the audience's mix (mostly-English listener → polished Hinglish; Hindi listener → plain Hindi); never monologue; Indian English is syllable-timed (each syllable about equal length), so a US/UK rhythm sounds foreign.

## 2. Measured: free Edge voices on the same Hinglish passage (2026-11-29)
Passage: the carpet-area hook + rate lines (36 words). Measured with librosa (pitch) and duration. Files in `Research/voice-lab/raw/`.

| Voice (default speed) | WPM | Median pitch | Pitch range (5-95%) | Silence share |
|---|---|---|---|---|
| hi-IN-MadhurNeural (used in videos 1-3) | 115 | 120 Hz | 18.4 st | 36% |
| hi-IN-SwaraNeural | 114 | 266 Hz | 13.4 st | 36% |
| en-IN-PrabhatNeural (Roman text) | 119 | 133 Hz | 15.5 st | 35% |
| en-IN-NeerjaExpressiveNeural (Roman) | 120 | 255 Hz | 13.5 st | 36% |
| en-US-AndrewMultilingualNeural (Devanagari) | 138 | 123 Hz | 13.0 st | 21% |
| en-US-BrianMultilingualNeural | 126 | 133 Hz | 15.1 st | 28% |
| en-US-EmmaMultilingualNeural | 135 | 178 Hz | 14.8 st | 27% |
| en-US-AvaMultilingualNeural | 143 | 227 Hz | 9.7 st | 22% |
| en-AU-WilliamMultilingualNeural | 147 | 105 Hz | 12.3 st | 25% |

What this shows:
- The Indian voices are **slow (114-120 WPM) and a third silence** at default speed: below the 135-155 target. Videos 1-3 used Madhur at only +10% (~127 WPM). This is the most likely reason the VO feels dull and robotic.
- All voices move their pitch enough (>9 semitones), so "flat pitch" is not the main problem.
- The multilingual "Copilot" voices are faster and less choppy, but they may say Hindi words with a foreign accent. Whisper could not judge accent (it translates clear Hindi into English), so **this needs a human ear**.

## 2b. Listening test result (user, 2026-11-29)
The user liked three from the pack: `02` hi-IN-SwaraNeural +27%, `08` en-IN-NeerjaExpressiveNeural +21% (Roman Hinglish), `09` hi-IN-MadhurNeural +20% pitch -6Hz. All with the FX chain. Now being tested in the three BrokerIQ reels (one voice each: carpet = Madhur -6Hz, lead = Neerja Expressive, agreement = Swara). `say.sh` supports `PITCH=` and applies the FX chain by default (`FX=0` to skip).

## 2c. Pronunciation and pauses (user feedback 2026-11-29: "Hindi pronunciation galat, pauses galat")
Diagnosis (Whisper in Hindi mode on our VO lines; heard text vs script):
- `--pitch` has **no effect** in edge-tts (Madhur 108 Hz vs 106 Hz with -6Hz). The edge-tts README says Microsoft blocks all custom SSML (no `<phoneme>`, `<break>`, `<lexicon>`) since v5 [edge-tts README].
- **Roman Hinglish on an en-IN voice is the worst**: Neerja said "Lead aaya" as "ली राया", "thande pad" as "थंडे पाट". Rule: Hindi words always in Devanagari, on a hi-IN voice.
- Devanagari lines on Swara/Madhur are mostly right; specific English words go wrong: "plus" → "लस", "Built-up" → "बिल्टप", "flat" → "फ्लाइ", "एक three BHK" → "13BHK".
- Whisper is a useful but noisy judge (it also mishears). The human ear decides.

What we built (free, edge-tts):
1. `toolkit/video-kit/lexicon/hinglish.tsv`: our own respelling dictionary (written → spoken), applied automatically by `say.sh`. Add a line for every word heard wrong.
2. Pause marks in VO text: ` | ` = 0.22 s clause pause, ` || ` = 0.55 s pause (before a figure), per section 1. `say.sh` synthesises each chunk, trims it (keeping 60-80 ms so plosives like प are not clipped) and joins with exact silence.
3. Check loop: Whisper `language=hi` on each line, compare with the script, fix the lexicon.
Trade-off: each chunk is spoken as its own phrase, so too many marks sound broken. Use few.

Better free engines (need a model download; not tested yet):
- AI4Bharat **IndicF5**: near-human Hindi, zero-shot voice cloning from a 3-10 s reference with consent; an MLX port runs on Apple Silicon. Licence unclear: card says MIT, but its training data (Emilia, IIT-M Indic TTS) is non-commercial per third parties.
- AI4Bharat **Indic Parler-TTS**: Apache-2.0 per the HF card, gated download (HF login + accept), voice style set by a text description. Mac speed unknown.
- **IndicXlit** (Apache-2.0): Roman Hinglish → Devanagari, useful if scripts are written in Roman.
- `harrrshall/hinglish-tts` (IndicXlit + IndicF5): single author, self-reported scores.
- Azure Speech free tier would give full SSML (phoneme, break, lexicon) but needs an Azure account and key: user decision.

## 2d. Local model bake-off (2026-11-29) and the 3-option decision
Same 4 lines (2 Hinglish, 2 English) through free local models. Files and scores in `Research/voice-lab/bakeoff/` (`out/scores.tsv`).
| Model (licence) | Speed on M5 | English (Whisper match) | Hindi | User verdict |
|---|---|---|---|---|
| Kokoro-82M (Apache-2.0) | ~1 s per line | 0.94-1.00 | hf_alpha transcribes almost exactly | voice "avg", Hindi weak |
| goonj-1-82M, Kokoro Hindi finetune (Apache-2.0) | ~1 s per line | 1.00 | near-exact, colloquial "जगा" | not judged separately |
| Chatterbox Multilingual (MIT, adds an invisible Perth watermark) | 40-70 s per line (MPS) | E2 1.00; E1 0.84 (invented words at the end) | rushed (213 WPM) but liked | **E1 and H2 liked; "speed kam karo"** |
| Veena 3B (Apache-2.0) | 2-3 min per line (MPS, eager attention) | 0.83-0.89 | ok | too slow for daily use; stopped after 1 voice |
User's overall view: all free Hindi is far below the ElevenLabs agents they built earlier. Paid stays out (no-paid policy).

**Decision (user, 2026-11-29): keep three voice options**, chosen per video with `toolkit/video-kit/tools/vo.py`:
1. `hindi`: **Edge hi-IN-MadhurNeural +10%, no FX** (user, later the same day: "isko rakh hindi ke liye" after hearing `lead-5-minute` v1). Chatterbox Hindi (cfg 0.3 / ex 0.35, liked in a sample) stays as `hindi-cb`; it invents words on short lines (a 7 s line came out 14 s).
2. `english`: Chatterbox Multilingual, language en (Kokoro / goonj are fast fallbacks).
3. `record`: a human take, split per line at the pauses, cleaned and finished. The only truly human-like free option.
Still open: Gemini 3.1 Flash TTS (free AI Studio key) and Indic Parler-TTS (free HF token), if the user creates the free accounts.

## 3. Voice finishing chain (new, untested on a full reel)
Applied after TTS, before `mix.mjs` (which loudnorms the whole mix):
```
highpass=f=80, equalizer=f=220:g=+1.5 (warmth), equalizer=f=3500:g=+2.5 (presence),
deesser=i=0.3, acompressor=threshold=-18dB:ratio=3.2:attack=15:release=120:makeup=3.5dB,
loudnorm=I=-16:TP=-1.5:LRA=7
```
A/B in `Research/voice-lab/pack/`: `01_..._FX` vs `10_..._noFX` (same voice, same speed).

## 4. Copy rules for scripts `[closkar:copy]`
- Hook = identity/context + a specific detail in the first seconds (their "7-second window" for calls; for reels our KB says 3 s, see `02`).
- Frameworks that fit 45-60 s reels: **PAS** (problem, agitate, solution), **BAB** (before, after, bridge), **4Ps** (picture, promise, prove, push).
- At least one specific number per reel; ban empty superlatives ("world-class", "ultra-luxury", "best-in-class").
- Low-friction CTA: ask an opinion or give value, not "book now".
- Delight-first / maverick posture: give real value first, state one honest trade-off, speak as a peer ("let's look at the numbers"), no "sir please 5 minute" begging tone.
- Code-switching: write Hinglish the way the target broker speaks; keep English for numbers and sector terms (carpet area, RERA, loading).
- The objection scripts (price, distance, delay, "prices will fall", family, loan, resale) are good **topic seeds** for BrokerIQ reels, but their numbers (11.2% CAGR, 140% appreciation, 32% vacancy...) are examples without sources: do not use them as facts.

## 5. Not applicable to video
Latency budgets, barge-in, VAD/endpointing, backchannel tokens, 8 kHz codec engineering, DND/TRAI calling hours, the ElevenLabs web SDK, orb UI and GA4 events.
