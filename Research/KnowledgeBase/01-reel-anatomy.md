# 01 Reel anatomy

Source: audio transcripts and measured cut counts for the 6 sample reels (see 07), plus frames to identify what is on screen. Music and SFX were not analysed yet (UNVERIFIED).

## Format facts
- All 9:16 vertical, 42 to 82 s, 360p to 720p, H.264 + AAC [sample, ffprobe].
- Topic: AI / tech news explained fast, personal-branding style.

## The layers (a reel is a stack of these)
| Layer | What it is | Seen in |
|---|---|---|
| Word captions | 2-3 words at a time in a box, centred low | all 6 |
| Host on camera | one person, fixed room, lav mic | 3, 6 |
| Source proof | screenshot or screen-record of tweet, press release, paper, website | 1, 2, 4, 5 |
| Highlight on proof | box or marker drawn over the key line of the screenshot, plus zoom | 1, 4, 5 |
| B-roll | stock, news clips, AI-generated visuals | 2, 3, 4, 6 |
| Motion graphics | big number pop (7.9), badge ("95K MEMBERS"), circle ("MVP"), step pills (Step 1/2/3), diagram | 1, 2, 5, 6 |
| Transitions | hard cuts mostly, one white flash burst, zoom into text | 1, 3, 4 |

## Per-sample breakdown
| # | Topic | Needs a face? | Recipe |
|---|---|---|---|
| 1 | Weight-space programming paper | No | paper screenshots + zoom on lines + chart + captions |
| 2 | Vibe-coding SaaS $100k/mo | No | code screens, community listing screenshots, tweet, stock b-roll, number badges |
| 3 | India AI in 2025 | Yes | host cuts to stock/war footage, AI b-roll (terminal), flash transition |
| 4 | Nvidia CEO news | No | press release + tweet screenshot with highlight, then news clips of the person |
| 5 | HackerTube | No | website screen-record, tweet, step-pill and server motion graphics |
| 6 | JSON prompting | Yes | host + ChatGPT screen, diagram, AI-generated image to show the idea |

## What this means for our machine
- Reels 1, 4, 5 need no face and no raw footage: they are screenshots + captions + motion graphics. Build these first. [ours, recommendation]
- Reels 3, 6 need a host. We have no budget for paid avatars, so a host reel is phase 2. [ours, decision pending]
- Edit pace, measured (hard cuts only): one cut every 1.8 to 5.0 s; talking-and-b-roll reels about every 1.9 s, screen-recording reels about every 5 s. See 07.
- Speaking rate, measured: 170 to 230 words per minute.

## Audio, measured (6 tech samples) [sample] (`_audio_measurements.json`)
- Loudness: all six sit at -14.0 to -14.4 LUFS integrated. Our `mix.mjs` already targets -14 LUFS, so our output matches without changes.
- Loudness range 1.3 to 4.1 LU: heavily levelled, little dynamics.
- Speech covers 94 to 98 percent of the timeline. The voice-over is almost continuous: only one reel (India AI) has pauses of 0.3 s or more (4 of them). Write scripts with no dead air.
- NOT determined: whether a music bed or SFX exist. There are no gaps to measure a bed in, and the tempo values from `librosa` (99 to 161 bpm) vary too much to trust because the voice dominates. Music and SFX style are still UNVERIFIED; needs a stem-separation tool or listening.
