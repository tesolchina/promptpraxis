# Entry 04 run-report draft — adaptive state-aware hinting (sandbox slice)

**Status: internal draft, not for submission.** This report records what our
hands-on pass actually ran in the Entry 04 AI Scientist try-out. It is a
rule-based simulator slice with explicit assumption parameters; it does **not**
report a causal effect on real learners, and it is not a finished manuscript.
All numbers below come from the committed files in this directory
(`results/summary.csv`, `results/sensitivity.csv`, `results/meta.json`); nothing
here is estimated from memory.

## 1. Scope

The upstream reference is Lu, C. et al. (2026), *Towards end-to-end automation
of AI research*, Nature 651, 914–919. Our slice follows the order idea →
novelty check → prototype → sensitivity → review probe, but stops well short of a
full replication: no real subjects, no wet-lab work, no LLM-as-student training,
and no manuscript submitted to a venue.

Research question (selected idea, see §4): can a state-aware hinting policy
match the completion of fixed timing policies while issuing fewer hints or
producing fewer struggle segments, in this calibrated Markov simulator?

## 2. Environment and sandbox

- Compute: CPU-only cloud host; no GPU.
- Repo: `tesolchina/promptpraxis`, branch `main`; this slice lives under
  `entries/entry-04/experiments/hint-timing-sim/`.
- Models are reached through a cheaper-inference OpenAI-compatible gateway;
  credentials are kept outside the repo and are never written to code, issues,
  comments or this report.
- Tooling: Python 3, matplotlib 3.11; `pdflatex`/`xelatex` are present but no
  LaTeX manuscript was produced in this slice.

## 3. Dataset and calibration

- Source: public TutorTrace behavioral telemetry from two introductory Python
  courses with an integrated AI tutor (branch `uist`). Deployments 1–3:
  **371 students, 10,590 segments**.
- Five behavioral states: thinking, implementing, testing, debugging,
  seekingHelp. Struggle states: debugging, seekingHelp.
- Derived tables committed to the repo: `derived/state_mix.csv`,
  `derived/state_transition_counts.csv`, `derived/state_dwell.csv`. The raw
  213 MB telemetry is **not** committed.
- The simulator's transition matrix is calibrated on these observed sequences.
  The dataset has **no counterfactual hint condition**, so the hint effect below
  is an explicit assumption, not a measured contrast.

## 4. Pipeline stages exercised

### 4.1 Ideation and novelty check

The upstream idea-generation flow was wired to the gateway and run once
(`ais-ideation/`). Three sandbox-scoped ideas were generated with one refinement
round each; novelty was checked with one OpenAlex query per idea. All three came
back `partial` (loosely related hits only; no confirmed overlap). This is a
shallow check, not a literature review. The Semantic Scholar endpoint returned
HTTP 403 in this environment, so novelty is OpenAlex-only.

### 4.2 Debate and selection

Two advisors debated the three ideas and a judge selected one:

- Debater 1: `deepseek-v3.2`; Debater 2: `claude-sonnet-5.5`; Judge:
  `claude-opus-5.5`.
- Round 1 was split; in round 2 both advisors ranked the same idea first. The
  judge selected **`adaptive_state_aware_hinting`** (runner-up:
  `hint_quality_timing_interaction`; rejected:
  `differential_struggle_state_hinting`).
- Model verdicts are advisory, not a literature verdict. The recorded decision
  was then confirmed by the human (Simon) before any prototype was built; see
  `SELECTION_LOG.md`. The transcript is `results/debate_transcript.json` and the
  recorded selection is `results/selected_idea.json`.

### 4.3 Stage-1 prototype

Five policies were implemented in `simulate.py` and run with the same seed and
student count:

- **immediate** — hint every time a struggle state is entered.
- **delayed** — hint only after two consecutive struggle segments. The
  consecutive-struggle counter accumulates within the struggle set
  `{debugging, seekingHelp}`, so a `debugging → seekingHelp` (or reverse) run
  still counts as consecutive; the counter resets as soon as the session enters a
  non-struggle state (`thinking`, `implementing`, `testing`).
- **none** — no hint; final feedback only.
- **adaptive_transition** — hint when a struggle state follows a testing segment
  (a test failure just led into struggle).
- **adaptive_persist** — hint after two consecutive steps in the same struggle
  state.

### 4.4 Sensitivity sweep

`sensitivity.py` varies the two assumption parameters one factor at a time
(`P_SOLVED_FROM_TESTING`, `HINT_HELP_MASS`), N=500/policy, seed 42. Output:
`results/sensitivity.csv`, `results/sensitivity.png`.

### 4.5 Review-stage probe

`ais-review/probe_gateway.py` checked the two review pieces of the upstream
pipeline against the gateway: VLM figure analysis (v2 `image_url` style) and a
text reviewer returning a structured JSON score form (v1 style). See
`ais-review/README.md` and `results/review_probe.json`.

## 5. Results

### 5.1 Base run

Config (`results/meta.json`): N=1000/policy, seed 42, max 40 steps,
`P_SOLVED_FROM_TESTING=0.15`, `HINT_HELP_MASS=0.45`.

**Definition of success.** A session is marked solved when it reaches the
`testing` state and the solve draw under `P_SOLVED_FROM_TESTING=0.15` succeeds;
if the session reaches the 40-step cap without that draw succeeding, it is
counted as not solved. Success rate = solved sessions / N. Steps, hints and
struggle segments are counted over all sessions, solved or not.

| policy | success rate | mean steps | mean hints | mean struggle segments |
| --- | --- | --- | --- | --- |
| immediate | 0.374 | 32.054 | 11.565 | 11.565 |
| adaptive_transition | 0.239 | 34.923 | 0.820 | 13.843 |
| delayed | 0.237 | 35.133 | 0.616 | 14.027 |
| adaptive_persist | 0.221 | 35.321 | 0.000 | 14.133 |
| none | 0.226 | 35.495 | 0.000 | 14.259 |

**Multi-seed spread (six seeds `[42, 1, 2, 3, 4, 5]`, N=1000/policy;
`results/multiseed_summary.csv`).** The base run above is a single seed. The
table below reports the across-seed mean and a 95% interval
(mean ± 1.96·SEM across seeds). This interval measures random-seed variability
of the simulator only; it is **not** a student-level confidence interval, and it
says nothing about real learners.

| policy | success rate, mean [95% seed CI] | mean hints, mean [95% seed CI] |
| --- | --- | --- |
| immediate | 0.409 [0.390, 0.428] | 11.29 [11.15, 11.43] |
| delayed | 0.225 [0.216, 0.235] | 0.60 [0.58, 0.62] |
| none | 0.220 [0.212, 0.228] | 0.00 [0.00, 0.00] |
| adaptive_transition | 0.226 [0.218, 0.234] | 0.80 [0.78, 0.82] |
| adaptive_persist | 0.206 [0.197, 0.216] | 0.00 [0.00, 0.00] |

The four non-`immediate` success intervals overlap heavily. `adaptive_transition`
edges `delayed` in 4 of 6 seeds, but the gap is within seed noise; the
multi-seed run does **not** support a robust advantage over `delayed`.

Stage-1 observations (this model only, not a pedagogical claim):

- `adaptive_transition` sits close to `delayed` (0.239 vs 0.237) with slightly
  more hints; both remain well below `immediate`.
- `adaptive_persist` never fires: the calibrated chain has zero
  debugging→debugging and seekingHelp→seekingHelp self-transitions, so "two
  steps in the same struggle state" never occurs. It collapses to `none`. This
  is a property of the observed transitions, not a tuned outcome.

**Trigger diagnostic (seed 42, N=1000, same random stream as the base run;
`results/policy_diagnostic.csv`, `results/policy_diagnostic.json`).** Counts of
how often each trigger condition actually fires, to check the rule behaviour
rather than to add a new comparison:

- `immediate` fires on every struggle segment (11,565 hints over 11,565
  struggle segments; 1.000 per segment).
- `delayed` fires 616 times, all on a **cross-state** move
  (debugging↔seekingHelp); 0 fires on a same-state repeat. Because the chain
  has no struggle self-transition, two consecutive struggle segments can only
  occur across the two struggle states.
- `adaptive_transition` fires 820 times, each with `prev == testing`.
- `adaptive_persist` has 0 candidate triggers (no struggle self-transition in
  the chain); it stays at 0 hints.

These counts diagnose the simulator's own rules; they do not change the
success-rate conclusions above.

### 5.2 Sensitivity sweep

- **Immediate** ranks first across the whole tested grid.
- Absolute success moves mainly with `P_SOLVED_FROM_TESTING`; that assumption is
  the dominant driver of the absolute numbers.
- The delayed policy does not beat none for completion in this model.
- `HINT_HELP_MASS` moves only the hinted policies; none is flat by
  construction.
- `adaptive_transition` beats `delayed` at 4 of 5 solved-probability levels and
  at all 5 hint-mass levels, but the edge is modest and reverses at the lowest
  `P_SOLVED_FROM_TESTING=0.05` (0.058 vs delayed 0.074). With N=500 this is
  **not a robust dominance claim**; the six-seed check in §5.1 reaches the same
  conclusion — the transition-vs-delayed gap sits within seed-to-seed noise.
- `adaptive_persist` tracks `none` across the grid: it rarely fires because the
  calibrated chain has no struggle-state self-transitions.

### 5.3 Review probe

- VLM: `claude-opus-5.5`, `claude-sonnet-5.5`, `claude-haiku-5.5` all recognized
  the `success_and_hints.png` chart and named the groups and panels.
- Text reviewer: `deepseek-v3.2`, `claude-sonnet-5.5`, `claude-opus-5.5` all
  returned parseable JSON once `max_tokens` was raised to 2500 (1200 cut the
  response mid-JSON).
- All three reviewers scored the existing slice `Reject`, Overall 2–3,
  Soundness 1–2. This is expected for a rule-based simulation slice. Reviewer
  scores are advisory model outputs, not a venue decision.

## 6. Figures

- `results/eda_overview.png` — state share, row-normalized transition
  probabilities, dwell-time median/IQR.
- `results/success_and_hints.png` — success rate and per-student hint volume by
  policy.
- `results/steps_box.png` — steps-to-completion box plot for completed sessions.
- `results/sensitivity.png` — success rate across the two assumption grids.

## 7. Assumptions and limits (read before citing any number)

- The transition matrix is calibrated on observed sequences; the source data has
  no counterfactual hint condition, so the **hint effect is an explicit
  assumption** (`HINT_HELP_MASS`), not a measured causal effect.
- How a hint shifts the next-state distribution: when a hint fires, the next
  state row is a mixture `(1 − HINT_HELP_MASS) × observed empirical row +
  HINT_HELP_MASS × helper row`. The helper row puts 0.6 mass on `implementing`
  and 0.4 on `testing`; with `HINT_HELP_MASS=0.45`, 45% of the next-step mass
  is pulled toward these productive states and 55% keeps the empirical row. The
  `none` policy never mixes, so it always follows the empirical row. This
  steering is the assumed hint model; it is not measured from a real intervention.
- Completion from a testing segment (`P_SOLVED_FROM_TESTING`) is also an
  assumption; absolute success rates depend on it.
- The 40-step cap (`MAX_STEPS=40`) is a working cutoff, not a value calibrated
  from real session lengths: the committed derived tables store per-state dwell
  times only, not a whole-session step-count distribution. Sessions reaching the
  cap are counted as not solved. A real session-length distribution should set
  this cap in any future run.
- This is a fixed-policy simulator, not yet the autonomous AI Scientist agent
  loop. The slice validates the loop, metrics and figures, **not** a validated
  pedagogical claim.
- Model selection and reviewer outputs are advisory; the human retains the
  decision to pursue any direction.
- No claim of literature novelty is made beyond the shallow OpenAlex `partial`
  verdicts.

## 8. Blockers and what a full run would still need

- A real intervention condition to calibrate the hint effect; otherwise any
  policy advantage may reflect how the assumed hint model responds to state, not
  real tutoring value.
- Connecting the real AI Scientist ideation module and a connected experiment
  stage; this slice runs fixed policies, not agentic tree search.
- Semantic Scholar access (currently 403) for a fuller novelty check.
- A write-up stage and a real manuscript before any automated review can be
  meaningful; the probe above reviewed the simulator slice, not a manuscript.
- For any venue submission: explicit human authorization first; no submission
  or contact with organizers has been made.

## 9. Provenance

- Code: `extract_transitions.py`, `eda_figure.py`, `simulate.py`,
  `sensitivity.py`, `multiseed.py`, `diagnostic.py`.
- Ideation: `ais-ideation/`; debate: `ais-ideation/debate_select.py`.
- Review probe: `ais-review/probe_gateway.py`.
- Decision record: `SELECTION_LOG.md`; outputs: `results/`.
