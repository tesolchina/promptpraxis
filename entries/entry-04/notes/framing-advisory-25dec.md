# Framing advisory — education vs ML/agent track (2026-12-25)

Scope: advisory only. Model outputs are advisory and do not represent any venue
decision. No submission, no contact with any PC or organiser has been made.

## Method

Two models were asked independently through the cheaper-inference OpenAI-compatible
gateway to choose the submission framing for the current slice:
- EDUCATION — AIED 2027 (tutoring / hints / learner-modelling community)
- ML_AGENT — ICLR 2027 SEA workshop / AAMAS 2027 workshops (agent-environment community)

Script: `experiments/hint-timing-sim/framing-advisory/advise_framing.py`; raw output:
`experiments/hint-timing-sim/results/framing_advisory.json`. Advisors: deepseek-v3.2,
claude-sonnet-5.5; temperature 0.2; structured JSON schema.

## Result

Both models returned **NEITHER_YET** (confidence 4/5): on the current evidence neither
track is submission-ready.

| Advisor | Recommendation | Closest venue (if forced) | Confidence |
| --- | --- | --- | --- |
| deepseek-v3.2 | NEITHER_YET | none named | 4 |
| claude-sonnet-5.5 | NEITHER_YET | AIED 2027 — closest-fit target, not ready | 4 |

## Shared points

- Topical fit favors EDUCATION: the slice is a tutoring/hint-timing simulator calibrated
  on TutorTrace, closer to learner-modelling / hint-policy work than to SEA or AAMAS
  agent themes.
- ML_AGENT fit is weak: the slice is a fixed-policy Markov simulator, not an autonomous
  LLM-agent closed loop; it has no verifiable-reward or rollout-scale environment
  contribution, and the CPU-only sandbox cannot close those gaps.
- Evidence is not sufficient even for the education track: no counterfactual hint
  control; adaptive policies do not beat immediate hinting; `adaptive_persist` never
  fires; the N=500 sensitivity margin is small and reverses at the lowest
  P_SOLVED_FROM_TESTING=0.05 tier; novelty check is OpenAlex-only; all parsed text
  reviewers returned Reject.

## Gaps both models list before any submission

- Add or clearly frame a counterfactual hint-policy comparison; do not present hint
  effectiveness or completion rates as causal estimates.
- Repair or justify the adaptive policies: `adaptive_persist` must fire under the
  calibrated chain or be explained; `adaptive_transition` must be compared against
  immediate hinting, not only delayed/none.
- Larger sensitivity sample size with uncertainty/robustness reported.
- Explicit assumption audit: P_SOLVED_FROM_TESTING, HINT_HELP_MASS, MAX_STEPS,
  N_STUDENTS, SEED tied to a simulation-validity argument.
- Broaden novelty checking beyond OpenAlex; position the contribution as an
  education-facing simulation/EDA study rather than an autonomous-agent or causal
  tutoring intervention.
- For ML_AGENT instead: an actual LLM-agent closed loop, verifiable rewards, and
  rollout-scale evaluation — outside the current sandbox scope.

## Boundary

This note records an advisory ranking and gap list. The venue and framing decision
stays with Simon; the current evidence should not be framed as submission-ready.
