# Candidate venues & deadlines — Entry 04 (checked 2026-12-25)

Scope: comparison only. No submission, no contact with any programme committee or
organiser has been made. Deadlines below are taken from the official / conference
pages listed in the last column; where a page marks dates tentative, that is noted.
All deadlines are end-of-day AoE (UTC-12) unless the source says otherwise.

Current slice for context: a rule-based Markov student simulator comparing hint-timing
policies (immediate / delayed / none / two adaptive rules), calibrated on the public
TutorTrace dataset. Hint effectiveness and completion rates are explicit assumptions,
not causal estimates; the advisory model review of the draft returned Reject on all
three text reviewers (see `results/report_review.json`). This note records feasibility
context, not a submission recommendation.

## Comparison table

| Venue / workshop | Where | Event dates | Abstract / registration | Paper submission | Notification | Status (2026-12-25) | Fit to current slice | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AIED 2027 (28th Int. Conf. on AI in Education), main track | Adelaide, Australia | 18–23 Jul 2027 | Abstract registration 22 Jan 2027 (AoE) | Submission 1 Feb 2027 (AoE); full paper 14 pages incl. references, short paper 8 pages incl. references | Not stated on CFP | Open; track aligned to "Fostering human agency in AIED through pedagogically-grounded AI" | Closest topic match (tutoring / hints / learner modelling), but current slice is a fixed-policy simulator with assumed parameters and no real learners; main-track standard is not met yet | EasyChair CFP: https://easychair.org/cfp/aied2027 ; conference site: https://aied-conference.com/2027 |
| AAMAS 2027 workshops (26th Int. Conf. on Autonomous Agents and Multiagent Systems) | Hanoi, Vietnam | Conference 3–7 May 2027; workshop day TBC per workshop | — | Recommended workshop paper deadline 24 Jan 2027; recommended notification 28 Feb 2027 | 28 Feb 2027 (recommended) | Main track and Blue Sky Ideas already closed (abstract 1 / 5 Nov 2026, paper 8 Oct / 12 Nov 2026); workshop papers still open, but each workshop publishes its own CfP and its own deadline — must be checked on the target workshop page | Agentic / multi-agent direction; current slice has no autonomous agent closed loop, so fit is indirect | Official dates: https://warwick.ac.uk/fac/sci/dcs/aamas2027/ ; main track CfP: https://warwick.ac.uk/fac/sci/dcs/aamas2027/calls/call-for-main-track/ |
| ICLR 2027 SEA workshop — Scaling Environments for Training, Evaluating, and Evolving LLM Agents | San Francisco, CA, USA | Workshop 29 or 30 Apr 2027 (day assigned by ICLR) | CFP opened 7 Dec 2026 (tentative) | Paper submission 1 Feb 2027 (tentative) | 26 Feb 2027 (AoE, tentative) | Dates marked tentative on the workshop page | Theme is LLM-agent training environments, RLVR, verifiable rewards and rollout scale; overlap with the tutoring-hint simulator is low | https://sea-workshop.github.io/2027/ |
| LAK 2027 (17th Int. Conf. on Learning Analytics & Knowledge) | Recife, Brazil | 8–12 Mar 2027 | Research track abstract 21 Sep 2026 (closed) | Research / short paper 28 Sep 2026 (closed); individual workshop papers 4 Dec 2026 (closed) | Research track 24 Nov 2026; workshop papers 18 Dec 2026 | Closed for this year's paper tracks | Learning-analytics community; deadlines have passed, not a viable target for the current cycle | https://www.solaresearch.org/events/lak/lak27/general-call/ |

## Notes

- AIED 2027 is the only education-facing main track still open in this list; the 22 Jan
  2027 abstract date is roughly four weeks away from this check. Whether anything from
  the current slice could be framed for that track is a Simon decision; no draft has been
  prepared for submission.
- AAMAS workshop deadlines are recommended conference-level dates; individual workshops
  may set earlier or later dates, and some workshops may not accept agent-education work.
- The SEA workshop dates are explicitly tentative on its own page; re-check the official
  site before relying on the 1 Feb 2027 deadline.
- LAK 2027 research and workshop paper tracks have both closed; only poster/demo and
  registration remain open (poster/demo notification 1 Dec 2026 per the official call).
- This slice remains a sandbox rule-based simulation: no real learners, no counterfactual
  hint condition, adaptive policies do not beat immediate hinting in the tested grid, and
  the N=500 sensitivity scan does not establish a robust advantage. Any later venue
  decision must weigh these limits against the target track's bar.
