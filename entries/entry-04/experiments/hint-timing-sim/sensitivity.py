#!/usr/bin/env python3
"""One-at-a-time sensitivity check on the two assumption parameters.

- P_SOLVED_FROM_TESTING: completion probability from a testing segment.
- HINT_HELP_MASS: share of next-step mass a hint steers to productive states.

Both are explicit assumptions (source data has no counterfactual hint condition).
This script shows how the policy success rates move when each parameter moves
around the base values; it does not estimate a causal effect.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
STRUGGLE = {"debugging", "seekingHelp"}
STATES = ["thinking", "implementing", "testing", "debugging", "seekingHelp"]
PRODUCTIVE = ["implementing", "testing"]

MAX_STEPS = 40
N_STUDENTS = 500
SEED = 42
BASE_SOLVED = 0.15
BASE_MASS = 0.45

SOLVED_GRID = [0.05, 0.10, 0.15, 0.20, 0.25]
MASS_GRID = [0.20, 0.35, 0.45, 0.60, 0.75]
POLICIES = ["immediate", "delayed", "none",
            "adaptive_transition", "adaptive_persist"]


def load_transitions():
    counts = pd.read_csv(os.path.join(HERE, "derived/state_transition_counts.csv"), index_col=0)
    return counts.div(counts.sum(axis=1), axis=0).fillna(0.0)


def assisted_row(P, state, mass):
    emp = P.loc[state].reindex(STATES).fillna(0.0).values
    helper = np.zeros(len(STATES))
    helper[STATES.index("implementing")] = 0.6
    helper[STATES.index("testing")] = 0.4
    row = (1 - mass) * emp + mass * helper
    return row / row.sum()


def run(P, solved, mass, rng):
    out = {p: 0 for p in POLICIES}
    for policy in POLICIES:
        solved_n = 0
        for _ in range(N_STUDENTS):
            state = "thinking"
            prev = None
            dwell = 1
            steps = 0
            consecutive = 0
            solved_flag = False
            while steps < MAX_STEPS:
                if state == "testing" and rng.random() < solved:
                    solved_flag = True
                    break
                need_hint = False
                if state in STRUGGLE:
                    consecutive += 1
                    if policy == "immediate":
                        need_hint = True
                    elif policy == "delayed" and consecutive >= 2:
                        need_hint = True
                    elif policy == "adaptive_transition" and prev == "testing":
                        need_hint = True
                    elif policy == "adaptive_persist" and dwell >= 2:
                        need_hint = True
                else:
                    consecutive = 0
                if need_hint:
                    row = assisted_row(P, state, mass)
                else:
                    row = P.loc[state].reindex(STATES).fillna(0.0).values
                new_state = rng.choice(STATES, p=row)
                dwell = dwell + 1 if new_state == state else 1
                prev = state
                state = new_state
                steps += 1
            solved_n += int(solved_flag)
        out[policy] = solved_n / N_STUDENTS
    return out


def main():
    P = load_transitions()
    rows = []

    for s in SOLVED_GRID:
        rng = np.random.default_rng(SEED)
        res = run(P, s, BASE_MASS, rng)
        for p in POLICIES:
            rows.append({"varied": "p_solved_from_testing", "value": s,
                          "policy": p, "success_rate": round(res[p], 3)})

    for m in MASS_GRID:
        rng = np.random.default_rng(SEED)
        res = run(P, BASE_SOLVED, m, rng)
        for p in POLICIES:
            rows.append({"varied": "hint_help_mass", "value": m,
                          "policy": p, "success_rate": round(res[p], 3)})

    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(HERE, "results/sensitivity.csv"), index=False)

    fig, ax = plt.subplots(1, 2, figsize=(11, 3.8), sharey=True)
    colors = {"immediate": "#4C78A8", "delayed": "#72B7B2", "none": "#B279A2",
              "adaptive_transition": "#F58518", "adaptive_persist": "#54A24B"}
    for ax_i, (varied, grid, title) in enumerate([
        ("p_solved_from_testing", SOLVED_GRID, "P(solved from testing)"),
        ("hint_help_mass", MASS_GRID, "Hint help mass"),
    ]):
        sub = df[df.varied == varied]
        for p in POLICIES:
            s = sub[sub.policy == p].set_index("value")["success_rate"].reindex(grid)
            ax[ax_i].plot(grid, s.values, marker="o", label=p, color=colors[p])
        ax[ax_i].set_title(title); ax[ax_i].set_xlabel(varied)
        ax[ax_i].set_ylabel("success rate")
    ax[0].legend()
    plt.tight_layout()
    plt.savefig(os.path.join(HERE, "results/sensitivity.png"), dpi=140)
    print(df)
    print("\nwrote results/sensitivity.csv and results/sensitivity.png")


if __name__ == "__main__":
    main()
