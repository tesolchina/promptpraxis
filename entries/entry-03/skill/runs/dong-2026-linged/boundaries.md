# Boundaries — Dong et al. (2026), *Linguistics and Education*

- **Citation:** Dong, Y., Wang, S., & Li, Y. (2026). Enhancing human-AI communication in language education: Developing customized chatbots for teaching genre analysis and annotation. *Linguistics and Education*, 93, 101542. https://doi.org/10.1016/j.linged.2026.101542
- **License / access:** CC BY-NC open access. Phrase-level anchor quotes only; the PDF is not reproduced in this repo.
- **Routine scope (per skill spec):** Introduction and literature review, up to Method.
- **Extraction:** `pdftotext -layout` plus `pdftotext -raw` for reading-order check; 25 PDF pages total. Page numbers are PDF physical page order, cited as "PDF p.N".

## Sections in scope

| Section (paper's own heading) | Start | End | PDF pages | Paragraphs counted |
|---|---|---|---|---|
| §1 Introduction | heading "1. Introduction", PDF p.1 | study-purpose declaration ends | PDF p.1 – PDF p.2 | 5 |
| §2.1 The emergence and evolution of generative AI in language education | heading "2.1", PDF p.2 | "paving the way" closing paragraph | PDF p.2 | 3 |
| §2.2 System-level customization of educational AI tools | heading "2.2", PDF p.2 | in-house-platform paragraph ends | PDF p.2 – PDF p.3 top | 3 |
| §2.3 Genre analysis and technology integration | heading "2.3", PDF p.3 | research-gap paragraph ends | PDF p.3 | 4 |
| **Out of scope:** §3 Method (§3.1 participants, §3.2 platform, §3.4 chatbot design) | heading "3. Method", PDF p.3 | — | from PDF p.3 | — |

**In-scope paragraph total: 15** (Introduction 5; Review 10), plus the milestone RQ block.

## How each boundary was confirmed

- **Layout check:** two-column document. `pdftotext -layout` interleaves the columns row by row; paragraph order was re-attached against `pdftotext -raw` reading order before numbering. One paragraph (L6) crosses p.2→p.3; re-attached by its opening ("In response, recent research has focused") to its tail on p.3.
- **§1 / §2 boundary (p.2):** confirmed by printed heading "2. Literature review" and subsection "2.1"; the introduction ends on the "This study investigates…" declaration paragraph.
- **§2.1 / §2.2 boundary (p.2):** confirmed by printed heading "2.2. System-level customization of educational AI tools".
- **§2.2 / §2.3 boundary (p.3):** confirmed by printed heading "2.3. Genre analysis and technology integration".
- **Review / Method boundary (p.3):** confirmed by printed heading "3. Method" and subsection "3.1. Research context and participants". The last in-scope paragraph is the research-gap paragraph directly above the RQ block.

## Boundary uncertainties left open

1. The paragraph pairing in §2.2: the burden-of-user-level-prompt paragraph and the system-level-direction paragraph are separated by a subsection turn; a second reader could split L4 and L5 differently. The inventory keeps them separate per the grain default (one paragraph, one node).
