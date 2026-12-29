"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"

fig, axes = plt.subplots(2, figsize=(9, 5.5), sharex=True)
monthly = json.loads((root / "monthly.json").read_text())
keys = sorted(monthly)
for i, (ax, label) in enumerate(zip(axes, ["CPI (2015 = 100)", "Annual rate (%)"])):
    ax.plot([monthly[k][i] for k in keys], color=[blue, teal][i], lw=2.4)
    ax.axvline(keys.index(results["peak_month"]), color=grey, ls="--")
    ax.set_ylabel(label)
axes[1].set_xticks(range(0, len(keys), 12), [k[:4] for k in keys[::12]])

fig.suptitle("UK consumer prices and the October 2022 inflation peak", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})
