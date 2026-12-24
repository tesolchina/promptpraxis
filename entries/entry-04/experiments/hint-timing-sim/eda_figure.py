#!/usr/bin/env python3
"""Descriptive EDA figure from the TutorTrace-derived tables (transparency view).

Panels: state mix, row-normalized transition heatmap, dwell time median/IQR.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
STATES = ["thinking", "implementing", "testing", "debugging", "seekingHelp"]

mix = pd.read_csv(os.path.join(HERE, "derived/state_mix.csv"), index_col=0)["proportion"]
counts = pd.read_csv(os.path.join(HERE, "derived/state_transition_counts.csv"), index_col=0)
dwell = pd.read_csv(os.path.join(HERE, "derived/state_dwell.csv"), index_col=0)

P = counts.div(counts.sum(axis=1), axis=0).reindex(index=STATES, columns=STATES)

fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))

# 1. state mix
ax[0].bar(STATES, [mix.get(s, 0) for s in STATES], color="#4C78A8")
ax[0].set_title("State share of segments")
ax[0].set_ylabel("proportion")
ax[0].tick_params(axis="x", rotation=35)

# 2. transition heatmap
im = ax[1].imshow(P.values, cmap="Blues", vmin=0, vmax=1)
ax[1].set_xticks(range(len(STATES))); ax[1].set_xticklabels(STATES, rotation=35)
ax[1].set_yticks(range(len(STATES))); ax[1].set_yticklabels(STATES)
ax[1].set_title("P(next | current)")
for i in range(len(STATES)):
    for j in range(len(STATES)):
        ax[1].text(j, i, f"{P.values[i,j]:.2f}", ha="center", va="center",
                   fontsize=8, color="black" if P.values[i,j] < 0.5 else "white")
fig.colorbar(im, ax=ax[1], fraction=0.046)

# 3. dwell median with IQR
med = [dwell.loc[s, "50%"] for s in STATES]
q1 = [dwell.loc[s, "25%"] for s in STATES]
q3 = [dwell.loc[s, "75%"] for s in STATES]
ax[2].bar(STATES, med, yerr=[[m - q for m, q in zip(med, q1)], [q - m for q, m in zip(q3, med)]],
          color="#72B7B2", capsize=4)
ax[2].set_title("Dwell time: median (IQR), s")
ax[2].set_ylabel("seconds")
ax[2].tick_params(axis="x", rotation=35)

plt.tight_layout()
plt.savefig(os.path.join(HERE, "results/eda_overview.png"), dpi=140)
print("wrote results/eda_overview.png")
