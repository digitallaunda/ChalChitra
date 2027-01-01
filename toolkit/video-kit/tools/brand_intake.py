#!/usr/bin/env python3
"""Brand intake: read a brand's public site and draft what a project needs.   brand_intake.py <url> <out_dir>
Writes <out_dir>/intake.md (name, tagline, colours by frequency, fonts, logo candidates, tone sample) and downloads logo
candidates to <out_dir>/logos/. It is a DRAFT for the user to confirm; nothing here becomes branding until
`brand.py new-project` is run with the logo the user approved. Prefer the SVG logo; a raster logo should be >= 512 px wide.
No browser tools; plain HTTP only (a page that needs JavaScript gives little: ask the user for the brand kit instead)."""
import sys, os, re, html, subprocess, collections, urllib.parse as up
url, out = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(os.path.join(out, 'logos'), exist_ok=True)
def get(u, binary=False):
    r = subprocess.run(['curl', '-sL', '--max-time', '30', '-A', 'Mozilla/5.0', u], capture_output=True)
    return r.stdout if binary else r.stdout.decode('utf-8', 'ignore')
t = get(url)
if len(t) < 500: sys.exit('page gave almost nothing (blocked or needs JavaScript): ask the user for the brand kit')
meta = lambda k: html.unescape((re.search(r'<meta[^>]+(?:name|property)=["\']' + k + r'["\'][^>]+content=["\']([^"\']*)', t, re.I) or [0, ''])[1])
title = html.unescape(re.sub(r'\s+', ' ', (re.search(r'<title[^>]*>(.*?)</title>', t, re.S) or [0, ''])[1])).strip()
css = ' '.join(re.findall(r'<style[^>]*>(.*?)</style>', t, re.S)) + ' ' + ' '.join(re.findall(r'style="([^"]*)"', t))
for href in re.findall(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)', t, re.I)[:6]: css += ' ' + get(up.urljoin(url, href))
cols = collections.Counter()
for h in re.findall(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', css):
    h = h.lower(); cols['#' + (''.join(c * 2 for c in h) if len(h) == 3 else h)] += 1
fonts = collections.Counter(f.strip(' \'"') for fam in re.findall(r'font-family\s*:\s*([^;}]+)', css) for f in fam.split(',')[:1])
gf = re.findall(r'fonts\.googleapis\.com/css2?\?family=([^"\'&]+)', t)
cands = []
for rel in ('icon', 'apple-touch-icon', 'mask-icon'): cands += re.findall(r'<link[^>]+rel=["\'][^"\']*' + rel + r'[^"\']*["\'][^>]+href=["\']([^"\']+)', t, re.I)
cands += [m for m in re.findall(r'<img[^>]+src=["\']([^"\']+)["\'][^>]*>', t, re.I) if re.search(r'logo|brand', m, re.I)]
cands += [s for tag, s in re.findall(r'(<img[^>]+(?:alt|class|id)=["\'][^"\']*logo[^"\']*["\'][^>]*)src=["\']([^"\']+)', t, re.I)]
if meta('og:image'): cands.append(meta('og:image'))
rows, seen = [], set()
for c in cands:
    u = up.urljoin(url, c)
    if u in seen or u.startswith('data:'): continue
    seen.add(u); name = re.sub(r'[^A-Za-z0-9._-]', '_', os.path.basename(up.urlparse(u).path))[:60] or 'logo'
    p = os.path.join(out, 'logos', f'{len(rows) + 1}_{name}'); b = get(u, True)
    if len(b) < 100: continue
    open(p, 'wb').write(b)
    dim = 'vector' if p.lower().endswith('.svg') else ' x '.join(re.findall(r'pixel(?:Width|Height): (\d+)', subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', p], capture_output=True, text=True).stdout)) or '?'
    rows.append((os.path.relpath(p, out), dim, u))
inline_svg = len(re.findall(r'<svg', t))
body = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style|svg|noscript)[\s\S]*?</\1>', ' ', t))); body = re.sub(r'\s+', ' ', body)
open(os.path.join(out, 'intake.md'), 'w', encoding='utf-8').write(f"""# Brand intake (DRAFT, confirm every line with the user): {url}
- Name (from the title): {title}
- Description / tagline: {meta('description') or meta('og:description') or '-'}
- Site name: {meta('og:site_name') or '-'} · theme colour: {meta('theme-color') or '-'}

## Colours in the site's CSS (most used first; pick brand colours with the user, ignore greys)
{chr(10).join(f'- `{c}` used {n}x' for c, n in cols.most_common(14)) or '- none found'}

## Fonts
{chr(10).join(f'- {f} ({n}x)' for f, n in fonts.most_common(6)) or '- none found'}
- Google Fonts loaded: {', '.join(up.unquote(g) for g in gf) or '-'}

## Logo candidates (downloaded to logos/)
{chr(10).join(f'- `{p}` · {d} · {u}' for p, d, u in rows) or '- none found'}
- Inline `<svg>` blocks on the page: {inline_svg} (a vector logo may be one of them)
Rule: use the brand's real file, never redraw. Prefer SVG; raster needs >= 512 px width. If nothing here is good enough, ask the user for the logo file.

## Tone sample (first words of the page)
> {body[:600]}

## To decide with the user
name · tag (short, caps) · tagline · url as shown on the end card · audience · voice (hindi | english | record) · logo file
Then: `brand.py new-project <slug> --name ... --logo <file> --tagline ... --url ... --audience ... --voice ...`
""")
print(f'wrote {out}/intake.md: {len(cols)} colours, {len(fonts)} fonts, {len(rows)} logo candidates')
