# Output Note — `arm-d-andy`

- **Source run:** Repackaged without rerun from [`entries/entry-03/independent-ai-run/`](../../independent-ai-run/README.md) (executed 6 December 2026 under `intro-mapper` v1.1 without reading Simon's narration, existing maps, or prior comparison results).
- **Source paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`

---

## Structural Reading & Scope Clarification

The map treats paragraphs `¶1–¶11` (`pp. 1–3`, stopping strictly before `3. Method`) as rhetorical moves at a strict 1-paragraph = 1-node grain (`0` merges, `2` cross-page paragraph re-attachments at `¶2` and `¶8`):

- **Local narrowing across `¶1–¶3` (Section 1: `1. Introduction`, Pass 1):** `P1` introduces broad ChatGPT adoption in education and L2 writing, handles an inside counter-move (`I-E1` limitations before `I-E2` discourse-skills offset), and narrows to L2 writing inquiry and concerns in `P2` (agency, identity, plagiarism, creativity/competence), which motivates the early declaration of the full-process classroom model in `P3` (`p. 2`).
- **Global `two-pass` structure across `¶1–¶11`:** Rather than running a single vertical ladder from `¶1` to `¶11`, the paper previews/declares its pedagogical model early in `P3` (without stating a Research Question), then uses `2. Literature review` (`P4–P10`) to rebuild the empirical and curricular case through two distinct gaps—feedback engagement (`P6`, `p. 2`) and partial trials / scarce comprehensive long-term models (`P7`, `p. 2`, restated as a `repeat` in `P10`, `p. 3`)—before re-declaring the action-research classroom model and stating the guiding Research Question at Milestone `P11` (`p. 3`).
- **Caption audit note:** Original deliverables in `independent-ai-run/` titled Map 1 *"Introduction Vertical Map (`two-pass`, Pass 1)"*, which conflated the global `two-pass` label with Section 1 without explicitly labeling `¶1–¶3` as a local narrowing sequence. In `arm-d-andy/`, the diagram topology (`11` nodes, `14` edges) is untouched, while `map.mmd`, `map-01-introduction.mmd`, `map-02-literature-review.mmd`, and `anchors.md` explicitly distinguish local narrowing (`¶1–¶3`) from global `two-pass` (`¶1–¶11`).
- **Packaging shape note:** The original run produced two separate Mermaid maps (`map-01-introduction` and `map-02-literature-review`) per `SKILL.md` Output 3 with no inter-section relation map. To match `comparison/arm-b/` and `comparison/arm-c/`, `map.mmd` and `map.svg` place both section maps inside two `subgraph` blocks without adding any cross-section edges, alongside the original section-level `.mmd`/`.svg` files.

---

## Divergence Table (Step 7 / Output 5)

**Not applicable (`N/A`)** — this run did not take Simon's narration as input.

---

## What the Map Cannot Show (Step 7 Limits)

1. The map cannot evaluate the methodological rigor, internal validity, or empirical strength of Jwa's study or of any cited study.
2. The map cannot represent citation density or differentiate between claims backed by one source and claims backed by multiple studies.
3. The map cannot capture broader disciplinary debates in L2 writing over AI authorship, plagiarism policy, or ethics outside the specific concerns surfaced on pp. 1–3.
4. The map cannot show whether the proposed instructional model actually improved learner autonomy, writing competence, or AI literacy, because `3. Method`, `Results`, `Discussion`, and `Conclusion` (pp. 3–15) are excluded.
5. The map cannot convey rhetorical tone, epistemic hedging, or persuasive prose texture beyond discrete structural transitions.
6. The map cannot display sentence-level sub-arguments inside multi-citation review paragraphs (`¶5`, `¶7`, `¶9`), because the 1-paragraph = 1-node grain default keeps each paragraph as a single node.
7. The map cannot represent the study summary previewed in the `ABSTRACT` on page 1, which sits outside the mapped sections (`1. Introduction` and `2. Literature review`).

---

## Reader's First Rep (Step 7)

1. Decide single-pass vs `two-pass` structure explicitly: check whether the Introduction declares the model early (`¶3`) before the Literature Review re-derives it, and ensure the closing Research Question reconnects cleanly to that previewed model.
2. Order inside counter-moves intentionally: when introducing a tool's limitations and strengths in one paragraph (`¶1`), place the limitation first and the offset second if the paragraph should end on the capability warranting inquiry.
3. Audit every review paragraph's closing sentence: check whether each Literature Review paragraph explicitly links to the study or ends implicitly on a missing piece (`¶6` engagement, `¶7` scaffolding).
4. Separate first gap arrival from consolidated gap repetition: distinguish where an evidentiary gap first enters (`¶6`, `¶7`) from where the review consolidates and repeats it (`¶10`).
5. Apply the F-7 transition test to every paragraph opening: inspect starts like `¶5` (`"Due to GenAI's..."`) to distinguish explicit back-reference connectives from topic adjacency.
6. Verify that major review gaps reach the Research Question: check whether missing evidence raised in the Literature Review (`¶6` engagement, `¶7` scaffolding/agency) lands in the wording of the Research Question (`¶11`).
