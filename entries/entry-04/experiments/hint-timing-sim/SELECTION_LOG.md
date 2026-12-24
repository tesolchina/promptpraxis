# Ideation / selection transparency log

Entry 04, Idea 3 slice. Purpose: keep the idea-selection step visible even
though the target system is end-to-end automated. Every decision below records
its inputs, evidence and assumptions so a human can audit it.

## What has and has not been run

- **Not yet run:** the AI Scientist `generate_ideas.py` ideation module, its
  novelty check against Semantic Scholar / OpenAlex, and the automated reviewer.
  Those need model and API access confirmed.
- **Done so far:** a human/agent-side selection over three candidate ideas, plus
  a descriptive EDA of the public dataset, and a fixed-policy simulator slice.

## Candidate ideas considered

1. **Validation-first run** — extend an existing v1 template (Grokking / NanoGPT /
   2D Diffusion) to confirm the pipeline. No literature gap claimed.
2. **Agent planning/reflection comparison** — compare reflection-loop variants on
   a public agent benchmark.
3. **eLearning-adjacent, computer-only** — tutoring hint-timing experiment on a
   public programming-course dataset, rule-based simulated student.

## Evidence reviewed (24 Dec 2026)

- **OpenAlex** works from 2024 onward; **arXiv** recent listings for each area.
  Raw scan outputs: `../../notes/evidence-24dec/`.
- **Literature state:**
  - Idea 2 is crowded: 2025–26 reflection frameworks (SPIRAL, SAMULE, ReflAct,
    Memento 3, REFLECT) plus many agent surveys and benchmarks.
  - Idea 3 is an emerging wave (Papersmith, REAT, CoLearn, withholding-answer
    tutor, EvalConvoLearn); strong on demonstration, thin on closed-loop
    computational experiments on specific pedagogical variables.
- **Model feedback:** DeepSeek v3.2 via the cheaper-inference gateway, acting as
  methods reviewer, ranked 3 → 1 → 2. Its input included the scan evidence and
  the sandbox constraints; model feedback is advisory, not a literature verdict.

## Decision recorded

- **Pursue Idea 3** as the research first run; run Idea 1 as the immediate
  pipeline-validation prerequisite; deprioritise Idea 2.
- First slice goal: validate the loop, metrics and figures on public data. Do
  **not** target a publishable result yet.

## Dataset EDA (what the simulator is calibrated on)

- Source: TutorTrace, Deployments 1–3 behavioral segments; 371 students,
  10,590 segments.
- Descriptive figure: `results/eda_overview.png` — state share, row-normalized
  transition probabilities, dwell-time median/IQR.
- Derived tables: `derived/state_mix.csv`, `state_transition_counts.csv`,
  `state_dwell.csv`.

## Real ideation module run (24 Dec 2026)

The upstream idea-generation flow was wired to the gateway and run once
(`ais-ideation/run_ideation.py`). Three sandbox-scoped ideas were generated with
one refinement round each; novelty was checked with one OpenAlex query per idea
(top five hits). All three came back `partial` — loosely related hits only, no
confirmed overlap. This is a shallow check, not a literature review; S2 was
unavailable (403). Ideas and verdicts: `results/ais_ideas.json`,
`results/ais_novelty.json`.

## Dual-model debate selection (24 Dec 2026)

Two debaters plus a neutral judge were called through the OpenAI-compatible
gateway (the Codex CLI was present but not logged in). Debater 1 `deepseek-v3.2`,
Debater 2 `claude-sonnet-5.5`, Judge `claude-opus-5.5`. Flow: independent
ranking, one rebuttal round each, then the judge picks one. Script
`ais-ideation/debate_select.py`; transcript `results/debate_transcript.json`;
verdict `results/selected_idea.json`.

- Judge verdict (temperature 0.2): selected `adaptive_state_aware_hinting`;
  runner-up `hint_quality_timing_interaction`; rejected
  `differential_struggle_state_hinting`. Round 2 both debaters converged on the
  adaptive idea; round 1 split.
- Stability caveat: an exploratory run at temperature 0.7 returned a different
  winner (`differential_struggle_state_hinting`). The verdict is advisory and
  non-deterministic, not a settled decision.
- **Status: authorized by Simon on 24 Dec 2026 to proceed with
  `adaptive_state_aware_hinting`** into experiment stage 1. The judge's pick was
  advisory; Simon confirmed the choice. The other two ideas are not implemented.

## Open assumptions to surface in any write-up

- Transition sequences are observed sequences; no counterfactual hint condition
  exists in the source data.
- The hint-effect parameter and the completion rate are explicit assumptions, not
  causal estimates.
- When the real ideation module is run, its generated ideas, novelty scores and
  reviewer scores must be logged here the same way.
