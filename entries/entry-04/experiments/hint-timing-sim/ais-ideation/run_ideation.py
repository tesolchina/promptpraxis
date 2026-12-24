#!/usr/bin/env python3
"""Minimal AI Scientist ideation slice for Entry 04.

Reuses the idea-generation and novelty-check flow from the upstream AI Scientist
repo (SakanaAI/AI-Scientist, ai_scientist/generate_ideas.py), but points the LLM
client at the configured OpenAI-compatible gateway and uses OpenAlex for the
novelty literature check (Semantic Scholar key is 403 in this environment).

This is a thin, auditable wrapper: prompts and JSON schema follow the upstream
module; no new research claim is produced. Generated ideas and novelty verdicts are
saved to ../results/ for review.

Environment: keys are read from CHEAP_INF_* and OPENALEX_*; the keys file is
sourced here if the variables are not already set.
"""
import json
import os
import re
import time
from pathlib import Path

import requests
from openai import OpenAI

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"
RESULTS.mkdir(exist_ok=True)

MODEL = "deepseek-v3.2"
MAX_GENERATIONS = 3
NUM_REFLECTIONS = 2  # initial + one refinement round
N_OPENALEX_HITS = 5

# --- load keys without printing them -----------------------------------------
KEYS_FILE = Path.home() / ".config/pp-keys/keys.env"
if KEYS_FILE.exists():
    for line in KEYS_FILE.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

# --- prompts, adapted verbatim from upstream generate_ideas.py ----------------
IDEA_FIRST_PROMPT = """{task_description}
<experiment.py>
{code}
</experiment.py>

Here are the ideas that you have already generated:

'''
{prev_ideas_string}
'''

Come up with the next impactful and creative idea for research experiments and directions you can feasibly investigate with the code provided.
Note that you will not have access to any additional resources or datasets.
Make sure any idea is not overfit the specific training dataset or model, and has wider significance.

Respond in the following format:

THOUGHT:
<THOUGHT>

NEW IDEA JSON:
```json
<JSON>
```

In <THOUGHT>, first briefly discuss your intuitions and motivations for the idea. Detail your high-level plan, necessary design choices and ideal outcomes of the experiments. Justify how the idea is different from the existing ones.

In <JSON>, provide the new idea in JSON format with the following fields:
- "Name": A shortened descriptor of the idea. Lowercase, no spaces, underscores allowed.
- "Title": A title for the idea, will be used for the report writing.
- "Experiment": An outline of the implementation. E.g. which functions need to be added or modified, how results will be obtained, ...
- "Interestingness": A rating from 1 to 10 (lowest to highest).
- "Feasibility": A rating from 1 to 10 (lowest to highest).
- "Novelty": A rating from 1 to 10 (lowest to highest).

Be cautious and realistic on your ratings.
This JSON will be automatically parsed, so ensure the format is precise.
You will have {num_reflections} rounds to iterate on the idea, but do not need to use them all.
"""

IDEA_REFLECTION_PROMPT = """Round {current_round}/{num_reflections}.
In your thoughts, first carefully consider the quality, novelty, and feasibility of the idea you just created.
Include any other factors that you think are important in evaluating the idea.
Ensure the idea is clear and concise, and the JSON is the correct format.
Do not make things overly complicated.
In the next attempt, try and refine and improve your idea.
Stick to the spirit of the original idea unless there are glaring issues.

Respond in the same format as before:
THOUGHT:
<THOUGHT>

NEW IDEA JSON:
```json
<JSON>
```

If there is nothing to improve, simply repeat the previous JSON EXACTLY after the thought and include "I am done" at the end of the thoughts but before the JSON.
ONLY INCLUDE "I am done" IF YOU ARE MAKING NO MORE CHANGES."""

NOVELTY_SYSTEM = """You are an ambitious AI PhD student looking to publish a conference or workshop paper. You have an idea and check whether it overlaps significantly with existing literature. Be a harsh critic for novelty. You are given the top OpenAlex results for the idea. Decide novel only if none significantly overlaps.
{task_description}
<experiment.py>
{code}
</experiment.py>
"""

NOVELTY_PROMPT = '''You have this idea:

"""
{idea}
"""

OpenAlex search results:
"""
{hits}
"""

If the results say "No results.", you MUST set verdict to "partial" and state that no literature check could be performed; do NOT claim the idea is novel from an empty result.

Respond in JSON only:
```json
{{"verdict": "novel" | "partial" | "not novel", "reason": "<one sentence>", "closest_overlap": "<title of the most overlapping hit, or none>"}}
```
'''


def extract_json(text):
    matches = re.findall(r"```json(.*?)```", text, re.DOTALL)
    if not matches:
        matches = re.findall(r"\{.*?\}", text, re.DOTALL)
    for s in matches:
        try:
            return json.loads(s.strip())
        except json.JSONDecodeError:
            try:
                return json.loads(re.sub(r"[\x00-\x1F\x7F]", "", s.strip()))
            except json.JSONDecodeError:
                continue
    return None


def openalex_search(query, limit=N_OPENALEX_HITS):
    headers = {"Authorization": f"Bearer {os.environ['OPENALEX_KEY']}"}
    params = {"search": query, "per-page": limit,
              "mailto": os.environ.get("OPENALEX_MAILTO", "")}
    r = requests.get("https://api.openalex.org/works", headers=headers,
                     params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    out = []
    for w in data.get("results", [])[:limit]:
        out.append({
            "year": w.get("publication_year"),
            "title": w.get("title"),
            "venue": (w.get("locations") or [{}])[0].get("source", {}).get("display_name")
                     if w.get("locations") else None,
            "cited": w.get("cited_by_count"),
            "doi": w.get("doi"),
        })
    return data.get("meta", {}).get("count", 0), out


def main():
    prompt = json.loads((HERE / "prompt.json").read_text())
    code = (HERE / "experiment.py").read_text()
    seed_ideas = json.loads((HERE / "seed_ideas.json").read_text())

    client = OpenAI(api_key=os.environ["CHEAP_INF_KEY"],
                    base_url=os.environ["CHEAP_INF_BASE"])

    def chat(user_msg, system, history=None):
        history = history or []
        msgs = [{"role": "system", "content": system},
                *history, {"role": "user", "content": user_msg}]
        resp = client.chat.completions.create(
            model=MODEL, messages=msgs, temperature=0.75, max_tokens=4096)
        content = resp.choices[0].message.content
        return content, history + [{"role": "assistant", "content": content}]

    archive = [json.dumps(x) for x in seed_ideas]
    ideas = list(seed_ideas)

    for i in range(MAX_GENERATIONS):
        print(f"Generating idea {i + 1}/{MAX_GENERATIONS}")
        history = []
        text, history = chat(
            IDEA_FIRST_PROMPT.format(
                task_description=prompt["task_description"], code=code,
                prev_ideas_string="\n\n".join(archive),
                num_reflections=NUM_REFLECTIONS),
            prompt["system"], history)
        idea = extract_json(text)
        if idea is None:
            print("  failed to parse idea, skipping")
            continue
        for j in range(NUM_REFLECTIONS - 1):
            text, history = chat(
                IDEA_REFLECTION_PROMPT.format(current_round=j + 2,
                                              num_reflections=NUM_REFLECTIONS),
                prompt["system"], history)
            refined = extract_json(text)
            if refined is not None:
                idea = refined
            if "I am done" in text:
                break
        archive.append(json.dumps(idea))
        ideas.append(idea)
        print(" ", idea.get("Name"), idea.get("Title"))
        time.sleep(1)

    # --- novelty check via OpenAlex + gateway verdict -------------------------
    novelty = []
    for idea in ideas[len(seed_ideas):]:
        query = idea.get("Title", "")
        try:
            count, hits = openalex_search(query)
        except Exception as e:
            count, hits = 0, []
            print(f"  OpenAlex error for {idea.get('Name')}: {e}")
        hits_str = "\n".join(
            f"{h['year']} {h['title']} (cited {h['cited']})" for h in hits) or "No results."
        text, _ = chat(
            NOVELTY_PROMPT.format(idea=json.dumps(idea), hits=hits_str),
            NOVELTY_SYSTEM.format(task_description=prompt["task_description"], code=code))
        verdict = extract_json(text) or {"verdict": "unknown", "reason": "parse failed",
                                         "closest_overlap": "none"}
        idea["novel"] = verdict.get("verdict")
        novelty.append({"Name": idea.get("Name"), "Title": idea.get("Title"),
                        "verdict": verdict.get("verdict"),
                        "reason": verdict.get("reason"),
                        "closest_overlap": verdict.get("closest_overlap"),
                        "openalex_count": count,
                        "openalex_hits": hits})
        print(f"  novelty {idea.get('Name')}: {verdict.get('verdict')} ({count} hits)")
        time.sleep(1)

    (RESULTS / "ais_ideas.json").write_text(json.dumps(ideas, indent=2))
    (RESULTS / "ais_novelty.json").write_text(json.dumps(novelty, indent=2))
    print("\nwrote results/ais_ideas.json and results/ais_novelty.json")


if __name__ == "__main__":
    main()
