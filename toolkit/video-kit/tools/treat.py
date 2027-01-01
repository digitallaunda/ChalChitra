#!/usr/bin/env python3
"""Print-style image treatments (numpy + ffmpeg only).   treat.py <in> <out.png> halftone|duotone|keyline
halftone: black dots on transparent, dot size by darkness (cell 10 px) · duotone: grey ramp between ink #1a1a1a and paper #f1e9d6, alpha kept ·
keyline: a 10 px white outline around a cut-out (needs transparency)."""
import sys, subprocess, json, numpy as np
src, dst, kind = sys.argv[1:4]
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', src], capture_output=True, text=True).stdout)['streams'][0]
w, h = p['width'], p['height']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True).stdout
im = np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32); rgb, al = im[..., :3], im[..., 3]
lum = rgb @ np.array([.299, .587, .114], np.float32)
if kind == 'halftone':
    c = 10; yy, xx = np.mgrid[0:h, 0:w]; cy, cx = (yy // c) * c + c / 2, (xx // c) * c + c / 2
    hh, ww = (h // c + 1), (w // c + 1); pad = np.pad(lum * (al / 255) + 255 * (1 - al / 255), ((0, hh * c - h), (0, ww * c - w)), constant_values=255)
    cell = pad.reshape(hh, c, ww, c).mean((1, 3)); dark = 1 - cell[yy // c, xx // c] / 255
    r = np.sqrt(dark) * c * 0.72; d = np.hypot(yy + .5 - cy, xx + .5 - cx)
    a = np.clip(r - d + .5, 0, 1) * 255 * (al > 8)
    out = np.dstack([np.full((h, w), 26.), np.full((h, w), 26.), np.full((h, w), 26.), a])
elif kind == 'duotone':
    t = (lum / 255)[..., None]; ink, paper = np.array([26, 26, 26.]), np.array([241, 233, 214.])
    out = np.dstack([ink + (paper - ink) * t, al])
elif kind == 'keyline':
    if al.min() > 250: sys.exit('keyline needs a cut-out (transparent background): run assets.py cutout first')
    k = 10; m = (al > 40).astype(np.float32); mp = np.pad(m, k); grow = m.copy()     # padded, so the outline never wraps round the edges
    for dy in range(-k, k + 1, 2):
        for dx in range(-k, k + 1, 2):
            if dx * dx + dy * dy <= k * k: grow = np.maximum(grow, mp[k + dy:k + dy + h, k + dx:k + dx + w])
    a = al / 255; out = np.dstack([rgb * a[..., None] + 255 * (1 - a[..., None]), np.maximum(al, grow * 255)])
else: sys.exit('kind: halftone | duotone | keyline')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-i', '-', dst], input=np.clip(out, 0, 255).astype(np.uint8).tobytes(), check=True)
