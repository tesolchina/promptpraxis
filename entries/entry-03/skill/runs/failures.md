# Failures log — `intro-mapper` v1, second and third runs

Runs recorded against `work/spec/skill-spec.md` (7-step routine, no added steps). Two non-Jwa papers:

- **A** = Derakhshan et al. (2026), *European Journal of Education*, DOI 10.1111/ejed.70639 (paywalled; phrase-level quotes only).
- **B** = Qin, Nassaji & Derakhshan (2026), *TESOL Quarterly*, DOI 10.1002/tesq.70109 (CC BY-NC-ND).

Each entry: failure phenomenon | where | attribution (routine / template / paper unsuited) | evidence (page + anchor) | suggested fix. Failures were reported, not repaired; deviations are left visible in each run's `notes.md` and `boundaries.md`.

## F-1. Paragraph boundaries broken by extraction and two-column layout

- **Phenomenon:** `pdftotext -layout` interleaves the two columns row by row and does not mark where a paragraph continues across the gutter. A paragraph that crosses columns can be read as two paragraphs, or a closing gap sentence can be detached from the review paragraph it belongs to.
- **Where:** A, §2.1 tail / §2.2 close — A-L2 (p.2 right col → p.3 left top), A-L5 (p.3 left col → right col). Also B-S2, which crosses from p.12 onto p.13 above the Method heading (single-column, but page-break boundary).
- **Attribution:** extraction/layout artifact; the routine's Step 1 ("locate start and end by reading") has no rule for detecting columns or re-attaching split paragraphs. Paper itself is not at fault.
- **Evidence:** A, PDF p.3 right col: "decision-making in AI-mediated instruction remains far less researched" sits below the Asghari et al. summary across the column break; B, PDF p.12–13: "aligns with SEM practices by explicitly specifying" tails onto p.13 before the "METHOD" heading.
- **Suggested fix:** Step 1 gains a layout check: detect single- vs. multi-column from the extracted text; in multi-column, read each column separately before numbering paragraphs; flag every cross-column / cross-page paragraph split as `inferred` until re-checked against the PDF.

## F-2. Heading structure does not match argument structure

- **Phenomenon:** A subsection headed like a literature block is actually a framework declaration, and its closing paragraph behaves like an introduction-to-method lead-in. The review landing template expects every review subsection to survey literature and land on a study node; this one does neither cleanly.
- **Where:** A, §2.3 "Theoretical Framework(s)", paragraphs A-L6, A-L7, A-L8, A-L9 (PDF p.3 right col – p.4 left col).
- **Attribution:** template mismatch. The routine assumes review = survey blocks; the paper mixes framework statement, framework synthesis, and gap restatement under one heading.
- **Evidence:** A, PDF p.3: "theoretically underpinned by the social constructivism framework"; A, PDF p.4: "uncharted research territory" (gap/aim close, not a survey landing).
- **Suggested fix:** before mapping, classify each subsection as `survey` / `framework` / `synthesis` / `lead-in`; do not draw survey→landing edges on framework or synthesis blocks. Record the classification in `boundaries.md`.
- **Cross-check:** a missing "literature review" heading on the paper — **未出现**. Both papers carry a discrete review heading (A: "2 | Literature Review", PDF p.2; B: "LITERATURE REVIEW", PDF p.5).

## F-3. CARS-style template pressed onto a phenomenological paper

- **Phenomenon:** territory–pivot–survey–gap move labels from the routine are imposed on a qualitative phenomenological report whose own organization is theme-and-framework driven. Two labels ("territory", "pivot") are routine vocabulary the paper never uses; its own words are "line of inquiry", "underexamined construct", "gap".
- **Where:** A, A-I1 (p.1), A-I2 (p.2); framework paras A-L6/A-L7 also resist survey moves.
- **Attribution:** template overgeneralization. The spec's applicability limit lists humanities essay, book review, purely theoretical piece, annotated bibliography, non-English, no-review-section — but not a qualitative/phenomenological empirical article.
- **Evidence:** A, PDF p.1: "AI has sparked substantial changes in L2 education" (labelled territory); A, PDF p.2: "pedagogical decision-making represents a particularly critical" (labelled pivot). The paper's own framing is the construct "pedagogical decision-making", not a CARS niche claim.
- **Suggested fix:** extend the refusal rule to qualitative/phenomenological designs; prefer move labels in the paper's own vocabulary; any imported label must be marked `inferred`. Refuse to draw a territory–gap–niche ladder where the paper does not climb one.

## F-4. Implicit pivot labelled as explicit

- **Phenomenon sought:** an implicit pivot or landing upgraded to a solid explicit edge.
- **Result:** **未出现 as an over-labelling failure.** Both runs kept implicit landings on dashed edges per Step 4: A-L2, A-L3, A-L4, A-L5; B-E5, B-V3, B-C3, B-R2. No implicit connection was drawn as an explicit pivot.
- **Residual evidence of the risk:** B, PDF p.8: "potential role in teachers' RT and CF has remained largely unexplored" names the gap problem but not the present study; the convergence is stated only later at B-S1, PDF p.12 ("interplay between RT and CF remains blurry"). The dashed edge to S1 is correct, but a future run could easily solidify it.
- **Suggested fix:** keep the dashed-edge convention, and require every dashed edge to carry a note naming what explicit text (if any) supports it; edges with no supporting sentence stay dashed or are dropped.

## F-5. Node granularity: two readers could not reproduce the same node count

- **Phenomenon:** the review clusters paragraphs by construct, but the paragraph count inside a cluster varies (enjoyment 5, vitality 3, CF 3, RT 2). A reader could draw one node per construct, one per paragraph, or one per reviewed study; the routine's hard rule ("two readers must produce the same node count") has no procedure to settle the level.
- **Where:** B, Teachers' Teaching Enjoyment B-E1–E5 (p.7–8); Cognitive Flexibility B-C1–C3 (p.9–11); same risk in A's §2.1/§2.2 survey runs.
- **Attribution:** routine/template gap — no granularity default or collapse rule.
- **Evidence:** B, PDF p.7: "Research on enjoyment as a positive emotional variable has been booming"; B, PDF p.8: "In a recent study, Zhang et al. (2023) explored whether teachers' well-being…" Two adjacent paragraphs each carry a separate reviewed study; whether they are one "enjoyment survey" node or two is a judgment call.
- **Suggested fix:** state a default: one node per paragraph, anchorable to one page and one quote; collapse adjacent same-move paragraphs into one node only when the block has its own anchor sentence; record the node-count rule used in `boundaries.md` so a second reader can reproduce it.

## F-6. Non-English / non-IMRaD papers

- **Non-English text:** **未出现.** Both papers are in English; no non-English run was tested. The routine's non-English limit remains unvalidated by this pair.
- **Non-IMRaD shape — partial failure:**
  - **A** is a phenomenological qualitative report. It has Intro → Review → Method, but the gap is distributed (intro A-I4, review tail A-L5, framework close A-L9) rather than carried by one discrete gap section; the theoretical framework sits inside the review. The IMRaD-ish template still mostly held, but the "one review, one gap, one milestone" expectation blurred.
  - **B** is a mixed-methods serial mediation study. It is IMRaD-like, but the milestone is a six-hypothesis block (H1–H6), not a research question; the introduction states the relational model before the review re-surveys constructs, so the structure is two-pass rather than a single ladder.
- **Attribution:** paper shape outside the spec's enumerated exceptions; routine Step 5 ("research question, or equivalent") accommodates hypotheses only loosely.
- **Evidence:** A, PDF p.2: "The study is guided by the following research question (RQ)"; A, PDF p.4: "uncharted research territory" (second gap restatement). B, PDF p.12: "H1: Cognitive flexibility is positively associated with reflective teaching" … "H6: …mediate the relationship … in a serial manner"; no RQ appears in scope.
- **Suggested fix:** (a) widen the applicability-limit list to qualitative/phenomenological and mixed-methods designs, and state which steps degrade; (b) Step 5 should name milestone alternatives explicitly: research question / hypothesis set / stated aim; (c) flag two-pass arguments (model previewed in intro, re-derived in review) so the vertical ladder is not forced onto them.

## F-7. The map looks more certain than the paper (pseudo-certainty)

- **Phenomenon:** edges labelled with relation words ("documents", "feeds", "grounds", "converges on") often rest on topical adjacency between adjacent paragraphs, not on a quotable transition in the text. The resulting directed graph reads as a clean argument topology even where the prose is cyclic, repeated, or only loosely connected.
- **Where:** B, adjacent survey paragraphs inside each construct cluster (e.g. B-E2→E3→E4, B-C1→C2→C3); B, intro-to-review edge I8 -.-> S1 ("review converges on", inferred); A, review-to-gap edges L5→L9.
- **Attribution:** template/visualization convention. The Mermaid diagram makes every edge look equally deliberate; the routine's Step 6 checks node anchors but not edge anchors as strictly.
- **Evidence:** B, PDF p.8: "surge of interest in foreign language teaching enjoyment" sits next to the Zhang et al. / Liu et al. study summary; the relation between them is continuation of topic, not an explicit stated transition. The map edge "documents" paraphrases that adjacency.
- **Suggested fix:** Step 6 must walk edges back to a quotable or clearly paraphrasable relation in the text; otherwise label the edge `inferred` (or drop it). Visually distinguish inferred/adjacency edges from anchored relations, so the diagram does not overstate structural certainty.

## Rendering status

- `derakhshan-2026-ejed/map.svg`: rendered successfully by `/opt/vm/preinstall/npm-global/bin/mmdc` (v11.12.0), 28.6 KB.
- `qin-nassaji-derakhshan-2026-tq/map.svg`: rendered successfully, 49.2 KB.
- No render failure to record; both `.mmd` sources are kept next to the SVGs.

## Run ratios (for reference)

| Run | In-scope paragraphs | Anchors located | Verified | Inferred | Unverified |
|---|---|---|---|---|---|
| A Derakhshan EJED | 13 | 13/13 | 11/13 | 2/13 | 0/13 |
| B Qin TQ | 27 | 27/27 | 26/27 | 1/27 | 0/27 |

## Most important skill change (recommendation)

**F-5 (granularity default) and F-7 (edge-level verification) should be fixed first.** F-5 breaks reproducibility — the skill's own hard rule (two readers produce the same node count) cannot be met without a stated node-level default and a collapse rule. F-7 breaks honesty of the artefact: nodes are anchored but edges are not, so the map can assert a cleaner argument than the paper makes. F-1, F-2, F-3, F-6 are scope/adaptability fixes the spec already gestures at; F-5 and F-7 are gaps inside the routine's own contract.
