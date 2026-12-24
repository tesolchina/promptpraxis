#!/usr/bin/env python3
"""Probe the cheaper-inference gateway for the two review-stage pieces.

Mirrors the upstream AI Scientist stages:
- v2 VLM feedback: plots sent as `image_url` base64 (parallel_agent.py).
- v1 reviewer: text-only LLM review returning a strict JSON score form.

This is a capability probe only: it scores our existing sandbox slice, not a real
manuscript. No credentials are written to the repo. Output: ../results/review_probe.json.
"""
import base64
import json
import os
import re
import time
from pathlib import Path

from openai import OpenAI

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"

KEYS_FILE = Path.home() / ".config/pp-keys/keys.env"
if KEYS_FILE.exists():
    for line in KEYS_FILE.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

client = OpenAI(api_key=os.environ["CHEAP_INF_KEY"], base_url=os.environ["CHEAP_INF_BASE"])

VLM_MODELS = ["claude-opus-5.5", "claude-sonnet-5.5", "claude-haiku-5.5"]
REVIEW_MODELS = ["deepseek-v3.2", "claude-sonnet-5.5", "claude-opus-5.5"]
PLOT = RESULTS / "success_and_hints.png"

REVIEW_SYSTEM = (
    "You are an AI researcher reviewing a submission to a prestigious venue. "
    "Be specific to the manuscript text; do not assume results that are not stated."
)

REVIEW_SCHEMA = {
    "Summary": "one paragraph",
    "Strengths": ["list"],
    "Weaknesses": ["list"],
    "Originality": "1-4",
    "Quality": "1-4",
    "Clarity": "1-4",
    "Significance": "1-4",
    "Questions": ["list"],
    "Limitations": ["list"],
    "Ethical Concerns": "boolean",
    "Soundness": "1-4",
    "Presentation": "1-4",
    "Contribution": "1-4",
    "Overall": "1-10",
    "Confidence": "1-5",
    "Decision": "Accept or Reject",
}

MANUSCRIPT = """
Title: A rule-based Markov simulator for hint-timing policies in programming tutoring (sandbox slice).

Data: public TutorTrace, 371 students, 10,590 segments; transition matrix calibrated on observed segments only.
Method: Markov-chain simulated student over five states (thinking, implementing, testing, debugging, seekingHelp);
three fixed policies immediate / delayed / none; N_STUDENTS=1000, seed=42, max steps=40.
Results (simulated, seed 42): success rate immediate 0.374, delayed 0.237, none 0.226;
mean hints immediate 11.565, delayed 0.616, none 0.0.
Limitations: hint-help mass 0.45 and solve-from-testing 0.15 are explicit assumptions; the source data has no
counterfactual hint condition; this is a rule-based simulation with no real learners.
""".strip()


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


def vlm_probe():
    b64 = base64.b64encode(PLOT.read_bytes()).decode()
    url = f"data:image/png;base64,{b64}"
    out = {}
    for model in VLM_MODELS:
        entry = {"ok": False, "recognized": False, "raw": "", "error": None}
        try:
            r = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": [
                    {"type": "text", "text": "In one sentence, describe this bar chart: name the three groups on the x-axis and the two panels. If you cannot see an image, say NO_IMAGE."},
                    {"type": "image_url", "image_url": {"url": url}},
                ]}],
                max_tokens=160,
                temperature=0.0,
            )
            txt = r.choices[0].message.content or ""
            entry["raw"] = txt[:300]
            entry["ok"] = True
            entry["recognized"] = all(w in txt.lower() for w in ["immediate", "delayed", "none"])
        except Exception as e:
            entry["error"] = repr(e)[:200]
        out[model] = entry
        time.sleep(1)
    return out


def review_probe():
    out = {}
    for model in REVIEW_MODELS:
        entry = {"ok": False, "json_parsed": False, "verdict": None, "raw": "", "error": None}
        try:
            prompt = (f"Manuscript:\n{MANUSCRIPT}\n\nReturn JSON only with fields: {json.dumps(REVIEW_SCHEMA)}.")
            r = client.chat.completions.create(
                model=model,
                messages=[{"role": "system", "content": REVIEW_SYSTEM},
                          {"role": "user", "content": prompt}],
                max_tokens=2500,
                temperature=0.0,
            )
            txt = r.choices[0].message.content or ""
            entry["raw"] = txt[:600]
            entry["ok"] = True
            parsed = extract_json(txt)
            if parsed:
                entry["json_parsed"] = True
                entry["verdict"] = {k: parsed.get(k) for k in
                                    ["Overall", "Decision", "Confidence", "Soundness", "Presentation", "Contribution"]}
        except Exception as e:
            entry["error"] = repr(e)[:200]
        out[model] = entry
        time.sleep(1)
    return out


def main():
    report = {
        "note": "Capability probe on the existing sandbox slice; reviewer scores are advisory, not a venue decision.",
        "vlm_image_url": PLOT.name,
        "vlm": vlm_probe(),
        "reviewer": review_probe(),
    }
    (RESULTS / "review_probe.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: {m: {"ok": v["ok"], "recognized" if k == "vlm" else "json_parsed": v.get("recognized" if k == "vlm" else "json_parsed")}
                           for m, v in report[k].items()}
                      for k in ["vlm", "reviewer"]}, indent=2))
    print("\nwrote results/review_probe.json")


if __name__ == "__main__":
    main()
