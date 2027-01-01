"""End card: brand colour background, product photo, CTA text. Local and free."""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from . import Preflight, Provider
from ..captions import _font, _wrap


class Endcard(Provider):
    name = "endcard"
    kinds = {"endcard"}

    def __init__(self, cfg: dict, brief=None):
        super().__init__(cfg)
        self.brief = brief

    def preflight(self) -> Preflight:
        return Preflight(True, 0.0, False, None, "local Pillow + ffmpeg")

    def generate(self, beat: dict, project_dir: Path, out: Path) -> Path:
        o = self.cfg["output"]
        W, H, fps = o["width"], o["height"], o["fps"]
        b = self.brief
        colours = (b.get("brand_assets") or {}).get("colours") or ["#141418", "#FFFFFF"]
        bg = Image.new("RGB", (W, H), colours[0])
        img_rel = beat["visual"].get("image") or b["product_images"][0]
        src = Image.open(project_dir / img_rel)
        cutout = src.mode == "RGBA" and src.getextrema()[-1][0] < 255
        prod = src.convert("RGBA" if cutout else "RGB")
        prod.thumbnail((int(W * (0.86 if cutout else 0.7)), int(H * 0.42)))
        if cutout:
            mask = prod.getchannel("A")
        else:
            mask = Image.new("L", prod.size, 0)
            ImageDraw.Draw(mask).rounded_rectangle((0, 0, *prod.size), 36, fill=255)
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        px, py = (W - prod.width) // 2, int(H * 0.3)
        if cutout:
            ImageDraw.Draw(shadow).ellipse((px + 40, py + prod.height - 30, px + prod.width - 40, py + prod.height + 30),
                                           fill=(0, 0, 0, 110))
        else:
            ImageDraw.Draw(shadow).rounded_rectangle((px + 10, py + 24, px + prod.width + 10, py + prod.height + 24),
                                                     36, fill=(0, 0, 0, 120))
        bg.paste(shadow.filter(ImageFilter.GaussianBlur(24)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(24)))
        bg.paste(prod.convert("RGB"), (px, py), mask)
        logo = (b.get("brand_assets") or {}).get("logo")
        if logo:
            lg = Image.open(project_dir / logo).convert("RGBA")
            lg.thumbnail((int(W * 0.45), 180))
            bg.paste(lg, ((W - lg.width) // 2, self.cfg["safe_zone"]["top"]), lg)
        d = ImageDraw.Draw(bg)
        font = _font(self.cfg, 66)
        lines = _wrap(d, b["cta"], font, W - 240)
        y = py + prod.height + 90
        accent = colours[1] if len(colours) > 1 else "#FFFFFF"
        for ln in lines:
            d.text((W // 2, y), ln, font=font, fill=accent, anchor="ma")
            y += 84
        still = out.with_suffix(".png")
        out.parent.mkdir(parents=True, exist_ok=True)
        bg.save(still)
        n = max(1, round(beat["duration"] * fps))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps), "-i", str(still),
                        "-vf", f"zoompan=z='1+0.0004*on':d={n}:s={W}x{H}:fps={fps},scale=out_range=tv,format=yuv420p",
                        "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-an", str(out)],
                       check=True)
        return out
