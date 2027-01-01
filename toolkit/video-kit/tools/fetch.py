#!/usr/bin/env python3
"""Save one web page as a source for a video (no browser tools).   fetch.py <url> <video_dir> --tier 1|2|3|4 [--note "..."] [--licence "..."]
Writes source/S<n>.md (readable text, URL + date header), source/raw/S<n>.html, and adds an entry to source/sources.json.
Source tiers (skill research-intake):  1 = the brand's own content · 2 = official / government / regulator data ·
3 = established news, research papers, company filings · 4 = anything else on the web (ideas only, never a fact).
For a file the user supplied instead of a URL: fetch.py file:///abs/path <video_dir> --tier N"""
import sys, os, re, json, html, subprocess, datetime
url, vdir = sys.argv[1], os.path.abspath(sys.argv[2])
args = sys.argv[3:]; tier = int(args[args.index('--tier') + 1]) if '--tier' in args else None
note = args[args.index('--note') + 1] if '--note' in args else ''
LIC = {1: "brand's own content: free to use for this brand", 2: 'official / public record: facts may be cited, name the authority', 3: 'copyrighted: facts only, in our own words; a quote stays under 25 words with the source named', 4: 'ideas only: no facts, no quotes'}
licence = args[args.index('--licence') + 1] if '--licence' in args else None
if tier not in (1, 2, 3, 4): sys.exit('--tier 1|2|3|4 is required (1 brand, 2 official, 3 news/research, 4 other = ideas only)')
src = os.path.join(vdir, 'source'); os.makedirs(os.path.join(src, 'raw'), exist_ok=True)
reg = os.path.join(src, 'sources.json'); S = json.load(open(reg)) if os.path.isfile(reg) else []
if any(s['url'] == url for s in S): sys.exit('already saved as ' + next(s['id'] for s in S if s['url'] == url))
sid = f'S{len(S) + 1}'; raw = os.path.join(src, 'raw', sid + '.html')
r = subprocess.run(['curl', '-sL', '--max-time', '40', '-A', 'Mozilla/5.0', '-o', raw, '-w', '%{http_code}', url], capture_output=True, text=True)
if not url.startswith('file://') and r.stdout.strip() != '200': sys.exit(f'fetch failed: HTTP {r.stdout.strip()} for {url}')
t = open(raw, encoding='utf-8', errors='ignore').read()
title = html.unescape(re.sub(r'\s+', ' ', (re.search(r'<title[^>]*>(.*?)</title>', t, re.S) or [0, ''])[1])).strip()
m = re.search(r'<article.*?</article>', t, re.S) or re.search(r'<main.*?</main>', t, re.S)
b = m.group(0) if m else t
b = re.sub(r'<(script|style|svg|noscript)[\s\S]*?</\1>', '', b)
b = re.sub(r'<h[1-4][^>]*>', '\n## ', b); b = re.sub(r'<li[^>]*>', '\n- ', b); b = re.sub(r'<(p|tr|br|div)[^>]*>', '\n', b); b = re.sub(r'</t[dh]>', ' | ', b)
b = html.unescape(re.sub(r'<[^>]+>', '', b)); b = re.sub(r'[ \t]+', ' ', b); b = re.sub(r'\n\s*\n+', '\n', b).strip()
today = str(datetime.date.today())
open(os.path.join(src, sid + '.md'), 'w', encoding='utf-8').write(f'Source {sid} · tier {tier} · {url}\nTitle: {title}\nFetched: {today}\n\n{b}\n')
S.append({'id': sid, 'url': url, 'title': title, 'tier': tier, 'fetched': today, 'file': f'source/{sid}.md', 'words': len(b.split()), 'note': note, 'licence': licence or LIC[tier]})
json.dump(S, open(reg, 'w'), indent=2, ensure_ascii=False)
print(f'{sid} saved: tier {tier}, {len(b.split())} words, "{title[:70]}"')
if len(b.split()) < 150: print('WARNING: very little text. The page may need JavaScript or blocks bots; ask the user for the text or a file.')
