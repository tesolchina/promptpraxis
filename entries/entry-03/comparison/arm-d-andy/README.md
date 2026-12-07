# Arm D (`arm-d-andy`) — Run with `intro-mapper` v1.1, Without Narration

- **Origin:** Repackaged without rerun from [`entries/entry-03/independent-ai-run/`](../../independent-ai-run/README.md) (Run 1, `2026-12-06`).
- **Paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Model & skill version:** Provider `antigravity`, thread-log router `gemini-pro-orchestrator-neon` / `executedModel: gemini-flash-worker-agy` (user-reported executor: **Gemini 4 Hydrogen** under `neon` planning router; exact public checkpoint build ID `unknown`); `intro-mapper` **v1.1** (`3 December 2026`, commit `36de2994c9c9a683296c4b341815f5df1cb3bd8a`).
- **SVG renderer:** `mise` Node `v26.14.0` (`npx` `11.21.3`), `@mermaid-js/mermaid-cli@12.2.0` (`mmdc` `12.2.0`).

## Summary Metrics

- **Nodes:** `11 / 11 verified` (`100.0%`; `0` merges across `¶1–¶11`). Template-label provenance: `3 / 11 verified` out loud, `8 / 11 inferred`.
- **Edges:** `10 / 14 verified` (`71.4%`), `4 / 14 inferred` (`28.6%`), `0 / 14 unverified` (`4 / 4 verified` in `1. Introduction`; `6 / 10 verified`, `4 / 10 inferred` in `2. Literature review`).
- **Combined:** `21 / 25 verified` (`84.0%`), `4 / 25 inferred` (`16.0%`), `0 / 25 unverified`.
- **Milestone `P11` direct edges:** `3 / 14` (`LR-E7`, `LR-E8`, `LR-E9`); `11 / 14` do not point directly to `P11`.

## Files

| File | Description |
|---|---|
| [`prompt.md`](prompt.md) | Verbatim Run 1 user prompt, Step 0 contract record, comparison-criteria separation note, and model/skill/renderer metadata |
| [`map.mmd`](map.mmd) | Combined two-subgraph Mermaid container (`SEC1` Introduction + `SEC2` Literature review; zero added inter-section edges) |
| [`map.svg`](map.svg) | Pre-rendered SVG of `map.mmd` (`mmdc` `12.2.0`) |
| [`map-01-introduction.mmd`](map-01-introduction.mmd) | Section 1 (`1. Introduction`, `P1–P3`) Mermaid map with local-narrowing scope header |
| [`map-01-introduction.svg`](map-01-introduction.svg) | Pre-rendered SVG of `map-01-introduction.mmd` (`mmdc` `12.2.0`) |
| [`map-02-literature-review.mmd`](map-02-literature-review.mmd) | Section 2 (`2. Literature review`, `P4–P11`) Mermaid landing map |
| [`map-02-literature-review.svg`](map-02-literature-review.svg) | Pre-rendered SVG of `map-02-literature-review.mmd` (`mmdc` `12.2.0`) |
| [`anchors.md`](anchors.md) | Node and edge evidence table (`P1–P11`, `I-E1..4`, `LR-E1..10`), verification ratios, milestone edge count, and caption-audit flag |
| [`output.md`](output.md) | Structural reading note, `¶1–¶3` local narrowing vs `¶1–¶11` `two-pass` clarification, `N/A` divergence note, Step 7 limits, and first rep |
