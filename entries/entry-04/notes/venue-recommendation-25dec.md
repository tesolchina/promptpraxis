# Venue recommendation — Entry 04 (2026-12-25)

Scope: recommendation only. No submission, no contact with any PC or organiser has
been made, and none will be made without explicit Simon authorisation. Deadlines are
carried over from `venue-comparison-25dec.md`, which cites the official pages; where a
date is tentative it is marked. All deadlines are end-of-day AoE (UTC-12) unless stated.

## Baseline: what the upstream design targets

The upstream AI-Scientist v1 templates ship the ICLR conference style
(`iclr2024_conference.sty` in the diffusion template), and the writeup prompts frame
output as work "publishable at top ML conferences". The source design therefore targets
the ML conference / workshop tier, not an education conference. Our slice has not met
that tier's bar yet (all three advisory text reviewers returned Reject; see
`results/report_review.json`).

## Two possible framings

The same sandbox slice can be pitched under two frames, and they map to different venues:

- **Frame A — tutoring-hint science.** A Markov student simulator comparing hint-timing
  policies, calibrated on public TutorTrace data. Audience: learning-teaching / learner
  modelling community.
- **Frame B — automatable research environment.** A CPU-computable, reproducible
  behaviour environment with automatic policy sweeps and a fixed end-to-end pipeline.
  Audience: ML-agent / environment-building community.

## Recommendation

| Rank | Venue | Frame | Why | Prerequisites before any submission | Risk / caveat |
| --- | --- | --- | --- | --- | --- |
| 1 (closest to upstream tier) | ICLR 2027 SEA workshop, San Francisco; submission 1 Feb 2027 (tentative), notification 26 Feb 2027 (tentative) | B | Upstream defaults to the ICLR / ML tier; the "reproducible environment for evaluating policies" framing matches the agent-environment theme | Need an agent-environment narrative the current rule-based simulator does not yet provide; missing autonomous closed loop; dates are explicitly tentative on the workshop page | Low topical overlap with the tutoring content; tentative dates; re-check the official site before relying on the deadline |
| 2 (closest topic match) | AIED 2027, Adelaide; abstract registration 22 Jan 2027 (AoE), paper 1 Feb 2027 (AoE); full 14 pp / short 8 pp incl. references | A | Tutoring / hints / learner modelling is the direct topic match; only open education main track in the list | Multi-seed runs + confidence intervals; explicit success definition; stated basis for the 40-step cap; honest assumption/limitation section; ideally a real-learner or counterfactual discussion | Current slice is a fixed-policy simulator with assumed parameters and no real learners; adaptive policies do not beat immediate hinting in the tested grid; N=500 sensitivity does not establish a robust advantage — main-track standard not met yet |
| 3 (alternative) | AAMAS 2027 workshops, Hanoi; recommended workshop deadline 24 Jan 2027, notification 28 Feb 2027 | B (indirect) | Agentic / multi-agent direction; main track and Blue Sky already closed | Must first identify a specific accepting workshop and read its own CfP; each workshop sets its own deadline | No autonomous agent closed loop in the current slice; fit is indirect |
| Excluded | LAK 2027, Recife | A | — | — | Research and workshop paper tracks closed for this cycle |

## Practical note

- The nearest actionable date is the AIED abstract registration on **22 Jan 2027**; the
  SEA and AAMAS paper dates fall around 24 Jan / 1 Feb 2027.
- On present evidence none of the three is submission-ready. The upstream-style route to
  a venue is: close the experiment evidence gaps first (multi-seed, confidence intervals,
  ablation, defined success metric), then writeup, then advisory review — the venue
  choice is the human end-of-run decision, which the source system itself does not make.
- This note records a target ranking and prerequisites, not a decision to submit.
