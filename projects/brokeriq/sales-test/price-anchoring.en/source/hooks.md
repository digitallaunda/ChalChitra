DESIGNED-BY: hook-designer (fable 5.2), 2026-12-06

# Hooks: price-anchoring (English version)

Body shape: one fix for a pain the broker meets every week (buyer says the price is too high; fix = the order of the visit) → pain → twist, F01.

Language note: English only. No "lakh" / "crore" and no rupee figures in any spoken line or frame-0 text; no currency conversion.
Scenario note: F59 (Scenario 2: show the stated-budget unit first) conflicts with F2 / F23 / F26 (pricier unit first). Lines marked `S2 out` are true only if Scenario 2 stays out of the script. Lines marked `both` are true in both.

## List A (specifics)
| A# | item | facts row |
|---|---|---|
| A1 | Order of the visit: a pricier unit first, the unit you want to sell second | F2, F23, F54 |
| A2 | **Biggest number (speakable): the first unit is 30-50% pricier than the target**, same area, a real unit | F36 |
| A3 | The opening line for the first unit: "just for reference" | F37, F55 |
| A4 | The first price a buyer sees or hears becomes the anchor; everything after is compared against it | F1 |
| A5 | Do not push the first unit; let the buyer feel it is out of budget | F38 |
| A6 | Next to the pricier unit, the target feels affordable (the article's scene) | F29 |
| A7 | Even experienced real-estate agents were anchored by a listing price (1987) | F15, F17 |
| A8 | 1974 experiment: a random wheel number moved estimates (10 → 25%, 65 → 45%, medians) | F5, F6, F8 |
| A9 | The anchor must be a real unit; fake anchors are not OK | F3, F48, F49 |
| A10 | Before tomorrow's visit: prepare 3 anchors (price, time, area) | F53 |
| A11 | Costs zero, usable from day 1 | F45 |
| A12 | Rupee amounts in the scenes (not spoken in this version) | F22-F35 |

## List B (viewer questions)
7 real questions, all from `viewer_q` rows.
| B# | question in his words | facts row |
|---|---|---|
| B1 | The client says "the price is too high". What do I say now? | F68 |
| B2 | The client himself can't tell if the price is fair. How do I show him? | F69 |
| B3 | Is the budget a client tells me his real budget? | F70 |
| B4 | Why show a unit that's over his budget? He won't buy it. | F71 |
| B5 | I have a site visit tomorrow. Which unit do I show first? | F72 |
| B6 | Buying a home is emotional. Even when I explain the numbers, he doesn't compare on logic. | F73 |
| B7 | In a negotiation, do I name the first price or let the client go first? | F74 |

## Candidates
| # | frame id | spoken line | words | pair (A#, B#) | on-screen text | frame-0 visual | Fit | Clarity | Pull | Truth | Speech | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | F01 | Client says it's too expensive? Show a pricier unit first. | 10 | A1, B1 | "Too expensive"? | A buyer speech bubble "Too expensive" pops in and is pushed aside by a bigger unit card sliding in from the right | 2 | 2 | 2 | 2 | 2 | 10 |
| 2 | F01 | A unit over his budget? Show it first. Just for reference. | 11 | A3, B4 | Over budget? Show it first. | A budget line is drawn across the frame; a unit card rises above it and gets a "1st" tag stamped on | 2 | 2 | 2 | 2 | 2 | 10 |
| 3 | F01 | Buyer unsure the price is fair? Show a costlier one first. | 11 | A1, B2 | Is the price fair? | A lone price tag with a wobbling question mark; a second, larger tag drops in beside it | 2 | 2 | 1 | 2 | 2 | 9 |
| 4 | F04 | Stop leading with the unit you're selling. Show it second. | 10 | A1, B5 | Show it second | Two unit cards labelled 1 and 2 swap places; the "your unit" card lands on 2 | 2 | 2 | 2 | 2 | 2 | 10 |
| 5 | F21 | Buyers judge every price against the first one. | 8 | A4, B2 | The first price sticks | A row of price tags slides in; the first one drops an anchor and the others tilt toward it | 2 | 2 | 1 | 2 | 2 | 9 |
| 6 | F21 | The first unit you show isn't for selling. | 8 | A5, - | Unit 1: not for selling | A unit card with a "SELL" stamp coming down; the stamp is struck out as it lands | 2 | 2 | 2 | 2 | 1 | 9 |
| 7 | F20 | How much pricier should the first unit be? Thirty percent? Fifty? | 11 | A2, - | How much pricier? | Two unit cards side by side; a percent counter between them spins upward | 2 | 2 | 1 | 2 | 2 | 9 |
| 8 | F30 | This unit is just for reference. You sell the next one. | 11 | A3, - | Just for reference | A premium unit card fills the frame while a "JUST FOR REFERENCE" label is taped across it; the next card peeks in from the edge | 2 | 2 | 1 | 2 | 2 | 9 |
| 9 | F32 | On a site visit, which unit goes first? | 8 | A1, B5 | Which unit goes first? | Two unit cards shuffle positions around a blinking "1st" slot | 2 | 2 | 1 | 2 | 2 | 9 |
| 10 | F08 | Don't show your unit until he's seen a pricier one. | 10 | A1, B1 | Not yet. | A hand covers the "your unit" card while a larger card slides past it | 2 | 2 | 1 | 2 | 2 | 9 |
| 11 | F22 | Try this on your next visit: two units, pricier one first. | 11 | A1, B5 | Two units. This order. | Two unit cards drop into numbered slots, the bigger one into slot 1 | 2 | 2 | 1 | 2 | 1 | 8 |
| 12 | F14 | What if a pricier unit makes yours feel affordable? | 9 | A6, B1 | Pricier first? | A small price tag grows a big neighbour and visibly shrinks beside it | 2 | 2 | 1 | 1 | 2 | 8 |
| 13 | F26 | Can a price feel lower without a discount? | 8 | A6, B1 | No discount. Feels lower. | A price tag stays fixed while a taller tag rises next to it | 1 | 2 | 2 | 1 | 2 | 8 |
| 14 | F27 | Even experienced agents were swayed by a listing price. | 9 | A7, - | Even experienced agents | A listing sheet with the price line circled in red as it is drawn | 1 | 2 | 1 | 2 | 2 | 8 |
| 15 | F05 | You're showing your units in the wrong order. | 8 | A1, B5 | Wrong order | Cards 1 and 2 flash red, then start to swap | 1 | 2 | 1 | 1 | 2 | 7 |
| 16 | F03 | Site visit tomorrow? Plan the order of units first. | 9 | A1, B5 | Site visit tomorrow? | A calendar page flips to "tomorrow"; two unit cards wait unnumbered | 1 | 2 | 0 | 2 | 2 | 7 |
| 17 | F34 | Three anchors to prepare before tomorrow's site visit. | 8 | A10, B5 | 3 anchors | Three blank cards fan out and get numbered 1, 2, 3 | 1 | 1 | 1 | 2 | 2 | 7 |
| 18 | F29 | The unit you show just for reference. | 7 | A3, - | Just for reference | A unit card with a reference label swinging on a string | 1 | 2 | 1 | 2 | 1 | 7 |

Candidate 4 is the one English line that carries the Hindi version's idea.

## Top picks
| rank | spoken line | words | frame id | pair | on-screen text | frame-0 visual | score | script note |
|---|---|---|---|---|---|---|---|---|
| 1 | Client says it's too expensive? Show a pricier unit first. | 10 | F01 | A1, B1 | "Too expensive"? | A buyer speech bubble "Too expensive" pops in and is pushed aside by a bigger unit card sliding in from the right | 10 | Next line: a real pricier unit, shown briefly, then the unit you want to sell second (F3, F26, F54). S2 out: keep Scenario 2 (F59) out of the script. |
| 2 | A unit over his budget? Show it first. Just for reference. | 11 | F01 | A3, B4 | Over budget? Show it first. | A budget line is drawn across the frame; a unit card rises above it and gets a "1st" tag stamped on | 10 | Next line: do not push it, let him feel it is out of budget, then pivot to the target (F38, F39). S2 out. |
| 3 | Stop leading with the unit you're selling. Show it second. | 10 | F04 | A1, B5 | Show it second | Two unit cards labelled 1 and 2 swap places; the "your unit" card lands on 2 | 10 | Next line: what goes first, a real pricier unit (F2, F3). True in both scenarios; same idea as the Hindi version's hook. |
| 4 | The first unit you show isn't for selling. | 8 | F21 | A5, - | Unit 1: not for selling | A unit card with a "SELL" stamp coming down; the stamp is struck out as it lands | 9 | Next line: it is there to be seen, "just for reference", no pushing; the second unit is the one you sell (F37, F38, F54). True in both scenarios. |
| 5 | Buyers judge every price against the first one. | 8 | F21 | A4, B2 | The first price sticks | A row of price tags slides in; the first one drops an anchor and the others tilt toward it | 9 | Next line: so choose the first price he sees, a pricier real unit before your unit (F1, F2). True in both scenarios. |
| 6 | How much pricier should the first unit be? Thirty percent? Fifty? | 11 | F20 | A2, - | How much pricier? | Two unit cards side by side; a percent counter between them spins upward | 9 | Next line: the rule, 30-50% above the unit you want to sell, same area, a real unit (F36). S2 out. |
| 7 | This unit is just for reference. You sell the next one. | 11 | F30 | A3, - | Just for reference | A premium unit card fills the frame while a "JUST FOR REFERENCE" label is taped across it; the next card peeks in from the edge | 9 | Next line: why the first unit is on the tour at all, everything after is compared against it (F1). The premium unit must be on screen at frame 0. True in both scenarios. |

## Round 2 (after the judge)

New candidates only. The 4 survivors and the optional swap in `hooks_judge.md` are not repeated or reworded, and their pairs (A1/B5, A1/B1, A2/-, A6/-) are not reused.
Speech-time limits used: two-part ≤ 9 words, one-part ≤ 7 words.
List changes after the judge: B1 now cites F22 / F25 (not F68). B3 and B7 are not used. B2 and B6 are not used (no short line). New row A13 below. `S2 out` = true only if Scenario 2 (F59) stays out of the script.

| A# | item | facts row |
|---|---|---|
| A13 | The cost of the mistake: he is shown the unit at his budget, walks the whole site, says "too expensive" and leaves; a different unit should have gone first | F22, F23 |

### Round 2 candidates
| # | frame id | spoken line | words | pair (A#, B#) | on-screen text | frame-0 visual | Fit | Clarity | Pull | Truth | Speech | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | F01 | 'Too expensive' after the tour? Blame the first unit. | 9 | A13, B1 | "Too expensive"? Blame unit 1 | A site-visit route with numbered stops; the buyer marker is already walking out at the last stop under a "Too expensive" bubble while a red ring closes around stop 1 | 2 | 2 | 2 | 2 | 1 | 9 |
| R2 | F32 | Why show a unit buyers can't afford? | 7 | A5, B4 | Why show this one? | A budget line across the frame; a unit card is already rising well above it and the question mark swings on it | 1 | 2 | 2 | 2 | 2 | 9 |
| R3 | F03 | Site visit tomorrow? A free answer to 'too expensive'. | 9 | A11, B5 | Tomorrow. Costs nothing. | A calendar page is flipping to "Tomorrow"; a "Too expensive" bubble sits on the visit card and a "Costs nothing" stamp is coming down on it | 1 | 2 | 2 | 2 | 2 | 9 |
| R4 | F32 | 'Too expensive' compared to what? | 5 | A4, B1 | Compared to what? | One unit card alone with a "Too expensive" bubble; an empty dashed slot beside it is already pulsing | 1 | 2 | 2 | 2 | 2 | 9 |
| R5 | F07 | Fake comparisons can cost you your reputation. | 7 | A9, - | Fake comparison = lost reputation | A comparison card with a "FAKE" stamp landing on it; a row of five rating stars is already draining one by one | 1 | 2 | 1 | 2 | 2 | 8 |
| R6 | F04 | Stop pushing the premium unit. Just show it. | 8 | A5, - | Show it. Don't push. | A premium unit card with a "SELL" arrow pressing on it; the arrow is already pulling back | 1 | 2 | 1 | 1 | 2 | 7 |
| R7 | F01 | Premium unit? Say 'just for reference'. Stop there. | 8 | A3, - | "Just for reference" | A premium card with a speech bubble typing "just for reference", then a full stop dropping in | 1 | 1 | 1 | 2 | 1 | 6 |
| R8 | F31 | Whole site shown. Buyer gone. Why? | 6 | A13, - | Whole site. Buyer gone. | The route's stops tick off one by one while the buyer marker is already leaving the frame | 1 | 2 | 1 | 2 | 1 | 7 |
| R9 | F08 | Comparison unit? Don't show it unless it's real. | 8 | A9, - | Real units only | Two comparison cards; one is already flickering out as a dotted outline | 1 | 2 | 1 | 2 | 2 | 8 |
| R10 | F26 | Can 'too expensive' be fixed for free? | 7 | A11, B1 | Fixed for free? | A "Too expensive" bubble with a blank price sticker spinning beside it | 1 | 2 | 1 | 1 | 2 | 7 |
| R11 | F22 | Try it tomorrow: one extra unit, zero cost. | 8 | A11, B5 | One extra unit. Zero cost. | A two-stop route; a third stop is already being drawn in | 1 | 1 | 1 | 2 | 1 | 6 |
| R12 | F14 | What if 'too expensive' isn't about the price? | 8 | A4, B1 | Not about the price? | A price tag with a "Too expensive" bubble; the tag is already fading while the bubble stays | 1 | 2 | 2 | 1 | 2 | 8 |
| R13 | F29 | The cost of a fake anchor. | 6 | A9, - | The cost of faking it | A "FAKE" stamp landing on a comparison card | 1 | 1 | 1 | 2 | 1 | 6 |

Not top picks: R6 (the source never says brokers push the premium unit), R10 ("fixed" promises an outcome), R12 (8 words for a one-part line; "isn't about the price" is stronger than F1), R7 / R11 / R13 (not clear in one hearing), R8 (pain with no twist), R9 (same pair as R5).

### Round 2 top picks
| rank | spoken line | words | frame id | pair | on-screen text | frame-0 visual | score | script note |
|---|---|---|---|---|---|---|---|---|
| 1 | 'Too expensive' after the tour? Blame the first unit. | 9 | F01 | A13, B1 (F22, F23 / F22, F25) | "Too expensive"? Blame unit 1 | A site-visit route with numbered stops; the buyer marker is already walking out at the last stop under a "Too expensive" bubble while a red ring closes around stop 1 | 9 | Next line plays the scene with no figures: he names a budget, you open with the unit at that budget, he walks the whole site, says "too expensive" and leaves (F22). Then what should have gone first (F23), with the rule: a real unit, same area, 30-50% above the one you are selling (F36, F3). S2 out. |
| 2 | Why show a unit buyers can't afford? | 7 | F32 | A5, B4 (F38 / F71) | Why show this one? | A budget line across the frame; a unit card is already rising well above it and the question mark swings on it | 9 | Next line answers it: so he feels it is out of budget; shown briefly, "just for reference", no push (F26, F37, F38). Then the unit you are selling, which now feels affordable, played as a scene (F28, F29). The unit must be real (F3). S2 out. |
| 3 | Site visit tomorrow? A free answer to 'too expensive'. | 9 | F03 | A11, B5 (F45 / F72) | Tomorrow. Costs nothing. | A calendar page is flipping to "Tomorrow"; a "Too expensive" bubble sits on the visit card and a "Costs nothing" stamp is coming down on it | 9 | Next line names the answer: the order of the visit, a real unit 30-50% above yours first, yours second (F54, F36, F3). Say "costs nothing" and "from day one" (F45); never a rupee sign or figure. No close-rate or conversion claim (Not usable). S2 out. |
| 4 | 'Too expensive' compared to what? | 5 | F32 | A4, B1 (F1 / F22, F25) | Compared to what? | One unit card alone with a "Too expensive" bubble; an empty dashed slot beside it is already pulsing | 9 | Next line: compared to the first price he saw; everything after is judged against it (F1). Then: so choose that first price, a real unit 30-50% above yours, then yours (F36, F3, F54). VO reads "too expensive" as a quote. S2 out. |
| 5 | Fake comparisons can cost you your reputation. | 7 | F07 | A9, - (F48, F49) | Fake comparison = lost reputation | A comparison card with a "FAKE" stamp landing on it; a row of five rating stars is already draining one by one | 8 | Next line: the comparison that is fine, a real unit on sale in the same area, 30-50% above yours, shown first (F3, F36, F54). The script must give the real-unit rule a full beat and keep "can" (F49: short-term deal possible, long-term reputation ruined, complaints possible). No invented case of a broker punished. |

Checks: frames F01, F32 (x2), F03, F07 = 4. F01 x1; no F02, F04, F14, F20. No pair repeats; no A item in more than one pick; B1 appears twice with different A items. First words: 'Too (x2), Why, Site, Fake. No line ends in a negative command. All five still lead to the same one fix (the order of the visit); ranks 1 and 4 enter through the same buyer quote, so send at most one of them with the survivors' F01 line.
