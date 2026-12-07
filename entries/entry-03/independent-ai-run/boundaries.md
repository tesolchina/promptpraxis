# Output 1 — Section Boundaries, Layout Check & Merge Log

> **Run Classification:** **Independent AI Run** (`intro-mapper` v1.1)  
> **Source Paper:** Soomin Jwa (2027), *"Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom"*, *Journal of Second Language Writing* 75, 101387. DOI: `https://doi.org/10.1016/j.jslw.2026.101387`  
> *(Note on title: The prompt refers to the paper in shortened form as "Enhancing learner autonomy with ChatGPT in L2 writing"; the published page 1 heading reads "Enhancing learner autonomy: Action research in a ChatGPT-assisted L2 writing classroom", with a minor publisher glyph artifact `classroomṅ` in the extracted text layer. Paywalled source file is not linked or redistributed.)*

---

## Layout Check (Step 1 / Failure F-1)

- **Column structure:** **Single-column** throughout pages 1–3 (`x = 39` body left margin, `x = 51` paragraph first-line indent, ~466 pt line width).
- **Re-attached paragraphs across page breaks:** **2** (both verified by body-text syntax and unindented continuation lines at `x = 39`):
  1. **`¶2` (pp. 1–2):** Page 1 ends `"...stripping students of their creativity,"` → Page 2 starts unindented at `x = 39` with `"critical thinking, and writing competence (p. 2)."` (`verified`).
  2. **`¶8` (pp. 2–3):** Page 2 ends `"...during different stages of writing (preparation, editing,"` → Page 3 starts unindented at `x = 39` with `"proofreading, and reflection)."` (`verified`).
- **Uncertain boundaries remaining:** **0**.

---

## Section Boundaries (Body-Text Verified)

- **Excluded front matter (p. 1):** Title, author/affiliation (`Dept. of English Education, Kongju National University...`), and `ABSTRACT` (p. 1) are outside the mapped sections.

### 1. `1. Introduction` — 3 paragraphs (`¶1–¶3`, pp. 1–2)

- **Start boundary (`¶1`, p. 1):**
  - First sentence: *"Since its public release in November 2022, ChatGPT (GPT-3.5) has been embraced by diverse sectors of society, with wide-ranging implications for educational contexts."*
- **End boundary (`¶3`, p. 2):**
  - First sentence: *"Investigating these concerns and aiming to advance current discussions in L2 writing, the present study examines a pedagogical model that fully integrates ChatGPT into all stages of the writing process—planning, drafting, and revising—within an authentic South Korean university-level EFL writing class."*
  - Closing sentence ends on `"The present study’s unique contribution lies in developing a pedagogically sound AI-assisted writing classroom model and examining its effectiveness in enhancing students’ AI literacy."` (p. 2).

### 2. `2. Literature review` — 8 paragraphs (`¶4–¶11`, pp. 2–3)

- **Start boundary (`¶4`, p. 2):**
  - First sentence: *"The advent of GenAI tools, such as ChatGPT, heralded groundbreaking changes in L2 writing pedagogy."*
- **End boundary (`¶11`, p. 3):**
  - First sentence: *"Adopting action research methodology, the present study is designed to analyze the implementation of ChatGPT in an authentic L2 writing classroom, with the aim of developing a thorough instructional model that fosters student agency and autonomy."*
  - Closing move: Colon-introduced Research Question lead-in (`"The research question guiding the present study is as follows:"`, p. 3) followed by the indented display Research Question (`"How do students engage with the evolving instructional model in the ChatGPT-assisted L2 writing classroom?"`, p. 3).

### Hard Stop — `3. Method` (Excluded)

- **Boundary (`3. Method` / `3.1. Context and participants`, p. 3):**
  - First body sentence: *"The present study is part of a larger project concerning ChatGPT-assisted L2 writing."*
  - Mapping stops strictly before `3. Method` on page 3. Pages 4–15 were not read.

---

## Grain & Merge Log (Step 2 / Failure F-5)

- **Grain default applied:** **1 paragraph = 1 node** (`one node, one page, one anchor`).
- **Merges performed:** **None (0 merges)**.
- **Node count reconciliation:**
  - `1. Introduction`: 3 paragraphs (`¶1–¶3`) → **3 nodes** (`P1–P3`).
  - `2. Literature review`: 8 paragraphs (`¶4–¶11`) → **8 nodes** (`P4–P11`).
  - **Total mapped:** `11 paragraphs − 0 merges = 11 nodes`.
  - *Note on `¶11` and the indented Research Question line:* The Research Question line on p. 3 is grammatically governed by the colon at the end of `¶11`'s prose (`"...is as follows:"`) and is retained inside Milestone node `P11` rather than split into a separate sentence-level node, preserving `node count = paragraph count (11)`.

---

## Architectural Flag (Step 5 / Failure F-6)

- **`two-pass` structure:** Jwa (2027) previews and declares her full-process action-research pedagogical model early at the end of `1. Introduction` (`¶3`, p. 2, without stating a research question), then re-derives the empirical and pedagogical need for that model across `2. Literature review` (`¶4–¶10`, pp. 2–3) before re-declaring it and producing the Research Question milestone in `¶11` (p. 3). Per `intro-mapper` v1.1 Step 5, the two sections are flagged **`two-pass`** and mapped separately rather than forced into a single continuous vertical ladder.
