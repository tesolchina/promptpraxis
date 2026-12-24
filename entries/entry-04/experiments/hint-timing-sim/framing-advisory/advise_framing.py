#!/usr/bin/env python3
"""Advisory venue-framing recommendation for the Entry 04 slice.

Calls two models through the cheaper-inference OpenAI-compatible gateway and asks
them to choose the submission framing for the current slice:
  EDUCATION  — AIED 2027 (tutoring / hints / learner-modelling community)
  ML_AGENT   — ICLR 2027 SEA workshop / AAMAS 2027 workshops (agent-environment community)

Output is advisory model text only; the final venue and framing decision stays
with Simon. No credentials are written to the repo. Output: ../results/framing_advisory.json.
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
Project: Entry 04 internal / blog-facing pilot replicating the end-to-end automated
AI research idea in Lu et al. (2026). The goal is to walk the end-to-end shape inside
what the CPU sandbox and one gateway can support. This pilot does NOT promise a
submission-ready paper.

Sandbox facts (fixed; do not assume more):
- CPU-only, no GPU; no real human subjects, no wet-lab data; no trained neural model
  in scope; LLM access goes through one OpenAI-compatible gateway only.

Study already built (committed):
- A rule-based Markov-chain simulated programming tutor comparing hint-timing
  policies: immediate, delayed, none, adaptive_transition, adaptive_persist.
- Calibrated on the public TutorTrace dataset (two introductory Python courses,
  AI tutoring); transition counts and dwell times are descriptive EDA only.
- Explicit assumption parameters: P_SOLVED_FROM_TESTING=0.15, HINT_HELP_MASS=0.45,
  MAX_STEPS=40, N_STUDENTS=1000, SEED=42. Hint effectiveness and completion rates
  are explicit assumptions, NOT causal estimates; the source data has no
  counterfactual hint condition.

Baseline run (N=1000, seed 42) success rate:
  immediate 0.374 (11.57 hints/student), delayed 0.237 (0.62),
  adaptive_transition 0.239 (0.82), none 0.226 (0.0), adaptive_persist 0.221 (0.0).
  The adaptive policies do NOT beat immediate hinting; adaptive_persist never fires
  (the calibrated chain has no same-state consecutive dwell).

Sensitivity sweep (N=500 per policy, one-factor grid): adaptive_transition leads
delayed in 4 of 5 success-rate tiers and all 5 hint-mass tiers, but margins are
small and it reverses at the lowest P_SOLVED_FROM_TESTING=0.05 tier (0.058 vs
delayed 0.074). On this sample size the advantage is not robust.

Advisory review of the internal draft: all three text reviewers returned Reject
(deepseek 3/2/2, sonnet 3/2/1, opus not parsed this round); VLM figure check ran.
Reviewers' recurring points: no counterfactual hint control; adaptive does not beat
immediate; N=500 sensitivity does not establish a robust advantage; novelty check
is OpenAlex-only; the slice is a fixed-policy simulator, not an autonomous agent loop.

Candidate venues still open (dates carried over from a checked comparison note):
- AIED 2027, Adelaide; abstract registration 22 Jan 2027, paper 1 Feb 2027 (AoE).
  Education-facing; topic closest to tutoring/hints/learner modelling; main-track
  standard appears not met by the current evidence.
- ICLR 2027 SEA workshop (Scaling Environments for Training/Evaluating/Evolving LLM
  Agents), San Francisco; submission 1 Feb 2027, notification 26 Feb 2027 (tentative).
  Theme is LLM-agent training environments / verifiable rewards / rollout scale;
  topical overlap with the tutoring simulator is low.
- AAMAS 2027 workshops, Hanoi; recommended workshop paper deadline 24 Jan 2027;
  each workshop sets its own CfP; current slice has no autonomous agent closed loop.

The human lead leans toward the education community but accepts the ML/agent track
if the evidence and framing make it the more realistic route.
"""

SCHEMA = {
    "recommendation": "EDUCATION or ML_AGENT or NEITHER_YET",
    "best_venue": "named venue or workshop",
    "rationale": ["list"],
    "evidence_gaps_to_close": ["list"],
    "risks": ["list"],
    "confidence": "1-5",
    "caveats": ["list"],
}

SYSTEM = (
    "You are an experienced programme-committee reviewer advising on a small CPU-only "
    "pilot. Stay strictly to the sandbox facts given; do not assume GPUs, real subjects, "
    "or extra infrastructure. This advice is advisory and does not represent any "
    "venue decision. Be explicit that the current evidence is not submission-ready."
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
        + "\nQuestion: based on the current slice's maturity and evidence, which "
        "submission framing is the more realistic route — EDUCATION (AIED 2027) or "
        "ML_AGENT (ICLR SEA / AAMAS workshop)? If neither is ready, say NEITHER_YET and "
        "state what must close first. Return JSON only with fields: "
        + json.dumps(SCHEMA)
        + ". Base the call on topical fit, evidence strength, the current CPU/sandbox "
        "limits, and what gaps would have to close before submission."
    )
    try:
        r = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": SYSTEM},
                      {"role": "user", "content": prompt}],
            max_tokens=2500,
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
        "note": "Advisory venue-framing recommendation; model outputs are advisory, the venue/framing decision stays with Simon.",
        "context": "CPU-only sandbox; rule-based Markov tutor simulator; adaptive policies do not beat immediate; N=500 sensitivity not robust; draft review all Reject.",
        "advisors": {},
    }
    for model in ADVISORS:
        out["advisors"][model] = advise(model)
        time.sleep(1)
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "framing_advisory.json").write_text(json.dumps(out, indent=2))
    summary = {m: {"ok": v["ok"], "parsed": v["json_parsed"],
                   "recommendation": (v["verdict"] or {}).get("recommendation"),
                   "best_venue": (v["verdict"] or {}).get("best_venue"),
                   "confidence": (v["verdict"] or {}).get("confidence")}
               for m, v in out["advisors"].items()}
    print(json.dumps(summary, indent=2))
    print("\nwrote results/framing_advisory.json")


if __name__ == "__main__":
    main()
