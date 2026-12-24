#!/usr/bin/env python3
"""Minimal sandbox slice: rule-based simulated student x three hint-timing policies.

The student is a Markov chain over the TutorTrace behavioral states. Transition
probabilities are calibrated on the public dataset (derived/state_transition_counts.csv);
the hint-effect parameters are explicit assumptions, NOT measured causal effects —
the dataset has no counterfactual hint condition.

Policies:
  immediate           : hint every time a struggle state is entered
  delayed             : hint only after two consecutive struggle segments
  none                : no hint, final feedback only
  adaptive_transition : hint when a struggle state follows a testing segment
  adaptive_persist    : hint after two steps in the same struggle state

Outputs: results/summary.csv and results/*.png
"""
import argparse, os, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
STRUGGLE = {"debugging", "seekingHelp"}
NONSTRUGGLE = ["thinking", "implementing", "testing"]
STATES = ["thinking", "implementing", "testing", "debugging", "seekingHelp"]

# --- explicit assumption parameters (no causal estimate in the data) ---
P_SOLVED_FROM_TESTING = 0.15   # probability a testing segment ends the task
HINT_HELP_MASS = 0.45         # share of next-step mass a hint steers to implementing/testing
MAX_STEPS = 40
N_STUDENTS = 1000
SEED = 42


def load_transitions():
    counts = pd.read_csv(os.path.join(HERE, "derived/state_transition_counts.csv"), index_col=0)
    P = counts.div(counts.sum(axis=1), axis=0).fillna(0.0)
    return P


def hint_assisted_row(P, state):
    """Distribution after a hint: mix empirical row with a helper favoring productive states."""
    emp = P.loc[state].reindex(STATES).fillna(0.0).values
    helper = np.zeros(len(STATES))
    helper[STATES.index("implementing")] = 0.6
    helper[STATES.index("testing")] = 0.4
    row = (1 - HINT_HELP_MASS) * emp + HINT_HELP_MASS * helper
    return row / row.sum()


def simulate_one(P, policy, rng):
    state = "thinking"
    prev = None
    dwell = 1
    steps = 0
    hints = 0
    struggle = 0
    consecutive_struggle = 0
    trace = [state]
    solved = False
    while steps < MAX_STEPS:
        if state == "testing" and rng.random() < P_SOLVED_FROM_TESTING:
            solved = True
            break
        need_hint = False
        if state in STRUGGLE:
            struggle += 1
            consecutive_struggle += 1
            if policy == "immediate":
                need_hint = True
            elif policy == "delayed" and consecutive_struggle >= 2:
                need_hint = True
            elif policy == "adaptive_transition" and prev == "testing":
                # test failure just led into a struggle state: hint now.
                need_hint = True
            elif policy == "adaptive_persist" and dwell >= 2:
                # same struggle state held for two consecutive steps: hint now.
                need_hint = True
        else:
            consecutive_struggle = 0

        if need_hint:
            hints += 1
            row = hint_assisted_row(P, state)
        else:
            row = P.loc[state].reindex(STATES).fillna(0.0).values
        new_state = rng.choice(STATES, p=row)
        dwell = dwell + 1 if new_state == state else 1
        prev = state
        state = new_state
        trace.append(state)
        steps += 1
    return {"solved": solved, "steps": steps, "hints": hints,
            "struggle": struggle, "trace": trace}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=N_STUDENTS)
    ap.add_argument("--seed", type=int, default=SEED)
    args = ap.parse_args()

    P = load_transitions()
    rng = np.random.default_rng(args.seed)
    rows = []
    traces = {}
    policies = ["immediate", "delayed", "none",
                "adaptive_transition", "adaptive_persist"]
    for policy in policies:
        for i in range(args.n):
            r = simulate_one(P, policy, rng)
            rows.append({"policy": policy, **{k: v for k, v in r.items() if k != "trace"}})
        traces[policy] = r["trace"]

    df = pd.DataFrame(rows)
    summary = df.groupby("policy").agg(
        n=("solved", "size"),
        success_rate=("solved", "mean"),
        median_steps=("steps", "median"),
        mean_steps=("steps", "mean"),
        mean_hints=("hints", "mean"),
        mean_struggle=("struggle", "mean"),
    ).round(3)
    summary.to_csv(os.path.join(HERE, "results/summary.csv"))
    print(summary)

    # Figure 1: success rate + mean hints side by side
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    order = policies
    colors = ["#4C78A8", "#72B7B2", "#B279A2", "#F58518", "#54A24B"]
    ax[0].bar(order, summary.loc[order, "success_rate"], color=colors)
    ax[0].set_title("Success rate within max steps")
    ax[0].set_ylim(0, 1); ax[0].set_ylabel("rate")
    ax[1].bar(order, summary.loc[order, "mean_hints"], color=colors)
    ax[1].set_title("Mean hints per session (load proxy)")
    ax[1].set_ylabel("hints")
    for a in ax:
        a.tick_params(axis="x", rotation=20)
    plt.tight_layout(); plt.savefig(os.path.join(HERE, "results/success_and_hints.png"), dpi=140)
    plt.close()

    # Figure 2: steps to solution, solved sessions only
    solved = df[df.solved]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    data = [solved[solved.policy == p]["steps"].values for p in order]
    ax.boxplot(data, tick_labels=order, showmeans=True)
    ax.tick_params(axis="x", rotation=20)
    ax.set_title("Steps to solution (solved sessions)")
    ax.set_ylabel("steps")
    plt.tight_layout(); plt.savefig(os.path.join(HERE, "results/steps_box.png"), dpi=140)
    plt.close()

    # Save one example trace per policy for inspection
    json.dump(traces, open(os.path.join(HERE, "results/example_traces.json"), "w"), indent=2)

    meta = {"n": args.n, "seed": args.seed, "max_steps": MAX_STEPS,
            "p_solved_from_testing": P_SOLVED_FROM_TESTING,
            "hint_help_mass": HINT_HELP_MASS,
            "note": "Hint effect is an explicit assumption; no causal estimate in the source data."}
    json.dump(meta, open(os.path.join(HERE, "results/meta.json"), "w"), indent=2)
    print("\nwrote results/")

if __name__ == "__main__":
    main()
