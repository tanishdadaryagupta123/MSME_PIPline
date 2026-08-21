"""Task 6 charts: penalty-vs-n and runtime-vs-n from result JSONs.

Matplotlib chart code is explicitly AI-permitted by the assignment
("AI may help with ... matplotlib charts").

Usage:
    python benchmarks/make_charts.py
Reads every benchmarks/results/result_*.json and writes:
    charts/penalty_vs_n.png
    charts/runtime_vs_n.png
"""

import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = Path("benchmarks/results")
CHARTS = Path("charts")
CHARTS.mkdir(exist_ok=True)

pattern = re.compile(r"result_n(\d+)_K(\d+)_d([\d.]+)_s(\d+)\.json")

rows = []
for f in sorted(RESULTS.glob("result_*.json")):
    m = pattern.match(f.name)
    if not m:
        continue
    n, K, density, seed = int(m[1]), int(m[2]), float(m[3]), int(m[4])
    data = json.loads(f.read_text())
    rows.append({
        "n": n, "K": K, "density": density, "seed": seed,
        "penalty": data["penalty"],
        "runtime_ms": data["runtime_ms"],
        "feasible": data["feasible"],
    })

if not rows:
    raise SystemExit("No result files in benchmarks/results/. Run run.py first.")

rows.sort(key=lambda r: r["n"])
ns = [r["n"] for r in rows]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ns, [r["penalty"] for r in rows], "o-", color="#2563eb")
for r in rows:
    if not r["feasible"]:
        ax.annotate("infeasible", (r["n"], r["penalty"]), color="red",
                    textcoords="offset points", xytext=(0, 8), ha="center")
ax.set_xlabel("n (number of tasks)")
ax.set_ylabel("Penalty P(σ)")
ax.set_title("Penalty vs instance size")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(CHARTS / "penalty_vs_n.png", dpi=150)
print("wrote charts/penalty_vs_n.png")

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ns, [r["runtime_ms"] for r in rows], "s-", color="#16a34a")
ax.set_xlabel("n (number of tasks)")
ax.set_ylabel("Runtime (ms)")
ax.set_title("Runtime vs instance size")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(CHARTS / "runtime_vs_n.png", dpi=150)
print("wrote charts/runtime_vs_n.png")
