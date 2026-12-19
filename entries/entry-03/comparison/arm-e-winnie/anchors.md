# Anchors — `arm-e-winnie`

- **Run classification:** With `intro-mapper` v1.1 skill, without Simon's narration or existing comparison maps (6 December 2026 run, summary posted in [`#issuecomment-7454980935`](https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7454980935)).
- **Source paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Scope & grain (Steps 1–2):** `1. Introduction` (`P1–P3`, pp. 1–2) and `2. Literature review` (`P4–P11`, pp. 2–3), stopping strictly before `3. Method` on p. 3. Single-column layout; 2 cross-page paragraph re-attachments (`¶2` pp. 1–2; `¶8` pp. 2–3); 0 uncertain boundaries; 0 merges (`11` paragraphs = `11` nodes).

---

## Scope Clarification (`¶1–¶3` Local Narrowing vs. `¶1–¶11` Two-Pass)

Per [`#issuecomment-7472842152`](https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7472842152) item 3, the map headers and tables distinguish two non-competing spans without changing any node, edge, or verification label from the 6 December run:

1. **Local narrowing across `¶1–¶3` (Section 1: `1. Introduction`, Pass 1):** `P1` narrows from societal uptake to education and L2 writing while offsetting tool limitations with discourse control; `P2` pivots to disciplinary hesitation and agency/plagiarism concerns; `P3` previews the full-process action-research model.
2. **Global `two-pass` structure across `¶1–¶11`:** After `P3` previews the pedagogical model early (without an RQ), `P4–P10` rebuild the empirical and curricular warrant across two gaps (`P6` feedback engagement; `P7` and `P10` scarce comprehensive models) before `P11` re-declares the semester-long study and states the guiding Research Question.

---

## Node Table (`P1–P11`)

| ID | Section | Claim / Move | Page | Anchor Quote (3–8 words, verbatim) | Label Provenance | Notes |
|---|---|---|---|---|---|---|
| **P1** | Intro | Broad societal uptake, criticism, discourse offset, L2 scope | p. 1 | `"embraced by diverse sectors of society"` / `"can offset some of these limitations"` | `inferred` (template `territory`; offset stated via `"nevertheless"`) | Anchored to p. 1; narrows to `"especially for L2 writers"` (p. 1). |
| **P2** | Intro | JSLW Vol. 62 hesitation, agency/identity, plagiarism concerns | p. 1 (cont. p. 2) | `"hesitant to support its integration"` | `inferred` (template `pivot to concern`; hesitation stated) | Re-attached across pp. 1–2 ending at `"(p. 2)"`. |
| **P3** | Intro | Early declaration (Pass 1): full-process classroom model & AI literacy | p. 2 | `"the present study examines a pedagogical model"` | `verified` (paper vocabulary `"the present study"`) | Introduces `"planning, drafting, and revising"` and action research (no RQ yet). |
| **P4** | Review | Disciplinary consensus shifting from whether to how | p. 2 | `"not whether but how to use GenAI"` | `verified` (`"consensus favoring the incorporation"`) | Refocuses review on `"explore the actual effects"`. |
| **P5** | Review | Versatile roles, surpasses corpus tools, improved revised writing | p. 2 | `"improvement of student writing revised"` | `verified` (`"Multiple studies have examined"`) | Surveys Tsai et al., Song & Song, and Strobl et al. |
| **P6** | Review | Gap 1: revision gains do not reveal feedback engagement | p. 2 | `"does not reveal how students actually process"` | `verified` (`"should be considered provisional"`) | First explicit gap; cites Yan & Zhang (2024) on engagement. |
| **P7** | Review | Gap 2: partial/short-term trials; voice/intertextuality; scaffolding call | p. 2 | `"GenAI was partially implemented"` / `"more sustained, explicit, and systematic scaffolding"` | `verified` (`"Studies ... remain scarce"`) | Imports AI-empowered voice, intertextuality, and AI literacy. |
| **P8** | Review | Stage-specific theoretical proposals pivoting to empirical studies | p. 2 (cont. p. 3) | `"Beyond these theoretical discussions"` | `verified` (closing pivot on p. 3) | Re-attached across pp. 2–3 (`"proofreading, and reflection"`, p. 3). |
| **P9** | Review | Empirical classroom and practicum integration precedents | p. 3 | `"One such study was guided"` | `verified` (`"One such study"` continuing empirical block) | Covers Tseng & Lin (ADDIE), Yan (1-week), Strobl et al. (2-week). |
| **P10** | Review | Consolidated master gap: short-term trials leave full model gap | p. 3 | `"Relatively little attention has been paid"` | `verified` (`"This gap suggests the need"`) | Consolidates `P7` and `P9` into long-term instructional model gap. |
| **P11** | Review | Milestone (Pass 2): semester-long action research & guiding RQ | p. 3 | `"How do students engage with the evolving"` | `verified` (`"research question guiding the present study"`) | Re-declares study across entire writing process; terminates in RQ. |

---

## Edge Table (`E1–E14`, Step 6 Edge Gate Applied)

| ID | From → To | Relation Claim | Page(s) | Textual Transition / Basis | Status |
|---|---|---|---|---|---|
| **E1** | `P1 --> P2` | Pivots from L2 writing benefits to inquiry and concerns | p. 1 | Explicit connective: `"As such, GenAI-assisted L2 writing"` | `verified` |
| **E2** | `P2 --> P3` | Responds to cited concerns by declaring the present study | p. 2 | Explicit demonstrative: `"Investigating these concerns"` | `verified` |
| **E3** | `P2 -.-> P4` | Reframes §1 hesitation into §2 "not whether but how" consensus | p. 1→2 | Cross-section shift (`"hesitant"` vs. `"not whether but how"`); no explicit cross-reference | `inferred` |
| **E4** | `P4 -.-> P5` | Follows focus on actual effects with survey of roles and essay gains | p. 2 | Topic continuation (`"actual effects"` → `"versatile roles"`); `¶5` lacks backward demonstrative | `inferred` |
| **E5** | `P5 --> P6` | Summarizes improvement studies and qualifies them as provisional | p. 2 | Explicit connective + demonstrative: `"As such ... However, since this line"` | `verified` |
| **E6** | `P6 -.-> P3` | Implicit landing: feedback-process gap points toward `¶3` revising stage | p. 2 | `¶6` flags missing feedback engagement without naming `¶3` | `inferred` |
| **E7** | `P6 --> P7` | Adds second critique: partial and short-term implementation | p. 2 | Explicit additive transition + demonstrative: `"Another point worth noting ... in these studies"` | `verified` |
| **E8** | `P7 -.-> P3` | Implicit landing: scarce full models echoes `¶3` model preview | p. 2 | `¶7` notes pedagogical models remain scarce without naming `¶3` | `inferred` |
| **E9** | `P7 --> P8` | Extends theoretical integration survey to stage-level proposals | p. 2 | Explicit additive marker: `"Additional theoretical knowledge came from"` | `verified` |
| **E10** | `P8 --> P9` | Illustrates closing empirical pivot with three classroom studies | p. 3 | Explicit closing pivot (`"Beyond these theoretical discussions"`) + `"One such study"` | `verified` |
| **E11** | `P9 --> P10` | Synthesizes empirical precedents into short-term limitation | p. 3 | Explicit synthesis + contrast: `"Overall, these studies ... however"` | `verified` |
| **E12** | `P10 --> P11` | Motivates full-semester action-research study and closing RQ | p. 3 | Explicit gap-to-design bridge: `"This gap suggests"` → `"Adopting action research"` | `verified` |
| **E13** | `P3 -.-> P11` | `two-pass` loop: early preview re-derived and specified at Milestone | p. 2→3 | `¶3` previews the action-research model; `¶11` re-declares it without citing `¶3` | `inferred` |
| **E14** | `P7 -.-> P11` | Implicit landing: `¶7` systematic scaffolding answered by `¶11` evolving model | p. 2→3 | `¶7` calls for systematic scaffolding; `¶11` embeds an evolving model all semester | `inferred` |

---

## Verification Ratios & Milestone Count (Steps 5 & 6)

- **Nodes only:** `11 / 11` anchored to page numbers and 3–8 word verbatim quotes (`100.0%`); label provenance reported separately is `9 / 11` `verified` text-derived labels and `2 / 11` `inferred` template labels (`0` `unverified`).
- **Edges only:** **`8 / 14` `verified` (`57.1%`)**, **`6 / 14` `inferred` (`42.9%`)**, **`0 / 14` `unverified` (`0.0%`)** (`2 / 2` `verified` in §1; `6 / 8` `verified` and `2 / 8` `inferred` within §2; `0 / 4` `verified` and `4 / 4` `inferred` across §1–§2 `two-pass` links).
- **Milestone `P11` direct edges (Step 5):** `3 / 14` edges point directly to `P11` (`E12` [`verified`], `E13` [`inferred`], `E14` [`inferred`]); `11 / 14` edges connect earlier steps or land implicitly on `P3` and are not re-routed.
