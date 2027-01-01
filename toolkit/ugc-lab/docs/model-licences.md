# Models, repos and licences (verified 2026-10-15)

Sources: `gh api repos/...` (licence files, commits), Hugging Face Hub API (model tags,
Space runtime stage), PyPI JSON, official docs. Re-verify before client work: Spaces
and licences change. "UNVERIFIED" means no primary source was found.

## In use

| Component | Role | Code licence | Weights licence | Commercial | Runs where |
|---|---|---|---|---|---|
| ffmpeg 9 (Homebrew) | assembly, QA | LGPL/GPL build | n/a | yes | local |
| Pillow | captions, end cards | HPND | n/a | yes | local |
| Kokoro-82M via kokoro-onnx 0.6.1 + onnxruntime 1.23.2 | TTS | MIT (kokoro-onnx) | Apache-2.0 | yes | local CPU |
| edge-tts 7.3.1 | TTS (drafts) | LGPL-3.0 client | Microsoft service | **grey area**: unofficial client of Edge Read Aloud; Microsoft points commercial users to Azure Speech. Drafts only. | Microsoft endpoint |
| Wan 2.2 I2V-A14B via Space `zerogpu-aoti/wan2-2-fp8da-aoti-faster` | image-to-video b-roll / presenter motion | Apache-2.0 | Apache-2.0 (ungated); "we claim no rights over the generated contents" | yes, subject to Wan's use restrictions | Hugging Face ZeroGPU |
| gradio_client 2.7.2 | calls public Spaces | Apache-2.0 | n/a | yes | local |

## Evaluated, not installed

| Repo | Verdict |
|---|---|
| SupercmoHQ/superCMO-skills (Apache-2.0, very active) | Orchestration only; generation via paid APIs (WaveSpeed, fal, ElevenLabs). Telemetry on by default. Useful as a structure reference, not zero-cost. |
| digitalinnovator/comfyui-production-workflows (MIT, 1 commit) | Good UGC chain design (Qwen-Image-Edit -> Wan I2V -> VibeVoice -> InfiniteTalk) but needs 24 GB+ VRAM and unpinned custom nodes. Reference only. |
| Wan-Video/Wan2.2 (Apache-2.0) | Best open video model. TI2V-5B needs 24 GB VRAM, A14B 80 GB, CUDA + flash_attn. Cannot run on this Intel Mac; used through a ZeroGPU Space instead. |
| TMElyralab/MuseTalk (MIT; weights "any purpose, even commercially") | Lip-sync on an existing video, 4 GB VRAM. Not runnable on Intel Mac. Fallback for Kaggle T4. Its `download_weights.sh` uses the third-party mirror hf-mirror.com and pickle checkpoints: override HF_ENDPOINT to huggingface.co. Its test data is non-commercial. |
| sub-level/marketing-videos (MIT, 3 commits) | Remotion + Claude skills; footage from paid Higgsfield. Remotion is free only for companies with <= 3 employees. ffmpeg used instead. |

## Lip-sync / talking-head options (for creator shots)

| Model | Licence | Commercial | Free path |
|---|---|---|---|
| LatentSync 1.6 (ByteDance) | Apache-2.0 code / OpenRAIL++ weights | yes, with use restrictions | Space `fffiloni/LatentSync` (ZeroGPU, declares 180 s GPU duration) |
| MuseTalk 1.5 | MIT | yes | Kaggle T4 notebook (manual) |
| FantasyTalking | Apache-2.0 | yes | Space `acvlab/FantasyTalking` |
| LivePortrait | MIT, but bundled InsightFace models are non-commercial | only after swapping the face detector | Space running |
| Sonic | CC BY-NC-SA | **no** | - |
| HunyuanVideo-Avatar | Tencent licence excludes EU, **UK**, South Korea | **no for UK work** | - |
| F5-TTS weights | CC-BY-NC-4.0 | **no** | - |

## Free compute (verified terms)

- **HF ZeroGPU**: 2 min/day anonymous, 5 min/day free account (`HF_TOKEN`), 40 min PRO.
  `gradio_client` is the documented way to call public Spaces. Spaces can disappear
  without notice (the official `Wan-AI/Wan-2.2-5B` Space now returns 401).
- **Google Colab free**: forbids remote control / bypassing the notebook UI for free users
  and forbids deepfakes. Manual use only; Claude Code must not drive it.
- **Kaggle**: ~30 GPU h/week T4 (UNVERIFIED from primary docs), phone verification,
  scriptable with the official `kaggle kernels push`. Planned fallback for MuseTalk.
