# Prompt & Run Metadata — `arm-d-andy`

## Run Metadata

- **Arm role:** **Arm D** — run **with `intro-mapper` v1.1 skill, without Simon's narration** (and without reading existing maps or comparison results).
- **Source run:** Repackaged without rerun from [`entries/entry-03/independent-ai-run/`](../../independent-ai-run/README.md) (executed `2026-12-06T06:07:46Z`–`2026-12-06T06:19:25Z`, Run 1).
- **Run 1 model metadata:**
  - Harness / provider (verified from thread run log): T3 Code (`antigravity`)
  - Requested model / router slug (verified from thread run log): `gemini-pro-orchestrator-neon`
  - Executed worker slug (verified from thread run log `executedModel`): `gemini-flash-worker-agy`
  - Model mapping (user-reported): `gemini-pro-orchestrator-neon` routes orchestration/planning (`neon`) and execution (`hydrogen` / **Gemini 4 Hydrogen**)
  - Public release / exact checkpoint build ID: `unknown` (not exposed in thread run metadata)
- **Skill & version:** [`entries/entry-03/skill/SKILL.md`](../../skill/SKILL.md) — `intro-mapper` **v1.1** (`3 December 2026`, commit `36de2994c9c9a683296c4b341815f5df1cb3bd8a`).
- **Source paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Mapped span:** Pages 1–3, paragraphs `¶1–¶11` (`1. Introduction` and `2. Literature review`, stopping strictly before `3. Method`). Pages 4–15 were not read.
- **SVG renderer (staged 7 December 2026):** `mise` Node `v26.14.0` (`npx` `11.21.3`) running `@mermaid-js/mermaid-cli@12.2.0` (`mmdc` `12.2.0`).

---

## Comparison-Criteria Separation Note

- **Did the user run prompt explicitly list the four comparison criteria (`R1–R4`: unstated/implicit landing, late/distributed gap, narrowing ladder, node/edge anchoring)?**
  - **No.** Andy's verbatim Run 1 prompt did **not** name the comparison rubric (`R1–R4`), unstated/implicit landings, late/distributed gaps, narrowing ladders, or `two-pass` structure. It asked only to: read `entries/entry-03/skill/SKILL.md`, map pp. 1–3 (`¶1–¶11`) without reading Simon's narration, existing maps, or comparison results, write independent reading bullets first, run `intro-mapper` once, and save *"the prompt, paragraph inventory, two Mermaid maps, and the node/edge evidence table with page numbers, short quotes, and verification labels"*.
  - **What came from `intro-mapper` v1.1 (`SKILL.md`):** The structural rules that shaped the output — layout check (`F-1`), 1-paragraph = 1-node grain (`F-5`), `two-pass` milestone alternatives (`F-6`), implicit dashed landings (`F-4` / Step 4), edge gate (`F-7` / Step 6), and 3–8 word verbatim anchor quotes — were all supplied by `entries/entry-03/skill/SKILL.md` v1.1, not by the user prompt. This arm therefore tests **skill transfer without Simon's narration**, not independent discovery without the skill.

---

## Verbatim User Run Prompt (Run 1, `2026-12-06T06:07:46Z`)

```text
Find the local `tesolchina/promptpraxis` checkout under `~/Developer/projects`. If it isn't there, clone https://github.com/tesolchina/promptpraxis.git to `~/Developer/projects/promptpraxis`. Do not overwrite any existing folder.

Find my local copy of Jwa (2027), “Enhancing learner autonomy with ChatGPT in L2 writing” (DOI: 10.1016/j.jslw.2026.101387). Search by filename in the checkout, Downloads, and Drive/Work. Verify the DOI or title before using it. If you still can't find it, stop and tell me where you looked.

Read `entries/entry-03/skill/SKILL.md`. Use only pp. 1–3, paragraphs 1–11 (Introduction + Literature Review, stop before Method). Don't read Simon's narration, the existing maps, or the comparison results. Write independent reading bullets, then run intro-mapper once. Save the prompt, paragraph inventory, two Mermaid maps, and the node/edge evidence table with page numbers, short quotes, and verification labels. Mark it as an independent AI run. Report the output paths. Don't upload the PDF, post to GitHub, or push anything.
```

---

## Step 0 Contract / Expanded Execution Record (From Run 1 `independent-ai-run/prompt.md`)

> *Note:* [`entries/entry-03/independent-ai-run/prompt.md`](../../independent-ai-run/prompt.md) also stored an expanded Step-0 self-instruction summarizing `SKILL.md` Steps 0–7 alongside the Step 0 Input/Output Contract stated before reading. It is preserved verbatim below for completeness; it was written by the Run 1 agent from `SKILL.md`, not supplied by the user.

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
