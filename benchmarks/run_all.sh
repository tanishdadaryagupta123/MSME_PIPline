#!/usr/bin/env bash
# Task 6 benchmark suite — the exact 9 instances from the assignment.
# Run from the repo root:  bash benchmarks/run_all.sh
set -e

# Small instances (compare against brute-force optimal)
python run.py --n 8   --K 3  --density 0.3  --seed 1  --brute
python run.py --n 10  --K 4  --density 0.4  --seed 2  --brute
python run.py --n 12  --K 4  --density 0.5  --seed 3  --brute

# Medium instances
python run.py --n 50  --K 8  --density 0.25 --seed 10
python run.py --n 100 --K 10 --density 0.30 --seed 11
python run.py --n 150 --K 12 --density 0.35 --seed 12

# Stress instances
python run.py --n 200 --K 15 --density 0.40 --seed 20
python run.py --n 200 --K 5  --density 0.60 --seed 21   # tight K
python run.py --n 200 --K 20 --density 0.10 --seed 22   # sparse conflicts

python benchmarks/make_charts.py
echo "Done. Results in benchmarks/results/, charts in charts/."
