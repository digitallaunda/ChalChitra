---
name: ugc-production
description: Produce a vertical UGC-style product ad with the UGC Lab pipeline in ~/Developer/ugc-lab. Use when the user wants a UGC / influencer-style / product review / unboxing / demo video for a new product or brand, or asks to run, extend or debug the ugc-lab pipeline.
---

# UGC production with UGC Lab

Work from `~/Developer/ugc-lab`. Everything runs through `./ugc <command> <project>`.
Read `README.md` once per session; `docs/model-licences.md` before choosing any model.

## 1. Brief

1. `./ugc new <project>` (never reuse another client's folder).
2. Put the client's real product photos in `projects/<p>/assets/`. Look at them yourself.
3. Fill `brief.yaml`. Every `verified_facts` entry needs a `source` the user gave you or
   that you checked yourself (website, packaging photo). Never invent prices, specs,
   benefits, reviews or testimonials. If a fact is missing, ask.
4. `./ugc validate <p>` must pass.

## 2. Script

1. `./ugc plan <p>`, then rewrite the lines in `scripts/script.yaml` as the creative
   director: hook in the first 1.5 s, one idea per beat, about 2.5 words a second.
2. Keep `uses_facts` honest. A synthetic presenter speaks *about* the product. It never
   says "I use / I bought / I love". Real people need written consent (`consent_on_file`).
3. `./ugc check-script <p>` must pass.

## 3. Cost and data gate (before any generation)

Run `./ugc preflight <p>` and show the user the table:
- Expected cost must be £0.00. Paid providers are not in this codebase. Never add one, buy
  credits, or start a billable GPU without the user's explicit approval for that request.
- If any beat lists a third party under uploads, confirm the client allows uploads
  (`data_sharing.allow_upload: true`) before running `clips`.
- ZeroGPU quota is 2 min/day anonymous or 5 min/day with `HF_TOKEN` in `.env`. Plan the
  number of AI clips to fit.

## 4. Voice, clips, render

- `./ugc voice <p>`: Kokoro (local, Apache-2.0) for finals. edge-tts is for drafts only
  (licence grey area). Beats are re-timed to the speech. If it says the voiceover is too
  long, shorten the lines.
- `./ugc clips <p>`. Product close-ups stay on real photos (`local_broll`), because
  generative models drift on labels and colours. AI clips (`hf_space`, Wan 2.2) are for
  motion and lifestyle. Presenter clips come from `manual_import` (`generated/incoming/<beat>.mp4`).
- `./ugc render <p> --variant vN`, with `--music <licensed file>` only if the licence
  allows ads.

## 5. QA, then report honestly

- `./ugc qa <p> --variant vN`, then **open the contact sheet** and look at it: product
  shape, colour and logo, hands and faces, caption overlap, label visible.
- Fix and re-render clear problems. Report remaining defects plainly.
- Never call AI footage "real", never claim the upscale added detail, and say which third
  parties received assets (QA prints this).
- Nothing gets published or uploaded to ad accounts without the user's go-ahead.
