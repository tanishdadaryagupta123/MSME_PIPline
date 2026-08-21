# MSME Credit Pipeline Scheduling — ScoreMe Assignment

Candidate: Rishi Sharma

Heuristic scheduler for the compound problem: graph coloring (conflicts)
+ multi-dimensional bin packing (CPU/RAM/GPU/Net capacity) + temporal
windows (SLA), minimising a weighted delay penalty.

## Status

- [x] Scaffold: models, I/O, generator, CLI, brute-force baseline, tests, charts
- [ ] **Task 2: penalty function** → `src/solver.py::penalty`
- [ ] **Task 3/5: algorithm** → `src/solver.py::solve`
- [ ] Task 1: NP-hardness proof → `report/`
- [ ] Task 4: approximation proof → `report/`
- [ ] Task 6: benchmarks → `bash benchmarks/run_all.sh`
- [ ] Task 7: design journal → `report/`

## Setup

```bash
python -m venv .venv && source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Run

```bash
# Single instance
python run.py --n 8 --K 3 --density 0.3 --seed 1 --brute

# Full Task-6 suite + charts
bash benchmarks/run_all.sh

# Tests
python -m pytest tests/ -v
```

## Layout

```
run.py                     CLI entry (Task 6 command format)
src/
  generator.py             Instance generator (provided by ScoreMe, verbatim)
  models.py                Dataclasses, feasibility checker, P_base
  solver.py                << YOUR ALGORITHM (Tasks 2/3/5) — currently empty
  brute_force.py           Exhaustive optimum for small-n comparison (Task 6)
tests/test_edge_cases.py   4 required edge cases (Task 5)
benchmarks/run_all.sh      The exact 9 benchmark commands
benchmarks/make_charts.py  penalty-vs-n and runtime-vs-n charts
report/REPORT_TEMPLATE.md  Section structure for Tasks 1–7
report/AI_USAGE_LOG.md     Mandatory AI usage log (pre-filled honestly)
```

## AI usage

Scaffold (I/O, dataclasses, checker, brute-force baseline, charts, test
fixtures, templates) was AI-assisted — permitted categories per the
assignment policy. All algorithmic logic in `src/solver.py`, all proofs,
and the design journal are candidate-authored. See `report/AI_USAGE_LOG.md`.
