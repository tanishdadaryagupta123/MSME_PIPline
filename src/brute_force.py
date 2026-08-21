"""Brute-force optimal baseline — benchmarking utility for Task 6.

This is NOT the candidate's algorithm and is never submitted as the
solution. Task 6 requires comparing the heuristic against the true
optimum on small instances (n <= ~12); this exhaustive search provides
that reference point. It is exponential (K^n) and only usable on the
three "small" benchmark instances.

Classified as tooling/boilerplate: it contains no design decisions —
it simply enumerates every assignment within SLA windows and keeps the
best feasible one under the provided penalty function.
"""

from __future__ import annotations

import itertools
import time
from typing import Callable

from .models import Instance, Result, check_feasibility, p_base


def solve_optimal(
    inst: Instance,
    penalty_fn: Callable[[Instance, list[int]], float] = p_base,
    time_limit_s: float = 300.0,
) -> Result:
    """Exhaustively search all window-respecting assignments.

    penalty_fn defaults to P_base; pass your Task-2 penalty to compare
    against the optimum of YOUR objective (that is what the empirical
    approximation ratio in Task 6 must use).
    """
    start = time.perf_counter()
    n = inst.n

    # Enumerate only slots inside each task's window (prunes massively).
    domains = [range(lo, hi + 1) for lo, hi in inst.windows]

    best_sigma: list[int] | None = None
    best_pen = float("inf")

    for combo in itertools.product(*domains):
        if time.perf_counter() - start > time_limit_s:
            return Result(
                assignment={},
                penalty=float("inf"),
                runtime_ms=int((time.perf_counter() - start) * 1000),
                feasible=False,
                violation_reason=f"brute force exceeded {time_limit_s}s time limit",
            )
        sigma = list(combo)
        ok, _ = check_feasibility(inst, sigma)
        if ok:
            pen = penalty_fn(inst, sigma)
            if pen < best_pen:
                best_pen = pen
                best_sigma = sigma

    runtime_ms = int((time.perf_counter() - start) * 1000)

    if best_sigma is None:
        return Result(
            assignment={},
            penalty=float("inf"),
            runtime_ms=runtime_ms,
            feasible=False,
            violation_reason="no feasible assignment exists (exhaustive proof)",
        )

    return Result(
        assignment={inst.tasks[i]: best_sigma[i] for i in range(n)},
        penalty=best_pen,
        runtime_ms=runtime_ms,
        feasible=True,
    )
