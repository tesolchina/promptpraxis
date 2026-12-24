# Hint-timing simulator — Idea 3 minimal slice

Sandbox-only first slice for the Entry 04 AI Scientist try-out. It tests three
hint-timing policies against a rule-based simulated student, using a public
programming-course dataset to calibrate the learner's state transitions. No
real learners are involved; no wet-lab or human-subject data is collected.

## Source dataset

- TutorTrace: behavioral telemetry from two introductory Python courses with an
  integrated AI tutor. https://github.com/divadbaroon/TutorTrace_dataset_and_benchmark (branch `uist`)
- Derived here from Deployments 1–3 behavioral segments: 371 students, 10,590
  segments. The raw 213 MB telemetry is **not** committed to this repo; only the
  small derived tables in `derived/` are.
- States: thinking, implementing, testing, debugging, seekingHelp. Struggle
  states: debugging, seekingHelp.

## Files

- `SELECTION_LOG.md` — transparent record of the candidate ideas, evidence and
  the recorded decision; states what the real ideation module has not run yet.
- `extract_transitions.py` — derive transition counts, dwell times and state mix
  from the TutorTrace segment CSVs.
- `eda_figure.py` — descriptive EDA overview figure.
- `simulate.py` — Markov-chain simulated student, three policies, metrics and figures.
- `derived/state_transition_counts.csv`, `state_dwell.csv`, `state_mix.csv`
- `results/summary.csv`, `results/success_and_hints.png`, `results/steps_box.png`,
  `results/eda_overview.png`, `results/example_traces.json`, `results/meta.json`

## Reproduce

```bash
git clone --branch uist https://github.com/divadbaroon/TutorTrace_dataset_and_benchmark.git
python3 extract_transitions.py --data /path/to/TutorTrace_dataset_and_benchmark
python3 simulate.py
```

## Policies

- **immediate** — hint every time a struggle state is entered.
- **delayed** — hint only after two consecutive struggle segments.
- **none** — no hint; final feedback only.
- **adaptive_transition** — hint when a struggle state follows a testing segment
  (test failure just led into struggle).
- **adaptive_persist** — hint after two consecutive steps in the same struggle
  state.

## Current run (seed 42, 1000 students/policy, max 40 steps)

| policy | success rate | mean hints | mean struggle segments |
| --- | --- | --- | --- |
| immediate | 0.374 | 11.57 | 11.57 |
| adaptive_transition | 0.239 | 0.82 | 13.84 |
| delayed | 0.237 | 0.62 | 14.03 |
| adaptive_persist | 0.221 | 0.00 | 14.13 |
| none | 0.226 | 0.00 | 14.26 |

Stage-1 observations (this model only, not a pedagogical claim):

- `adaptive_transition` sits close to `delayed` (0.239 vs 0.237) with slightly
  more hints; both remain well below `immediate`.
- `adaptive_persist` never fires: the calibrated chain has zero
  debugging→debugging and seekingHelp→seekingHelp self-transitions, so "two
  steps in the same struggle state" never occurs. It collapses to `none`. This
  is a property of the observed transitions, not a tuned outcome.

## Assumptions and limits (read before citing any number)

- The transition matrix is calibrated on observed sequences; the dataset has no
  counterfactual hint condition, so the **hint effect is an explicit assumption**
  (`HINT_HELP_MASS`), not a measured causal effect.
- Completion from a testing segment (`P_SOLVED_FROM_TESTING`) is also an
  assumption; absolute success rates depend on it. The slice validates the loop,
  metrics and figures, **not** a validated pedagogical claim.
- This is a fixed-policy simulator, not yet the AI Scientist agent loop. The next
  step is to connect the ideation/experiment stage to the agent once dataset and
  model access are confirmed.

## AI Scientist ideation slice (A stage)

`ais-ideation/` wires the upstream idea-generation flow to this sandbox:
gateway-generated ideas with ratings, plus a shallow OpenAlex novelty verdict.
See `ais-ideation/README.md` for provenance and limits; outputs are
`results/ais_ideas.json` and `results/ais_novelty.json`.

## Sensitivity check

`sensitivity.py` varies the two assumption parameters one factor at a time around
the base values. Output: `results/sensitivity.csv`, `results/sensitivity.png`.

Observations (this model only, not a pedagogical claim; N=500/policy, seed 42):

- Immediate hinting ranks first across the whole tested grid.
- Absolute success rate moves mainly with `P_SOLVED_FROM_TESTING`; that assumption
  is the dominant driver of the absolute numbers.
- The delayed policy does not beat the none policy for completion in this model.
- `HINT_HELP_MASS` only moves the hinted policies; the none policy is flat by
  construction.
- `adaptive_transition` beats `delayed` at 4 of 5 solved-probability levels and at
  all 5 mass levels, but the edge is modest and reverses at the lowest
  `P_SOLVED_FROM_TESTING=0.05`; with N=500 this is not a robust dominance claim.
- `adaptive_persist` tracks `none` across the grid: it rarely fires because the
  calibrated chain has no struggle-state self-transitions.

## Next steps

- Calibrate any hint effect against a real intervention condition if obtainable.
- Connect the real AI Scientist ideation module (`generate_ideas.py`) and log its
  ideas, novelty scores and reviewer scores.
- Connect one AI Scientist v2 experiment stage to this sandbox.
