# Architecture

```
ugclab/
  brief.py        load + validate projects/<p>/brief.yaml (merged over config/defaults.yaml)
  plan.py         beat structures per style, draft script.yaml, claim tracing check
  tts.py          edge | kokoro | file voice adapters, word timings, re-timing to the beats
  captions.py     Pillow caption cards, disclosure pill, safe-zone check
  providers/      one class per clip source, each with preflight() -> cost, auth, uploads
    local_broll   real product photo -> blurred-fill 9:16 push-in / pan (ffmpeg zoompan)
    endcard       brand colour + product photo + CTA
    manual_import clips the user dropped into generated/incoming/<beat>.mp4
    hf_space      any public Gradio Space, declaratively mapped in config/providers.yaml
  assemble.py     provider selection (preferred -> fallback_order), concat, overlays, audio mix
  qa.py           ffprobe + blackdetect + freezedetect + ebur128 + silencedetect + contact sheet
scripts/ugc.py    CLI; ./ugc is the venv wrapper
```

Source footage (`generated/`) is separate from edits (`edits/<variant>/`) so one set of
clips can produce many variants (`./ugc render <p> --variant v2`).

## Provider selection

For each beat: the brief's `preferred_provider`, then `config/providers.yaml`
`fallback_order`. A provider is skipped if its `preflight()` says unavailable, if its
cost is unknown (`budget.stop_if_cost_unknown`), or if the cost exceeds
`budget_ceiling_gbp` (default 0). `hf_space` also refuses unless the brief sets
`data_sharing.allow_upload: true`.

## Path to realistic presenter shots (next build)

1. Presenter still: a commercially-licensed text-to-image model on a ZeroGPU Space
   (e.g. FLUX.1-schnell, Apache-2.0) from the look bible, or a licensed stock/consented photo.
2. Motion: Wan 2.2 I2V (`hf_space`) from that still, optionally with the real product
   composited into the frame first.
3. Lip-sync: LatentSync (`fffiloni/LatentSync`, ZeroGPU) with the Kokoro voice line, or
   MuseTalk on a Kaggle T4 notebook, imported via `manual_import`.
4. Daily budget: ZeroGPU gives 5 GPU-minutes/day on a free account, roughly 2-4 short
   clips. Plan shoots across days or use Kaggle for bulk.
