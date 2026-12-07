# Output 3b — Literature Review Landing Map (`two-pass`, Pass 2)

> **Run Classification:** **Independent AI Run** (`intro-mapper` v1.1)  
> **Source Paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`  
> **Section Mapped:** `2. Literature review` (pp. 2–3, `¶4–¶11`) — stops strictly before `3. Method` on p. 3 and lands on Milestone `P11` (Study Re-declaration + Research Question).

---

## Mermaid Diagram (`2. Literature review`)

```mermaid
flowchart TD
    P4["¶4 Consensus: not whether, how"]
    P5["¶5 Feedback and writing gains"]
    P6["¶6 Provisional gains; missing engagement"]
    P7["¶7 Partial trials; voice, scaffolding"]
    P8["¶8 Stage frameworks; empirical pivot"]
    P9["¶9 Empirical classroom/practicum interventions"]
    P10["¶10 Gap: comprehensive long-term model"]
    P11(["¶11 Milestone: re-declaration and RQ"])

    P4 -.->|"LR-E1 frames focus on effects [inferred]"| P5
    P5 -->|"LR-E2 As such: documents then qualifies"| P6
    P6 -->|"LR-E3 Another point: partial implementation"| P7
    P7 -->|"LR-E4 Additional theoretical knowledge"| P8
    P8 -->|"LR-E5 Beyond theoretical: empirical pivot"| P9
    P9 -->|"LR-E6 Overall: synthesizes short-term limit"| P10
    P10 -->|"LR-E7 answers gap: action research"| P11

    P6 -.->|"LR-E8 implicit landing: engagement gap [inferred]"| P11
    P7 -.->|"LR-E9 implicit landing: scaffolding/agency [inferred]"| P11
    P7 -.->|"LR-E10 repeat: short-term/model gap [inferred]"| P10
```

---

## Structural Notes

- **Node count:** **8 nodes** (`P4–P11`), matching the 8 paragraphs (`¶4–¶11`) of `2. Literature review` (with `¶8` re-attached across pp. 2–3). Combined across both maps: **11 nodes = 11 paragraphs**.
- **Dashed edges remain dashed (`inferred`):**
  - `LR-E1` (`P4 -.-> P5`): Fails the F-7 explicit-connective edge gate at the opening of `¶5` (`"Due to GenAI's..."`), relying on `¶4`'s closing framing (`"explore the actual effects of GenAI"`, p. 2).
  - `LR-E8` (`P6 -.-> P11`) and `LR-E9` (`P7 -.-> P11`): Implicit landings where `¶6` (feedback engagement gap) and `¶7` (scaffolding/agency & model-scarcity gap) motivate the present study without naming it.
  - `LR-E10` (`P7 -.-> P10`): Marks `¶10` as a consolidated `repeat` of the short-term / model-scarcity gap first introduced in `¶7`.
- **Milestone (`P11`):** Re-declares the full-process action-research classroom model previewed in `¶3` (`"the present study is designed to analyze"`, p. 3) and states the guiding Research Question (`"engage with the evolving instructional model"`, p. 3). **3 / 10** edges in Map 2 (`LR-E7`, `LR-E8`, `LR-E9`) point directly to `P11`.
- **Edge verification:** **6 / 10** edges `verified` (solid arrows) and **4 / 10** edges `inferred` (dashed arrows); **0** `unverified`. See [`evidence-table.md`](evidence-table.md) for every anchor quote and page number.
