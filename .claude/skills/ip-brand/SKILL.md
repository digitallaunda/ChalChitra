---
name: ip-brand
description: Project and IP branding for ChalChitra. Use when creating a new project (brand/channel) or a new IP (series) inside a project, when starting any video (every video belongs to a project + IP), or when the user asks to change design style, colours, fonts, voice, music or branding. Branding is set once, approved by the user, locked, and inherited by every video in that IP.
---

> Added 2026-11-30: **Brand intake** for a new brand: `tools/brand_intake.py <url> <out_dir>` drafts name, tagline, colours, fonts and logo candidates from the public site for the user to confirm (prefer an SVG logo; raster at least 512 px). **New project** also gets `compliance.json` (disclaimers, banned claim words): edit it with the user. **IP data spec**: an IP cannot be locked until the user has confirmed its `data.json` (`brand.py confirm-data <project> <ip>`, only after their OK). **Content plan**: `plan.py init` for every IP (skill `content-plan`). **Character**: `ip.json` `"character"` is `none` unless the user adds a host to the IP; a film that brings one in fails the brand check. **New look**: `brand.py new-preset <name> --from <preset> --look "..."`, edit its five files, `brand.py preset-check <name>` (rules + proof image), show the user before any IP uses it. **Updating the runtime of an existing IP** (for example to get measured caption times): only on the user's request: unlock, copy the preset's `ip.js`, proof, lock.

# IP branding: set once, lock, inherit

User's rule (2026-11-29): **the branding is consistent, the video is not.** A viewer should know in one second which brand and which series a video belongs to, while every episode stays fresh. Never turn an IP into a fixed template.

```
projects/<project>/
  brand.json  brand/logo.png          project level: name, tag, tagline, URL, logo, default voice, audience
  <ip>/
    ip.json                           IP level: look, fonts, music, voice override, captions, "locked"
    style.css                         colours (CSS variables), fonts, tag, headline, captions, end card, shared pieces
    ip.js                             captions, end card, finish layer, the IP's standard moves
    starter.html                      what every new episode starts from
    STYLE.md                          always-the-same vs free-per-episode, and the rules
    scenes/                           reusable pieces, grows with each episode
    <video>/                          an episode (film.html links ../style.css and ../ip.js)
```
Working example: `projects/brokeriq/` + IP `realtyindex` (Vox paper collage).

## A. New project (once per brand/channel)
1. Ask the user only what the brand's own site cannot answer: name, tagline, URL, audience + language, default voice (`hindi` / `english` / `record`, KB 14).
2. Get the **real logo file** from the brand (their site or the user). Never redraw a logo.
3. `python3 toolkit/video-kit/tools/brand.py new-project <slug> --name "..." --logo <file> --tagline "..." --url ... --audience "..." --voice hindi`

## B. New IP (as many as needed; minutes each)
1. Agree with the user in one line each: IP name, what it covers, which preset look, accent colour(s), music, voice only if different from the project's.
   `brand.py presets` lists the looks and the colour variables each one accepts.
2. `brand.py new-ip <project> <slug> --name "..." --preset <preset> --about "..." [--color var=#hex ...] [--music A|B|LUX|TECH] [--voice ...]`
   Brand colours come from the brand's site or the user, never invented.
3. `brand.py proof <project> <slug>` → show the user `<ip>/proof.png` (first frame + end card).
4. Changes wanted? Edit the IP's `style.css` / `ip.json` while it is still open, run `proof` again.
5. User says OK → `brand.py lock <project> <slug>` (and `brand.py lock <project>` once the project itself is approved).
`brand.py list` shows every project and IP with its lock state.

### Design the IP to spread (KB 19, from Contagious)
Decide these with the user while the IP is still open, and write them into the IP's `STYLE.md`:
- **Signature cue** (Public): one rare, ownable visual or sound device that appears in every episode, and the brand tag inside the frame at all times (a forwarded reel travels without the profile).
- **Habitat** (Triggers): the everyday cue or day this series belongs to, repeated every episode.
- **What the viewer gets to show** (Social currency): numbered facts, a scorecard, a test or a level he can use in front of a client.
- **Recurring story device** (Stories): something that carries the lesson each time and cannot be told without it.
Rotate formats over time; keep the principles. No fake scarcity, no paid sharing.

### A look that no preset covers
Build it once as a new preset in `toolkit/video-kit/ip-presets/<name>/` (`style.css` with all colours as `:root` variables, `ip.js` with `IP.timing/captions/endcard/finish` + the look's moves, `starter.html`, `STYLE.md`, `ip.json`), by copying the closest preset. Prove it with a throwaway project, then use it for the IP. Presets today: `paper-collage`, `dark-data`.

## C. New video in an IP
```
toolkit/video-kit/tools/new.sh <project> <ip> <video>      # film.html arrives branded
# hook-gate skill -> source/script.md, source/vo.txt
~/.venvs/tts/bin/python toolkit/video-kit/tools/vo.py ip source/vo.txt vo/     # the IP's locked voice
toolkit/video-kit/tools/build.sh film <seconds> ip '<vo json>'                  # the IP's music; runs the brand check first
```
Read the IP's `STYLE.md` before writing `film.html`. Write only the episode's beats. Colours via `var(--...)`, fonts via the IP's variables, pieces from `scenes/` when they fit; add good new pieces to `scenes/`.

## Enforcement (do not work around it)
- `.claude/hooks/brand-guard.sh` (PreToolUse Write|Edit): blocks edits to locked brand files, and blocks `film.html` content with colours or fonts outside the IP or without the IP wiring.
- `build.sh` runs `tools/brand.py check` and refuses to render a video that breaks the IP.
- `new.sh` refuses to create a video outside an IP.
- A branding change happens only on the user's explicit request: unlock (`"locked": false`), change, show stills, lock again. Note the change and date in the IP's `STYLE.md`.

Older videos directly under `projects/brokeriq/<video>/` predate this system and are not checked.
