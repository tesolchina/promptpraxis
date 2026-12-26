#!/usr/bin/env python3
"""Fork B re-evaluation advisory for the Entry 04 pilot (post-slice-update).

Re-runs the two-model fork decision after the gap-fill, multi-seed robustness,
and trigger diagnostic were committed. Calls two models through the
cheaper-inference OpenAI-compatible gateway and asks whether the pilot should
now build Fork B (v2-style agentic tree-search manager).

Output is advisory model text only; the build decision stays with Simon.
No credentials are written to the repo. Output: ../results/fork_b_advisory.json.
"""
import json
import os
import re
import time
from pathlib import Path

from openai import OpenAI

HERE = Path(__file__).resolve().parent
SIM = HERE.parent
RESULTS = SIM / "results"

KEYS_FILE = Path.home() / ".config/pp-keys/keys.env"
if KEYS_FILE.exists():
    for line in KEYS_FILE.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

client = OpenAI(api_key=os.environ["CHEAP_INF_KEY"], base_url=os.environ["CHEAP_INF_BASE"])

ADVISORS = ["deepseek-v3.2", "claude-sonnet-5.5"]

CONTEXT = """
Project: Entry 04 pilot, an internal / blog-facing replication of the end-to-end
automated AI research idea in Lu et al. (2026), "Towards end-to-end automation of
AI research" (Nature). Goal: walk the end-to-end shape inside what the available
gateway and CPU sandbox can support. We do NOT promise to reproduce the full
upstream pipeline or a submission-ready paper.

Sandbox facts (fixed, do not assume more):
- CPU-only, no GPU; no real human subjects, no wet-lab data; one OpenAI-compatible
  gateway is the only external capability; no trained neural model in scope.

The built slice: a rule-based Markov-chain simulated programming tutor comparing
five hint-timing policies, calibrated on the public TutorTrace dataset (371
students, 10,590 segments; five states; struggle states debugging/seekingHelp).

Completed and committed since the first 25 Dec fork advisory:
- Fork A fixed scripted pipeline runs end to end (simulate -> sensitivity -> draft
  check -> review); one command, rule-based completion, run record and logs saved.
- Report draft gap-fill: success definition, HINT_HELP_MASS state-mix mechanics,
  40-step cap rationale, multi-seed CI, delayed cross-state trigger, persist
  non-firing explanation.
- Multi-seed robustness: 6 seeds [42,1,2,3,4,5], N=1000/policy, mean + 95% CI
  (mean +/- 1.96*SEM). Results (success rate, mean CI):
    immediate            0.4085 [0.3895, 0.4275]
    adaptive_transition  0.2258 [0.2182, 0.2335]
    delayed              0.2252 [0.2157, 0.2347]
    none                 0.2198 [0.2121, 0.2276]
    adaptive_persist     0.2063 [0.1970, 0.2157]
  immediate leads clearly; the other four policy CIs overlap heavily; transition
  does not show a robust edge over delayed.
- Trigger diagnostic (seed 42, N=1000): immediate 11,565 hints / 11,565
  struggle segments; delayed 616 hints, all cross-state (616 cross / 0 same);
  transition 820 triggers, all prev==testing; persist 0 candidate triggers. The
  calibrated chain has zero struggle self-transitions (debugging->debugging 0,
  seekingHelp->seekingHelp 0), so persist collapses to none by construction.

Remaining evidentiary limits (still true):
- No counterfactual hint condition in the source data; hint effect and completion
  rate are explicit assumptions (HINT_HELP_MASS=0.45, P_SOLVED_FROM_TESTING=0.15),
  not causal estimates.
- Uncertainty is seed-level over a simulated chain, not student-level real-data
  variance; no external validation.
- Advisory text reviewers (deepseek-v3.2, claude-sonnet-5.5) returned Reject; opus
  JSON did not parse; VLM sonnet returned empty. Reviews are advisory, not a
  venue decision.
- Read-only venue survey done; venue held as HOLD.

Two forks:
- A (already built) — fixed scripted pipeline; policy, metrics, stage order fixed
  up front; completion decided by a rule or one structured model call; the loop
  does NOT autonomously generate new experiments.
- B — v2-style agentic tree-search manager (like the upstream AgentManager):
  stages 1->4, parallel candidate nodes per stage, an LLM evaluator picks the best
  leaf, the LLM proposes the next sub-stage goal, hyperparameter / ablation ideas
  are generated inside the loop; on weak results it backtracks and tries another
  branch. Heavier: many more model calls, retries, a Journal / agent
  infrastructure to maintain, more failure surface on a single gateway.

Autonomy requirement: inside a run the loop must not stop to ask a human whether
to continue; the human configures before the run and reads the final output/review
afterwards.
"""

SCHEMA = {
    "recommendation": "NOW or NOT_YET or AFTER_SLICE or NEVER",
    "rationale": ["list"],
    "slice_settled": "yes or no",
    "blocking_before_fork_b": ["list"],
    "minimal_prerequisites": ["list"],
    "fork_b_costs": ["list"],
    "risks": ["list"],
    "confidence": "1-5",
    "caveats": ["list"],
}

SYSTEM = (
    "You are an AI research-systems architect advising on a small CPU-only pilot. "
    "Stay strictly to the sandbox facts given; do not assume GPUs, real subjects, "
    "or extra infrastructure. This advice is advisory, not a venue decision."
)


def extract_json(text):
    m = re.findall(r"```json(.*?)```", text, re.DOTALL)
    cands = [x.strip() for x in m] if m else []
    cands.append(text.strip())
    if "{" in text:
        start = text.find("{")
        depth = 0
        for i, ch in enumerate(text[start:], start):
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    cands.append(text[start:i + 1])
                    break
    for s in cands:
        try:
            return json.loads(s)
        except json.JSONDecodeError:
            continue
    return None


def advise(model):
    entry = {"ok": False, "json_parsed": False, "verdict": None, "raw": "", "error": None}
    prompt = (
        CONTEXT
        + "\nQuestion: after the gap-fill, multi-seed CI and trigger diagnostic, "
        "is this slice settled enough to start Fork B (v2 agentic tree-search "
        "manager) now? Return JSON only with fields: "
        + json.dumps(SCHEMA)
        + ". Base the recommendation on CPU feasibility, what is already built, "
        "evidence strength (overlapping CIs, no counterfactual, seed-level "
        "uncertainty), call/infrastructure cost, and the pilot's internal/blog "
        "purpose. If NOT_YET or AFTER_SLICE, list what must be true first."
    )
    try:
        r = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": SYSTEM},
                      {"role": "user", "content": prompt}],
            max_tokens=4000,
            temperature=0.2,
        )
        txt = r.choices[0].message.content or ""
        entry["raw"] = txt[:1200]
        entry["ok"] = True
        parsed = extract_json(txt)
        if parsed:
            entry["json_parsed"] = True
            entry["verdict"] = parsed
    except Exception as e:
        entry["error"] = repr(e)[:200]
    return entry


def main():
    out = {
        "note": "Fork B re-evaluation advisory post gap-fill/multiseed/diagnostic; model outputs are advisory, the build decision stays with Simon.",
        "context": "CPU-only sandbox; Fork A fixed pipeline already runs; simulator slice with explicit assumptions; internal/blog pilot.",
        "advisors": {},
    }
    for model in ADVISORS:
        out["advisors"][model] = advise(model)
        time.sleep(1)
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "fork_b_advisory.json").write_text(json.dumps(out, indent=2))
    summary = {m: {"ok": v["ok"], "parsed": v["json_parsed"],
                   "recommendation": (v["verdict"] or {}).get("recommendation"),
                   "slice_settled": (v["verdict"] or {}).get("slice_settled"),
                   "confidence": (v["verdict"] or {}).get("confidence")}
               for m, v in out["advisors"].items()}
    print(json.dumps(summary, indent=2))
    print("\nwrote results/fork_b_advisory.json")


if __name__ == "__main__":
    main()
