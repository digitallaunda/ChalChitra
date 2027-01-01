# UGC Lab

A modular, zero-spend-first pipeline for vertical UGC-style product ads, driven from
Claude Code. One folder per project, one brief per project, nothing client-specific
hardcoded.

```
brief.yaml -> script.yaml (Claude) -> voiceover (Kokoro/edge) -> clips per beat
           -> captions + labels + end card -> 1080x1920 H.264/AAC MP4 -> QA report
```

## Quick start

```sh
cd ~/Developer/ugc-lab
./ugc new my-product              # copies projects/_template
# put real product photos in projects/my-product/assets/, fill brief.yaml
./ugc validate my-product
./ugc plan my-product             # draft scripts/script.yaml, then edit the lines
./ugc check-script my-product     # every claim must trace back to verified_facts
./ugc preflight my-product        # provider, cost and upload status per beat
./ugc all my-product              # voice -> clips -> render -> QA
```

Output: `projects/<p>/exports/<p>_v1.mp4`, QA in `projects/<p>/qa/`.

## What makes each shot

| Shot kind | Provider (in order) | Cost |
|---|---|---|
| product / lifestyle | `manual_import` clip if present, `hf_space` (Wan 2.2 I2V) if the brief allows uploads, else `local_broll` from real photos | £0 |
| creator (presenter) | `manual_import` (e.g. a Kaggle MuseTalk/LatentSync render) or `hf_space`; otherwise replaced by product b-roll and reported | £0 |
| endcard | `endcard` (brand colour, product photo, CTA) | £0 |

Paid providers do not exist in this codebase. Adding one requires explicit approval
and a cost-estimating `preflight()`.

## Rules the code enforces

- Brief refuses `REPLACE_ME`, missing sources for facts, images outside the project folder.
- Script lines must cite a fact, the CTA or the offer; numbers must appear in what they cite.
- Synthetic presenters must be labelled on screen and may not claim personal use.
- Real people need `consent_on_file: true`.
- Client assets go to a remote provider only if `data_sharing.allow_upload: true`; every
  upload is logged in `qa/providers_log.json` and printed by QA.
- Generated footage gets an on-screen "AI-generated footage" label.

## Status (2026-10-15)

- Working locally: brief/script validation, Kokoro + edge TTS with word timings, auto
  re-timing, photo b-roll, end cards, PNG captions (this ffmpeg has no libass), assembly,
  loudness normalisation, QA with contact sheets.
- Working remotely at £0: Wan 2.2 image-to-video through a ZeroGPU Space (tested: 3.5 s,
  672x832 @16 fps in 62 s).
- Not yet built: presenter face generation + lip-sync. See `docs/architecture.md`.

See `docs/installation.md`, `docs/model-licences.md`, `docs/troubleshooting.md`.
