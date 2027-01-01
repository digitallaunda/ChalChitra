# Installation (as done on 2026-10-15)

Machine: MacBook Pro, Intel i7-9750H, 16 GB RAM, Radeon Pro 555X 4 GB, macOS 15.7.
There is no CUDA and the last Intel-Mac PyTorch wheel is 2.2.2, so no generative video
model runs locally. Everything heavy goes to free remote GPUs.

```sh
cd ~/Developer/ugc-lab
/usr/local/bin/python3.12 -m venv .venv          # 3.12: kokoro-onnx needs <= 3.13
.venv/bin/pip install -r requirements.txt
mkdir -p models/kokoro                            # kokoro.onnx (310 MB) + voices.bin (27 MB)
# download from https://github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0)
cp .env.example .env && chmod 600 .env            # optional HF_TOKEN for 5 min/day ZeroGPU
```

ffmpeg/ffprobe come from Homebrew (`brew install ffmpeg`). This build lacks libass and
freetype, which is why captions are rendered with Pillow.

Nothing was installed globally. No ComfyUI, no model weights for Wan or MuseTalk.
