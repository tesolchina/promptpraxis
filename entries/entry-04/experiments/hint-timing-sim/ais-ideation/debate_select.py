#!/usr/bin/env python3
"""Two-model debate + judge selection for the three sandbox ideas.

This replaces a headless Codex orchestrator: both debaters are called through the
configured OpenAI-compatible gateway. No Codex CLI session or separate Anthropic
key is used.

- Debater 1: deepseek-v3.2
- Debater 2: claude-sonnet-5.5
- Judge: claude-opus-5.5

Flow: independent ranking -> one rebuttal round each -> judge selects one idea.
Outputs: ../results/debate_transcript.json, ../results/selected_idea.json.
"""
import json
import os
import re
import time
from pathlib import Path

from openai import OpenAI

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"

DS_MODEL = "deepseek-v3.2"
CL_MODEL = "claude-sonnet-5.5"
JUDGE_MODEL = "claude-opus-5.5"

KEYS_FILE = Path.home() / ".config/pp-keys/keys.env"
if KEYS_FILE.exists():
    for line in KEYS_FILE.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

client = OpenAI(api_key=os.environ["CHEAP_INF_KEY"], base_url=os.environ["CHEAP_INF_BASE"])

CONSTRAINTS = """
Sandbox constraints (must hold for any chosen idea):
- Rule-based Markov-chain simulated student over five states (thinking, implementing,
  testing, debugging, seekingHelp), calibrated on public TutorTrace transitions.
- No real learners, no LLM-as-student training, no GPU, no HuggingFace dataset pull.
- Metrics available: completion rate, steps to completion, hint volume, struggle segments.
- Hint-effect and completion parameters are explicit assumptions, not causal estimates.
- CPU-only Python simulator; idea must be implementable by editing this simulator.
"""

RANK_SCHEMA = {
    "rank": ["idea names in best-to-worst order"],
    "scores": {"<idea name>": {"feasibility": "1-10", "insight": "1-10", "risk": "1-10"}},
    "reason": "one paragraph",
}

JUDGE_SCHEMA = {
    "selected": "name of the chosen idea",
    "runner_up": "name of the second idea",
    "rejected": ["names of rejected ideas"],
    "rationale": "one paragraph",
    "sandbox_concern": "main risk to watch in implementation",
}


def chat(model, system, messages):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system}, *messages],
        temperature=0.2,
        max_tokens=2048,
    )
    return r.choices[0].message.content


def extract_json(text):
    text = text.strip()
    # fenced block first
    m = re.findall(r"```json(.*?)```", text, re.DOTALL)
    candidates = [x.strip() for x in m] if m else []
    candidates.append(text)
    # balanced-brace scan for bare JSON
    if "{" in text:
        start = text.find("{")
        depth = 0
        for i, ch in enumerate(text[start:], start):
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    candidates.append(text[start:i + 1])
                    break
    for s in candidates:
        try:
            return json.loads(s)
        except json.JSONDecodeError:
            continue
    return None


def main():
    prompt = json.loads((HERE / "prompt.json").read_text())
    ideas = json.loads((RESULTS / "ais_ideas.json").read_text())
    candidates = ideas[3:]
    names = [i["Name"] for i in candidates]
    brief = "\n\n".join(
        f"### {x['Name']}\nTitle: {x['Title']}\nExperiment: {x['Experiment']}"
        for x in candidates)

    system = ("You are an education-technology research advisor reviewing candidate "
              "sandbox experiments. Be realistic and critical. Score feasibility "
              "strictly against the sandbox constraints.")

    def rank_prompt(extra=""):
        return (f"{CONSTRAINTS}\n\nResearch direction: {prompt['task_description']}\n\n"
                f"Candidates:\n{brief}\n\n{extra}\n\nReturn JSON only: {json.dumps(RANK_SCHEMA)}.")

    transcript = {"candidates": names, "rounds": []}

    # Round 1: independent ranking
    r1 = {}
    for label, model in [("deepseek", DS_MODEL), ("claude", CL_MODEL)]:
        text = chat(model, system, [{"role": "user", "content": rank_prompt()}])
        parsed = extract_json(text)
        r1[label] = {"model": model, "raw": text, "parsed": parsed}
        transcript["rounds"].append({"round": 1, "debater": label, "model": model,
                                    "response": text, "parsed": parsed})
        time.sleep(1)

    # Round 2: rebuttal, each sees the other's round 1
    rebuttal = {}
    other = {"deepseek": "claude", "claude": "deepseek"}
    for label, model in [("deepseek", DS_MODEL), ("claude", CL_MODEL)]:
        other_parsed = json.dumps(r1[other[label]]["parsed"])
        extra = (f"The other advisor ranked as follows:\n{other_parsed}\n\n"
                 "Reply with your revised ranking and note where you disagree; "
                 "you may keep or change your ranking. Same JSON schema.")
        text = chat(model, system, [{"role": "user", "content": rank_prompt(extra)}])
        parsed = extract_json(text)
        rebuttal[label] = {"model": model, "raw": text, "parsed": parsed}
        transcript["rounds"].append({"round": 2, "debater": label, "model": model,
                                    "response": text, "parsed": parsed})
        time.sleep(1)

    # Judge
    judge_context = json.dumps(
        {"round1": {k: v["parsed"] for k, v in r1.items()},
         "round2": {k: v["parsed"] for k, v in rebuttal.items()}})
    judge_text = chat(
        JUDGE_MODEL,
        "You are a neutral third reviewer. Pick the single most defensible idea for "
        "this CPU sandbox, weighing feasibility first, then expected insight.",
        [{"role": "user", "content": (
            f"{CONSTRAINTS}\n\nCandidates:\n{brief}\n\nDebate record:\n{judge_context}\n\n"
            f"Return JSON only: {json.dumps(JUDGE_SCHEMA)}.")}])
    verdict = extract_json(judge_text) or {}
    transcript["judge"] = {"model": JUDGE_MODEL, "response": judge_text, "parsed": verdict}

    chosen = next((x for x in candidates if x["Name"] == verdict.get("selected")), None)
    selected = {
        "selected": chosen,
        "judge": {"model": JUDGE_MODEL, **verdict},
        "debater_round1": {k: v["parsed"] for k, v in r1.items()},
        "debater_round2": {k: v["parsed"] for k, v in rebuttal.items()},
    }

    (RESULTS / "debate_transcript.json").write_text(json.dumps(transcript, indent=2))
    (RESULTS / "selected_idea.json").write_text(json.dumps(selected, indent=2))
    print("selected:", verdict.get("selected"))
    print("runner_up:", verdict.get("runner_up"))
    print("\nwrote results/debate_transcript.json and results/selected_idea.json")


if __name__ == "__main__":
    main()
