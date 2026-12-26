#!/usr/bin/env python3
"""Multi-seed robustness check (CPU-only, explicit assumptions).

Runs the same five policies across several independent seeds and reports the
seed-to-seed spread plus a 95% interval (mean +/- 1.96 * SEM across seeds) for
success rate, mean steps, mean hints and mean struggle.

This measures random-seed variability of the simulator only; it is NOT a
student-level confidence interval and NOT a causal estimate. The source data has
no counterfactual hint condition, so hint effectiveness stays an explicit
assumption.

Outputs:
  results/multiseed_long.csv     one row per seed x policy
  results/multiseed_summary.csv  per policy x metric: mean, sd, SEM, 95% CI
  results/multiseed_meta.json    parameters and caveat
"""
import argparse, os, json
import numpy as np
import pandas as pd

import simulate as S

HERE = os.path.dirname(__file__)
POLICIES = ["immediate", "delayed", "none",
            "adaptive_transition", "adaptive_persist"]
DEFAULT_SEEDS = [42, 1, 2, 3, 4, 5]
METRICS = ["success_rate", "mean_steps", "mean_hints", "mean_struggle"]
Z = 1.96


def run_seed(P, seed, n):
    rng = np.random.default_rng(seed)
    out = {}
    for policy in POLICIES:
        solved, steps, hints, struggle = [], [], [], []
        for _ in range(n):
            r = S.simulate_one(P, policy, rng)
            solved.append(r["solved"])
            steps.append(r["steps"])
            hints.append(r["hints"])
            struggle.append(r["struggle"])
        out[policy] = {
            "success_rate": float(np.mean(solved)),
            "mean_steps": float(np.mean(steps)),
            "mean_hints": float(np.mean(hints)),
            "mean_struggle": float(np.mean(struggle)),
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=S.N_STUDENTS)
    ap.add_argument("--seeds", type=int, nargs="+", default=DEFAULT_SEEDS)
    args = ap.parse_args()

    P = S.load_transitions()
    long_rows = []
    for seed in args.seeds:
        res = run_seed(P, seed, args.n)
        for policy in POLICIES:
            long_rows.append({"seed": seed, "policy": policy, **res[policy]})
    long_df = pd.DataFrame(long_rows)
    long_df.to_csv(os.path.join(HERE, "results/multiseed_long.csv"), index=False)

    summary_rows = []
    for policy in POLICIES:
        sub = long_df[long_df.policy == policy]
        for metric in METRICS:
            vals = sub[metric].values
            mean = float(np.mean(vals))
            sd = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0
            sem = sd / np.sqrt(len(vals))
            summary_rows.append({
                "policy": policy, "metric": metric,
                "mean": round(mean, 4), "sd": round(sd, 4),
                "sem": round(sem, 4),
                "ci95_lo": round(mean - Z * sem, 4),
                "ci95_hi": round(mean + Z * sem, 4),
                "n_seeds": len(vals),
            })
    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(os.path.join(HERE, "results/multiseed_summary.csv"), index=False)

    meta = {
        "n_per_seed": args.n,
        "seeds": args.seeds,
        "max_steps": S.MAX_STEPS,
        "p_solved_from_testing": S.P_SOLVED_FROM_TESTING,
        "hint_help_mass": S.HINT_HELP_MASS,
        "interval": "mean +/- 1.96*SEM across seeds; seed-to-seed variability only, not a student-level CI.",
        "note": "Hint effect is an explicit assumption; no causal estimate in the source data.",
    }
    json.dump(meta, open(os.path.join(HERE, "results/multiseed_meta.json"), "w"), indent=2)

    print("=== multi-seed success rate (mean [95% CI across seeds]) ===")
    for policy in POLICIES:
        row = summary_df[(summary_df.policy == policy) &
                         (summary_df.metric == "success_rate")].iloc[0]
        print(f"{policy:22s} {row['mean']:.3f} "
              f"[{row['ci95_lo']:.3f}, {row['ci95_hi']:.3f}] (sd {row['sd']:.3f})")
    print("\nwrote results/multiseed_long.csv, multiseed_summary.csv, multiseed_meta.json")


if __name__ == "__main__":
    main()
