# 16 BrokerIQ: what it is, its data, and how Parallel was used

Read-only review on 2026-11-29 of: `~/DataOpps/Master-Data-AI/02-Real-Estate-Products/BrokerIQ` (12 docx, only 3 distinct), `~/ProjectKart/BrokerIQ` (only a stray LOG_BOOK and one image), and, because that log says the project moved, `~/ResearchPad/BrokerIQ` plus its memory notes. Nothing was copied or changed there.

## What BrokerIQ is (two things with one name)
1. **The product idea** `[seed docs]`: a tool that tells a broker, before they spend time on a project, whether it is worth it. Seven sections: Fundamental Opportunity Evaluation, Growth Indicators, Competitive Market Analysis, Opportunity Scorecard, Horizon-alignment Fundamentals, Builder Reputation Scorecard, Sales Strategy Framework. Output in Hinglish that "every broker can understand". Writing rule from the prompt doc: Context → Key Findings → Simple Reasoning ("a 15-year-old can follow") → Conclusion and why it matters.
2. **The content hub** mzzi.in/brokeriq (374 Hinglish guides) that our first reels used.
Sharper framing from the later research `[researchpad memory]`: the broker's decision is an earnings equation, (demand ÷ competing brokers) × ticket × net brokerage − payout risk − reputation risk; a verdict plus money math beats a 50-metric dashboard; "verification > coverage: a hallucinated red flag is a defamation and trust risk".

## Data sources that worked for BrokerIQ research `[researchpad: parallel-data-sourcing-spike, Axon case study]`
| Source | Gives | Our tier |
|---|---|---|
| State RERA project pages (UP RERA, MahaRERA) and RERA aggregators | promoter (legal SPV), registration, completion date, extensions, complaints; MahaRERA also booked/sold inventory | 2 (official) / 3 (aggregators) |
| ICRA / CRISIL rating rationales (public PDFs) | % sold, unsold inventory, collections, debt, for rated SPVs only | 3 |
| Authority pages (e.g. Noida Authority dues, registry freeze) | locality-level risk invisible in project data | 2 |
| Ready reckoner / circle rates, IGRS registered deeds | registered vs asking price gap | 2 |
| Portals: MagicBricks, Housing, SquareYards, NoBroker (99acres only via cache, captcha live) | listings, resale vs builder price, quarterly price tables | 3, noisy: "never show raw" |
| Builder's own sites | claims, offers, push signals | 1 for "the builder says", never as verified fact |
| Meta Ad Library | active ads per builder/broker | 3 |
Not public: channel-partner brokerage %, real discounts, payout timeliness.
Known traps: brand ≠ legal promoter (track both); inconsistent counts between sources; a court order naming a builder as applicant read as insolvency. Rule there: numbers from deterministic sources with citations, the LLM only for narrative.
Reusable method: the 8-number pricing template (asking ÷ ready reckoner, local median, peer set, anchor benchmark, registered deeds, taluka news scan, land-law eligibility, scheme flags) and the evidence layout: `sources.md` (URL, what was found, snapshot file) + `evidence/raw` + `evidence/readable`.

## How Parallel was used there
`parallel-cli` (installed at `/opt/homebrew/bin/parallel-cli`, org login) as the **research layer for the open web**: `search` for portal and news queries, `extract`/`fetch` for clean page text (it reaches pages that block plain fetching, and has a cache that sometimes holds captcha-walled pages), `enrich` for structured fields, hard-question probes; `monitor` was noted as a fit for alerts (new complaint, extension, price cut). Every output was saved as evidence. It cannot drive government ASP.NET portals. Spend recorded: about $0.15, $0.04 and $0.19 per session from a prepaid balance (about $19.6 left on 2026-10-29).

## For ChalChitra
- **Free route (current):** `tools/fetch.py` + WebSearch. Works for plain pages (mzzi.in), fails on JavaScript or captcha pages.
- **Parallel route:** fills exactly that gap; `findall` / `monitor` could feed topic backlogs per IP. **Decision (user, 2026-11-29): backup only, the free route always first; existing credits may be used, never a top-up.** Balance checked the same day: $0.00, so it is unavailable for now and not wired into `fetch.py`.
- **BrokerIQ research as a source:** the Axon case study and spikes are tier-1 material we own; an IP such as RealtyIndex can use them through `fetch.py file:///...`, with the same exact-phrase rule. Client or builder names stay out of this KB; a video that names a builder with a negative claim needs the user's explicit OK (defamation risk noted in their own research).
- The seven BrokerIQ sections and the earnings equation are ready-made **content pillars** for BrokerIQ IPs (see `docs/SOP-TODO.md` B1).
