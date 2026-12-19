# Arm E (`arm-e-winnie`) — Run with `intro-mapper` v1.1, Without Narration

- **Origin:** Packaged from Winnie's 6 December 2026 English `intro-mapper` v1.1 run (posted summary in Issue #31 [`#issuecomment-7454980935`](https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7454980935)), repackaged to match `entries/entry-03/comparison/arm-d-andy/` per [`#issuecomment-7472842152`](https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7472842152) without re-running the analysis or altering node/edge verification statuses.
- **Paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Model & skill version:** Antigravity (`Gemini 4 Hydrogen`); `intro-mapper` **v1.1** (`3 December 2026`, commit `36de2994c9c9a683296c4b341815f5df1cb3bd8a`).
- **SVG renderer:** Rendered from `.mmd` sources via Kroki Mermaid SVG renderer (`map.svg`, `map-01-introduction.svg`, `map-02-literature-review.svg`).

## Summary Metrics

- **Nodes:** `11 / 11` anchored to page numbers and 3–8 word verbatim quotes (`100.0%`; `0` merges across `¶1–¶11`). Label provenance: `9 / 11` `verified` text-derived labels, `2 / 11` `inferred` template labels (`P1`, `P2`), `0 / 11` `unverified`.
- **Edges:** **`8 / 14` `verified`** (`57.1%`, solid), **`6 / 14` `inferred`** (`42.9%`, dashed), **`0 / 14` `unverified`** (`0.0%`).
- **Milestone `P11` direct edges:** `3 / 14` (`E12` [`verified`], `E13` [`inferred`], `E14` [`inferred`]); `11 / 14` edges connect earlier steps or land implicitly on `P3`.

## Files

| File | Description |
|---|---|
| [`prompt.md`](prompt.md) | Verbatim user request context, Step 0 contract record, comparison-criteria separation note, and model/skill/renderer metadata |
| [`map.mmd`](map.mmd) | Combined two-subgraph Mermaid container (`SEC1` Introduction `P1–P3` local narrowing + `SEC2` Literature review `P4–P11` Pass 2, preserving all 14 mapped edges) |
| [`map.svg`](map.svg) | Pre-rendered SVG of `map.mmd` |
| [`map-01-introduction.mmd`](map-01-introduction.mmd) | Section 1 (`1. Introduction`, `P1–P3`) Mermaid map with local-narrowing scope header |
| [`map-01-introduction.svg`](map-01-introduction.svg) | Pre-rendered SVG of `map-01-introduction.mmd` |
| [`map-02-literature-review.mmd`](map-02-literature-review.mmd) | Section 2 (`2. Literature review`, `P4–P11`) Mermaid landing map (showing cross-section Pass 1 context anchors `P2` and `P3`) |
| [`map-02-literature-review.svg`](map-02-literature-review.svg) | Pre-rendered SVG of `map-02-literature-review.mmd` |
| [`anchors.md`](anchors.md) | Node and edge evidence table (`P1–P11`, `E1–E14`), separate node/edge verification ratios, milestone count, and `local` vs. `two-pass` scope note |
| [`output.md`](output.md) | Structural reading note, `¶1–¶3` local narrowing vs. `¶1–¶11` `two-pass` clarification, `N/A` divergence note, Step 7 limits, and reader's first rep |
