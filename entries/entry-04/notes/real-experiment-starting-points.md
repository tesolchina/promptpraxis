---

## Proposed starting points — 24 Dec 2026

### A. Inputs the ideation module actually needs (checked against the cloned repos)

**v1 AI-Scientist (template-based)**
- `task_description`: a short brief of the subfield/experiment to work in.
- Template code: one of the provided `experiment.py` templates — NanoGPT, 2D Diffusion, Grokking. Ideas are constrained to what can be run with that code and its data.
- Number of ideas to generate, and number of reflection rounds per idea.
- Base LLM model + provider API key.
- Novelty engine: Semantic Scholar (`S2_API_KEY`) or OpenAlex; ideas too close to existing literature are filtered.
- A running list of ideas already generated in the run.

**v2 AI-Scientist-v2 (template-free, agentic tree search)**
- `goal`: the research goal/brief; `eval`: how a result is scored; `data_dir`: the dataset or data to work on.
- Base LLM model + provider API key; agent worker count and stage iteration settings.

**Constraint in both versions:** experiments must run in the sandbox on a computer. There is no wet-lab work and no real human participants; any eLearning angle must use a public, already-collected dataset and a score the sandbox can compute.

### B. Upcoming venues identified (checked 24 Dec 2026; confirm deadlines on OpenReview before committing)

- **AIED 2027** main track, Adelaide, 18–23 Jul 2027. Abstracts due **22 Jan 2027**; theme: human agency in AIED, pedagogically-grounded AI. The most eLearning-friendly main track. Full-paper deadline not yet confirmed on the conference site.
- **AAMAS 2027 workshops** (agentic AI / multi-agent), workshop papers due **23–26 Jan 2027**. Main technical track has closed.
- **ICLR 2027 SEA workshop** (Scaling Environments for LLM Agents), 29–30 Apr 2027; submission deadline to check.
- **LAK 2027** (Mar 2027); the XAI-Ed workshop deadline (4 Dec 2026) has already passed.

### C. Three candidate starting ideas

1. **Validation-first run (lowest risk).** Extend one existing v1 template — Grokking or NanoGPT — and push one idea through the full loop: ideation → experiment → write-up → review. Purpose is to confirm the pipeline, config and sandbox work before touching any non-CS topic. Suitable venue: any open ML/agentic workshop.

2. **Agentic AI architecture (closer to non-CS readers).** Compare LLM-agent planning and reflection-loop variants on a small public agent benchmark; run under v2 (template-free). Target: an AAMAS 2027 workshop or the ICLR 2027 SEA workshop. Still technical, but the object is "how an agent plans and revises its own work", which readers outside CS can follow.

3. **eLearning-adjacent, computer-only.** Agent-generated tutoring dialogue or knowledge-tracing strategy tested on a public, anonymised tutor dataset; target AIED 2027. Closest to eLearning, but the most setup work: a suitable public dataset and a sandbox-scorable eval have to be located first, and no real learners are involved.

### D. Decisions still needed

- Which repo to run: v1 template-based or v2 template-free.
- Which candidate idea (1–3) to take as the first run; whether the AIED 22 Jan abstract date is realistic.
- Dataset/eval availability for option 3.
- Provider and model for the run; the API key already recorded in this doc is not copied to any other file or public page.
- Run scope: full replication vs a single-stage slice.
