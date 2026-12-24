---

## Recommendation report — which first idea to pursue (24 Dec 2026)

### Method

- **Scholarship scan:** OpenAlex (works from 2024 onward) and arXiv recent listings, run for the three candidate ideas below. Counts are broad full-text search counts, not strict topic-level saturation; the arXiv titles are the more directional evidence.
- **Model feedback:** DeepSeek `deepseek-v3.2` consulted through the CheaperInference OpenAI-compatible gateway, acting as a research-methods reviewer. Its input included the scan evidence and our sandbox constraints. Model feedback is advisory, not a literature verdict.
- **Tooling note:** the Semantic Scholar key in the keys document returned HTTP 403 on probe; when the ideation module is actually run, the novelty filter should rely on OpenAlex until a working S2 key is confirmed.

### What the scan shows

**Idea 1 — Validation-first run on an existing v1 template (Grokking / NanoGPT / 2D Diffusion).**
This is a pipeline and configuration test, not a research contribution. No literature gap is claimed.

**Idea 2 — Agent planning/reflection-loop comparison on a public agent benchmark.**
The area is crowded. arXiv 2025–2026 shows an active stream of reflection frameworks (e.g., SPIRAL, SAMULE, ReflAct, Memento 3, REFLECT) alongside many agent surveys and benchmarks. The open questions have moved from whether reflection helps to under what task structures and cost constraints it adds marginal value; a standard-benchmark comparison would likely be incremental, and robust loop evaluation is compute-intensive.

**Idea 3 — eLearning-adjacent, computer-only: agent tutoring dialogue / knowledge tracing on a public dataset.**
arXiv 2026 shows an emerging wave of agentic tutoring work (e.g., Papersmith, REAT, CoLearn, withholding-answer tutor, EvalConvoLearn), and LLM-for-education surveys are heavily cited. The wave is strong on demonstration but thin on systematic, closed-loop computational experiments that test specific pedagogical variables.

### DeepSeek reviewer feedback (ranked)

1. **Idea 3 first.** Most defensible gap for an education venue: a sandbox-compatible setup that uses simulated student interactions on public data to run agentic experiments on specific pedagogical principles, rather than one-off human evaluations or simplistic answer-correctness metrics.
2. **Idea 1 as a prerequisite.** Necessary engineering step to confirm the pipeline, but it does not itself answer the literature-gap criterion.
3. **Idea 2 last.** Too crowded and technically nuanced for a first run aimed at non-CS readers.

### Recommendation

- **Take Idea 3 as the research first run; do Idea 1 as a short validation milestone immediately before it.** Do not aim the first run at a publishable result; aim to prove the loop works end to end on public data, with interpretable outputs.
- **Deprioritise Idea 2** unless a later cycle needs an agent-architecture angle.

### Proposed first slice (Idea 3)

**Working title:** An AI Scientist test of hint-timing policies in programming tutoring.

- **Dataset/simulation:** a public, anonymised programming-tutoring log (submissions + tutor hints; candidates to locate and confirm, e.g., DataShop / ASSISTments-style tutoring corpora). Use a **rule-based simulated student** grounded in the dataset's historical patterns (3–5 struggle states such as syntax error, logic flaw, blank submission, with probabilistic pathways to success). Do **not** train a black-box LLM-as-student for the first slice.
- **Agent action space:** the tutoring agent chooses a hint from a taxonomy derived from the dataset (e.g., syntax pointer, logic analogy, worked-example snippet).
- **Experimental manipulation:** 2–3 heuristic hint-timing policies from educational theory — hint immediately on first error; allow two struggle states before hinting; never hint, only final feedback.
- **Metrics:** steps to correct solution (learning efficiency); success rate across struggle states (robustness); total hint volume as a cognitive-load proxy; policy changes across sessions (adaptability).
- **Non-goals for this slice:** real learners, trained simulated student, LLM-generated hint content, knowledge-tracing backbone. These are later cycles.

### Open risks and items to confirm

- Validity of the rule-based simulation is the main feasibility risk; keep struggle states and transitions transparent and auditable.
- Confirm a suitable public dataset and a sandbox-scorable eval before the run.
- Verify AIED 2027 abstract deadline (22 Jan 2027) and whether the first slice can be framed for that track; otherwise target a later workshop.
- Confirm provider/model access and the OpenAlex novelty filter; resolve the S2 403 before relying on that engine.
