# Anchors — `arm-d-andy`

- **Run classification:** With `intro-mapper` v1.1 skill, without Simon's narration or existing comparison maps (repackaged without rerun from [`entries/entry-03/independent-ai-run/`](../../independent-ai-run/README.md)).
- **Source paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Scope & grain (Step 1–2):** `1. Introduction` (`P1–P3`, pp. 1–2) and `2. Literature review` (`P4–P11`, pp. 2–3), stopping strictly before `3. Method` on p. 3. Single-column layout; 2 cross-page paragraph re-attachments (`¶2` pp. 1–2; `¶8` pp. 2–3); 0 uncertain boundaries; 0 merges (`11 paragraphs = 11 nodes`).

---

## Caption & Scope Flag (`¶1–¶3` Local Narrowing vs `¶1–¶11` Two-Pass)

- **Audit finding on original captions:** In [`entries/entry-03/independent-ai-run/map-01-introduction.md`](../../independent-ai-run/map-01-introduction.md), the section map was titled *"Introduction Vertical Map (`two-pass`, Pass 1)"*, and edge `I-E3` was labeled `"As such: emerges as inquiry"` in Mermaid (while `evidence-table.md` noted `"Narrows/pivots from L2 writing benefits to inquiry & concerns"`). The original map caption did **not** explicitly distinguish:
  1. **Local narrowing across `¶1–¶3` (Pass 1):** `P1` narrows from general ChatGPT adoption in education to L2 writing discourse offset, `P2` pivots to L2 writing concerns (agency, identity, plagiarism, creativity), and `P3` declares the present full-process classroom model.
  2. **Global `two-pass` structure across `¶1–¶11`:** The study model is previewed/declared early in `P3` (p. 2, no RQ), then re-derived across `P4–P10` (`2. Literature review`) before re-declaration and Research Question statement at Milestone `P11` (p. 3).
- **Package handling:** The graph topology, node labels, edge labels, and verification statuses in `arm-d-andy/` remain identical to the original run (zero reruns, zero new edges); the scope distinction is made explicit in the headers/captions of `map.mmd`, `map-01-introduction.mmd`, `map-02-literature-review.mmd`, and `output.md`.

---

## Node Table (`P1–P11`)

| ID | Section | Claim / Move | Page | Anchor Quote (3–8 words, verbatim) | Status | Provenance / Layout Notes |
|---|---|---|---|---|---|---|
| **P1** | Intro | ChatGPT embraced for education/L2 writing with limits/offset | p. 1 | `"embraced by diverse sectors of society"` | `verified` | Paper vocabulary `verified`; template `territory` `inferred`. Counter-move ends on benefit (`"facilitating L2 acquisition"`, p. 1). |
| **P2** | Intro | Disciplinary concerns over agency, identity, plagiarism, creativity | p. 1 (cont. p. 2) | `"remain concerned about its potential drawbacks"` | `verified` | Paper vocabulary `verified`; template `pivot` `inferred`; re-attached across pp. 1–2 (`"critical thinking, and writing competence"`, p. 2). |
| **P3** | Intro | Early declaration of full-process action-research model | p. 2 | `"the present study examines a pedagogical model"` | `verified` | Both paper vocabulary and template `declaration` `verified` out loud in S1 (`two-pass` Pass 1; no RQ yet). |
| **P4** | Review | Disciplinary consensus shifting from whether to how | p. 2 | `"not whether but how to use GenAI"` | `verified` | Paper vocabulary `verified`; template `territory` `inferred`. |
| **P5** | Review | Empirical survey of GenAI roles & writing improvement | p. 2 | `"examined the improvement of student writing"` | `verified` | Paper vocabulary `verified`; template `survey` `inferred`. |
| **P6** | Review | Provisional impact claims; missing feedback engagement evidence | p. 2 | `"does not reveal how students actually process"` | `verified` | Paper vocabulary `verified`; template `gap`/`pivot` `inferred` (arrives at S3 `"However"`); first gap arrival. |
| **P7** | Review | Partial trials, scarce curricular models, voice/agency, scaffolding | p. 2 | `"GenAI was partially implemented"` | `verified` | Paper vocabulary `verified`; template `gap` + `survey` `inferred`; re-establishes `¶3` classroom model as missing. |
| **P8** | Review | Stage-by-stage theoretical proposals (Barrot; Su et al.) + pivot | p. 2 (cont. p. 3) | `"each stage of the writing process"` | `verified` | Paper vocabulary `verified`; template `survey` + `pivot` `inferred`; re-attached across pp. 2–3 (`"proofreading, and reflection"`, p. 3). |
| **P9** | Review | Empirical classroom & practicum integration studies | p. 3 | `"integrated ChatGPT into an EFL writing class"` | `verified` | Paper vocabulary `verified`; template `survey` `inferred`. |
| **P10** | Review | Consolidated gap: comprehensive long-term instructional model | p. 3 | `"This gap suggests the need"` | `verified` | Both paper vocabulary and template `gap` `verified` (`"This gap"`); `repeat` of `¶7` model-scarcity gap. |
| **P11** | Review | Action-research study re-declaration & Research Question (Milestone) | p. 3 | `"engage with the evolving instructional model"` | `verified` | Both paper vocabulary and template `declaration` + `milestone` `verified` (S1 study design + S5 `"research question guiding the present study"`, p. 3). |

---

## Edge Table (`I-E1–I-E4` and `LR-E1–LR-E10`)

| ID | From → To | Relation Claim | Page | Anchor Quote (3–8 words, verbatim) | Status | Edge Gate / Landing Rationale |
|---|---|---|---|---|---|---|
| **I-E1** | `P1 --> P1` *(limitation)* | Inside counter-move: ongoing criticism of inherent limitations | p. 1 | `"because of their inherent limitations"` | `verified` | Explicit transition `"At the same time"` + causal phrase `"because of their inherent limitations"`. |
| **I-E2** | `P1 --> P1` *(offset)* | Inside counter-move: discourse control offsets limitations | p. 1 | `"can offset some of these limitations"` | `verified` | Explicit adversative `"nevertheless"` + verb `"offset"`; paragraph closes on benefit (`"facilitating L2 acquisition"`, p. 1). |
| **I-E3** | `P1 --> P2` | Narrows/pivots from L2 writing benefits to inquiry & concerns | p. 1 | `"As such, GenAI-assisted L2 writing has emerged"` | `verified` | Explicit inferential connective `"As such"` opening `¶2`. |
| **I-E4** | `P2 --> P3` | Responds to cited concerns by declaring the present study | p. 2 | `"Investigating these concerns"` | `verified` | Explicit demonstrative `"these concerns"` referring directly to `¶2`'s concern cluster. |
| **LR-E1** | `P4 -.-> P5` | Frames research focus on actual effects before surveying roles/gains | p. 2 | `"explore the actual effects of GenAI"` | `inferred` | Dashed (F-7 edge gate): `¶5` opens `"Due to GenAI's..."` without explicit back-reference; closest bridging clause is `¶4` closing. |
| **LR-E2** | `P5 --> P6` | Summarizes writing-improvement evidence, then qualifies it | p. 2 | `"As such, previous literature has documented"` | `verified` | Explicit inferential connective `"As such"` opening `¶6` summarizing `¶5`. |
| **LR-E3** | `P6 --> P7` | Adds second critique: partial implementation in prior studies | p. 2 | `"Another point worth noting is that"` | `verified` | Explicit additive transition `"Another point worth noting"` + demonstrative `"in these studies"`. |
| **LR-E4** | `P7 --> P8` | Extends theoretical proposals to stage-by-stage frameworks | p. 2 | `"Additional theoretical knowledge came from Barrot"` | `verified` | Explicit additive back-reference `"Additional theoretical knowledge"` continuing `¶7`'s theoretical survey. |
| **LR-E5** | `P8 --> P9` | Pivots from theoretical discussions to empirical classroom studies | p. 3 | `"Beyond these theoretical discussions"` | `verified` | Explicit closing pivot (`"Beyond these theoretical discussions"`, p. 3) paired with `¶9`'s demonstrative `"One such study"`. |
| **LR-E6** | `P9 --> P10` | Synthesizes empirical implementations into short-term limitation | p. 3 | `"Overall, these studies shed light on"` | `verified` | Explicit synthesis connective `"Overall"` + demonstrative `"these studies"`. |
| **LR-E7** | `P10 --> P11` *(to Milestone)* | Responds to general gap with full-course action research study | p. 3 | `"Adopting action research methodology, the present study"` | `verified` | Relation-naming opening + lexical contrast repeating `¶10`'s short-term gap. |
| **LR-E8** | `P6 -.-> P11` *(implicit landing)* | Engagement gap implicitly motivates the Research Question | p. 2 | `"how students actually process or engage"` | `inferred` | Dashed (Step 4 / F-4): `¶6` does not name the present study; S3 lexically anticipates `¶11`'s RQ (`"How do students engage..."`, p. 3). |
| **LR-E9** | `P7 -.-> P11` *(implicit landing)* | Scaffolding/agency need implicitly motivates evolving classroom model | p. 2 | `"sustained, explicit, and systematic scaffolding seems necessary"` | `inferred` | Dashed (Step 4 / F-4): `¶7` does not name the present study; closing sentence aligns with `¶11`'s aim (fostering agency and autonomy, p. 3). |
| **LR-E10** | `P7 -.-> P10` *(`repeat`)* | Restates `¶7`'s short-term / model-scarcity gap in consolidated form | p. 3 | `"mainly involved short-term trials"` | `inferred` | Dashed (`repeat` per Template B): `¶10` S1 repeats `¶7`'s terms (`short-term trials`, `for research purposes`) without an explicit cross-reference. |

---

## Verification Ratios & Milestone Count

- **Combined (nodes + edges):** `21 / 25 verified (84.0%)`, `4 / 25 inferred (16.0%)`, `0 / 25 unverified (0.0%)`.
- **Nodes only:** `11 / 11 verified (100.0%)`; template-label provenance reported separately is `3 / 11 verified` out loud (`P3`, `P10`, `P11`) and `8 / 11 inferred`.
- **Edges only:** `10 / 14 verified (71.4%)`, `4 / 14 inferred (28.6%)`, `0 / 14 unverified (0.0%)` (`4 / 4 verified` in `1. Introduction`; `6 / 10 verified`, `4 / 10 inferred` in `2. Literature review`).
- **Milestone `P11` direct edges (Step 5):** `3 / 14` (`LR-E7` [`verified`], `LR-E8` [`inferred`], `LR-E9` [`inferred`]); `11 / 14` edges do not point directly to `P11` and are not re-routed.
