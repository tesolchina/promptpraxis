#!/usr/bin/env python3
"""CPU-only trigger diagnostic for the five hint-timing policies.

Reproduces the baseline chain (seed 42, N=1000, max 40 steps) and records how
often each policy's trigger condition actually fires, plus the chain facts that
determine whether the two adaptive triggers can ever fire. This is a diagnostic
of the simulator's own rules; it does not add a real control or estimate any
causal effect.

Outputs:
  results/policy_diagnostic.csv  — per-policy trigger counts
  results/policy_diagnostic.json — chain-level facts (self/cross struggle moves)
"""
import os, json
import numpy as np
import pandas as pd

HERE = os.path.dirname(__file__)
STRUGGLE = {"debugging", "seekingHelp"}
STATES = ["thinking", "implementing", "testing", "debugging", "seekingHelp"]
P_SOLVED_FROM_TESTING = 0.15
HINT_HELP_MASS = 0.45
MAX_STEPS = 40
N_STUDENTS = 1000
SEED = 42
POLICIES = ["immediate", "delayed", "none",
            "adaptive_transition", "adaptive_persist"]


def load_transitions():
    counts = pd.read_csv(os.path.join(HERE, "derived/state_transition_counts.csv"), index_col=0)
    return counts.div(counts.sum(axis=1), axis=0).fillna(0.0)


def assisted_row(P, state):
    emp = P.loc[state].reindex(STATES).fillna(0.0).values
    helper = np.zeros(len(STATES))
    helper[STATES.index("implementing")] = 0.6
    helper[STATES.index("testing")] = 0.4
    row = (1 - HINT_HELP_MASS) * emp + HINT_HELP_MASS * helper
    return row / row.sum()


def simulate(P, policy, rng):
    state = "thinking"
    prev = None
    dwell = 1
    steps = 0
    hints = 0
    struggle_segs = 0
    consecutive = 0
    # trigger diagnostics
    persist_candidates = 0      # current struggle state held dwell>=2
    transition_candidates = 0    # prev == testing and now struggle
    delayed_cross = 0           # delayed fire while coming from the other struggle state
    delayed_same = 0           # delayed fire while staying in the same struggle state
    solved = False
    while steps < MAX_STEPS:
        if state == "testing" and rng.random() < P_SOLVED_FROM_TESTING:
            solved = True
            break
        need_hint = False
        if state in STRUGGLE:
            struggle_segs += 1
            consecutive += 1
            if policy == "immediate":
                need_hint = True
            elif policy == "delayed":
                if consecutive >= 2:
                    need_hint = True
                    if prev == "debugging" and state == "seekingHelp":
                        delayed_cross += 1
                    elif prev == "seekingHelp" and state == "debugging":
                        delayed_cross += 1
                    else:
                        delayed_same += 1
            elif policy == "adaptive_transition":
                if prev == "testing":
                    transition_candidates += 1
                    need_hint = True
            elif policy == "adaptive_persist":
                if dwell >= 2:
                    persist_candidates += 1
                    need_hint = True
        else:
            consecutive = 0

        if need_hint:
            hints += 1
            row = assisted_row(P, state)
        else:
            row = P.loc[state].reindex(STATES).fillna(0.0).values
        new_state = rng.choice(STATES, p=row)
        dwell = dwell + 1 if new_state == state else 1
        prev = state
        state = new_state
        steps += 1
    return {"solved": solved, "hints": hints, "struggle_segs": struggle_segs,
            "persist_candidates": persist_candidates,
            "transition_candidates": transition_candidates,
            "delayed_cross": delayed_cross, "delayed_same": delayed_same}


def chain_facts(P):
    counts = pd.read_csv(os.path.join(HERE, "derived/state_transition_counts.csv"), index_col=0)
    self_trans = {s: int(counts.loc[s, s]) for s in STRUGGLE}
    cross = {
        "debugging_to_seekingHelp": int(counts.loc["debugging", "seekingHelp"]),
        "seekingHelp_to_debugging": int(counts.loc["seekingHelp", "debugging"]),
    }
    return {"struggle_self_transitions": self_trans,
            "struggle_cross_transitions": cross,
            "note": "Persist requires a struggle self-transition; both are 0 in "
                    "the calibrated chain, so persist never fires. Cross struggle "
                    "moves exist, so delayed's consecutive counter can span states."}


def main():
    P = load_transitions()
    # Share one RNG across policies in the same order as simulate.py, so the
    # diagnostic success rates reproduce the baseline rather than drifting.
    rng = np.random.default_rng(SEED)
    rows = []
    for policy in POLICIES:
        agg = {"hints": 0, "struggle_segs": 0, "persist_candidates": 0,
               "transition_candidates": 0, "delayed_cross": 0, "delayed_same": 0}
        solved_n = 0
        for _ in range(N_STUDENTS):
            r = simulate(P, policy, rng)
            solved_n += int(r["solved"])
            for k in agg:
                agg[k] += r[k]
        rows.append({"policy": policy, "n": N_STUDENTS,
                      "success_rate": round(solved_n / N_STUDENTS, 3),
                      "hints_total": agg["hints"],
                      "hints_per_session": round(agg["hints"] / N_STUDENTS, 3),
                      "struggle_segs_total": agg["struggle_segs"],
                      "hints_per_struggle_seg": round(agg["hints"] / agg["struggle_segs"], 3)
                      if agg["struggle_segs"] else None,
                      "persist_candidates": agg["persist_candidates"],
                      "transition_candidates": agg["transition_candidates"],
                      "delayed_cross_state_fires": agg["delayed_cross"],
                      "delayed_same_state_fires": agg["delayed_same"]})
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(HERE, "results/policy_diagnostic.csv"), index=False)
    json.dump({"seed": SEED, "n": N_STUDENTS, "max_steps": MAX_STEPS,
               "p_solved_from_testing": P_SOLVED_FROM_TESTING,
               "hint_help_mass": HINT_HELP_MASS,
               "chain_facts": chain_facts(P),
               "per_policy": df.to_dict(orient="records")},
              open(os.path.join(HERE, "results/policy_diagnostic.json"), "w"),
              indent=2)
    print(df.to_string(index=False))
    print("\nwrote results/policy_diagnostic.csv and results/policy_diagnostic.json")


if __name__ == "__main__":
    main()
