# Anchors — arm-c

Reader stance: L2 writing researcher (agency, identity & textual ownership, intertextuality).
Method: intro-mapper v1.1. Grain: one node per paragraph; no merges (each paragraph ends on a distinct point; P3 and P11 are kept separate as a two-pass declaration, not merged).
Labels: `verified` = anchor phrase directly states the move/relation; `inferred` = implied, dashed edge; `unverified` = no anchor found (none here).

## Node table

| id | type | page | anchor phrase (3–8 words) | status |
|---|---|---|---|---|
| N1 | territory + internal limitation/offset | p.1 | "embraced by diverse sectors of society" | verified |
| N2 | pivot to concern (agency, identity, plagiarism) | p.1–p.2 | "undermine students' sense of agency and identity" | verified |
| N3 | declaration: integrated model, AI-literacy contribution | p.2 | "a pedagogical model that fully integrates ChatGPT" | verified |
| N4 | survey: consensus on how to use GenAI | p.2 | "not whether but how to use GenAI" | verified |
| N5 | survey: feedback quality, gains, uptake | p.2 | "versatile roles" / "high level of student uptake" | verified |
| N6 | gap: engagement/processing side unexamined | p.2 | "how students actually process or engage with feedback" | verified |
| N7 | gap + theory: partial implementation; voice, agency, intertextuality, appropriation, scaffolding | p.2 | "maintain student writers' agency and authenticity" | verified |
| N8 | survey: theory proposals vs emerging empirical work | p.2–p.3 | "Beyond these theoretical discussions" | verified |
| N9 | survey: empirical classroom cases | p.3 | "One such study was guided by the ADDIE" | verified |
| N10 | gap repeat: no comprehensive long-term model | p.3 | "Relatively little attention has been paid to" | verified |
| N11 | milestone: action-research model; RQ on engagement | p.3 | "How do students engage with the evolving instructional model" | verified |

## Edge table

| id | from → to | relation word | page | anchor phrase | status |
|---|---|---|---|---|---|
| E0 | N1 → N1 (internal) | limitation offset by strengths | p.1 | "can offset some of these limitations" | verified |
| E1 | N1 → N2 | pivots from adoption to concern | p.1 | "As such, GenAI-assisted L2 writing has emerged" | verified |
| E2 | N2 → N3 | concern motivates declaration | p.2 | "Investigating these concerns and aiming to advance" | verified |
| E3 | N3 → N4 | section hand-off; adjacency only | p.2 | no connective; P3 closes on "students' AI literacy", P4 opens "The advent of GenAI tools" | inferred (dashed) |
| E4 | N4 → N5 | documents claimed educational value | p.2 | "Due to GenAI's inherent generative, conversational features" | inferred (dashed) |
| E5 | N5 → N6 | closes effects line, opens engagement gap | p.2 | "As such, previous literature has documented" / "However" | verified |
| E6 | N6 → N7 | opens second, implementation-depth gap | p.2 | "Another point worth noting is that" | verified |
| E7 | N7 → N8 | continues theoretical-proposal thread | p.2 | "Additional theoretical knowledge came from Barrot" | verified |
| E8 | N8 → N9 | demonstrative pick-up of empirical list | p.3 | "One such study" | verified |
| E9 | N9 → N10 | closes case block, restates gap | p.3 | "Overall, these studies shed light" | verified |
| E10 | N10 → N11 | present study answers stated gap | p.3 | "Adopting action research methodology, the present study" | verified |
| E11 | N7 → N11 | implicit landing: agency/scaffolding need on P11 model | p.2 → p.3 | "maintain student writers' agency and authenticity" → "fosters student agency and autonomy" | inferred (dashed) |
| E12 | N6 → N11 | implicit landing: engagement gap on RQ verb | p.2 → p.3 | "how students actually process or engage" → "How do students engage" | inferred (dashed) |
| E13 | N2 → N11 | implicit landing: early concern returns in P11 aim | p.2 → p.3 | "sense of agency and identity" → "student agency and autonomy" | inferred (dashed) |
| E14 | N3 → N11 | two-pass: model and design re-declared | p.2 → p.3 | "Grounded in action research methodology" → "Adopting action research methodology" | verified |

## Milestone accounting (Step 5)

- Milestone node: N11 (research question, p.3).
- Edges reaching N11: E10, E11, E12, E13, E14 (5).
- Edges not reaching N11: E0, E1, E2, E3, E4, E5, E6, E7, E8, E9 (10).

## Ratios

- Nodes: 11 total, verified 11, inferred 0, unverified 0 → node verified ratio **11/11 = 100%**.
- Edges: 15 total, verified 10, inferred 5, unverified 0 → edge verified ratio **10/15 = 66.7%**.
- Combined: 26 items, verified 21 → overall verified ratio **21/26 = 80.8%**; inferred 5/26 = 19.2%; unverified 0/26 = 0%.
- Note: the five inferred edges are three implicit review-to-study landings (E11–E13) and two weak section/topic hand-offs (E3, E4); no edge rests on an unverified anchor.
