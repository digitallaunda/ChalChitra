# 11 Repo audit (2026-11-29)

Eleven GitHub repos the user shared, checked for malware risk, prompt-injection risk and usefulness to our faceless reel machine (`video-kit`: HTML + GSAP + Chrome + ffmpeg). Nothing was installed or run.

## How they were checked
1. GitHub metadata: age, stars, owner account age, licence, last push.
2. Full file list: binaries (`.dll .exe .enc .bin .zip`), install/setup scripts, agent files (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `.mcp.json`, plugin configs).
3. Agent-facing files and scripts read in full through the GitHub API.
4. Four small repos (awesome-opus5-5-videos, opus-video-prompts, ClaudeAnimationBase, pixelfx) downloaded as text into `/tmp/repoaudit` and scanned for: injection phrases ("ignore previous instructions", "don't tell the user", "send ... key/token"), secrets paths (`~/.ssh`, keychain, `.env`), remote-exec (`curl | sh`, `| iex`, `base64 -d`, `eval`), zero-width and bidi characters, hidden HTML comments, `package.json` install hooks.

## Not checked
- Line-by-line code of the large repos (three.js, lemo-opuscar 3,950 files, video-shotcraft 1,228 files).
- npm/pip dependency trees.
Before running `npm install` or any setup script from these repos, review it first.

## Results

| Repo | Malware risk | Injection risk | Useful to us | Verdict |
|---|---|---|---|---|
| [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | None found. 18 files, MIT, no install hooks; `render.mjs` only spawns local ffmpeg and Chrome | None | **High.** p5.js + p5.brush cartoon character (Clawd), 31 acted emotions, renders with Chrome + ffmpeg like our kit. A zero-budget AI character | **Use** |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Low. `setup.sh` clones the repo, runs npm/pip into its own folder; `rm -rf` only on its own folder or lock | **Watch.** `CLAUDE.md` = `@AGENTS.md`, so a Claude session opened in that folder auto-loads instructions that steer the agent (e.g. "don't use AskUserQuestion"). Not malicious, but it takes effect | **High.** 99 film styles made in code, no video model. Fits: Caption News, Dark Tech Keynote, Data Storytelling, Swiss Motion Graphics, Whiteboard Explainer | **Read, borrow style prompts; do not run `setup.sh`.** Licence is NOASSERTION, so reusing its code is not clearly allowed |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Low. Apache-2.0. `gallery/fetch-media.sh` downloads only from the repo's own GitHub releases. `workbench` has an npm `prepare` hook that runs a local script (no remote download) | Low. `SKILL.md` (Chinese) includes a social-media publish module (Upload-Post API) that needs an API key and runs only on request | **High.** 124 shot recipe cards, beat sync, sound design. Built on Remotion | **Use as reference** (recipes into KB); install later |
| [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) | None. No code, prompts only | None. Zero-width chars found in 4 files are emoji joiners (U+200D) and Persian non-joiners (U+200C), normal text | Medium-high: prompt ideas. Somewhat promotional (Skillry) | **Use** (read only) |
| [joeseesun/opus-video-prompts](https://github.com/joeseesun/opus-video-prompts) | None. 20 files | None | Medium: 54 cases with copy-ready prompts (Chinese/English). No licence | **Use** (read only) |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | None. Since 2010, ~120K stars; `.bin` files are 3D model data | None | Already used in `video-kit` (`three-importmap.html`, `logo3d.js`) | **Use** |
| [librosa/librosa](https://github.com/librosa/librosa) | None | None | For beat sync; already installed in `~/.venvs/whisper` | **Use** |
| [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) | Low | Low. Its skill tells Claude to offer publishing on patch.gg and to install their CLI with `curl … \| sh` (after the user's OK). Promotional | Low, pixel-art style only | **Skip for now** |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Genuine, popular repo, but `install.ps1` runs a remote script (`irm … \| iex`) and the MCP lets the AI execute arbitrary Python inside Blender | Medium: MCP output flows straight into Claude's context | Not now, we don't use Blender | **Do not install** (for now) |
| [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) | None | None | No: React + physics; our kit is not React | **Skip** |
| [pmndrs/react-postprocessing](https://github.com/pmndrs/react-postprocessing) | None | None | No, same reason | **Skip** |

## Next steps proposed
1. Test ClaudeAnimationBase for an AI-character reel.
2. Pull 4-5 tech-news-friendly style prompts from lemo-opuscar and the shot recipes from video-shotcraft into the KB.

## General rules for future repos
- A repo with `CLAUDE.md`, `AGENTS.md` or `SKILL.md` gives instructions to Claude the moment it is opened or installed. Read those files before opening a session in the repo or installing the skill.
- Red flags (seen in the `CivilTarantula/instagram-bulk-downloader` case): random file names, `.dll`/`.enc` in a non-Windows tool, identical-size filler docs, a new account or a repo created in one day, no README.
- Never run `curl … | sh` or `irm … | iex` installers without reading the script.
