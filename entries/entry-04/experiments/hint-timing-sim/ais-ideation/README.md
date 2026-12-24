# AI Scientist ideation slice (A stage)

Minimal wiring of the upstream AI Scientist idea-generation flow to our sandbox
tutor simulator. This stage produces candidate ideas and a shallow novelty check;
it does not run experiments or write a paper.

## Provenance

- Prompts and JSON schema follow `generate_ideas.py` from
  https://github.com/SakanaAI/AI-Scientist (`ai_scientist/generate_ideas.py`).
- The LLM client is pointed at the configured OpenAI-compatible gateway
  (`deepseek-v3.2`), not a first-party OpenAI/Anthropic endpoint.
- Novelty literature check uses OpenAlex only. The Semantic Scholar key returned
  HTTP 403 in this environment, so S2 is not consulted.

## Files

- `prompt.json` — task description the idea generator sees.
- `seed_ideas.json` — the three prior candidates carried into the archive.
- `experiment.py` — snapshot of the simulator code the ideas are scoped to.
- `run_ideation.py` — gateway idea generation + OpenAlex novelty verdict.
- `../results/ais_ideas.json` — seed ideas plus generated ideas with ratings.
- `../results/ais_novelty.json` — per-idea OpenAlex hits and verdict.

## Run

```bash
python3 run_ideation.py
```

Keys are read from `~/.config/pp-keys/keys.env` (`CHEAP_INF_*`, `OPENALEX_*`).

## Outputs and limits (read before citing)

- Three ideas were generated with one refinement round each.
- Novelty verdicts are **partial by default**: the check runs one OpenAlex query
  per idea and reads the top five hits; loosely related results are not a full
  literature review. A `novel` verdict should not be treated as a novelty guarantee.
- The gateway model acts as an advisory reviewer, not a conference reviewer.
- The generated ideas are sandbox-scoped; none has been implemented or run as an
  experiment yet.

## Debate selection

`debate_select.py` runs two debaters and a neutral judge over the three generated ideas.
The Codex CLI was present but not logged in, so orchestration goes through the same
OpenAI-compatible gateway; no first-party Anthropic/OpenAI key is used.

- Debater 1: `deepseek-v3.2`; Debater 2: `claude-sonnet-5.5`; Judge: `claude-opus-5.5`.
- Flow: independent ranking -> one rebuttal round each -> judge selects one.
- Outputs: `../results/debate_transcript.json`, `../results/selected_idea.json`.

```bash
python3 debate_select.py
```

Selection record (temperature 0.2):
- Judge selected `adaptive_state_aware_hinting`; runner-up `hint_quality_timing_interaction`.
- Round 2 both debaters converged on the adaptive idea; round 1 split (DeepSeek favoured
  the factorial idea, Claude the adaptive idea).
- Stability caveat: an earlier exploratory run at temperature 0.7 returned a different
  winner (`differential_struggle_state_hinting`), so the verdict is not deterministic.
  Treat the judge's choice as a recommendation; final sign-off is a human call.
- All judge/debater outcomes remain advisory: ideas still need sensitivity sweeps,
  matched seeds, and per-idea metrics before any claim is made.

## Next

- Review the three generated ideas against the sandbox constraints and pick one to
  carry into the experiment stage.
- If a working S2 key is restored, rerun the novelty check with both engines.
