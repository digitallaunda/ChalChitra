"""Caption and overlay cards rendered as transparent PNGs with Pillow.

This machine's ffmpeg build has no libass/freetype (no `subtitles`/`drawtext`
filters), so text is rasterised here and composited with ffmpeg `overlay`
using enable='between(t,a,b)'. Every card is checked against the safe zone.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def _font(cfg: dict, size: int):
    for p in cfg["captions"]["font_candidates"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def group_words(words, max_words: int, max_gap: float = 0.6):
    """[(w,s,e)] -> [(text, start, end)] cards of <= max_words, split on pauses."""
    cards, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or w[1] - cur[-1][2] > max_gap):
            cards.append(cur); cur = []
        cur.append(w)
    if cur:
        cards.append(cur)
    # Don't leave a lone word on its own card: fold it into the previous card when the
    # speech is continuous (allows one extra word on that card).
    merged = []
    for c in cards:
        if len(c) == 1 and merged and c[0][1] - merged[-1][-1][2] <= max_gap and len(merged[-1]) <= max_words:
            merged[-1] = merged[-1] + c
        else:
            merged.append(c)
    cards = merged
    out = []
    for i, c in enumerate(cards):
        end = c[-1][2]
        if i + 1 < len(cards):                           # hold until the next card, max 0.4s gap
            end = min(cards[i + 1][0][1], end + 0.4)
        out.append((" ".join(x[0] for x in c), c[0][1], end))
    return out


def _wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines


def render_card(text: str, cfg: dict, out: Path, *, size=None, y_center=None, fill=None,
                box: str | None = None) -> dict:
    W, H = cfg["output"]["width"], cfg["output"]["height"]
    sz = cfg["safe_zone"]
    cap = cfg["captions"]
    font = _font(cfg, size or cap["size"])
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    max_w = W - sz["left"] - sz["right"] - 40
    lines = _wrap(d, text, font, max_w)
    lh = int((size or cap["size"]) * 1.2)
    y0 = (y_center or cap["y_center"]) - lh * len(lines) // 2
    cx = sz["left"] + (W - sz["left"] - sz["right"]) // 2
    bbox_all = None
    for i, line in enumerate(lines):
        y = y0 + i * lh
        bb = d.textbbox((cx, y), line, font=font, anchor="ma", stroke_width=cap["stroke_width"])
        if box:
            d.rounded_rectangle((bb[0] - 24, bb[1] - 12, bb[2] + 24, bb[3] + 12), 18, fill=box)
        d.text((cx, y), line, font=font, anchor="ma", fill=fill or cap["fill"],
               stroke_width=0 if box else cap["stroke_width"], stroke_fill=cap["stroke"])
        bbox_all = bb if bbox_all is None else (min(bbox_all[0], bb[0]), min(bbox_all[1], bb[1]),
                                                max(bbox_all[2], bb[2]), max(bbox_all[3], bb[3]))
    im.save(out)
    inside = (bbox_all[0] >= sz["left"] - 30 and bbox_all[2] <= W - sz["right"] + 30
              and bbox_all[1] >= sz["top"] and bbox_all[3] <= H - sz["bottom"])
    return {"path": str(out), "bbox": bbox_all, "in_safe_zone": inside, "lines": len(lines)}


def render_label(text: str, cfg: dict, out: Path) -> dict:
    """Small top-left pill for the AI / ad disclosure."""
    W, H = cfg["output"]["width"], cfg["output"]["height"]
    sz = cfg["safe_zone"]
    font = _font(cfg, cfg["disclosure"]["size"])
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, y = sz["left"], sz["top"]
    bb = d.textbbox((x + 22, y + 12), text, font=font)
    d.rounded_rectangle((x, y, bb[2] + 22, bb[3] + 14), 16, fill=(0, 0, 0, 150))
    d.text((x + 22, y + 12), text, font=font, fill=(255, 255, 255, 235))
    im.save(out)
    return {"path": str(out)}
