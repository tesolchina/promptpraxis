# Entry 04 — Module 1 (Ideation): our code, notes, and upstream source map (26 Dec 2026)

Module 1 = idea generation + novelty check, the first phase of Lu et al. (2026).
This note records what **we** ran in our sandbox slice, what the upstream Nature
repos actually contain, and the file-by-file links. All upstream facts were read
from the public GitHub trees on 26 Dec 2026; our outputs are under
`experiments/hint-timing-sim/`.

## 1. What we did (our Module 1 slice)

Scope: a minimal, auditable ideation slice scoped to a CPU-only programming-tutoring
hint-timing simulator. It produces candidate ideas and a shallow novelty verdict;
no experiment was run, no paper drafted.

### Our code (repo: tesolchina/promptpraxis)

| File | Role | Link |
|---|---|---|
| `ais-ideation/run_ideation.py` | Gateway idea generator: follows the upstream idea-generation flow, three ideas with one refinement round each; LLM client pointed at the OpenAI-compatible gateway (`deepseek-v3.2`), not a first-party endpoint | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/run_ideation.py) |
| `ais-ideation/prompt.json` | Task description the idea generator sees: five-state Markov tutor simulator, three fixed hint policies, completion/steps/hints/struggle metrics; no new dataset or human participants | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/prompt.json) |
| `ais-ideation/seed_ideas.json` | Prior candidates carried into the idea archive | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/seed_ideas.json) |
| `ais-ideation/experiment.py` | Snapshot of the simulator the ideas are scoped to | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/experiment.py) |
| `ais-ideation/debate_select.py` | Two debaters + neutral judge over the generated ideas: independent ranking → one rebuttal round → judge selects; debaters `deepseek-v3.2` / `claude-sonnet-5.5`, judge `claude-opus-5.5`, all via the same gateway | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/debate_select.py) |
| `ais-ideation/README.md` | Provenance, run command, limits and caveats | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/ais-ideation/README.md) |

### Our outputs

| File | Content | Link |
|---|---|---|
| `results/ais_ideas.json` | Seed ideas plus generated ideas with Interestingness / Feasibility / Novelty ratings | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/results/ais_ideas.json) |
| `results/ais_novelty.json` | Per-idea OpenAlex hits and verdict; all `partial` (one query per idea, top five hits) | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/results/ais_novelty.json) |
| `results/debate_transcript.json` | Candidate list, round-1/round-2 debate, judge record | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/results/debate_transcript.json) |
| `results/selected_idea.json` | Selected idea `adaptive_state_aware_hinting`; runner-up `hint_quality_timing_interaction`; rejected `differential_struggle_state_hinting`; judge rationale and sandbox concern | [source](https://github.com/tesolchina/promptpraxis/blob/main/entries/entry-04/experiments/hint-timing-sim/results/selected_idea.json) |

### Notes and boundaries

- Novelty engine: OpenAlex only. The Semantic Scholar key returned HTTP 403 in this
  environment, so S2 is not consulted; a `novel` verdict is not a novelty guarantee.
- The judge/debaters are advisory reviewers, not conference reviewers; the choice is
  not deterministic (an earlier temperature-0.7 run returned a different winner), so
  final sign-off is a human call.
- The hint-effect model is an assumption; any adaptive-policy advantage may reflect
  how the simulator responds to state, not real tutoring value. Results are conditional
  on the assumed parameters, not causal findings.
- Our EDA (state mix, transition counts, dwell from the public TutorTrace-derived
  tables) is scaffold calibration, not a system stage — matching the upstream design
  where data inspection happens inside experiment nodes.

## 2. Upstream source codes (Nature paper)

Paper: Lu, C. et al. (2026). Towards end-to-end automation of AI research. *Nature*
651, 914–919. https://www.nature.com/articles/s41586-026-10265-5
Both repos are Apache 2.0.

### v1 — template-based (with Automated Reviewer)

Repo: https://github.com/SakanaAI/AI-Scientist

| Upstream file | Module 1 role | Link |
|---|---|---|
| `ai_scientist/generate_ideas.py` | Idea generation: `idea_first_prompt`, `idea_reflection_prompt` (quality/novelty/feasibility reflection round), `generate_ideas()`, `generate_next_idea()`; reads `prompt.json` system + task description; novelty filter before experiments | [source](https://github.com/SakanaAI/AI-Scientist/blob/main/ai_scientist/generate_ideas.py) |
| `ai_scientist/llm.py` | Shared LLM client wrapper used by the idea stage | [source](https://github.com/SakanaAI/AI-Scientist/blob/main/ai_scientist/llm.py) |
| `ai_scientist/utils.py` | Shared helpers | [source](https://github.com/SakanaAI/AI-Scientist/blob/main/ai_scientist/utils.py) |
| `fewshot_examples/` | Few-shot idea examples carried into generation | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/ai_scientist/fewshot_examples) |
| `launch_scientist.py` | Top-level entry: generate ideas → novelty check → loop novel ideas → experiments → writeup → review | [source](https://github.com/SakanaAI/AI-Scientist/blob/main/launch_scientist.py) |
| `templates/` | Starting scaffolds the ideas are scoped to: official NanoGPT, 2D Diffusion, Grokking; community templates also checked in | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/templates) |
| `example_papers/` | Generated papers readable without running anything | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/example_papers) |
| `review_ai_scientist/` | Automated Reviewer prompts, notebooks and parsed reviewer papers (Module 3) | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/review_ai_scientist) |
| `review_iclr_bench/` | Reviewer benchmark against OpenReview/ICLR decisions | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/review_iclr_bench) |
| `data/` | `enwik8`, `shakespeare_char`, `text8` preparation scripts; actual text set prepared at run time | [dir](https://github.com/SakanaAI/AI-Scientist/tree/main/data) |

### v2 — template-free, agentic tree search

Repo: https://github.com/SakanaAI/AI-Scientist-v2

| Upstream file | Module 1 role | Link |
|---|---|---|
| `ai_scientist/perform_ideation_temp_free.py` | Template-free ideation: topic Markdown (Title / Keywords / TL;DR / Abstract) → ideation JSON; system prompt, generation and reflection prompts; calls the Semantic Scholar search tool | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/perform_ideation_temp_free.py) |
| `ai_scientist/tools/semantic_scholar.py` | Semantic Scholar novelty/literature search tool | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/tools/semantic_scholar.py) |
| `ai_scientist/llm.py` | Shared LLM client | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/llm.py) |
| `launch_scientist_bfts.py` | Top-level entry for the tree-search run | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/launch_scientist_bfts.py) |
| `bfts_config.yaml` | Model choices, budgets and search parameters | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/bfts_config.yaml) |
| `ai_scientist/treesearch/agent_manager.py` | Experiment-manager agent guiding the best-first tree search (Module 2) | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/treesearch/agent_manager.py) |
| `ai_scientist/treesearch/perform_experiments_bfts_with_agentmanager.py` | Tree-search experiment execution, four stages | [source](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/treesearch/perform_experiments_bfts_with_agentmanager.py) |
| `ai_scientist/perform_writeup.py` · `perform_llm_review.py` · `perform_vlm_review.py` · `perform_plotting.py` | Module 3 write-up and review chain | [writeup](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/perform_writeup.py) · [LLM review](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/perform_llm_review.py) · [VLM review](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/perform_vlm_review.py) · [plotting](https://github.com/SakanaAI/AI-Scientist-v2/blob/main/ai_scientist/perform_plotting.py) |

### Upstream models (template-free system, per the paper)

- o3 — ideation and code critique
- Claude Sonnet 4 — code generation
- GPT-4o — vision-language tasks
- o4-mini — review

## 3. Mapping: upstream phase vs our slice

| Upstream phase | Our status |
|---|---|
| Idea generation + novelty check | Done: 3 sandbox ideas, OpenAlex-only verdicts, all `partial`; debate selection recorded |
| Experiment Stage 1 (prototype) | Baseline rule-based simulator runs; none of the generated ideas implemented yet |
| Experiment Stage 2 (hyperparameter tuning) | Not started |
| Experiment Stage 3 (main agenda) | Not started |
| Experiment Stage 4 (ablation) | Not started |
| Manuscript writing | Not started |
| Automated review | Not started |

Source for this mapping: `notes/ais-pipeline-mapping-24dec.md` and
`notes/upstream-code-and-outputs-25dec.md` in this repo.
