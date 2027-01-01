---
name: publish
description: Getting an approved ChalChitra film ready to post and onto the calendar. Use after the quality gate passed and the user approved the film, when the user asks for captions, hashtags, titles or post copy, an export for Instagram / Facebook / YouTube, a posting schedule, or "publish", "post kar do", "schedule kar do". Uploading is not built yet; this skill covers everything before it and says so.
---

# Publish: package → post copy → the user's OK → calendar

Tool: `python3 toolkit/video-kit/tools/publish.py`. **Nothing is uploaded by anything in this repo yet.** The upload tool needs the user's own Meta app (Instagram / Facebook publishing permission) and Google Cloud project (YouTube Data API); until those exist, the last real step here is `dry-run`.

## Rules
1. Only a film that passed all three layers of the quality gate can be packaged (`prep` runs the same checks as `deliver.sh`).
2. Nothing is scheduled without the user's OK for that exact package (film + post copy): `publish.py ok <video> "<their words>"`, run only on their word. If the film or the copy changes, the OK is void.
3. Post copy obeys the same truth rules as the video: every number is in the facts sheet, no banned claim words, the disclaimer for the topic type, only the IP's CTA, credit for every cc-by asset.
4. Tokens and keys never go in the repo, chat, logs, memory or the KB. When the upload tool is built they live in `~/.config/chalchitra/`, placed there by the user.
5. Free only: any hosting an upload API needs must stay inside a free tier or be approved by the user first.

## Steps
1. `publish.py post-init <video>` → write `source/post.json` from the approved script: Instagram / Facebook caption (first line = the video's promise, 125 characters or fewer; 2-4 short lines; the IP's CTA; 3-8 hashtags), YouTube title (70 characters or fewer) and description. In the video's language; one line the viewer could forward (KB 19).
2. `publish.py check <video>` until it passes.
3. `publish.py prep <video> [--cover <seconds>]` → `deliver/<project>/<ip>/<slug>/` with the film named `<project>-<ip>-e<NN>-<slug>[-<lang>]-v<K>.mp4`, `cover.jpg`, `post.json`, the QA and rights reports. Other shapes: `reformat.sh <video> 4x5|1x1|16x9`.
4. Show the user the film, the cover and the post copy. On their yes: `publish.py ok <video> "<their words>"`.
5. Calendar, once per project with the user: `publish.py schedule-init <project> --tz Asia/Kolkata`, `publish.py cadence <project> <ip> --days ... --time ... --platforms ...`. Then `publish.py slot <video>` gives the package the next free slot; `publish.py calendar <project>` shows the queue.
6. `publish.py dry-run <project>` prints exactly what the next upload would send.

## Not built (needs the user's accounts)
Upload and scheduling through the platform APIs, token storage and refresh, the publish log with post IDs and a "is it live" check, pulling views / saves / shares back for the learning loop, quota tracking. The limits in `check` are ours and on the safe side; read each platform's current API documentation before building the upload tool, and review any third-party client before running it (CLAUDE.md rule 5).
