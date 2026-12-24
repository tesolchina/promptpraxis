#!/usr/bin/env python3
"""Advisory review of the committed run-report draft.

Reuses the gateway access verified in ``probe_gateway.py``:
- Text reviewer: structured JSON score form over ``REPORT_DRAFT.md`` (v1 style).
- VLM figure review: plots sent as ``image_url`` base64 (v2 style).

Scores are advisory model outputs, not a venue decision. No credentials are
written to the repo. Outputs:
- ``../results/report_review.json``
- ``../results/report_vlm.json``
"""
import base64
import json
import os
import re
import time
from pathlib import Path

from openai import OpenAI

HERE = Path(__file__).resolve().parent
SIM = HERE.parent
RESULTS = SIM / "results"
DRAFT = SIM / "REPORT_DRAFT.md"

KEYS_FILE = Path.home() / ".config/pp-keys/keys.env"
if KEYS_FILE.exists():
    for line in KEYS_FILE.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

client = OpenAI(api_key=os.environ["CHEAP_INF_KEY"], base_url=os.environ["CHEAP_INF_BASE"])

REVIEW_MODELS = ["deepseek-v3.2", "claude-sonnet-5.5", "claude-opus-5.5"]
VLM_MODELS = ["claude-opus-5.5", "claude-sonnet-5.5", "claude-haiku-5.5"]
VLM_FIGURES = ["success_and_hints.png", "sensitivity.png"]

REVIEW_SYSTEM = (
    "You are an AI researcher reviewing a draft internal report for a workshop "
    "slice. Stay strictly to the text; do not assume results that are not stated. "
    "This is a rule-based simulation with explicit assumption parameters."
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

SCORE_KEYS = ["Overall", "Decision", "Confidence", "Soundness", "Presentation", "Contribution"]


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


def review_draft():
    manuscript = DRAFT.read_text()
    out = {}
    for model in REVIEW_MODELS:
        entry = {"ok": False, "json_parsed": False, "verdict": None, "raw": "", "error": None}
        try:
            prompt = (
                f"Draft text:\n{manuscript}\n\n"
                f"Return JSON only with fields: {json.dumps(REVIEW_SCHEMA)}."
            )
            r = client.chat.completions.create(
                model=model,
                messages=[{"role": "system", "content": REVIEW_SYSTEM},
                           {"role": "user", "content": prompt}],
                max_tokens=2500,
                temperature=0.0,
            )
            txt = r.choices[0].message.content or ""
            entry["raw"] = txt[:800]
            entry["ok"] = True
            parsed = extract_json(txt)
            if parsed:
                entry["json_parsed"] = True
                entry["verdict"] = {k: parsed.get(k) for k in SCORE_KEYS}
                entry["weaknesses"] = parsed.get("Weaknesses")
                entry["limitations"] = parsed.get("Limitations")
        except Exception as e:
            entry["error"] = repr(e)[:200]
        out[model] = entry
        time.sleep(1)
    return out


VLM_PROMPT_FULL = (
    "Describe this figure in one or two sentences: name the policies/series and "
    "panels visible. Then note any trend or label that looks missing or "
    "inconsistent. If you cannot see an image, say NO_IMAGE."
)
VLM_PROMPT_SIMPLE = "Name the policies/series and panels in this figure in one sentence."


def _vlm_call(model, url, prompt):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": url}},
        ]}],
        max_tokens=200,
        temperature=0.0,
    )
    return r.choices[0].message.content or ""


def vlm_figures():
    out = {}
    for fig in VLM_FIGURES:
        path = RESULTS / fig
        b64 = base64.b64encode(path.read_bytes()).decode()
        url = f"data:image/png;base64,{b64}"
        fig_entry = {}
        for model in VLM_MODELS:
            entry = {"ok": False, "raw": "", "error": None, "retried": False}
            try:
                txt = _vlm_call(model, url, VLM_PROMPT_FULL)
                if not txt.strip():
                    entry["retried"] = True
                    time.sleep(1)
                    txt = _vlm_call(model, url, VLM_PROMPT_SIMPLE)
                entry["raw"] = txt[:300]
                entry["ok"] = True
            except Exception as e:
                entry["error"] = repr(e)[:200]
            fig_entry[model] = entry
            time.sleep(1)
        out[fig] = fig_entry
    return out


def main():
    review = {
        "note": "Advisory review of REPORT_DRAFT.md; scores are model outputs, not a venue decision.",
        "draft": DRAFT.name,
        "reviewer": review_draft(),
    }
    (RESULTS / "report_review.json").write_text(json.dumps(review, indent=2))

    vlm = {
        "note": "Advisory VLM figure check; descriptions are model outputs, not a venue decision.",
        "figures": vlm_figures(),
    }
    (RESULTS / "report_vlm.json").write_text(json.dumps(vlm, indent=2))

    summary = {
        "reviewer": {m: {"ok": v["ok"], "parsed": v["json_parsed"],
                         "verdict": v["verdict"]}
                     for m, v in review["reviewer"].items()},
        "vlm": {f: {m: v["ok"] for m, v in e.items()} for f, e in vlm["figures"].items()},
    }
    print(json.dumps(summary, indent=2))
    print("\nwrote results/report_review.json and results/report_vlm.json")


if __name__ == "__main__":
    main()
