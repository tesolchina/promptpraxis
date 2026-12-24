# Original AI Scientist pipeline vs our slice — mapping (24 Dec 2026)

Source: Lu, C. et al. (2026). Towards end-to-end automation of AI research.
*Nature* 651, 914–919. https://www.nature.com/articles/s41586-026-10265-5

## What the original pipeline says

The paper (Fig. 1a) describes four phases, in order:

1. **Idea generation** — generate research ideas, literature search / novelty check.
2. **Tree-based experimentation** — an experiment progress manager coordinates four
   stages, each running its own agentic tree search:
   - Stage 1: preliminary investigation, basic working prototype / viability.
   - Stage 2: hyperparameter tuning; stabilize (converging curves, ≥2 datasets).
   - Stage 3: execute the main research agenda / novel improvements.
   - Stage 4: ablation studies, contribution of each component.
   At each stage an LLM evaluator picks the best leaf node to seed the next stage.
3. **Manuscript writing** — aggregate results, compound figures, LaTeX draft with
   reflection cycles, LaTeX-linter and VLM figure review.
4. **Automated review** — reviewer scores soundness, presentation, contribution,
   accept/reject, following a conference reviewer guideline.

Two settings are reported: a **focused mode** on a human-provided code scaffold,
and a **template-free open-ended mode** with agentic tree search.

## What the original does *not* have

- No standalone **EDA / data-exploration phase**. Datasets come from a provided
  local scaffold or are pulled from HuggingFace by query; any data inspection
  happens inside experiment nodes (code run, plotting, VLM critique), not as a
  front-loaded human EDA step.
- No repeated ideation between experiments. Ideation is the front phase; ideas are
  archived and downstream stages run against them.

## Mapping to our slice

| Original phase | Our status |
| --- | --- |
| Idea generation + novelty check | First run done: 3 sandbox ideas, OpenAlex-only verdicts, all `partial` (S2 403) |
| Experiment Stage 1: basic prototype | Baseline rule-based simulator runs; none of the three generated ideas implemented yet |
| Experiment Stage 2: hyperparameter tuning | Not started |
| Experiment Stage 3: main agenda | Not started |
| Experiment Stage 4: ablation | Not started |
| Manuscript writing | Not started |
| Automated review | Not started |

## Disposition of our EDA

The TutorTrace-derived tables (state mix, transition counts, dwell) are
**focused-mode scaffold calibration**, not a system stage. They were produced
once up front to ground the simulated student; per the original method they do
not need to be extended or revisited unless a chosen idea's implementation needs
a new measurement.

## Environment caveats

Our slice runs CPU-only on the sandbox simulator, uses the DeepSeek gateway rather
than the paper's Claude Sonnet 4 coding model, and has no HuggingFace dataset
pull. It is a walkthrough-compatible minimal slice, not the paper's full compute
setup or a reproduction of its results.
