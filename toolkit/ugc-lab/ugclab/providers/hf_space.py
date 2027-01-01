"""Remote generation through a public Hugging Face Space (gradio_client).

Disabled until a Space is configured in config/providers.yaml with:
  enabled: true, space: owner/name, api_name, verified_terms: <date + note>
It uploads the beat's inputs (prompt, and a product/creator image if the Space
takes one) to Hugging Face, so it also needs `allow_upload: true` in the
project brief (client-data rule). ZeroGPU Spaces bill nothing, but draw on the
caller's daily GPU quota; this adapter never touches paid endpoints.
"""
from __future__ import annotations

import shutil
from pathlib import Path

from . import Preflight, Provider


class HFSpace(Provider):
    name = "hf_space"
    kinds = {"creator", "lifestyle", "product"}

    def __init__(self, cfg: dict, pcfg: dict | None = None, brief=None):
        super().__init__(cfg)
        self.p = pcfg or {}
        self.brief = brief

    def preflight(self) -> Preflight:
        if not self.p.get("enabled"):
            return Preflight(False, None, True, "huggingface.co", "disabled in config/providers.yaml")
        if not self.p.get("verified_terms"):
            return Preflight(False, None, True, "huggingface.co", "space terms/quota not verified yet")
        if self.brief is not None and not (self.brief.get("data_sharing") or {}).get("allow_upload"):
            return Preflight(False, 0.0, True, "huggingface.co",
                             "brief.data_sharing.allow_upload is false: client assets may not leave the machine")
        try:
            import gradio_client  # noqa: F401
        except ImportError:
            return Preflight(False, 0.0, True, "huggingface.co", "pip install gradio_client")
        return Preflight(True, 0.0, True, "huggingface.co",
                         f"{self.p['space']} (ZeroGPU quota applies: {self.p.get('quota_note','see docs')})")

    def generate(self, beat: dict, project_dir: Path, out: Path) -> Path:
        from gradio_client import Client, handle_file
        client = Client(self.p["space"], token=__import__("os").environ.get("HF_TOKEN") or None,
                        verbose=False)

        def fill(v):
            if v == "{prompt}":
                return beat["visual"].get("prompt") or beat.get("line", "")
            if v == "{image}":
                return handle_file(str(project_dir / beat["visual"]["image"]))
            if v == "{duration}":
                return min(float(beat["duration"]), float(self.p.get("max_seconds", beat["duration"])))
            return v
        kwargs = {k: fill(v) for k, v in (self.p.get("kwargs") or {}).items()}
        res = client.predict(**kwargs, api_name=self.p["api_name"])
        path = res[0] if isinstance(res, (list, tuple)) else res
        if isinstance(path, dict):
            path = path.get("video") or path.get("path")
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, out)
        return out
