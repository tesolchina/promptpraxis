# Decision advisory — pending forks (2026-12-25)

Scope: advisory only. Model outputs are advisory; every actual decision stays
with Simon. No experiment, build, venue lock, or submission has been started.

## Method

Two models were asked independently through the cheaper-inference
OpenAI-compatible gateway to recommend how Simon should decide the five open
forks: target position, next action order, experiment depth, Fork B timing, and
venue/framing.

Script: `experiments/hint-timing-sim/decision-advisory/advise_decision.py`; raw
output: `experiments/hint-timing-sim/results/decision_advisory.json`. Advisors:
deepseek-v3.2, claude-sonnet-5.5; temperature 0.2; structured JSON schema
(max_tokens 4000; sonnet's first pass truncated at 2500 and was re-run).

## Result

Both models agree on the overall direction (confidence 4/5 each):

| Advisor | Target | Fork B | Venue | Confidence |
| --- | --- | --- | --- | --- |
| deepseek-v3.2 | BLOG_INTERNAL | NOT_YET | HOLD | 4 |
| claude-sonnet-5.5 | BLOG_INTERNAL | AFTER_SLICE | HOLD | 4 |

**Recommended path (shared):** finish the current slice as a transparent,
CPU-only internal/blog experiment with explicit assumptions and reproducible
metrics; close the report gaps and run cheap robustness checks first; then
reassess Fork B and venue only after the slice settles. Neither model advises
starting a fresh idea now.

## Shared next actions (ordered)

1. Lock the target as internal/blog: state explicitly this is a simulated-tutor
   pilot, not a submission-ready reproduction and not a causal study.
2. Fill the report-draft gaps before adding new scope: define success, explain
   how HINT_HELP_MASS shifts transitions, justify the MAX_STEPS=40 cap, report
   confidence intervals / multi-seed spread, specify the delayed cross-state
   trigger, and document that adaptive_persist never fires because the calibrated
   chain has no same-state self-transition.
3. Cheap CPU-only robustness checks: multi-seed runs with uncertainty intervals
   for the existing grid (esp. the adaptive_transition vs delayed reversal at
   P_SOLVED_FROM_TESTING=0.05); larger sensitivity sample where CPU time allows;
   ablation of policies and key assumption parameters.
4. Update the internal report and reproducibility notes with assumptions,
   metrics, limitations, and the OpenAlex-only novelty-check limitation.
5. After the slice settles, decide whether a v2-style tree-search manager
   (Fork B) is worth starting; hold venue/framing until evidence strengthens.

## Experiment depth: do now / defer / out of scope

**Do now (CPU-only):** multi-seed runs with CIs; policy and assumption
ablation; larger sensitivity sample; diagnose and document the non-firing
adaptive_persist; clarify/test the delayed cross-state trigger.

**Defer:** any expansion implying a submission-ready causal or generalization
claim; additional novelty/framing push before the slice and report gaps are
settled; Fork B until after the slice settles.

**Out of scope for this sandbox:** real counterfactual learners / human-subject
experiments; LLM-as-student training or any trained neural model; an autonomous
agent loop or full upstream pipeline reproduction; GPU-dependent work; wet-lab
or real-world deployment; novelty check beyond OpenAlex (S2 key 403).

## Point of divergence

- adaptive_persist: deepseek suggests a simple rule fix so it can fire; sonnet
  treats non-firing first as a structural property of the calibrated chain to
  document, and any self-transition variant must be labelled a sensitivity
  assumption rather than forced.

## What both say NOT to do

- Do not submit to a venue now, and do not lock a conference.
- Do not build Fork B inside this slice.
- Do not write HINT_HELP_MASS, P_SOLVED_FROM_TESTING, or any policy effect as a
  causal estimate; hint effectiveness and completion are explicit simulation
  assumptions.
- Do not run real human trials, GPU training, real counterfactual learners, or an
  autonomous agent loop in this CPU-only sandbox.
- Do not overstate novelty coverage beyond the OpenAlex-only check.
- Do not silently change the calibrated chain to force adaptive_persist to fire.

## Caveats

- All results are simulated; margins and reversals may be noise without
  multi-seed validation.
- The review Reject and the NEITHER_YET framing are model advisory scores, not a
  venue decision and not a real rejection.
- This advice informs Simon's decision; it does not start any experiment, build,
  or submission. Simon's call remains the binding one.
