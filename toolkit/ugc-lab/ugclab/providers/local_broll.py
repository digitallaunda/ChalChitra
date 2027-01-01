"""Product B-roll from the client's real photos, fully local and free.

Slow push-in / pan over a blurred, colour-matched background so any photo
aspect ratio fills 9:16 without cropping the product. This keeps the product's
real colour, proportions, packaging and logo exactly as photographed, which is
why product close-ups never go through a generative model by default.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from . import Preflight, Provider

MOVES = {
    # zoompan expressions: (zoom, x, y) evaluated per output frame `on`
    "push_in":  ("1+0.0009*on", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    "pull_out": ("1.12-0.0009*on", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    "pan_up":   ("1.08", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/{n})"),
}


class LocalBroll(Provider):
    name = "local_broll"
    kinds = {"product", "lifestyle"}

    def preflight(self) -> Preflight:
        return Preflight(True, 0.0, False, None, "local ffmpeg, product photos only")

    def generate(self, beat: dict, project_dir: Path, out: Path, move: str | None = None) -> Path:
        o = self.cfg["output"]
        W, H, fps = o["width"], o["height"], o["fps"]
        img = project_dir / beat["visual"]["image"]
        n = max(1, round(beat["duration"] * fps))
        mv = move or ("push_in" if beat["shot"] == "product" else "pan_up")
        z, x, y = (s.replace("{n}", str(n)) for s in MOVES[mv])
        # Compose one still at 2x (blurred photo background + the photo fitted on top,
        # never cropped), then animate the composite. 2x keeps zoompan from jittering.
        W2, H2 = W * 2, H * 2
        # Photos already composed for 9:16 fill the frame; anything else is fitted
        # (never cropped) over a blurred copy of itself.
        from PIL import Image
        with Image.open(img) as im:
            ar = im.width / im.height
        fit = (W2, H2) if abs(ar - W / H) < 0.03 else (int(W2 * 0.94), int(H2 * 0.78))
        graph = (
            f"[0:v]split[a][b];"
            f"[a]scale={W2}:{H2}:force_original_aspect_ratio=increase,crop={W2}:{H2},"
            f"gblur=sigma=80,eq=brightness=-0.06:saturation=0.9[bg];"
            f"[b]scale={fit[0]}:{fit[1]}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,"
            f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={fps},"
            f"scale=out_range=tv,format=yuv420p[v]"
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps), "-i", str(img),
                        "-filter_complex", graph, "-map", "[v]", "-frames:v", str(n), "-r", str(fps),
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-an", str(out)], check=True)
        return out
