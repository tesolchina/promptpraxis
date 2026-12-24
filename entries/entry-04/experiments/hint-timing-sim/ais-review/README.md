# Review-stage gateway probe

Capability check for the two review-stage pieces of the upstream AI Scientist
pipeline, run against the cheaper-inference OpenAI-compatible gateway.

- **VLM feedback (v2):** plots are sent as `image_url` base64, mirroring
  `ais-v2/ai_scientist/treesearch/parallel_agent.py` plot analysis.
- **Text reviewer (v1):** LLM review returning a strict JSON score form,
  mirroring `ais-clone/ai_scientist/perform_review.py`.

## Run

```bash
python3 probe_gateway.py
```

Keys are read from `~/.config/pp-keys/keys.env` (`CHEAP_INF_*`); no credential
is written to the repo. Output: `../results/review_probe.json`.

## Findings (24 Dec 2026)

- **VLM (`image_url`):** `claude-opus-5.5`, `claude-sonnet-5.5`,
  `claude-haiku-5.5` all recognized the `success_and_hints.png` chart — they
  named the three groups (`immediate`, `delayed`, `none`) and the two panels.
  The gateway forwards image content to these Claude vision models.
- **Text reviewer:** `deepseek-v3.2`, `claude-sonnet-5.5`, `claude-opus-5.5`
  all returned parseable JSON once `max_tokens` was raised to 2500 (1200 cut the
  response mid-JSON).
- **Probe verdicts:** all three reviewers scored the existing sandbox slice
  `Reject`, Overall 2–3, Soundness 1–2. This is expected: the slice is a
  rule-based simulation with explicit assumption parameters, not a finished
  manuscript. The reviewer does not rubber-stamp; scores are advisory, not a
  venue decision.

## Draft review (24 Dec 2026)

`review_draft.py` runs the same two review pieces over the committed
`REPORT_DRAFT.md` and the two main result figures:

```bash
python3 review_draft.py
```

Outputs: `../results/report_review.json` (text reviewer scores) and
`../results/report_vlm.json` (figure descriptions).

- **Text reviewer:** all three models returned parseable JSON and scored the
  draft `Reject` — deepseek Overall 3 / Soundness 2 / Contribution 2;
  sonnet Overall 3 / Soundness 2 / Contribution 1; opus Overall 2 /
  Soundness 1 / Contribution 1.
- **VLM:** `claude-opus-5.5` and `claude-haiku-5.5` described both figures;
  `claude-sonnet-5.5` returned an empty content body on both figures across two
  attempts (no error raised). This is a degraded run for that model's vision
  path, not a confirmed recognition failure.
- Recurring reviewer points: no counterfactual hint condition (hint effect
  assumed), adaptive policies do not beat immediate in this simulator, N=500
  sensitivity is not a robust dominance claim, novelty check is OpenAlex-only
  and shallow, and the slice is a fixed-policy simulator rather than the
  autonomous agent loop.

## Boundaries

- The probe reviews the simulator slice; `review_draft.py` reviews the internal
  `REPORT_DRAFT.md`, which is not a finished manuscript.
- Hint-help mass and solve-from-testing remain explicit assumptions; the source
  data has no counterfactual hint condition, so no causal claim is made.
- The reviewer/VLM calls are advisory model outputs, not conference reviewers.
- Semantic Scholar stays 403 in this environment; novelty checks remain
  OpenAlex-only.
