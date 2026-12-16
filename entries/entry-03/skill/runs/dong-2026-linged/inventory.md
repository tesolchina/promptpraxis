# Paragraph inventory — Dong et al. (2026), LingEd 93:101542

Scope: Introduction + Literature review, up to Method. Pages = PDF physical page. Anchor quotes are phrase-level.

Status key:
- **verified** — anchor quote located on the cited PDF page; the sentence supports the move assigned.
- **inferred** — anchor located, but the move relation or boundary is read in from rhetoric / layout, not stated outright.
- **unverified** — anchor could not be located (none in this run).

## §1 Introduction (PDF p.1–2)

| ¶ | PDF page | Rhetorical move (routine label; paper's own word in notes) | Anchor quote (3–8 words) | Status |
|---|---|---|---|---|
| D-I1 | p.1 | Territory: GenAI transformations in higher education; dialogic-partner potential | "GenAI has brought significant transformations" | verified |
| D-I2 | p.1 | Niche: genre analysis as promising area; DDL limits; GenAI constraints | "One area where GenAI shows significant promise" | verified |
| D-I3 | p.1–2 | Survey: prompt engineering as critical skill; untrained users; time cost | "many users lack formal training" | verified |
| D-I4 | p.2 | Survey: chatbot customization via system prompts; commercial stores; Guo & Li example | "Recent advances in chatbot customization" | verified |
| D-I5 | p.2 | Declaration: study purpose and contribution | "This study investigates how human-AI communication" | verified |

## §2.1 Emergence and evolution of GenAI in language education (PDF p.2)

| ¶ | PDF page | Rhetorical move | Anchor quote (3–8 words) | Status |
|---|---|---|---|---|
| D-L1 | p.2 | Survey: human–AI communication central; user-level prompts depend on skill | "depends heavily on users' ability to craft precise" | verified |
| D-L2 | p.2 | Survey: prompt design influences output quality | "do not adequately consider the crucial influence" | verified |
| D-L3 | p.2 | Gap: prompt-engineering teaching barriers; data-access limits; pave way to system-level | "paving the way for system-level customization" | verified |

## §2.2 System-level customization of educational AI tools (PDF p.2–3)

| ¶ | PDF page | Rhetorical move | Anchor quote (3–8 words) | Status |
|---|---|---|---|---|
| D-L4 | p.2 | Problem restatement: need for solutions without prompt expertise; user-level burden | "growing need for solutions that enable learners" | verified |
| D-L5 | p.2 | Survey: system-level direction; Custom GPTs; adoption constraints and history-access gap | "shifts the responsibility for prompt engineering" | verified |
| D-L6 | p.2–3 | Survey: embedded-knowledge studies; commercial-platform limits; in-house platform answer | "most studies still rely on commercial AI platforms" | verified |

## §2.3 Genre analysis and technology integration (PDF p.3)

| ¶ | PDF page | Rhetorical move | Anchor quote (3–8 words) | Status |
|---|---|---|---|---|
| D-L7 | p.3 | Territory: genre analysis as ERPP cornerstone; manual CARS cost | "Genre analysis is a cornerstone of English for Research" | verified |
| D-L8 | p.3 | Survey: DDL and corpus tools; CIRRUS, AntMover examples | "DDL and corpus-based tools such as AntMover" | verified |
| D-L9 | p.3 | Gap: persistent DDL usability, feedback, static-experience problems | "several challenges persist" | verified |
| D-L10 | p.3 | Gap: no systematic exploration of iterative system-level chatbot customization in ERPP | "no studies have systematically explored" | verified |
| D-M | p.3 | Milestone: RQ1 and RQ2 | "our study addresses the following research questions" | verified |

## Verification ratio (Step 6)

- Nodes: 16/16 verified, 0 inferred, 0 unverified.
- Edges: 14 total — 12 verified, 2 inferred (dashed), 0 unverified.
- Inferred edges:
  - D-L1 -.-> D-L2: topic adjacency between the prompt-skill problem and the prompt-design evidence; no connective names the relation. Closest sentence: L2's opening "Recent studies comparing AI-generated texts".
  - D-L6 -.-> D-L10: implicit landing; commercial-platform limits recur in the final gap, but the study is not named at L6.
- Verified edges trace to a quoted connective or referent:
  - D-I1 → D-I2: "One area where GenAI shows"
  - D-I2 → D-I3: "Nevertheless, GenAI applications… constraints"
  - D-I3 → D-I4: "Recent advances in chatbot customization"
  - D-I4 → D-I5: "This study investigates"
  - D-L2 → D-L3: "Nevertheless, teaching prompt engineering"
  - D-L3 → D-L4: "paving the way" → "growing need"
  - D-L4 → D-L5: "One promising direction"
  - D-L5 → D-L6: "In response, recent research has focused"
  - D-L7 → D-L8: technology integration survey follows the manual-annotation account
  - D-L8 → D-L9: "Despite these advances"
  - D-L9 → D-L10: "Generative AI presents new opportunities"
  - D-L10 → D-M: "Given these considerations, our study addresses"
- Edges not routed to the milestone: D-I1 through D-I4 set the context; the review-side evidence converges on D-M through D-L10 only.
