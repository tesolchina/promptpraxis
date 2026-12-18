# Entry 04 — five-part outline (18 Dec 2026)

Working title: *From idea to manuscript: an end-to-end AI research pipeline*

Source anchor: Lu, C., Lu, C., Lange, R. T., Yamada, Y., Hu, S., Foerster, J., Ha, D., & Clune, J. (2026). Towards end-to-end automation of AI research. *Nature*, 651, 914–919. https://www.nature.com/articles/s41586-026-10265-5

Source code (Apache 2.0):
- Template-based + Automated Reviewer: https://github.com/SakanaAI/AI-Scientist
- Template-free, agentic tree search: https://github.com/SakanaAI/AI-Scientist-v2

Feishu planning doc: https://my.feishu.cn/docx/QvbHdqBznoYIkZxyNDMcOEW3nIc
Cadence: drafts to Traci & Breman by end Dec; publish Jan 15, 2026 (per planning doc).

## Scope note

Entry 04 reads the Nature paper and walks through its source codes; it does not
replicate the pipeline. The reader invitation and try-out belong to Entry 05.

## Status

| Part | What the reader ends up agreeing with | Status |
|---|---|---|
| 1 | Entries 1–3 used AI for bounded single tasks; the paper takes on the whole research life cycle | Pending |
| 2 | The AI Scientist runs one pipeline — idea, novelty check, experiment, write-up, review — in two modes | Pending |
| 3 | What the two public repos actually contain, and what a reader can inspect without running them | Pending |
| 4 | What the evidence shows: one workshop pass, and the failure modes and limits the authors report | Pending |
| 5 | What we chose to cover, the boundaries, and the bridge to Entry 05 | Pending |

## Part 1 — What the series has covered so far (problem)

- Recap Entry 01: plain sentences in, working artefact out.
- Recap Entry 02: agentic mini apps replaced off-the-shelf Zotero/Feedly for locating and curating literature.
- Recap Entry 03: a written reading routine, taught to an agent and applied at scale, still with the human in the loop for judgement.
- Each earlier task was bounded: one lesson, one feed, one paper. The human chose the input, judged the output.
- Turn: Lu et al. (2026) ask what happens when an AI system navigates the entire research life cycle — conception to publication.
- Open: standfirst still pending; working title above.

## Part 2 — The basic idea: one pipeline, from idea to review

- Pipeline phases: LLM idea proposal → novelty check (Semantic Scholar API + web access) → experiment execution → plotting and feedback → manuscript writing (LaTeX template) → Automated Reviewer.
- Two execution modes:
  - **Template-based**: a human-provided code template scaffolds a training run; the system plans a multi-step experiment (up to five experiments), edits code through Aider, auto-debugs (up to four retries per experiment, 7,200 s timeout per run), keeps an experimental journal as memory.
  - **Template-free**: no starting code; generalized ideation, an experiment progress manager over four stages (preliminary investigation → hyperparameter tuning → research agenda execution → ablation studies), and a parallelised agentic tree search.
- The Automated Reviewer: five independent reviews ensembled, then a meta-review in which the model acts as area chair; scores soundness, presentation, contribution, overall quality, confidence; NeurIPS 2022 reviewer guidelines; built on o4-mini.
- Validation: decisions compared against OpenReview/ICLR human decisions; balanced accuracy comparable to humans; F1 above inter-human agreement in the NeurIPS 2021 consistency benchmark; possible contamination noted (69% pre-cutoff vs 66% post-cutoff), post-cutoff still human-comparable.
- Models in the template-free system: o3 for ideation and code critique, Claude Sonnet 4 for code generation, GPT-4o for vision-language tasks, o4-mini for review.

## Part 3 — Looking at the source codes (hands-on code walkthrough)

### Repo 1: AI-Scientist (template-based + reviewer) — SakanaAI/AI-Scientist

- `launch_scientist.py`: entry point for a full generation run.
- `ai_scientist/`: idea generation, experiment execution, manuscript generation modules; prompts live here.
- `review_ai_scientist/` and `review_iclr_bench/`: the Automated Reviewer and its benchmark against OpenReview decisions.
- `templates/`: three starting scaffolds — NanoGPT (character-level language model), 2D diffusion, Grokking.
- `example_papers/`: ten AI-generated papers readers can read directly without running anything.
- `experimental/`: experiment journal and logging outputs.

### Repo 2: AI-Scientist-v2 (template-free) — SakanaAI/AI-Scientist-v2

- `launch_scientist_bfts.py`: entry point for the tree-search run.
- `ai_scientist/`: four-stage experiment manager, tree search node types, VLM critique hook, HuggingFace Hub dataset access.
- `bfts_config.yaml`: model choices, budgets and search parameters.
- Node types worth naming: hyperparameter, ablation, replication, aggregation; buggy nodes are re-debugged, non-buggy nodes refined; best-first selection guided by GPT-4o.

### What a reader can inspect without running anything

- Prompts, config, templates, example generated papers, reviewer prompts and benchmark results.
- What needs a real run: any new generated paper; v2 additionally requires Linux + NVIDIA GPU/CUDA and takes several hours to over 15 h per paper.

### Safety caution (publish with the code links)

- The codebase executes LLM-written code: potentially dangerous packages, web access, spawned processes. Both READMEs recommend a containerised sandbox with restricted web access.
- We do not endorse running an unvetted pipeline on a local machine; the entry links the repos and states this boundary.

## Part 4 — What the evidence shows: one workshop pass, and the limits

- Human evaluation: three manuscripts submitted to the ICLR 2025 ICBINB workshop with leadership and IRB approval (UBC H24-02652); reviewers blind to which submissions were AI-generated.
- One manuscript scored 6.33 (6 / 7 / 6), above the workshop acceptance threshold; ranked in the top 45%; withdrawn after review per the pre-established protocol. The other two did not meet the bar.
- Author-stated limits:
  - One of three accepted; workshop acceptance ~70% vs ICLR main conference ~32%; not yet at main-conference standard, nor consistent at workshop level.
  - Failure modes: naive or underdeveloped ideas, incorrect implementation of the main idea, weak methodological rigour, experimental implementation errors, duplicated figures between main text and appendix, hallucinations including inaccurate citations.
  - Only computational experiments; no wet-lab or physical experiments.
  - Open risks: overwhelming review systems, inflating credentials, uncredited reuse of others' ideas, job displacement, unethical or dangerous experiments; open-ended exploration safety still under-researched.
- Trends the authors report: paper quality improves with underlying model release date (P < 0.00001) and with test-time compute budget; task length AI can reliably complete is doubling roughly every seven months.

## Part 5 — What we chose to cover, and the bridge to Entry 05

- This entry is a conceptual read plus a source-code walkthrough, not a replication; we do not run the pipeline or reproduce its numbers.
- Series rule held throughout: the agent reasons and arranges; the source supplies the facts; the person judges.
- What Entry 05 will do: invite readers to inspect or remix — run the reviewer on an existing paper, read an example generated paper against a human one, or adapt the idea to a narrow local task — and share what they find.
- Open: whether Entry 04 keeps Andy/Winnie as guest authors; standfirst; one figure (pipeline phases, redrawn from Fig. 1a or our own beat diagram, per series rule that no entry ships without pre-rendered figures).
