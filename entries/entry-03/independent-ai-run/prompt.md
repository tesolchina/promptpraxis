# Prompt & Step 0 Input/Output Contract — Independent AI Run

> **Run Classification:** **Independent AI Run** (`intro-mapper` v1.1)  
> **Source Paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`  
> **Scope:** Pages 1–3, paragraphs 1–11 (`1. Introduction` and `2. Literature review`, hard stop immediately before `3. Method`)  
> **Isolation Guarantee:** Executed directly from the source article (pp. 1–3, ¶1–¶11 only) without reading Simon's narration, existing maps, or comparison results. Pages 4–15 were not read.

---

## Exact Execution Prompt

```text
Run an independent AI execution of `intro-mapper` (entries/entry-03/skill/SKILL.md, v1.1) on Soomin Jwa (2027), "Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom" (DOI: 10.1016/j.jslw.2026.101387), using ONLY pages 1–3, paragraphs 1–11 (1. Introduction and 2. Literature review, stopping strictly before 3. Method).

Isolation and source constraints:
- Do NOT read Simon's narration, any existing maps, any prior skill run logs, or any comparison results.
- Do NOT read beyond the hard stop at `3. Method` on page 3.
- Cite only the DOI (`10.1016/j.jslw.2026.101387`). Do NOT upload, copy, redistribute, or link the paywalled source file.

Workflow:
1. Write independent reading bullets for ¶1–¶11 (pp. 1–3) BEFORE mapping.
2. Execute `intro-mapper` v1.1 Steps 0–7 strictly once:
   - Step 0: State the Input and Output Contract before reading/mapping and do not revise it mid-read.
   - Step 1 (F-1): Perform a body-text boundary check and layout check (column structure, cross-page/column paragraph re-attachment, uncertain boundaries).
   - Step 2 (F-5 & Label Provenance): Build a paragraph-by-paragraph inventory (1 paragraph = 1 node default, merge log if any, 3–8 word verbatim anchor quotes, paper-vocabulary vs template label provenance).
   - Step 3: Draw the Introduction map (Mermaid, node labels <= 6 words, inside counter-moves kept as separate edges).
   - Step 4 (F-4): Draw the Literature Review landing map (Mermaid, node labels <= 6 words, keep implicit landings dashed and marked `inferred`).
   - Step 5 (F-6): Identify the milestone (and check for `two-pass` or hypothesis alternatives); count edges pointing directly to the milestone vs edges not pointing there without re-routing.
   - Step 6 (F-7): Build the full node/edge claims evidence table with page numbers, 3–8 word verbatim anchor quotes, and three-way verification labels (`verified` / `inferred` / `unverified`). Apply the edge gate so adjacency-only transitions stay dashed and `inferred`. Report overall, node-only, and edge-only verification ratios separately.
   - Step 7: List plain-sentence limits of what the map cannot show, plus the reader's first rep. Mark the human-narration divergence table as N/A for this independent AI run.
3. Mark all saved deliverables clearly as an Independent AI Run, and report all output paths. Do not push or post anything to GitHub.
```

---

## Step 0 — Input and Output Contract (Stated Before Reading)

### Inputs

- **Paper:** One English empirical journal article — Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75 (2027) 101387, DOI `10.1016/j.jslw.2026.101387` (note: referred to in shortened form in the task prompt as *"Enhancing learner autonomy with ChatGPT in L2 writing"*).
- **Sections in scope:** `1. Introduction` and `2. Literature review` on pages 1–3 (paragraphs 1–11), stopping immediately before `3. Method` on page 3.

### Outputs That Will Be Produced

1. **Output 1 — Section boundaries, layout check, and merge log** ([`boundaries.md`](boundaries.md)): Page numbers for section start/end boundaries, quoted first sentences, hard stop at `3. Method`, layout check (column layout and cross-page paragraph re-attachments), node-count/merge log, and structural pass classification.
2. **Output 2 — Paragraph inventory** ([`paragraph-inventory.md`](paragraph-inventory.md)): One numbered line per paragraph (`¶1–¶11`), paper-grounded and template move labels with provenance (`verified` vs `inferred`), verbatim 3–8 word anchor quotes with page numbers, and closing move / landing classification.
3. **Output 3 — Two section maps (Mermaid)**:
   - Introduction map ([`map-01-introduction.md`](map-01-introduction.md))
   - Literature review landing map ([`map-02-literature-review.md`](map-02-literature-review.md))
   - *No inter-section relation map* will be produced (not requested; kept strictly to the two section maps per Step 0 contract).
4. **Output 4 — Node and edge claims table** ([`evidence-table.md`](evidence-table.md)): Every node and edge mapped to a page number, a 3–8 word verbatim anchor quote, and a three-way verification label (`verified` / `inferred` / `unverified`), accompanied by separate node-only, edge-only, and combined verification ratios and direct vs non-direct milestone edge counts.
5. **Output 5 — Divergence table** ([`evidence-table.md`](evidence-table.md)): Explicitly marked `N/A` because this is an independent AI run with no human narration input.
6. **Output 6 — Plain-sentence limits list** ([`evidence-table.md`](evidence-table.md)): What the rhetorical structure maps cannot represent.
7. **Output 7 — Reader's first rep** ([`evidence-table.md`](evidence-table.md)): Numbered structural actions for applying the findings to the reader's own manuscript.
- **Supporting independent artefacts:** This saved execution prompt and contract (`prompt.md`), pre-mapping [`reading-bullets.md`](reading-bullets.md), and run index [`README.md`](README.md).

### What Will NOT Be Produced

- No quality judgment, novelty assessment, or evaluation of the paper's pedagogical effectiveness or research rigor.
- No summary or mapping of `Abstract`, `3. Method`, `Results`, `Discussion`, or `Conclusion` (pages 4–15 are out of scope).
- No comparison against Simon's narration, existing maps, or prior comparison results.
- No redistribution, copy, upload, or file link to the paywalled source document (only the DOI `10.1016/j.jslw.2026.101387` is published).

### Verification Commitment

- Every node and edge in the maps and claims table carries an exact page number (pp. 1–3) and a verbatim 3–8 word anchor quote checkable against the published page.
