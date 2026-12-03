# Entry 3 — demo layer: reading Jwa (2027), Introduction and literature review

**Paper:** Jwa, S. (2027). Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom. *Journal of Second Language Writing* 75, 101387. DOI: https://doi.org/10.1016/j.jslw.2026.101387

The local copy is paywalled. These materials are prepared for **personal study and demonstration only**; they quote short citation-level phrases, carry no PDF, and must be readable without the paywalled file at hand.

## What is in this folder

| File | Encodes |
|------|---------|
| `claims-check.md` | Two tables. (a) A paragraph map of every paragraph in §1 and §2: paragraph number, page, rhetorical move, short quoted anchor, verification status. (b) Simon's six spoken claims checked one by one against the paper, with page, anchor phrase, verdict, and the concrete difference. |
| `intro-map.mmd` / `intro-map.svg` | §1 as a vertical narrowing ladder (society sectors → educational context → L2 writer → writing skill), with the criticism-then-offset reverse move visible as its own branch, landing on the study declaration. |
| `review-map.mmd` / `review-map.svg` | §2 as review blocks, each pointing to the point it actually lands on (feedback engagement gap, scaffolding/voice/agency gap, comprehensive-model gap). The research question is the milestone node. Implicit links are dashed and marked inferred; only stated pivots are solid. |
| `combined.mmd` / `combined.svg` | Optional join of the two maps at the study declaration. Use it for an overview; check the two single-section maps for paragraph-level detail. |

## How to check the map against the paper, paragraph by paragraph

1. Open the paper at §1 (p. 1–2). Take `intro-map.mmd` top to bottom: each node quotes a short phrase; find that phrase in the paragraph listed on the node.
2. For each edge, read the relation label (`narrows`, `offsets`, `documents`, `pivots`, `lands on`). Confirm the paragraph actually moves that way. A dashed edge means the link is reconstructed, not stated — treat it as a hypothesis to check, not a finding.
3. Move to §2 (p. 2–3). In `review-map.mmd`, follow one block at a time to the gap node it closes on. If a block closes on consensus, evidence, or a case rather than a missing point, the map does not send it to a gap node.
4. Cross-check every status in `claims-check.md` table (a) against the same paragraph. **verified** = move and anchor are visible in that paragraph; **inferred** = reconstructed from neighbours; **unverified** = could not be checked.
5. Then read table (b) claim by claim. The "Difference" column states where the spoken reading and the text diverge; do not smooth those differences into agreement.

## Tally

- Paragraph map: **verified 9 / 11**, inferred 2 / 11, unverified 0 / 11 (81.8% verified).
- Spoken claims: **成立 2 / 6**, 部分成立 4 / 6, 不成立 0 / 6.
- Paragraph counts, counted from the extracted text: §1 = 3 paragraphs; §2 = 8 paragraphs (five open p. 2, three close p. 3, one crosses the break). See the count note in `claims-check.md` for the discrepancy with the working brief.

## What these maps do NOT show

- **Evidence quality.** A node records that a study is cited; it does not judge the study's design, sample, or findings.
- **Citation density.** Counting references per paragraph is out of scope; the map records moves, not bibliography.
- **Disciplinary debate.** Only the positions Jwa reports are drawn; opposing literature outside this paper is not represented.
- **What the study actually delivered.** Results, analysis, and implications live after §3 Method and are not mapped here. The milestone research question is drawn; its answer is not.
- **Generalizability of the route.** The map demonstrates one reading of one paper; whether the same moves appear in other papers is a separate check.

## Do this on your own paper now (minimum action)

1. Pick a paper you are stuck on, open its Introduction.
2. Number each paragraph. For each one, write: page, one quoted anchor phrase, one rhetorical move in plain words.
3. Draw the Introduction as a ladder or chain. Mark any counter-move (criticism then offset, claim then reservation) as its own branch.
4. Move to the literature review. For each block, write what it closes on: consensus, evidence, a case, or a missing point. Draw an edge only to the point it actually closes on; leave implicit links dashed.
5. Find where the research question first appears. Check which edges truly lead to it.
6. Compare your spoken or written summary against your map: any summary claim without a node and anchor behind it is filler.

## Rendering note

All three `.mmd` files were rendered to SVG with Mermaid CLI `mmdc` 11.12.0 in this environment; no render failed. If a future render fails, record the failure message beside the file rather than substituting a hand-drawn image.
