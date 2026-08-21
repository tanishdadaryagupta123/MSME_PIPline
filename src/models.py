"""Data models for the MSME Credit Pipeline Scheduling problem.

Boilerplate only (dataclasses + validation helpers). Explicitly permitted
for AI assistance under the assignment's AI Usage Policy (Task 5:
"AI may help with JSON parsing, data class definitions").

All algorithmic logic lives in solver.py and is candidate-authored.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Instance:
    """One scheduling problem instance.

    Attributes mirror the generator's dict format exactly so instances
    round-trip through JSON without translation.
    """

    tasks: list[str]                      # task ids, e.g. ["T0", "T1", ...]
    conflicts: list[tuple[int, int]]      # index pairs that cannot share a slot
    resources: list[list[float]]          # per-task [CPU, RAM, GPU, Net]
    capacities: list[list[float]]         # per-slot [CPU, RAM, GPU, Net]
    windows: list[tuple[int, int]]        # per-task inclusive (lo, hi) slot window
    weights: list[float]                  # per-task priority weight
    K: int                                # number of slots

    # Derived, built after construction:
    adj: list[set[int]] = field(default_factory=list, repr=False)

    def __post_init__(self) -> None:
        n = len(self.tasks)
        self.adj = [set() for _ in range(n)]
        for i, j in self.conflicts:
            self.adj[i].add(j)
            self.adj[j].add(i)

    @property
    def n(self) -> int:
        return len(self.tasks)

    @property
    def d(self) -> int:
        return len(self.capacities[0]) if self.capacities else 0

    @classmethod
    def from_dict(cls, data: dict) -> "Instance":
        return cls(
            tasks=data["tasks"],
            conflicts=[tuple(c) for c in data["conflicts"]],
            resources=data["resources"],
            capacities=data["capacities"],
            windows=[tuple(w) for w in data["windows"]],
            weights=data["weights"],
            K=data["K"],
        )


@dataclass
class Result:
    """Solver output matching the required JSON schema of Task 5."""

    assignment: dict[str, int]   # task_id -> slot (0-indexed)
    penalty: float
    runtime_ms: int
    feasible: bool
    violation_reason: str = ""

    def to_dict(self) -> dict:
        return {
            "assignment": self.assignment,
            "penalty": self.penalty,
            "runtime_ms": self.runtime_ms,
            "feasible": self.feasible,
            "violation_reason": self.violation_reason,
        }


def check_feasibility(inst: Instance, sigma: list[int]) -> tuple[bool, str]:
    """Verify F1 (conflicts), F2 (capacity), F3 (SLA windows) for a full
    assignment ``sigma`` (sigma[i] = slot of task i, 0-indexed).

    This is a *checker*, not a solver — it validates any proposed
    assignment against the three constraint families. Used by unit tests
    and by the brute-force baseline.

    Returns (feasible, reason). reason is "" when feasible.
    """
    n = inst.n

    # F3 — SLA windows
    for i in range(n):
        lo, hi = inst.windows[i]
        if not (lo <= sigma[i] <= hi):
            return False, (
                f"F3 violated: task {inst.tasks[i]} assigned slot {sigma[i]} "
                f"outside SLA window [{lo}, {hi}]"
            )

    # F1 — conflicts
    for i, j in inst.conflicts:
        if sigma[i] == sigma[j]:
            return False, (
                f"F1 violated: conflicting tasks {inst.tasks[i]} and "
                f"{inst.tasks[j]} share slot {sigma[i]}"
            )

    # F2 — capacity per slot per dimension
    d = inst.d
    for s in range(inst.K):
        usage = [0.0] * d
        for i in range(n):
            if sigma[i] == s:
                for dim in range(d):
                    usage[dim] += inst.resources[i][dim]
        for dim in range(d):
            if usage[dim] > inst.capacities[s][dim] + 1e-9:
                return False, (
                    f"F2 violated: slot {s} exceeds capacity in dimension "
                    f"{dim} ({usage[dim]:.2f} > {inst.capacities[s][dim]:.2f})"
                )

    return True, ""


def p_base(inst: Instance, sigma: list[int]) -> float:
    """Base penalty from the spec: sum_i w(t_i) * slot(t_i).

    NOTE: the assignment uses 1-indexed slots in its examples; we store
    slots 0-indexed internally and add 1 here so P_base matches the
    written formula. Keep this convention consistent everywhere.
    """
    return sum(inst.weights[i] * (sigma[i] + 1) for i in range(inst.n))
