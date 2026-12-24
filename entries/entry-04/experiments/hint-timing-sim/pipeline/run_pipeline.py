#!/usr/bin/env python3
"""Fork A fixed-pipeline orchestrator for the Entry 04 pilot.

One command chains the existing deterministic scripts in a fixed pre-run config.
No stage hands back to a human: completion is decided by a rule check (exit code 0
plus required artifacts present and non-empty). The human configures before and
reads the run record and review afterwards.

Stages:
  1. simulate   - five-policy Markov tutor simulator
  2. sensitivity- one-factor sweep over the two assumption parameters
  3. draft      - check the committed internal report draft exists (human-written;
                  this pipeline does not rewrite it)
  4. review     - advisory text review + VLM figure check (ais-review)

Scope note: this is procedural autonomy only. The loop does not invent new
experiments. Hint effect and completion rate remain explicit assumptions; review
scores are advisory, not a venue decision.

Output: results/pipeline_run.json (+ results/pipeline_logs/<stage>.log).
"""
import json
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RESULTS = HERE / "results"
LOGS = RESULTS / "pipeline_logs"

# --- fixed pre-run config (not chosen inside the loop) ---
CONFIG = {
    "seed": 42,
    "n_students_simulate": 1000,
    "n_students_sensitivity": 500,
    "max_steps": 40,
    "p_solved_from_testing": 0.15,
    "hint_help_mass": 0.45,
    "stages": ["simulate", "sensitivity", "draft", "review"],
    "review_models_text": ["deepseek-v3.2", "claude-sonnet-5.5", "claude-opus-5.5"],
    "review_models_vlm": ["claude-opus-5.5", "claude-sonnet-5.5", "claude-haiku-5.5"],
}

STAGES = [
    {
        "name": "simulate",
        "cmd": ["python3", "simulate.py"],
        "artifacts": ["results/summary.csv", "results/success_and_hints.png",
                      "results/steps_box.png", "results/example_traces.json",
                      "results/meta.json"],
    },
    {
        "name": "sensitivity",
        "cmd": ["python3", "sensitivity.py"],
        "artifacts": ["results/sensitivity.csv", "results/sensitivity.png"],
    },
    {
        "name": "draft",
        "cmd": None,  # check-only; the committed draft is human-written
        "artifacts": ["REPORT_DRAFT.md"],
        "draft_check": True,
    },
    {
        "name": "review",
        "cmd": ["python3", "ais-review/review_draft.py"],
        "artifacts": ["results/report_review.json", "results/report_vlm.json"],
    },
]


def check_artifacts(names):
    out = []
    missing = []
    for name in names:
        p = HERE / name
        exists = p.exists() and p.stat().st_size > 0
        out.append({"path": name, "exists": exists,
                    "bytes": p.stat().st_size if p.exists() else 0})
        if not exists:
            missing.append(name)
    return out, missing


def run_stage(stage):
    entry = {"name": stage["name"], "cmd": stage["cmd"], "ok": False,
             "exit_code": None, "duration_s": None, "artifacts": [], "missing": [],
             "log_tail": "", "error": None}
    t0 = time.time()
    if stage.get("draft_check"):
        entry["artifacts"], entry["missing"] = check_artifacts(stage["artifacts"])
        entry["ok"] = not entry["missing"]
        entry["exit_code"] = 0 if entry["ok"] else 1
    else:
        LOGS.mkdir(parents=True, exist_ok=True)
        log_path = LOGS / f"{stage['name']}.log"
        try:
            proc = subprocess.run(stage["cmd"], cwd=HERE, capture_output=True,
                                  text=True, timeout=600)
            entry["exit_code"] = proc.returncode
            entry["log_tail"] = (proc.stdout + proc.stderr)[-800:]
            log_path.write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr)
            entry["artifacts"], entry["missing"] = check_artifacts(stage["artifacts"])
            entry["ok"] = proc.returncode == 0 and not entry["missing"]
        except Exception as e:  # noqa: BLE001 - record and continue to next stage
            entry["error"] = repr(e)[:200]
            entry["artifacts"], entry["missing"] = check_artifacts(stage["artifacts"])
    entry["duration_s"] = round(time.time() - t0, 2)
    return entry


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    started = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    stage_entries = []
    for stage in STAGES:
        stage_entries.append(run_stage(stage))

    missing = [a for s in stage_entries for a in s["missing"]]
    failed = [s["name"] for s in stage_entries if not s["ok"]]
    overall_ok = not failed and not missing
    record = {
        "note": ("Fixed-pipeline pilot run. Hint effect and completion rate are "
                 "explicit assumptions, not causal estimates; review scores are "
                 "advisory, not a venue decision."),
        "config": CONFIG,
        "started_at": started,
        "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "stages": stage_entries,
        "overall": {
            "ok": overall_ok,
            "failed_stages": failed,
            "missing_artifacts": missing,
            "reason": "all stages exit 0 and required artifacts are present"
            if overall_ok else f"failed stages: {failed}; missing: {missing}",
        },
    }
    (RESULTS / "pipeline_run.json").write_text(json.dumps(record, indent=2))
    print(json.dumps({"overall": record["overall"],
                      "stages": [(s["name"], s["ok"], s["exit_code"]) for s in stage_entries]},
                     indent=2))
    print("\nwrote results/pipeline_run.json")


if __name__ == "__main__":
    main()
