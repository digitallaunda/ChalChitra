---
name: production
description: Production rules for a ChalChitra video after the script is approved: voice (Hindi, English, a human recording), captions, images and their licences, scene design, motion, sound, render, other formats. Use when generating voiceover, timing captions, adding any image or outside file, writing film.html beats, choosing eases and durations, adding sound cues, building or re-building a film, or making 4:5, 1:1 or 16:9 versions.
---

# Production: from an approved script to a film that passes the gate

Order: voice → captions → assets → film.html → stills → build → `qa-gate`. Every rule below has a check in `qa.py`; fix the film, never the check.

## Voice
- `vo.py ip source/vo.txt vo/` uses the voice locked in the IP. `vo.txt` comes from `script.py vo`; never edit it by hand (the gate compares it to the script).
- **Hindi** (Edge Madhur): Hindi words in Devanagari, trade words as brokers say them in Latin, numbers as spoken words, pause marks ` | ` 0.22 s and ` || ` 0.55 s. **English**: `vo.py english` (Chatterbox, about a minute per line; its audio carries an inaudible AI watermark).
- **Recording** (`vo.py record source/vo.txt vo/ --take take.m4a`): quiet room, phone 15 cm from the mouth, read the lines in order, **stay silent 2 full seconds between lines**, keep any pause inside a line under 1 s, one take. Check every split file against its line; re-record a wrong one alone.
- The gate transcribes every line (Whisper): invented or missing words block, a line that sounds unlike its script is flagged. The user still judges pronunciation by ear.

## Captions
- `~/.venvs/whisper/bin/python toolkit/video-kit/tools/captions.py <video> [--lang en]` listens to the voice files and writes `source/captions.json` with real word times. Paste its `CAP` and `CAPT` into film.html and call `IP.captions(CAP, S, LEN, CAPT)`.
- Caption text comes from the script. When the spoken spelling is not what should be read ("twelve hundred" vs "1200", Devanagari vs Roman), write `source/cap.txt`, one line per VO line; the user sees it in the review form.
- At most 6 words per caption phrase; caption style comes from the IP.

## Images and other outside files
- Everything that is not our own drawing in HTML goes through `assets.py add <video> <file> --source ... --licence ...` (own, brand, cc0, public-domain, cc-by with author, unsplash, pexels, pixabay). Paid stock, unknown origin and "found online" are refused. No remote URLs in film.html.
- `assets.py cutout` (subject cut-out, on-device), `assets.py treat ... halftone|duotone|keyline` (print looks for paper-collage). Derived files inherit the licence.
- Study reels and the user's books are never assets.

## Scene design (one beat = one scene)
- Something is already moving at frame 0, and the hook text is fully readable by 0.5 s.
- One idea per beat: 16 words on screen at most, including labels. The text on screen changes at least every 5 s. No frozen picture for 2.5 s (the end card may hold).
- Text never sits on a busy picture without a plate; contrast 3:1 or better. Keep text inside the safe zone (top 220, bottom 1500, right 1000).
- Every word on screen comes from the approved script (VO, on-screen or visual column), the facts sheet or the brand. Dated data shows its date.
- Reuse: a piece that worked goes to the IP's `scenes/`; never repeat another episode's opening or hero picture (the gate compares key frames and hook lines).
- Never restyle the IP in film.html: colours and fonts only through the IP's variables.

## Motion (`tik.js` motion set, from measured pro films: `toolkit/video-kit/refs/DIGEST.md`)
- Entries land, exits leave: `softLand` for most entries, `snapSettle` for the hero and the CTA, `accelExit` for every exit (never an ease-out on an exit; cut while it is still moving).
- Springs: `wordRise`, `popIn`, `letterDrop` with `duration: SPR.<name>`. `overshoot` and `anticip` for one accent per scene at most.
- Durations: `M.move` 0.40 s, `M.fade` 0.20 s, `M.exit` 0.40 s, `M.snap` 0.08 s; for calm explainer pacing multiply moves by `M.calm`, never slow a snap.
- Stagger: `M.stagger.parts` .02, `.chips` .035, `.list` .055, `.counted` .12 (only 2-4 items); a whole wave stays under 0.6 s.
- Numbers count up in discrete steps and land on the spoken word.

## Sound
- Music is the IP's style (`build.sh ... ip`). One sound cue per visual event, placed on the event; at least one cue in every beat; never more than 4 inside one second; gain at or below 1.
- A short silence before the payoff is allowed: `MUTE='[[a,b]]'`.

## Render and build
- `build.sh film <seconds> ip '<vo json>'`, one build at a time (it holds a lock). It renders in segments: after a crash, run the same command again and it resumes.
- A film that exists is never overwritten: the old one moves to `out/versions/film_v<N>.mp4` with its QA folder. A film over 50 MB is re-encoded automatically.
- Look at stills (t = 0, 0.5 and each beat) before a full build.

## Many films, and keeping them current
- Several films ready at once: `buildq.py add <video> ...` then `buildq.py run` builds them one after another, each followed by `qa.py`; it reads each film's own duration and voice timings, resumes an interrupted build, and never approves or delivers anything.
- After a change to the toolkit or a preset: `brand.py drift` lists IPs whose `ip.js` or starter is older than their preset and videos holding older kit files. An unbuilt video: `brand.py refresh-video <video>`. An IP: `brand.py refresh <project> <ip>` works only on an unlocked IP, so a locked one needs the user's request first. A film already approved stays as it was built.
- Disk: `clean.py` reports per video; `clean.py --do` removes only render leftovers that can be made again.

## Other shapes and lengths
- Length classes are set in the script's `target_seconds`: 15 (12-22 s, 3-6 beats), 30 (24-36 s, 4-8 beats), 45-60 (30-58 s, 5-10 beats).
- `reformat.sh <video> 4x5|1x1|16x9` works only on a film the user approved: 4:5 is a crop of the safe zone; 1:1 and 16:9 put that crop over a blurred copy.
