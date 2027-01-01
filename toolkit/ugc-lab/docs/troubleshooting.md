# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Unrecognized option 'filter_complex_script'` | removed in ffmpeg 7+ | code uses `-/filter_complex <file>` |
| `the voiceover needs Xs but the video is Ys` | lines longer than the video | shorten lines, `tts.rate: "+10%"`, or raise `duration_s` |
| QA: pixel format yuvj420p | JPEG sources are full-range | already converted to TV-range yuv420p in providers and assembly |
| edge-tts `NoAudioReceived` | flaky endpoint | retried 4x automatically; or switch to `engine: kokoro` |
| hf_space skipped in preflight | `enabled: false`, unverified terms, or brief `allow_upload: false` | intentional guard; flip only with client approval |
| ZeroGPU "quota exceeded" | 2 min/day anonymous, 5 min/day with HF_TOKEN | wait for reset (24 h after first use) or use the Kaggle fallback |
| Space returns 401 / RUNTIME_ERROR | Space taken down or broken | check runtime: `curl -s https://huggingface.co/api/spaces/<id>/runtime` and pick another listed in model-licences.md |
| AI clip looks soft | Wan Space outputs ~672x832 @16 fps, upscaled to 1080x1920 | expected; upscaling does not add detail. Keep product close-ups on real photos. |
