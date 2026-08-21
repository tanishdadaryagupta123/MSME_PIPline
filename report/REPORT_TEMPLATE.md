# MSME Credit Pipeline Scheduling — Assignment Report

Candidate: Rishi Sharma
Date: __________

> Structure template only. Every section body must be written by you.
> Convert to PDF (or LaTeX for Task 1) before submission.

---

## Task 1 — NP-Hardness Proof [20 pts]

**Reducing from:** (state: 3-SAT or Graph k-Coloring)

### 1.1 Construction function
<!-- How an arbitrary instance of the source problem maps to a scheduling
     instance. Must engage ALL THREE families: conflicts, capacities, windows. -->

### 1.2 Feasibility-preserving direction
<!-- If source instance is a YES instance => a feasible assignment exists. -->

### 1.3 Completeness direction
<!-- If a feasible assignment exists => source instance is a YES instance. -->

### 1.4 Polynomial-time argument
<!-- Why the construction itself runs in poly time. -->

---

## Task 2 — Penalty Function Design [15 pts]

**P(σ) = P_base(σ) + λ · (your term)**

### 2.1 Formal definition
### 2.2 Motivation (ScoreMe platform concern it models)
### 2.3 Polynomial-time computability
### 2.4 Monotonic meaningfulness (why minimising it is desirable)

---

## Task 3 — Algorithm Design [40 pts]

**Algorithm name:** ______________________

### 3.1 Pseudocode (with line-level justifications)
### 3.2 Design rationale (1 page)
### 3.3 Rejected alternative #1 (and why)
### 3.4 Rejected alternative #2 (and why)
### 3.5 Complexity analysis

---

## Task 4 — Approximation Proof [30 pts]

### 4.1 Feasibility guarantee [10 pts]
<!-- Show F1/F2/F3 cannot be violated by your algorithm; or characterise
     exactly when it reports infeasibility. -->

### 4.2 Approximation ratio [+10 pts]
<!-- P(σ_yours) ≤ α · P(σ_opt); derive α from YOUR algorithm's structure. -->

### 4.3 Tight adversarial example [+10 pts]
<!-- Hand-constructed instance achieving exactly α. -->

---

## Task 5 — Implementation Notes [25 pts]

- Repo layout, how to run, test results summary.
- Statement: code matches pseudocode in §3.1 (verify before submitting!).

---

## Task 6 — Empirical Analysis [20 pts]

| Instance | n | K | density | seed | Penalty | Runtime (ms) | Feasible | Ratio vs opt |
|---|---|---|---|---|---|---|---|---|
| small-1 | 8 | 3 | 0.3 | 1 | | | | |
| small-2 | 10 | 4 | 0.4 | 2 | | | | |
| small-3 | 12 | 4 | 0.5 | 3 | | | | |
| med-1 | 50 | 8 | 0.25 | 10 | | | | — |
| med-2 | 100 | 10 | 0.30 | 11 | | | | — |
| med-3 | 150 | 12 | 0.35 | 12 | | | | — |
| stress-1 | 200 | 15 | 0.40 | 20 | | | | — |
| stress-2 | 200 | 5 | 0.60 | 21 | | | | — |
| stress-3 | 200 | 20 | 0.10 | 22 | | | | — |

### Anomaly discussion
<!-- Explain EVERY anomaly. Do not hide failures — documenting a failure
     honestly earns marks (and feeds Task 7). -->

---

## Task 7 — Design Journal [20 pts]

<!-- 2 pages, your own words, all four prompts:
     1. Hardest design decision (name the step, trade-off, rejected alternative)
     2. Where it failed empirically (name the benchmark instance + failure mode)
     3. Real ScoreMe production system where this problem class appears
     4. What surprised you -->
