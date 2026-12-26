# Venue candidate survey — Entry 04 hint-timing slice (read-only)

**Status: advisory comparison only. No submission has been made, no organizer has been
contacted. Reviewer scores and model advisories are recommendations, not a venue
decision.** Prepared 26 Dec 2026.

## Where the slice actually stands

- This is a CPU-only rule-based simulator calibrated on TutorTrace segments; the hint
  effect and completion rate are explicit assumptions, not measured causal effects, and
  there is no counterfactual hint control.
- The advisory text review returned Reject across the three reviewers (see
  `results/report_review.json`). The two earlier model advisories set venue = HOLD /
  NEITHER_YET until the slice is settled (`results/decision_advisory.json`,
  `results/framing_advisory.json`).
- This survey therefore lists outlets and deadlines for later comparison; it does **not**
  recommend submitting now.

## Closest-fit education outlets (Festival of Learning 2027, Adelaide)

AIED, EDM and L@S run together in Adelaide, 18–23 July 2027.

| Venue | Deadline (as verified) | Fit | Note |
| --- | --- | --- | --- |
| AIED 2027 (main track) | Abstracts due **22 Jan 2027** (official site); full-paper deadline not yet published | Closest-fit education venue; tutoring / hint-timing simulator | Main track CFP published; other tracks pending |
| EDM 2027 (main track) | Third-party aggregate: abstract 8 Feb 2027, full/short/industry 15 Feb 2027, notification 6 Apr 2027 — **verify on official EDM site** | Educational data mining; struggle-state transitions | Co-located; dates not confirmed on the official site in this run |
| L@S 2027 (ACM Learning @ Scale) | CFP not yet published | Learning at scale | Watch official site; no deadline to act on |

## Already closed for 2027

- **LAK 27** (Recife, 8–12 Mar 2027): full/short paper deadline 28 Sep 2026; notification
  24 Nov 2026. Closed.
- **EAAI-27** (co-located AAAI-27): paper deadline 8 Sep 2026; notification 17 Nov 2026.
  Closed.

## Lighter-weight / workshop options

- **CHI 2027 HAIL workshop** (Human–AI Interaction in Learning): 1–2 page non-anonymous
  position paper, non-archival, new empirical results optional; proposal lists a
  11 Feb 2027 deadline. Fit is workshop discussion rather than a main-track empirical
  paper.
- **ICBINB** (NeurIPS/ICLR workshop where the upstream AI-Scientist v2 manuscripts went):
  the 2027 call was not located; OpenReview `NeurIPS.cc/2027` group is empty at query time.
  Revisit when the 2027 workshop groups appear.
- Other AI-for-education / AI4Research workshops seen listed under AAAI 2025 only; 2027
  editions not yet published.

## Lower-confidence listings (do not rely without official verification)

- **EdAI 2027** (Nice, 13–17 Jun 2027): aggregator lists submission 4 Mar 2027; not
  verified on an official society site.
- **World Conference on AI in Education** (London, 26–28 Feb 2027): first edition;
  abstract 5 Feb 2027; indexing and peer-review claims unverified.

## Open items to verify before any real decision

1. AIED 2027 full-paper deadline, page limits, and double-blind policy on the official CFP.
2. EDM 2027 and L@S 2027 official dates and submission types once their calls publish.
3. Whether an AI4EDU / AI4Research / ICBINB workshop appears on OpenReview for 2027.
4. Evidence gaps that still must close before a main-track submission: a counterfactual
   control, student-level (not seed-level) uncertainty, and a real-world or external
   validation check.

## Sources

- AIED 2027 official: https://aied-conference.org/2027/
- EDM 2027 dates (third-party): https://cycu.uedu.tw/conferences/edm
- IAED Society (Festival of Learning co-location): https://iaied.org/conferences
- LAK 27 general call: https://www.solaresearch.org/events/lak/lak27/general-call/
- EAAI-27 call: http://www.aaai.org/conference/aaai/aaai-27/eaai-27-call/
- CHI 2027 HAIL proposal PDF: https://extendedhorizon.com/chi2027ws-ai-hci-ls/files/workshop-proposal.pdf
- OpenReview API probe: https://api.openreview.net/groups?prefix=NeurIPS.cc/2027
- EdAI 2027 aggregator: https://callforpaper.org/cfp/call-for-papers-edai-2027
- World AI Education London: https://www.worldaiedu.org/

Machine-readable table: `results/venue_candidates.csv`.
