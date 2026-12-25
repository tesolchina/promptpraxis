#!/usr/bin/env python3
"""Advisory decision input for the open Entry 04 forks (advisory only).

Calls two models through the cheaper-inference OpenAI-compatible gateway and
asks them to recommend how Simon should decide the pending forks. Model output
is advisory; every actual decision stays with Simon. No credentials are written
to the repo. Output: ../results/decision_advisory.json.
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
Project: Entry 04 pilot — an internal / blog-facing pass at the end-to-end
automated AI research shape in Lu et al. (2026), "Towards end-to-end automation
of AI research" (Nature). We do NOT promise to reproduce the full upstream
pipeline or a submission-ready paper.

Sandbox facts (fixed, do not assume more):
- CPU-only, no GPU; no real human subjects, no wet-lab data; no trained neural
  model in scope for this slice. Only capability beyond the simulator is a set
  of LLM calls through one OpenAI-compatible gateway.
- Built and committed: rule-based Markov-chain simulated programming tutor,
  five hint-timing policies (immediate / delayed / none / adaptive_transition /
  adaptive_persist), calibrated on public TutorTrace telemetry; one-factor
  sensitivity sweep; internal report draft; advisory text review (three models,
  Reject) and VLM figure check; a fixed Fork A pipeline chaining the scripts.
- Known results: immediate hinting leads on completion across the grid;
  adaptive_transition beats delayed on most but not all settings and the margin
  reverses at P_SOLVED_FROM_TESTING=0.05; adaptive_persist never fires (the
  calibrated chain has no same-state self-transition); sensitivity N=500 margins
  are small. HINT_HELP_MASS, P_SOLVED_FROM_TESTING, MAX_STEPS=40, N_STUDENTS,
  SEED are explicit assumption parameters, NOT causal estimates.
- Review Reject is a model advisory score, not a venue decision. Novelty check
  so far is OpenAlex only (S2 key returns 403). A separate framing advisory
  already returned NEITHER_YET from both models: current evidence does not meet
  the bar for either the education track or the ML/agent track.

The open forks Simon must decide:
1. Target position: finish this slice as blog material / internal experiment
   (assumptions clear, metrics reproducible), or push toward a submission-ready
   paper?
2. Next action order: deepen the experiment first (multi-seeds / confidence
   intervals / ablation / real counterfactual control), fill the report-draft
   gaps first (success definition, how HINT_HELP_MASS shifts transitions,
   basis for the 40-step cap, confidence intervals / multi-seed, delayed
   cross-state trigger), build the automated review / closed loop, or take the
   lessons and start a fresh idea instead.
3. Experiment depth: which extensions are worth doing in the CPU sandbox now
   (multi-seed runs + uncertainty, ablation, repairing/justifying the
   non-firing adaptive_persist, larger sensitivity sample), and which are out
   of scope here (real counterfactual learners, LLM-as-student training,
   autonomous agent loop).
4. Fork B: a v2-style agentic tree-search manager — build now, after the slice
   settles, or not yet.
5. Venue/framing: lock a candidate conference now, or hold until evidence
   strengthens.
"""

SCHEMA = {
    "recommended_overall": "one-sentence recommended path",
    "target_position": "BLOG_INTERNAL | SUBMISSION_READY | UNDECIDED",
    "next_actions": ["ordered list of concrete next steps"],
    "experiment_deepen": {"do_now": ["..."], "defer": ["..."], "out_of_scope": ["..."]},
    "fork_b": "NOW | AFTER_SLICE | NOT_YET",
    "venue": "LOCK | HOLD",
    "rationale": ["list"],
    "what_not_to_do": ["list"],
    "confidence": "1-5",
    "caveats": ["list"],
}

SYSTEM = (
    "You are an AI research-methods advisor for a small CPU-only teaching pilot. "
    "Stay strictly to the sandbox facts given; do not assume GPUs, real subjects, "
    "trained models, or extra infrastructure. Treat hint effectiveness and "
    "completion as explicit simulation assumptions, never as causal claims. "
    "This advice is advisory and is not a venue decision."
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
        + "\nQuestion: based only on these facts, recommend how Simon should "
        "decide the five open forks. Return JSON only with fields: "
        + json.dumps(SCHEMA)
        + ". Be concrete and ordered; flag what should NOT be done in this "
        "sandbox. The recommendation informs Simon's decision, it does not "
        "start any experiment or submission."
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
        "note": "Advisory input for the open Entry 04 forks; model outputs are advisory, the decisions stay with Simon.",
        "context": "CPU-only sandbox; rule-based Markov tutor simulator already built; pilot walks the end-to-end shape, not a submission paper.",
        "advisors": {},
    }
    for model in ADVISORS:
        out["advisors"][model] = advise(model)
        time.sleep(1)
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "decision_advisory.json").write_text(json.dumps(out, indent=2))
    summary = {m: {"ok": v["ok"], "parsed": v["json_parsed"],
                   "path": (v["verdict"] or {}).get("recommended_overall"),
                   "target": (v["verdict"] or {}).get("target_position"),
                   "fork_b": (v["verdict"] or {}).get("fork_b"),
                   "venue": (v["verdict"] or {}).get("venue"),
                   "confidence": (v["verdict"] or {}).get("confidence")}
               for m, v in out["advisors"].items()}
    print(json.dumps(summary, indent=2))
    print("\nwrote results/decision_advisory.json")


if __name__ == "__main__":
    main()
