# Entry 04 — outline v4 (26 Dec 2026)

## Sources and links

- Lu, C. et al. (2026). Towards end-to-end automation of AI research. *Nature*, 651, 914–919. https://www.nature.com/articles/s41586-026-10265-5
- Code v1 (template-based, with Automated Reviewer): https://github.com/SakanaAI/AI-Scientist — Apache 2.0
- Code v2 (template-free, agentic tree search): https://github.com/SakanaAI/AI-Scientist-v2 — Apache 2.0
- Gibney, E. (2026). How AI slop is causing a crisis in computer science. *Nature News*. https://www.nature.com/articles/d41586-025-03967-9
- Beel, J., Kan, M.-Y. & Baumgart, M. (2025). Evaluating Sakana's AI Scientist: bold claims, mixed results, and a promising future? arXiv:2502.14297 https://arxiv.org/abs/2502.14297
- Alam, N., Maniktala, M., Mostafavi, B., Chi, M., & Barnes, T. (2023). Does knowing when help is needed improve subgoal hint performance in an intelligent data-driven logic tutor? *AAAI-23 Proceedings*, 15895–15902. https://ojs.aaai.org/index.php/AAAI/article/download/26887/26659 (verified; supports the adaptive-hint-timing topic)
- Feishu draft: https://my.feishu.cn/docx/NC4Ud7RvRoUEwJxh80hcxsWlnIf
- Code pass verified against shallow clones on 24 Dec 2026; notes in `notes/upstream-code-and-outputs-25dec.md`.

## Decisions to confirm before drafting

- Title: **How can an AI agent conduct research autonomously?** (confirmed 26 Dec 2026; h1 updated in Feishu).
- **Standfirst.** Confirmed draft wording in the Feishu doc ("New Standfirst" paragraph); one sentence in the Entry 01–03 style connecting the series through-line: Entries 01–03 handed the agent one bounded task each; this entry follows a system that claims the whole research lifecycle. No Chinese remains in the entry body.
- **Co-author Cici LUO.** Only co-author for Entry 04 (Andy / Winnie do not appear). Portrait: `assets/cici-luo-portrait.jpg` (Feishu folder: https://my.feishu.cn/file/FDwsbUtDmoZrqNxI1TFcQV6onjf ). Profile: third-year undergraduate, Biology, Hong Kong Baptist University. Byline card after the standfirst: name, role line, one-line bio.
- **Language.** All Chinese is removed from the entry body; Chinese notes stay in internal planning docs only.

## What v4 changes from v3

- The five parts are remapped to the module order agreed in the Feishu draft: pipeline overview → Module 1 ideation → Module 2 experiments → Module 3 writing and review → human in the loop. v3's evidence/ablation material folds into Part 4; the bridge-to-Entry-05 material folds into Part 5.
- Outline stays bullet points and links; Simon writes the prose. No generated manuscript, submission, or deep experiment is claimed as ours.

## Part 1 · An autonomous pipeline for doing research on AI

- Recap Entries 01–03: one bounded task each — an artefact from plain sentences; a rebuilt feed and reference manager; a reading routine taught to an agent and applied at scale, with the human still judging each result.
- The bigger claim: one system that proposes an idea, checks it against the literature, runs the experiment, writes the manuscript, and reviews the result.
- Scope: plain-language reading of the Nature paper, then our operational look at the open code. Cross-field transfer (biology, chemistry, humanities) and the reader invitation are Entry 05's case.
- Audience: no CS/AI background assumed.
- **Visual V1:** two-column comparison — three bounded-task cards (Entries 01–03) vs a lifecycle arrow (idea → novelty check → experiment → manuscript → review).

## Part 2 · Module 1 — Ideation

**Draft status (26 Dec, Feishu rev 826):** latest prose in the Feishu doc — upstream four stages (input/seeding, idea proposal and archiving, novelty filtering and verification, candidate selection) + novelty ≠ validation caveat; our own four-step run (topic, generation/reflection, literature check, debate/selection) + three boundaries. Extracted draft state and gateway Gemini check: `notes/gemini-share-draft-26dec.md`.

- What the module does: grow an archive of research directions and hypotheses inside a user-specified ML subfield; each idea carries a title, the reasoning, why it matters, and a proposed experimental plan.
- Novelty check against the literature: Semantic Scholar API; OpenAlex noted as an alternative to verify.
- v1 path: idea generation prompts and few-shot examples in `ai_scientist/generate_ideas.py` and `fewshot_examples/`; novelty filter before experiments.
- v2 path: `perform_ideation_temp_free.py` — a topic Markdown (Title / Keywords / TL;DR / Abstract) seeds ideation JSON; no starting template.
- Models in the template-free system: o3 for ideation and code critique, Claude Sonnet 4 for code generation, GPT-4o for vision-language tasks, o4-mini for review.
- What the module does not do: it does not validate the idea's correctness; a known field idea can be re-proposed as novel (see Beel et al. 2025 audit, below).
- **Visual V2:** ideation flow — topic/subfield → idea archive → novelty check → candidates passed to experiments. **Done (26 Dec):** redrawn as our own SVG/PNG, placed in Feishu Part 2 (Fig. 1 upstream, Fig. 2 our run); assets in `assets/`, mirror `blog-site/ieee/assets/`. See `notes/ideation-flow-figures-26dec.md`.

## Part 3 · Module 2 — Experiments

- What the module does: execute the proposed experiments, log results, and visualise for the write-up.
- v1 (template-based): a human-provided scaffold — official templates NanoGPT, 2D Diffusion, Grokking; community templates also checked in; the system plans up to five experiments, edits code through Aider, debugs its own failures, and keeps an experimental journal as memory. Stage order `generate_ideas → perform_experiments → perform_writeup → perform_review`; entry `launch_scientist.py`.
- v2 (template-free): progressive best-first agentic tree search over four stages (preliminary investigation → hyperparameter tuning → research agenda execution → ablation studies), guided by an experiment manager agent; entry `launch_scientist_bfts.py`, config `bfts_config.yaml`; built on the AIDE project; node types include hyperparameter, ablation, replication, aggregation.
- Data: no standalone front-loaded EDA stage in either version; data inspection happens inside experiment nodes. v1 works on small character-level text sets prepared by the template; v2 takes a broad topic description plus an optional dataset reference (`--add_dataset_ref`).
- Compute and environment: v2 needs Linux + NVIDIA GPU/CUDA; a single paper can run many hours. Expected inputs: template/subfield, base model and provider API key, novelty engine, number of ideas, GPUs.
- Safety boundary: the codebase executes LLM-written code, may use potentially dangerous packages, uncontrolled web access, and spawn processes; run in a restricted container, and state this boundary in the entry.
- **Visual V3:** repo/entry-point call graph from the cloned trees — v1 linear stages vs v2 tree search.

## Part 4 · Module 3 — Writing and reviewing a manuscript

- Write-up module: produce a concise manuscript in the standard ML conference-paper style (LaTeX); plotting and VLM figure review feed back into the draft.
- Automated Reviewer: five independent reviews ensembled, then a meta-review where the model acts as area chair; scores soundness, presentation, contribution, overall quality, confidence; NeurIPS 2022 reviewer guidelines; built on o4-mini. Code in `review_ai_scientist/`; benchmark against OpenReview/ICLR decisions in `review_iclr_bench/`.
- Evidence reported by the authors:
  - Reviewer calibration: compared against human reviewers on acceptance prediction; balanced accuracy 0.69 vs 0.66; F1 0.62 vs 0.49; after the training cutoff the two level at 0.66, with possible contamination noted and judged small.
  - Ablations: paper quality rises with test-time compute and with base-model quality; future models are expected to improve. Report as the authors' finding, not our focus.
  - Real-world test: three manuscripts submitted to the ICLR 2025 ICBINB workshop (blind to reviewers, per pre-agreed protocol); scores 6 / 7 / 6, average 6.33, top 45% of 43 submissions; the accepted paper was withdrawn after review per the agreed protocol. The workshop bar is lower but non-trivial; place this in the wider "AI slop" context, citing Gibney (2026).
  - Author-stated failure modes: underdeveloped ideas, implementation that misses the main idea, weak methodological rigour, duplicated figures between main text and appendix, hallucinated or inaccurate citations.
- Independent audit to set beside the authors' report: Beel et al. (2025) installed v1 and ran their own experiments — 42% of proposed experiments failed on coding errors; several well-known ideas were reported as novel; generated manuscripts carried a median of five citations; a paper cost USD 6–15; summary: a rushed undergraduate paper at a speed no human matches. Both readings are needed.
- Scope limit: ML-only, because experiments run on a computer; the experimentation module is field-specific; ideation and write-up travel more readily to other fields.
- **Visuals:** V4 reviewer calibration (AI vs human); V5 ablation sketches (compute, base model); V6 venue-bar ladder (top-tier conference → workshop; where the generated paper landed).

## Part 5 · How to keep human in the loop

- Series rule held throughout: the agent reasons and arranges; the source supplies the facts; the person judges.
- Human touchpoints, stage by stage:
  - Choice of subfield/topic and the starting template (or none, in v2).
  - Reading the novelty check and deciding which candidates are worth running.
  - Reviewing experiment output and figures before the manuscript is drafted.
  - Judging the reviewer's scores and weaknesses against the field's own criteria; the reviewer is calibrated on ML conferences and is triage, not verdict.
- Our own hands-on pass (smallest feasible slice): clone → map inputs → run a defined slice → record a written run report — environment and sandbox, exact config and inputs, each stage's output, figures/screenshots, where it blocks, what a full run still needs. No wet-lab ground truth is sent to the model.
- What Entry 04 does not claim: we do not replicate the pipeline's numbers; we do not defend the generated papers' findings; run scope (full replication vs reviewer-only or single-stage slice) and the starting subfield/venue remain open.
- Bridge to Entry 05: whether the pipeline travels to biology, chemistry or the humanities, and the reader invitation (reviewer-only check on one manuscript; side-by-side read of a generated and a human paper; small remix of one loop in the reader's own subject) are deferred to Entry 05.
- **Visual V7:** our run-report dashboard — config card, stage outputs, figures, blockers; screenshots from our own run (placeholder until the slice runs).

## Open items before review (31 Dec 2026)

- Decide run scope: full replication vs reviewer-only or single-stage slice; pick starting subfield and venue.
- Confirm provider/model and API access for the run; set up the sandbox/container.
- Redraw V1, V3, V6 ourselves; no copied figure from the paper. V2 (ideation flow) done 26 Dec.
- Verify citation metadata: Lu et al. pages; Gibney Nature News date and title; Beel et al. arXiv details; the ITS meta-analysis suggested by Gemini (Ma et al. 2014) before it goes into the entry.
- Feishu cleanup: move the Part 1 recap/scope/audience/Visual V1 bullets currently sitting under Part 2 back to Part 1.
- Cici LUO portrait and bio done (third-year Biology undergraduate, HKBU); finish the standfirst.
- Move the old 18 Dec draft's biology Part 5 and appendix to Entry 05 materials; remove from the Entry 04 body.
