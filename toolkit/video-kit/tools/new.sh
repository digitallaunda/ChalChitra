#!/bin/bash
# Start a new video inside an IP:   tools/new.sh <project> <ip> <video>
# Creates ChalChitra/projects/<project>/<ip>/<video>/ wired to the kit AND to the IP's locked branding:
#   film.html comes from the IP's starter.html (links ../style.css, ../ip.js, project logo, tag, end card),
#   voice and music come from ip.json / brand.json (vo.py ip ..., build.sh ... ip). The logo is brand.json "logo", unless ip.json names
#   its own variant in "logo" (for example dark text for a light background).
# A project needs projects/<project>/brand.json; an IP needs ip.json + style.css + ip.js + starter.html (skill: ip-brand).
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "$KIT/../.." && pwd)"
[ -n "$3" ] || { echo "usage: $0 <project> <ip> <video>   (every video belongs to an IP; create the IP first with the ip-brand skill)"; exit 1; }
PR="$ROOT/projects/$1"; IP="$PR/$2"; P="$IP/$3"
[ -f "$PR/brand.json" ] || { echo "no $PR/brand.json: set up the project's branding first (ip-brand skill)"; exit 1; }
for f in ip.json style.css ip.js starter.html; do [ -f "$IP/$f" ] || { echo "IP '$2' is missing $f: set up the IP first (ip-brand skill)"; exit 1; }; done
python3 "$KIT/tools/plan.py" has "$1" "$2" "$3" || exit 1
[ -e "$P" ] && { echo "$P exists; refusing to overwrite"; exit 1; }
mkdir -p "$P"/{assets,vo,out,source}
ln -s "$KIT/node_modules" "$P/node_modules"
cp "$KIT/core/render.mjs" "$KIT/core/mix.mjs" "$KIT/lib/tik.js" "$KIT/lib/tik.css" "$KIT/lib/clip.js" "$P/"
python3 - "$PR/brand.json" "$IP/ip.json" "$IP/starter.html" "$P/film.html" <<'PY'
import sys, json
brand, ip = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
t = open(sys.argv[3], encoding='utf-8').read()
for k, v in {'TAG': f"{brand['tag']} · {ip['tag']}", 'TAGLINE': brand.get('tagline', ''), 'URL': brand.get('url', ''),
             'BRAND': brand['name'], 'LOGO': '../../' + ip.get('logo', brand['logo']), 'LOGO_ALT': brand.get('logo_alt', brand['name'])}.items():
    t = t.replace('{{' + k + '}}', v)
open(sys.argv[4], 'w', encoding='utf-8').write(t)
PY
echo "created $P  (project $1, IP $2)"
echo "next: hook-gate skill -> source/script.md + source/vo.txt -> vo.py ip source/vo.txt vo/ -> film.html -> build.sh film <s> ip '<vo json>'"
