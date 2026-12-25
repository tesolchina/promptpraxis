# Entry 04 博客实跑骨架 — 三模块（25 Dec 2026）

Scope: outline for the hands-on "we ran it through once" blog section. Evidence
standard = each stage was actually run and the artifact is reproducible; this is
NOT a submission-quality paper. Structure follows the repo's three modules. Each
module has two parts: **A — what the paper says**, **B — how we ran it, what we
found, what we actually did, details and visuals**.

This is a structural outline only, not a finished draft. Numbers and files below
are taken from committed artifacts in `experiments/hint-timing-sim/`.

## Through-line

The blog proves we walked the end-to-end shape once: ideation → novelty check →
prototype → sensitivity → draft → review. It is a walkthrough of our own run,
not a claim of a validated pedagogical result or a submission-ready manuscript.
Limits are gathered at the end, not used as an opening critique frame.

---

## Module 1 · EDA and finding an idea

### A. What the paper says

- Paper phase 1: idea generation plus literature / novelty check. Ideas carry a
  title, reasoning, why worth pursuing, and a proposed experimental plan; they are
  filtered against the literature.
- The paper has **no standalone front-loaded EDA phase**: data inspection happens
  inside experiment nodes, not as a separate human EDA step. (Per our mapping note,
  our TutorTrace tables are focused-mode scaffold calibration, not a system stage.)

### B. How we ran it / what we found / what we did

**B1. Data calibration EDA (scaffold calibration).**
- Source: public TutorTrace telemetry, two introductory Python courses with an
  integrated AI tutor (branch `uist`); Deployments 1–3: 371 students, 10,590
  segments. Five states: thinking, implementing, testing, debugging, seekingHelp;
  struggle states: debugging, seekingHelp.
- Scripts: `extract_transitions.py`, `eda_figure.py`. Committed tables:
  `derived/state_mix.csv`, `derived/state_transition_counts.csv`,
  `derived/state_dwell.csv`. The raw 213 MB telemetry is not committed.
- Visual: `results/eda_overview.png` — state share, row-normalized transition
  probabilities, dwell median/IQR.
- Honest note: the source data has no counterfactual hint condition; the hint
  effect downstream is an explicit assumption, not a measured contrast.

**B2. Idea generation.**
- Module: `ais-ideation/` (`run_ideation.py`, `experiment.py`, `prompt.json`,
  `seed_ideas.json`). Three sandbox-scoped ideas, one refinement round each.
  Outputs: `results/ais_ideas.json`.

**B3. Novelty check.**
- One OpenAlex query per idea; all three returned `partial` (loosely related hits
  only, no confirmed overlap). Output: `results/ais_novelty.json`.
- Honest note: this is a shallow check, not a literature review. The Semantic
  Scholar endpoint returns HTTP 403 in this environment; novelty is OpenAlex-only.

**B4. Debate and selection.**
- Debater 1 `deepseek-v3.2`, Debater 2 `claude-sonnet-5.5`, Judge `claude-opus-5.5`.
  Round 1 split; round 2 both advisors ranked the same idea first; judge selected
  `adaptive_state_aware_hinting` (runner-up `hint_quality_timing_interaction`;
  rejected `differential_struggle_state_hinting`).
- Outputs: `results/debate_transcript.json`, `results/selected_idea.json`,
  `SELECTION_LOG.md`. The recorded decision was confirmed by the human (Simon)
  before any prototype was built.
- Visuals to add: an idea comparison table (title / reasoning / novelty verdict);
  a small two-round debate flow diagram.

---

## Module 2 · Running the experiments

### A. What the paper says

- Paper phase 2: tree-based experimentation. An experiment manager coordinates four
  stages — preliminary investigation / basic prototype; hyperparameter tuning; main
  research agenda; ablation studies; an LLM evaluator picks the best leaf node to
  seed the next stage.
- Our slice reaches only the Stage-1 prototype plus a one-factor sensitivity sweep.
  Tuning, the main agenda, ablations, and the agentic tree search are not started.

### B. How we ran it / what we found / what we did

**B1. Stage-1 prototype — five policies.**
- Script: `simulate.py`. Policies: `immediate` (hint on every struggle entry),
  `delayed` (hint after two consecutive struggle segments), `none` (no hint),
  `adaptive_transition` (struggle follows a testing segment), `adaptive_persist`
  (two consecutive steps in the same struggle state).
- Config (`results/meta.json`): N=1000/policy, seed 42, max 40 steps,
  `P_SOLVED_FROM_TESTING=0.15`, `HINT_HELP_MASS=0.45`.
- Outputs: `results/summary.csv`, `results/success_and_hints.png`,
  `results/steps_box.png`, `results/example_traces.json`.

**B2. Base run results.**

| policy | success | mean steps | mean hints | mean struggle segments |
| --- | --- | --- | --- | --- |
| immediate | 0.374 | 32.054 | 11.565 | 11.565 |
| adaptive_transition | 0.239 | 34.923 | 0.820 | 13.843 |
| delayed | 0.237 | 35.133 | 0.616 | 14.027 |
| adaptive_persist | 0.221 | 35.321 | 0.000 | 14.133 |
| none | 0.226 | 35.495 | 0.000 | 14.259 |

- Observations (this model only, not a pedagogical claim): `adaptive_transition`
  sits close to `delayed` with slightly more hints; both stay well below
  `immediate`. `adaptive_persist` never fires — the calibrated chain has zero
  debugging→debugging and seekingHelp→seekingHelp self-transitions, so "two steps
  in the same struggle state" never occurs; it collapses to `none`.

**B3. Sensitivity sweep.**
- Script: `sensitivity.py`; varies `P_SOLVED_FROM_TESTING` and `HINT_HELP_MASS`
  one factor at a time, N=500/policy, seed 42. Outputs: `results/sensitivity.csv`,
  `results/sensitivity.png`.
- Observations: `immediate` ranks first across the whole grid; absolute success
  moves mainly with `P_SOLVED_FROM_TESTING`; `HINT_HELP_MASS` moves only the
  hinted policies; `adaptive_transition` beats `delayed` at 4/5 solved-probability
  levels and 5/5 hint-mass levels, but the edge reverses at the lowest
  `P_SOLVED_FROM_TESTING=0.05` (0.058 vs delayed 0.074) — with N=500 this is not
  a robust dominance claim; `adaptive_persist` tracks `none` across the grid.

**B4. Fixed pipeline串联.**
- `pipeline/run_pipeline.py` chains simulate → sensitivity → draft check → review;
  completion is decided by rules (subprocess exit code + required artifacts present
  and non-empty), not by a model call. Run record: `results/pipeline_run.json`;
  stage logs: `results/pipeline_logs/`.
- Visuals to add: a pipeline stage flow (stage → script → artifact → exit code);
  a policy-trigger comparison table.
- Honest note: `P_SOLVED_FROM_TESTING`, `HINT_HELP_MASS`, `MAX_STEPS`,
  `N_STUDENTS`, `SEED` are explicit assumption parameters; the slice validates the
  loop, metrics and figures, not a validated pedagogical claim.

---

## Module 3 · Writing and reviewing the paper

### A. What the paper says

- Paper phase 3 (manuscript writing): aggregate results, compound figures, a draft
  in standard ML conference style, reflection cycles, a LaTeX linter, and VLM
  figure review.
- Paper phase 4 (automated review): a reviewer scores soundness, presentation and
  contribution and returns accept/reject following a conference reviewer guideline.

### B. How we ran it / what we found / what we did

**B1. Report draft.**
- `REPORT_DRAFT.md` (193 lines) is an internal experiment report / blog draft,
  marked `not for submission`; every number comes from the committed CSVs. The
  pipeline's draft stage currently only checks that the existing hand-written draft
  exists and is non-empty — it does not yet generate a draft from the results.
  State this honestly.

**B2. Automated text review.**
- Script: `ais-review/review_draft.py`. Three models returned a structured JSON
  score form; output: `results/report_review.json`.
- `deepseek-v3.2` and `claude-sonnet-5.5` scored Reject; `claude-opus-5.5` returned
  content but its structured JSON did not parse (not scored this round). JSON
  parsing needed `max_tokens=2500`; 1200 cut the response mid-JSON.

**B3. VLM figure review.**
- Output: `results/report_vlm.json`. `claude-opus-5.5` and `claude-haiku-5.5`
  described the two main charts; `claude-sonnet-5.5` returned empty body twice —
  the visual path is degraded this round and recorded as a stable phenomenon.

**B4. Fork / framing / decision advisory traces.**
- `results/ab_advisory.json` (A fixed pipeline vs B tree-search),
  `results/framing_advisory.json` (education vs ML/agent track; both NEITHER_YET),
  `results/decision_advisory.json` (pending forks; both BLOG_INTERNAL, venue HOLD,
  Fork B not yet). These record how model advice was solicited at each fork; the
  human retains the final decision.
- Visuals to add: a review-score comparison table (model / Overall / Soundness /
  Contribution / Decision / parse status); VLM caption excerpts; a small
  draft → review → feedback flow diagram.
- Honest note: reviewer scores are advisory model outputs, not a venue decision;
  no real manuscript was reviewed; the draft is not a submission manuscript.

---

## Ending (limits gathered in one place)

- Rule-based simulator with explicit assumption parameters; no real subjects, no
  wet-lab work, no causal claim.
- No Fork B autonomous agent loop / tree search; this is a fixed-policy slice.
- Novelty check is OpenAlex-only (S2 403).
- The pipeline draft stage does not yet auto-generate a draft; no LaTeX manuscript
  was produced.
- Reviewer parse failures and the sonnet VLM empty-body path are recorded
  degradations, not hidden.
- Boundary: no submission, no contact with any organizer; any venue step needs
  explicit human authorization first.

## Visual inventory

| ID | Module | Visual | Status |
| --- | --- | --- | --- |
| F1 | 1 | EDA overview (state share / transitions / dwell) | Done: `eda_overview.png` |
| F2 | 1 | Idea comparison table (title / reasoning / novelty) | To add |
| F3 | 1 | Two-round debate flow | To add |
| F4 | 2 | Success rate + per-student hints by policy | Done: `success_and_hints.png` |
| F5 | 2 | Steps-to-completion box plot | Done: `steps_box.png` |
| F6 | 2 | Sensitivity sweep across two assumption grids | Done: `sensitivity.png` |
| F7 | 2 | Pipeline stage flow (stage → script → artifact → exit code) | To add |
| F8 | 2 | Policy-trigger comparison table | To add |
| F9 | 3 | Review-score comparison table + parse status | To add |
| F10 | 3 | VLM caption excerpts | To add |
| F11 | 3 | Draft → review → feedback flow | To add |
| F12 | 0 | Three-module end-to-end route map (main visual) | To add |

## Open items for Simon

- Confirm this three-module organization for the hands-on section.
- The blog write-up itself is a separate step; this outline does not write the prose.
- Which "to add" visuals to produce first (suggest F12 route map, then F2/F7/F9).
