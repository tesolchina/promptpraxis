# anchors.md — node table, edge table, divergence table

**Scope (Step 1).** Section 1 Introduction: P1 p.1, P2 p.1–p.2, P3 p.2. Section 2 Literature review: P4 p.2, P5 p.2, P6 p.2, P7 p.2, P8 p.2–p.3, P9 p.3, P10 p.3, P11 p.3. Method begins after P11; hard stop at P11. Layout: single-column working text; zero paragraphs re-attached. Grain: one node per paragraph (11); the P1 counter-move is split into two sub-nodes per Template A, recorded as `¶1 → N1a + N1b`. No other merges or splits.

## Node table

| id | 类型 | 页码 | 锚句 (3–8 words, verbatim) | 状态 |
|---|---|---|---|---|
| N1 | territory ladder | p.1 | "embraced by diverse sectors of society" | verified |
| N1a | limitation (counter-move, P1) | p.1 | "inherent limitations such as opaque information processing" | verified |
| N1b | offset (counter-move, P1) | p.1 | "can offset some of these limitations" | verified |
| N2 | pivot to concern cluster | p.1–p.2 | "Chief among those concerns is that an overreliance on GenAI" | verified |
| N3 | declaration / niche | p.2 | "the present study examines a pedagogical model" | verified |
| N4 | survey: consensus how-to-use | p.2 | "not whether but how to use GenAI" | verified |
| N5 | survey: roles & feedback quality | p.2 | "serve versatile roles" | verified |
| N6 | gap: feedback engagement | p.2 | "does not reveal how students actually process or engage with feedback" | verified |
| N7 | survey: partial use; agency/voice/scaffolding | p.2 | "GenAI was partially implemented" | verified |
| N8 | survey: theory + emerging empirical integration | p.2–p.3 | "Additional theoretical knowledge came from Barrot" | verified |
| N9 | survey: three classroom interventions | p.3 | "guided by the ADDIE instructional design model" | verified |
| N10 | gap repeat: comprehensive long-term model | p.3 | "Relatively little attention has been paid to building a comprehensive" | verified |
| N11 | milestone: research question | p.3 | "How do students engage with the evolving instructional model" | verified |

**Node labels provenance.** N1, N2, N3, N4–N10 are template move labels (territory / pivot / declaration / survey / gap); the paragraphs do not name the moves out loud, so the labels themselves are `inferred` in provenance terms, but every node's page and anchor quote are `verified`. N11's object is the paper's own research question, `verified`.

## Edge table

| id | 从 → 到 | 关系 | 页码 | 过渡 / 最接近的句子 | 状态 |
|---|---|---|---|---|---|
| E1 | N1a → N1b | offsets | p.1 | "can offset some of these limitations" (offset clause names the relation) | verified |
| E2 | N1 → N2 | narrows; pivots to concern | p.1 | Connective "As such, GenAI-assisted L2 writing has emerged as a prominent area of inquiry" | verified |
| E3 | N2 → N3 | declares | p.2 | Demonstrative referring back: "Investigating these concerns" | verified |
| E4 | N3 → N4 | hands off to review | p.2 | No connective; topic adjacency only. Closest sentence: P3 "fully integrates ChatGPT into all stages of the writing process"; P4 "The advent of GenAI tools, such as ChatGPT" | inferred (dashed) |
| E5 | N4 → N5 | documents effects | p.2 | No connective; repeated noun phrase only: P4 "actual effects of GenAI on L2 writing", P5 "alleviate the cognitive and linguistic burden" | inferred (dashed) |
| E6 | N5 → N6 | documents, then however gap | p.2 | "As such, previous literature has documented the effects" + "However, since this line of evidence alone" | verified |
| E7 | N6 → N7 | pivots to second limitation | p.2 | Discourse marker: "Another point worth noting is that" | verified |
| E8 | N7 → N8 | continues theory survey | p.2 | Referring adjective: "Additional theoretical knowledge came from Barrot" | verified |
| E9 | N8 → N9 | exemplifies empirical studies | p.3 | Demonstrative: "One such study was guided by the ADDIE" | verified |
| E10 | N9 → N10 | summarizes studies | p.3 | Demonstrative: "Overall, these studies shed light on the ways" | verified |
| E11 | N10 → N11 | declares study against gap | p.3 | Sentence names the relation: "Adopting action research methodology, the present study" | verified |
| E12 | N4 → N11 | implicit landing | p.2 | Block ends "most research has continued to explore the actual effects"; the present study is not named | inferred (dashed) |
| E13 | N5 → N11 | implicit landing | p.2 | Block ends on Strobl's content-focused revisions; the study is not named | inferred (dashed) |
| E14 | N7 → N11 | implicit landing | p.2 | Block ends "more sustained, explicit, and systematic scaffolding seems necessary"; the study is not named | inferred (dashed) |
| E15 | N8 → N11 | implicit landing | p.3 | Block ends on the empirical integration body (Strobl; Tseng & Lin; Yan); the study is not named | inferred (dashed) |
| E16 | N9 → N11 | implicit landing | p.3 | Block ends on Strobl's reflecting/noticing/revising claim; the study is not named | inferred (dashed) |
| E17 | N6 → N10 | repeat gap (general form) | p.2 → p.3 | P6 feedback-engagement gap; P10 restates a comprehensive long-term model gap. No sentence links the two directly; closest: P10 "research involving long-term trial and error seems warranted" | inferred (dashed) |

**Milestone count (Step 5).** Edges reaching N11: E11, E12, E13, E14, E15, E16 = **6**. Edges not reaching N11: E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E17 = **11** (listed, not re-routed).

## Divergence table (narration vs page; seed not rewritten)

| # | Narration claim | What the page says | Verdict |
|---|---|---|---|
| D1 | ¶1 counter-move lists "opaque output, over-reliance" as limitations | P1 limitations: "opaque information processing, misinformation generation, restricted context, and apathetic interactions". Over-reliance appears in P2, not P1 | Divergence; anchor kept to P1 text |
| D2 | ¶2 "closes by declaring the study and its two contributions" | The declaration and two contributions are in P3 (p.2): "the present study examines a pedagogical model…"; P2 closes on Kubota's "formidable competitor" / "dictator" (p.1–p.2) | Divergence; declaration node placed at N3 (P3) |
| D3 | Concern cluster includes "expertise" | P2 cluster: overreliance → agency/identity, plagiarism risk, creativity/critical thinking/writing competence. No "expertise" concern is named | Unverified item; kept in this table, not asserted on the map |
| D4 | "The pedagogical model appears in paragraph 2" | The model is declared in P3 (p.2), one paragraph later than the narration says; early declaration itself is confirmed | Divergence in paragraph number; early-declaration move verified at N3 |
| D5 | "Each block … ends pointing at what is missing — scaffolding, feedback, voice, agency" | P4 ends on consensus/effects exploration; P5 ends on a finding (content-focused revisions); P8 ends on the empirical integration body; P9 ends on an engagement claim. Only N6, N7, N10 end on a missing line | Partial; four blocks do not end on a gap |
| D6 | "revising is where the model has to do its work" | P3 places the model across "planning, drafting, and revising"; no revising-specific claim is made | Inferred; not drawn as an edge |

## Ratios (Step 6)

- **Nodes:** 13 total — verified 13, inferred 0, unverified 0. Node verified ratio: **13/13 = 100.0%**.
- **Edges:** 17 total — verified 9, inferred 8, unverified 0. Edge verified ratio: **9/17 = 52.9%**.
- **Combined:** 30 items — verified 22, inferred 8, unverified 0. Overall verified ratio: **22/30 = 73.3%**.
- The map's edges rest partly on adjacency (E4, E5) and partly on implicit landings (E12–E16); per v1.1 this is a diagram that must say so, not a diagram of a fully explicit argument.
