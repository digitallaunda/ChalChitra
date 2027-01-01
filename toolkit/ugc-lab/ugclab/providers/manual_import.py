"""Use clips generated elsewhere (e.g. a free Colab/Kaggle notebook run by the user).

Drop a file named after the beat id into projects/<p>/generated/incoming/
(e.g. hook.mp4). It is conformed to the project's resolution, fps and beat length.
Nothing is uploaded anywhere by this provider.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from . import Preflight, Provider


class ManualImport(Provider):
    name = "manual_import"
    kinds = {"creator", "product", "lifestyle"}

    def preflight(self) -> Preflight:
        return Preflight(True, 0.0, False, None, "uses files the user placed in generated/incoming/")

    def find(self, beat: dict, project_dir: Path) -> Path | None:
        inc = project_dir / "generated" / "incoming"
        for ext in (".mp4", ".mov", ".webm"):
            p = inc / f"{beat['id']}{ext}"
            if p.exists():
                return p
        return None

    def generate(self, beat: dict, project_dir: Path, out: Path) -> Path:
        src = self.find(beat, project_dir)
        if not src:
            raise FileNotFoundError(f"no incoming clip for beat '{beat['id']}' in generated/incoming/")
        o = self.cfg["output"]
        W, H, fps = o["width"], o["height"], o["fps"]
        # Fill 9:16 by scaling + centre crop; hold the last frame if the clip is short.
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},"
              f"tpad=stop_mode=clone:stop_duration={beat['duration']},trim=duration={beat['duration']},"
              f"setpts=PTS-STARTPTS,format=yuv420p")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, "-an",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", str(out)], check=True)
        return out
