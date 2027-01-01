# Learning log: every rejection becomes a check or a rule

Rule (quality gate, layer 3): when the user rejects something, it is logged here with `review.py reject`, and it stays open (TODO) until
`review.py learned <n> "<what now prevents it>" <file>` points at the tool or skill that holds the new check or rule. `doctor.py` fails while any entry is open.
The path in the last column must exist.

| # | date | what the user rejected | what it became | where |
|---|---|---|---|---|
| 1 | 2026-11-29 | Voice: Hindi pronunciation and pauses wrong | Devanagari on hi-IN voices, lexicon, pause marks, Whisper check of every line in the gate | `toolkit/video-kit/tools/qa.py` |
| 2 | 2026-11-29 | Hooks average, clever but not relatable | Hook gate: Fable-only writer, independent judge, user picks from at least 5 | `.claude/skills/hook-gate/SKILL.md` |
| 3 | 2026-11-29 | Hook selection reasoning weak | The writer never judges its own work; the judge's verdicts reach the user | `.claude/agents/hook-judge.md` |
| 4 | 2026-11-29 | Videos did not look like one brand | Branding locked per IP, brand check before every build, guard on brand files | `toolkit/video-kit/tools/brand.py` |
| 5 | 2026-11-29 | Layout bugs in test films (overlaps, text over dots) | Layout audit: off-frame, safe zone, overlap, contrast, crowding | `toolkit/video-kit/tools/qa_layout.mjs` |
| 6 | 2026-11-29 | "Pain? then fix." forced on every topic | Hook shape chosen from the video's body; backtest of 39 real reels | `.claude/skills/hook-craft/SKILL.md` |
| 7 | 2026-11-29 | A hook promised an outcome the source did not support | Truth column checked by the judge against the facts sheet; viewer questions only from sources | `.claude/agents/hook-judge.md` |
| 8 | 2026-11-29 | Paid tools suggested | Free-only rule; guard blocks paid AI hosts; asset licences limited to free ones | `toolkit/video-kit/tools/assets.py` |
