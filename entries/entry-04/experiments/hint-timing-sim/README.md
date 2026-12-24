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

## Current run (seed 42, 1000 students/policy, max 40 steps)

| policy | success rate | mean hints | mean struggle segments |
| --- | --- | --- | --- |
| immediate | 0.374 | 11.57 | 11.57 |
| delayed | 0.237 | 0.62 | 14.03 |
| none | 0.226 | 0.00 | 14.26 |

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

## Next steps

- Sensitivity check on `HINT_HELP_MASS` and `P_SOLVED_FROM_TESTING`.
- Calibrate any hint effect against a real intervention condition if obtainable.
- Connect one AI Scientist v2 stage (ideation or experiment) to this sandbox.
