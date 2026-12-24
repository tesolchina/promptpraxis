#!/usr/bin/env python3
"""Advisory A/B fork recommendation for the Entry 04 end-to-end pipeline.

Calls two models through the cheaper-inference OpenAI-compatible gateway and
asks them to choose between:
  A — fixed scripted pipeline (chain existing deterministic scripts)
  B — v2-style agentic tree-search manager

Output is advisory model text only; the final build decision stays with Simon.
No credentials are written to the repo. Output: ../results/ab_advisory.json.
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
AI research" (Nature). The goal is to walk the end-to-end shape inside what the
available gateway and CPU sandbox can support. We do NOT promise to reproduce the
full upstream pipeline or a submission-ready paper.

Sandbox facts (fixed, do not assume more):
- CPU-only, no GPU (`nvidia-smi` absent); no real human subjects, no wet-lab data.
- The study already selected and built is a rule-based Markov-chain simulated
  programming tutor comparing hint-timing policies (immediate / delayed / none /
  two adaptive rules), calibrated on the public TutorTrace dataset. It is CPU-computable
  (simulation + statistics + matplotlib).
- Already built and committed: five-policy simulator, one-factor sensitivity sweep,
  internal report draft, advisory text review (three models, all Reject) and VLM
  figure check. Review Reject is expected: the slice is a fixed-policy simulator
  with explicit assumption parameters, not a causal study.
- Available LLM access goes through one OpenAI-compatible gateway; model calls are
  the only external capability. No trained neural model is in scope for this slice.

Two build forks under consideration:
- A — Fixed pipeline (scripted control flow). One command chains the existing
  deterministic scripts: simulator -> sensitivity -> report draft -> text review +
  VLM review. Policy, metrics and stage order are fixed up front; completion is
  decided by a rule or one structured model call; the loop does NOT autonomously
  generate new experiments. Reuses what exists; fast and verifiable on CPU.
- B — v2-style agentic tree-search manager. A manager like the upstream AgentManager:
  stages 1->4, parallel candidate nodes per stage, an LLM evaluator picks the best
  leaf, the LLM proposes the next sub-stage goal, and hyperparameter / ablation ideas
  are generated inside the loop. Heavier: many more model calls, retries, and a
  Journal / agent infrastructure to maintain.

Autonomy requirement: inside the run the loop must not stop to ask a human whether
to continue; the human only sets up the config before the run and reads the final
output and review afterwards.
"""

SCHEMA = {
    "recommendation": "A or B",
    "rationale": ["list"],
    "risks": ["list"],
    "minimal_steps": ["list"],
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
        + "\nQuestion: under these sandbox facts and this pilot goal, should the "
        "pilot first build fork A (fixed pipeline) or fork B (tree-search manager)? "
        "Return JSON only with fields: "
        + json.dumps(SCHEMA)
        + ". Base the recommendation on CPU feasibility, what is already built, "
        "call/infrastructure cost, and the pilot's purpose."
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
        "note": "Advisory A/B fork recommendation; model outputs are advisory, the build decision stays with Simon.",
        "context": "CPU-only sandbox; rule-based Markov tutor simulator already built; pilot reproduces the end-to-end shape, not a submission paper.",
        "advisors": {},
    }
    for model in ADVISORS:
        out["advisors"][model] = advise(model)
        time.sleep(1)
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "ab_advisory.json").write_text(json.dumps(out, indent=2))
    summary = {m: {"ok": v["ok"], "parsed": v["json_parsed"],
                   "recommendation": (v["verdict"] or {}).get("recommendation"),
                   "confidence": (v["verdict"] or {}).get("confidence")}
               for m, v in out["advisors"].items()}
    print(json.dumps(summary, indent=2))
    print("\nwrote results/ab_advisory.json")


if __name__ == "__main__":
    main()
