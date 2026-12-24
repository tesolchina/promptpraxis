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

## Next

- Review the three generated ideas against the sandbox constraints and pick one to
  carry into the experiment stage.
- If a working S2 key is restored, rerun the novelty check with both engines.
