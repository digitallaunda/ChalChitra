# 05 Scene spec (proposal, untested)

Goal: one JSON file describes a reel. A generator turns it into a video-kit `film.html` (one paused GSAP timeline, 1080x1920, `window.__seek(t)`), then `tools/build.sh` renders it. [ours]

Why not an EDL: we have no raw footage to cut. EDLs (in/out points on source clips) fit footage editing. Our reels are composed from screenshots, text and generated clips. An EDL would only apply later if we add a host reel built from real recorded footage.

## Shape
```json
{
  "meta": { "title": "", "aspect": "9:16", "fps": 30, "music": "TECH", "voice": "en-IN-NeerjaNeural" },
  "scenes": [
    {
      "id": "s1",
      "dur": 3.0,
      "vo": "Spoken line, numbers written as they are spoken",
      "layers": [
        { "type": "image", "src": "assets/source1.png", "motion": "zoom_in", "highlight": { "box": [x, y, w, h], "at": 1.2 } },
        { "type": "caption", "style": "A", "words": "from_vo" },
        { "type": "badge", "text": "95K MEMBERS", "at": 1.0 },
        { "type": "broll", "src": "assets/b1.mp4", "from": 0, "to": 3 }
      ],
      "transition_out": "cut",
      "sfx": [ { "t": 0.0, "type": "whoosh" }, { "t": 1.2, "type": "pop" } ]
    }
  ]
}
```

## Open questions (UNVERIFIED)
- How `tools/words.sh` returns word timings, and whether `caption words:"from_vo"` can use it directly.
- Whether highlight boxes should be given by hand or detected automatically from the screenshot.
- Scene `dur` from the voice-over length versus fixed.
