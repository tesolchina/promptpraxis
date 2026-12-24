#!/usr/bin/env python3
"""Derive struggle-state transition counts and dwell times from the public
TutorTrace behavioral-segment CSVs (Deployments 1-3, intro Python courses).

Source dataset: https://github.com/divadbaroon/TutorTrace_dataset_and_benchmark
(branch uist). Raw telemetry is NOT committed to this repo; only the small
derived transition/dwell tables are written to ./derived/.

Usage:
    python3 extract_transitions.py --data /path/to/tutortrace
"""
import argparse, glob, os
import pandas as pd

STATES = ["thinking", "implementing", "testing", "debugging", "seekingHelp"]
STRUGGLE = {"debugging", "seekingHelp"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="TutorTrace clone root")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "derived"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    frames = []
    for f in sorted(glob.glob(os.path.join(args.data, "dataset/behavioral_sequences/*_segments.csv"))):
        df = pd.read_csv(f)
        df["source"] = os.path.basename(f)
        frames.append(df)
    seg = pd.concat(frames, ignore_index=True)

    # Consecutive transitions within each student, in segment order.
    trans = {s: {t: 0 for t in STATES} for s in STATES}
    for _, grp in seg.groupby("student_id"):
        grp = grp.sort_values("segment_index")
        states = grp["behavioral_state"].tolist()
        for a, b in zip(states, states[1:]):
            if a in trans and b in trans[a]:
                trans[a][b] += 1
    trans_df = pd.DataFrame(trans).T.fillna(0).astype(int)
    trans_df.index.name = "from_state"
    trans_df.to_csv(os.path.join(args.out, "state_transition_counts.csv"))

    dwell = seg.groupby("behavioral_state")["duration_s"].describe(
        percentiles=[0.25, 0.5, 0.75]).round(2)
    dwell.to_csv(os.path.join(args.out, "state_dwell.csv"))

    mix = seg["behavioral_state"].value_counts(normalize=True).round(4)
    mix.rename("proportion").to_csv(os.path.join(args.out, "state_mix.csv"), header=True)

    print("segments:", len(seg), "students:", seg["student_id"].nunique())
    print("\nstate mix:\n", mix)
    print("\ntransition counts:\n", trans_df)
    print("\nwrote:", args.out)

if __name__ == "__main__":
    main()
