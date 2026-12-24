# A/B fork advisory — 25 Dec 2026 (deepseek-v3.2 × claude-sonnet-5.5)

Question: under the CPU-only sandbox and the Entry 04 pilot goal, should the
end-to-end pilot first build fork **A** (fixed scripted pipeline) or fork **B**
(v2-style agentic tree-search manager)?

Both advisors were called through the cheaper-inference gateway with the same
fixed context (CPU-only, no GPU, no real subjects; rule-based Markov tutor
simulator already built; pilot walks the end-to-end shape, not a submission
paper). Structured JSON output; script `../experiments/hint-timing-sim/ab-fork-advisory/advise_ab.py`; raw verdicts in `../experiments/hint-timing-sim/results/ab_advisory.json`.

## Advisory result

| Advisor | Recommendation | Confidence |
| --- | --- | --- |
| deepseek-v3.2 | A | 4 / 5 |
| claude-sonnet-5.5 | A | 4 / 5 |

Both converge on **A**. The build decision remains Simon's; this note records
advisory model output, not an approved start.

## Shared rationale (both advisors)

- **CPU feasibility:** A reuses the already-built deterministic simulator,
  sensitivity sweep, report draft, text review and VLM check, all CPU-computable.
  B adds agent infrastructure, retries and many model calls without adding CPU-side
  scientific capability.
- **Already-built assets:** A chains committed scripts directly; B would require
  rebuilding orchestration around them first.
- **Cost / failure surface:** A needs only a small number of structured gateway
  calls for completion/review. B needs parallel candidate nodes, an LLM evaluator,
  goal proposal and generated ablations, increasing cost and failure surface on a
  single gateway.
- **Pilot purpose:** the goal is to walk the end-to-end automated-research shape
  inside the sandbox, not to reproduce the full upstream tree-search pipeline.
  A demonstrates the shape with verifiable artifacts.
- **Autonomy:** A can meet the no-human-in-the-loop requirement by fixing policy,
  metrics and stage order in a pre-run config, and using a rule or one structured
  model call for completion; the human configures before and reviews after.

## Risks both raised

- A may read as scripted automation rather than autonomous research: the loop does
  not generate new experiments itself.
- A fixed pipeline can hide brittle assumptions; a poorly specified completion
  rule or model call can terminate the run incorrectly.
- Gateway-only model access carries external-call failure modes, rate limits and
  nondeterminism in review stages.
- Outputs remain simulation-based and assumption-driven; they cannot support causal
  claims or submission-ready conclusions.
- A's simplicity may understate the coordination and failure-recovery work a true
  agentic manager would need later.

## Minimal steps both outlined for A

1. Freeze one pre-run config: five policies, metrics, sensitivity factor, stage
   order, completion rule, review prompts.
2. Wrap existing deterministic scripts behind one command: simulator -> sensitivity
   -> report draft -> text review + VLM review, no human interruption.
3. Implement completion as a deterministic rule or one structured gateway call,
   with explicit success/failure criteria and logged outputs.
4. Persist all intermediate artifacts, model-call logs and final review outputs in a
   run directory for post-run inspection.
5. Run once end-to-end on CPU; verify no stage needs GPU, human input or extra
   infrastructure.
6. Document the pilot as a fixed-pipeline replication of the end-to-end shape,
   with explicit limitations and the expected Reject status.

## Agent-side read

Concur with A, for the same facts: the existing slice is a set of deterministic
scripts, so A chains them into the end-to-end shape first; the tree-search layer
(B) is a later optional addition on top of that shape, not a prerequisite. The
honest scope statement for the blog/ pilot is procedural autonomy (the loop does
not stop to ask a human to continue), not self-directed experiment invention.

Boundaries unchanged: hint effect and completion rate remain explicit assumptions;
review scores are advisory, not a venue decision; no submission or contact with any
committee has been made.
