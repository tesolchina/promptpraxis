# Pipeline (Fork A) — fixed scripted orchestration

This is the Fork A fixed pipeline for the Entry 04 pilot: one command chains the
existing deterministic scripts in a pre-run fixed config. It is **procedural
autonomy only** — the loop does not stop to ask a human to continue, but it also
does not invent new experiments. The human configures before the run and reads the
run record and review afterwards.

## Run

```bash
python3 pipeline/run_pipeline.py
```

Run from the experiment directory (`entries/entry-04/experiments/hint-timing-sim/`).

## Stages (fixed order)

| Stage | Command | Required artifacts |
| --- | --- | --- |
| simulate | `python3 simulate.py` | `results/summary.csv`, `results/success_and_hints.png`, `results/steps_box.png`, `results/example_traces.json`, `results/meta.json` |
| sensitivity | `python3 sensitivity.py` | `results/sensitivity.csv`, `results/sensitivity.png` |
| draft | check-only (committed `REPORT_DRAFT.md`, human-written; this pipeline does not rewrite it) | `REPORT_DRAFT.md` |
| review | `python3 ais-review/review_draft.py` | `results/report_review.json`, `results/report_vlm.json` |

## Fixed pre-run config

Seed 42; simulate N=1000/policy; sensitivity N=500/policy; max 40 steps;
`P_SOLVED_FROM_TESTING=0.15`; `HINT_HELP_MASS=0.45`. These are explicit assumption
parameters (see main `README.md`); the pipeline does not tune them to chase a
result.

## Completion rule

A stage passes when its subprocess exits 0 and every required artifact exists and is
non-empty. The overall run passes when every stage passes; the rule check, not a
model call, decides advancement. Per-stage stdout/stderr is logged to
`results/pipeline_logs/<stage>.log`; the run record is `results/pipeline_run.json`.

## Run record

`results/pipeline_run.json` holds, per stage: exit code, duration, artifact
existence/bytes, log tail, and any error; plus an `overall` block with passed/failed
stages and missing artifacts.

## Scope and limits

- The draft stage reuses the committed internal report; the pipeline does not
  generate a new manuscript or tune the write-up.
- Hint effect and completion rate are explicit assumptions, not causal estimates;
  the source data has no counterfactual hint condition.
- Reviewer/VLM outputs are advisory model calls, not a venue decision.
- This slice is a fixed-policy simulator, not the v2 agentic tree-search loop (Fork
  B, not built here).

## Advisory review notes (latest pipeline run)

- Text reviewer: `deepseek-v3.2` Reject (Overall 3 / Soundness 2 / Contribution 2);
  `claude-sonnet-5.5` Reject (Overall 3 / Soundness 2 / Contribution 1);
  `claude-opus-5.5` returned content but the structured JSON did not parse in this
  run (`json_parsed=false`), so no score is recorded for it — this is a parse/run
  degradation, not a confirmed Accept or Reject.
- VLM: `claude-opus-5.5` and `claude-haiku-5.5` described both figures;
  `claude-sonnet-5.5` returned an empty body on both figures (degraded vision path,
  consistent across runs).
