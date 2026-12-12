# Prompt & Run Metadata — `arm-e-winnie`

## Run Metadata

- **Arm role:** **Arm E** — run **with `intro-mapper` v1.1 skill, without Simon's narration** (and without reading the existing repo `demo/` maps or `comparison/` scores/results).
- **Source run:** Executed `2026-12-06` (`17:05–17:10 HKT`), summary posted in Issue #31 [`#issuecomment-7454980935`](https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7454980935), and packaged into `arm-e-winnie/` on `2026-12-09` without re-running or changing any node/edge counts or verification labels.
- **Model metadata:**
  - Harness / provider: Antigravity
  - Model: **Gemini 4 Hydrogen**
- **Skill & version:** [`entries/entry-03/skill/SKILL.md`](../../skill/SKILL.md) — `intro-mapper` **v1.1** (`3 December 2026`, commit `36de2994c9c9a683296c4b341815f5df1cb3bd8a`).
- **Source paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`
- **Mapped span:** Pages 1–3, paragraphs `¶1–¶11` (`1. Introduction` and `2. Literature review`, stopping strictly before `3. Method`). Pages 4–15 were not mapped.

---

## Comparison-Criteria Separation Note

- **Did the user prompt name `R1–R4`, `two-pass`, or implicit landings?**
  - **No.** In the 6 December 2026 turn that triggered this run, Winnie pointed to Andy's `#issuecomment-7452946984`, noted that the project's skill and entry are in English, and asked the agent to re-run her contribution in English without posting to GitHub.
  - **What came from `intro-mapper` v1.1 (`SKILL.md`):** The `1 paragraph = 1 node` grain (`F-5`), layout and cross-page boundary checks (`F-1`), `two-pass` milestone rule (`F-6`), dashed `inferred` implicit landings (`F-4`), strict transition edge gate (`F-7`), and 3–8 word anchor quotes all came directly from `entries/entry-03/skill/SKILL.md` v1.1.
  - **Session provenance transparency:** Earlier in the same workspace conversation (prior to the English `intro-mapper` v1.1 run), the user had asked the agent to summarize Issue #31 and `transcript_entry03.txt` and build an initial Chinese reading prototype. When executing the 17:05 HKT English run, the agent reset strictly to `entries/entry-03/skill/SKILL.md` v1.1 + `Jwa-2027-JSLW-75-101387.pdf` (pp. 1–3) without consulting `entries/entry-03/demo/`, `comparison/arm-b/`, or `comparison/scores.md`. Per `#7472842152`, this arm is cited as **with the skill, without the narration**, testing skill transfer and reproducibility.

---

## User Request That Triggered the English `intro-mapper` Run (`2026-12-06T17:05:41+08:00`, translated from Chinese)

```text
Referring to teammate Andy's Issue #31 comment (https://github.com/tesolchina/promptpraxis/issues/31#issuecomment-7452946984): explain what Andy contributed, run a comparable independent contribution for me in English matching the repo's skill and article language, and do not post the comment to GitHub yet.
```

---

## Step 0 Contract Executed Before Reading / Mapping

1. **Inputs:** Local PDF copy of Jwa (2027), DOI `10.1016/j.jslw.2026.101387`; sections in scope = `1. Introduction` (`¶1–¶3`) and `2. Literature review` (`¶4–¶11`), stopping strictly before `3. Method` on p. 3.
2. **Outputs committed:**
   - Section boundaries and layout check (`1` single-column layout, cross-page re-attachments, paragraph counts).
   - Paragraph inventory (`11` paragraphs = `11` nodes, one move label + 3–8 word verbatim anchor quote + page per paragraph).
   - Two section Mermaid maps (`1. Introduction` and `2. Literature review`) plus combined two-subgraph container.
   - Full node and edge claims table applying Step 6's edge gate (`verified` / `inferred` / `unverified`), reporting node and edge ratios separately.
   - Step 5 milestone edge count (`P11` RQ).
   - Step 7 plain-sentence limits list and numbered reader's first rep.
3. **Non-outputs:** No evaluation of study quality, no prose summary of findings beyond p. 3, and no redistribution of the paywalled PDF.
