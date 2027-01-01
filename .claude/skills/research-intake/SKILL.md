---
name: research-intake
description: Research and facts for a ChalChitra video. Use at the start of every video, before the hook gate and the script: picking the topic's sources, saving them, and building source/facts.md. Also use when defining what data an IP needs (data.json) or when a number or claim has no source.
---

# Research intake: sources → facts sheet → everything else

Order for every video: **research → hook gate → script → voice → film → quality gate.** Nothing downstream may contain a number, name or claim that is not in `source/facts.md`.

## What each IP needs: `<ip>/data.json`
Created by `brand.py new-ip` with two default fields; edit it with the user before the IP is locked (it is locked with the IP).
`fields` (key, label, `required`, `needs_date`), `allowed_tiers`, `min_sources_for_tier3_numbers`, `topic_sources` (where this IP's topics usually come from). Example: `projects/brokeriq/realtyindex/data.json` (location, rate with date, connectivity, driver, who, risk).

## Source tiers
| Tier | What | Use |
|---|---|---|
| 1 | The brand's own content (its site, its documents, what the user gives us) | Facts, as the brand states them |
| 2 | Official: government, regulator (RERA), authority pages, court / statute text | Facts |
| 3 | Established news, research papers, company filings | Facts; a **number** needs 2 independent sources |
| 4 | Everything else: blogs, forums, social posts, competitor content, AI answers | Ideas only, never a fact |
Never: a statistic with no named origin ("90% of brokers..."), a number rounded or merged by us, a quote we tidied up. If the brand's own article gives a claim with no source, we may quote it as the brand's claim ("as quoted") or list it under "Not usable"; the user decides.

## Steps
1. Spawn the `researcher` agent (Agent tool, `subagent_type: "researcher"`) with the video folder, the topic and any URLs from the user. Or do the same steps yourself for a single known article:
2. `python3 toolkit/video-kit/tools/fetch.py <url> <video_dir> --tier N` for every source (saves `source/S<n>.md`, the raw page and `sources.json`). No browser tools.
3. `python3 toolkit/video-kit/tools/facts.py init <video_dir>` and fill `source/facts.md`: `| F1 | field | fact as we will say it | "exact phrase from the source" | S1 | as of |`.
   Two kinds of rows (the two-list rule): **facts** the video has (required fields, `extra`) and **viewer questions** (`viewer_q`, 5-8): what the viewer already asks or says in his week, in his words, each with the exact source phrase that describes that situation. No overlap between the two, no invented questions; fewer than 3 is reported as a gap. For BrokerIQ, our own research folder is a good tier-1 source of real broker questions.
4. `python3 toolkit/video-kit/tools/facts.py check <video_dir>` → `facts ok` writes `source/facts.ok`.
5. Tell the user in 3 lines: the strongest facts, what is missing, what is "not usable".

## Licences and quoted claims
- `fetch.py` writes a licence note per source (by tier; override with `--licence`). Facts are free to restate in our own words; a quote from a copyrighted source stays under 25 words with the source named. The gate blocks 12 or more words in a row copied from a tier 3-4 source, and any source without a licence note.
- A claim from the brand that we could not verify may be used only as a `quoted` row; the script must then say whose claim it is.
- Images and other files are not research: they go through `assets.py` (skill `production`).

## Enforcement
- `hook-gate-guard.sh`: in an IP video, `source/script.md`, `source/vo.txt` and `film.html` are blocked until `facts.ok` matches the current `facts.md`. Changing the sheet means running the check again.
- `qa.py` FACTS: every number on screen and in captions must be in the facts sheet.
- Data that goes stale (rates, prices): the fact carries an as-of date, and the video shows it on screen.

## BrokerIQ projects
Known sources, traps and the evidence layout are in `Research/KnowledgeBase/16-brokeriq-data-and-parallel.md`. Our own BrokerIQ research (`~/ResearchPad/BrokerIQ`) can be a tier-1 source via `fetch.py file:///...`. Naming a builder with a negative claim needs the user's explicit OK.

## Pages that plain fetching cannot read
Order (user's rule, 2026-11-29): **free first, Parallel only as backup.**
1. `fetch.py` + WebSearch. 2. Another free source for the same fact (official page, the brand's own page, a file from the user).
3. Only if those fail and the fact is needed: `parallel-cli extract <url> --full-content` (prepaid credits, the user allowed using the existing balance). Check `parallel-cli balance get` first; never run `balance add` or any top-up. Save the output as a source like any other (text file + `sources.json`, same tier rules) and say in the report that Parallel was used and why.
Balance was $0.00 on 2026-11-29, so step 3 is unavailable until the user adds credit; the `fetch.py` fallback will be wired and tested then.

## Not covered yet
Licence to reuse third-party data or quotes commercially, per-IP content plans and topic backlogs, reference-reel collection. See `docs/SOP-TODO.md` B1, B7, B8.
