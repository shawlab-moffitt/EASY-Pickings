"""Draw the course of every released time set of a study. Needs matplotlib.

Run after 2_build.py:  python scripts/5_plot_times.py tan2017
"""
import csv, json, os, re, statistics, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
study = sys.argv[1] if len(sys.argv) > 1 else "tan2017"
folder = f"studies/{study}/results"
rows = list(csv.DictReader(open(f"{folder}/time_patterns.csv", encoding="utf-8")))
sets = [c for c in json.load(open("agent/cards.json", encoding="utf-8"))["sets"]
        if c["study"] == study and c.get("time_pattern") and c["species"] == c["measured_in"]]
times = sets[0]["time_pattern"]["times"]
hours = [float(re.match(r"[\d.]+", t).group()) for t in times]
columns = [f"fold_{t}_vs_{times[0]}" for t in times[1:]]

plt.rcParams.update({"font.size": 10, "axes.titlesize": 10.5, "axes.titlelocation": "left",
                     "axes.spines.top": False, "axes.spines.right": False})
n_col = min(4, len(sets))
n_row = -(-len(sets) // n_col)
fig, axes = plt.subplots(n_row, n_col, figsize=(2.4 * n_col, 2.6 * n_row), sharex=True, sharey=True, layout="constrained", squeeze=False)
for ax in axes.flat[len(sets):]:
    ax.set_visible(False)
for ax, c in zip(axes.flat, sets):
    lines = [[1.0] + [float(r[k]) for k in columns] for r in rows if r["set"] == c["id"]]
    middle = [statistics.median(x) for x in zip(*lines)]
    ax.axhline(1, color="#AAAAAA", lw=0.8, ls=(0, (3, 3)), zorder=0)
    for y in lines:
        ax.plot(hours, y, color="#8A8A8A", lw=0.5, alpha=min(0.6, 0.12 + 6 / len(lines)), zorder=1)
    ax.plot(hours, middle, color="#B5452C" if middle[-1] > 1 else "#1F5FA8", lw=2.4, marker="o", ms=4.5, zorder=3)
    code = c["time_pattern"]["code"]
    title = ", ".join(re.sub(r"(UP|DN|NC)$", r" \1", x) for x in code.split("_")[1:]) if "_" in code else code.capitalize()
    ax.set_title(f"{title}\n{len(lines)} genes")
    ax.set_yscale("log", base=2)
    ax.yaxis.set_major_formatter(lambda y, _: f"{y:g}")
    ax.set_xticks(hours)
fig.supxlabel("Hours")
fig.supylabel(f"Fold change from {times[0]}")
fig.savefig(f"{folder}/time_patterns.png", dpi=200)
