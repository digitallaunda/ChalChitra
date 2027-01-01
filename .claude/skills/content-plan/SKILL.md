---
name: content-plan
description: Content plan of a ChalChitra IP. Use when an IP is created, when the user asks "kaunsi video banayein", "topics do", "content plan", before any new video is started (new.sh refuses a topic that is not planned), and when collecting reference reels for an IP. Covers pillars, the topic backlog with episode numbers, the IP's call to action, the two-list method for finding topics, and the reference board.
---

# Content plan: what this IP makes, in what order

Every IP has `plan.json` (tool: `python3 toolkit/video-kit/tools/plan.py`). It is not a brand file: it grows. `new.sh` refuses a video whose slug is not a planned topic, so planning comes before production.

## 1. Set it up once per IP (with the user)
```
plan.py init <project> <ip> --pillars "a;b;c" --cta none|follow|question|comment_keyword [--cta-keyword WORD --cta-asset "what we really send"]
```
- **Pillars**: 2-5 lasting themes the IP owns. Each should have a clear viewer and an everyday moment it belongs to (KB 19: triggers).
- **CTA**: one type per IP. `comment_keyword` only if the asset exists and someone will really send it; `script.py` then requires that keyword and that asset in every script and refuses any other promise.

## 2. Find topics: two lists, no overlap
Adapted from the user's dual-list research prompt. For one pillar, from real sources (the brand's own articles, our research folder, questions people really ask):
- **List A, topics**: what we know and could show (objective, no questions). Each needs a source we can fetch.
- **List B, viewer questions**: what this viewer is asking or deciding in his week (questions, in his words).
Up to 25 + 25 when the material is rich; fewer is fine, but say what is thin. Nothing may sit in both lists in different words.
A planned episode = **one A item that answers one B item**. Prefer pairs with inner remarkability (something in it breaks what he expects) and practical value he can use tomorrow (KB 19). Drop pairs with no source.

## 3. Add to the backlog
```
plan.py add <project> <ip> --title "..." --pillar "..." --question "the B item" [--slug s] [--source URL]
plan.py list <project> <ip>      plan.py check <project> <ip>
```
The tool numbers the episode and refuses a repeat (same slug, or a title or question that overlaps an earlier one by 60 % or more). `check` warns when a pillar is empty, one pillar holds most topics, or fewer than 3 planned topics remain. Show the user the backlog; the user decides the order.

## 4. Reference board (target 15 reels per IP)
```
plan.py ref <project> <ip> <url> --hook "its first spoken line" --format "list / screen-led / talking head ..." --why "what to learn"
```
Audio first: write down the first spoken line before judging the pictures. References are for study only, never for reuse (CLAUDE.md rule 4). No bulk downloads.

## 5. Language versions
One topic, several languages: `toolkit/video-kit/tools/langfork.sh <video_dir> en` makes `<slug>.en` with the same research. The hook and the script are written fresh in that language (both gates run again); never translated line by line. Pictures may be shared.
