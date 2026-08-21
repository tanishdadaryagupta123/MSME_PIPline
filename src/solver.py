"""YOUR ALGORITHM GOES HERE — candidate-authored (Task 3 + Task 5).

============================================================================
  THIS FILE IS INTENTIONALLY EMPTY OF ALGORITHMIC LOGIC.
  Per the assignment's AI Usage Policy, the scheduling loop, conflict
  resolution, resource repacking, and neighbourhood search must be
  written by the candidate. The viva (Task 8) will examine this file
  line by line.
============================================================================

Design checklist before you write code (from Task 3):
  [ ] Your algorithm has a NAME (e.g. "Priority-Weighted DSATUR",
      "Conflict-First Greedy with Repacking")
  [ ] You have pseudocode on paper FIRST — code must match pseudocode
  [ ] You can explain every non-obvious line (docstrings should say WHY,
      not just what)
  [ ] It runs in polynomial time
  [ ] It either returns a feasible assignment or reports infeasibility
      with a violation_reason

Suggested skeleton shape (structure only — fill in your own logic):

    def solve(inst: Instance) -> Result:
        start = time.perf_counter()
        # 1. ORDER the tasks (by what? degree? weight? window tightness?
        #    This ordering choice is a core viva question.)
        # 2. PLACE each task in a slot that satisfies F1/F2/F3
        #    (first-fit? best-fit by your penalty? this is your design)
        # 3. If a task cannot be placed: REPAIR (backtrack? swap? move?)
        #    or declare infeasibility with a reason
        # 4. Optional: IMPROVE the feasible assignment (local search on
        #    your penalty P from Task 2)
        # 5. Return Result(...)

Helper functions you may want (write them yourself):
    - fits(inst, slot_usage, task, slot) -> bool     # F2 check for one move
    - allowed_slots(inst, sigma_partial, task) -> list[int]  # F1+F3 filter
    - penalty(inst, sigma) -> float                  # YOUR P from Task 2
"""

import time  # noqa: F401  (you will need it for runtime_ms)

from .models import Instance, Result  # noqa: F401


def penalty(inst: Instance, sigma: list[int]) -> float:
    """YOUR extended penalty function P(sigma) — Task 2.

    Must be: formally defined in your report, polynomial-time,
    monotonically meaningful, and non-trivial (P_base + something real).

    Replace the NotImplementedError with your formula, and make sure the
    code here matches the math in your report EXACTLY (viva red flag
    otherwise).
    """
    raise NotImplementedError("Task 2: write your penalty function")


def solve(inst: Instance) -> Result:
    """YOUR algorithm — Task 3 design, Task 5 implementation.

    Input:  Instance (see models.py)
    Output: Result with assignment / penalty / runtime_ms / feasible /
            violation_reason
    """
    raise NotImplementedError("Task 3/5: implement your algorithm")
