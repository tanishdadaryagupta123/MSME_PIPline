"""Unit tests for the four REQUIRED edge cases (Task 5):

  1. all-conflict graph with chromatic number > K  -> must report infeasible
  2. zero-capacity slot                            -> must never assign there
  3. tight SLA windows (window = single slot)      -> must respect or report
  4. single-task instance                          -> trivially feasible

The test *fixtures* are boilerplate (AI-permitted). The assertions marked
TODO depend on your solver's behaviour — review and finish them yourself
so you can defend them in the viva.

Run:  python -m pytest tests/ -v
"""

import pytest

from src.models import Instance, check_feasibility


def make_instance(n, K, conflicts, resources, capacities, windows, weights):
    return Instance(
        tasks=[f"T{i}" for i in range(n)],
        conflicts=conflicts,
        resources=resources,
        capacities=capacities,
        windows=windows,
        weights=weights,
        K=K,
    )


@pytest.fixture
def solver():
    """Import inside fixture so the file collects even before solver exists."""
    from src.solver import solve
    return solve


class TestAllConflictGraph:
    """K_n complete conflict graph with n > K slots: chromatic number n > K,
    so NO feasible assignment exists. Solver must detect and report it."""

    def test_complete_graph_infeasible(self, solver):
        n, K = 5, 3
        conflicts = [(i, j) for i in range(n) for j in range(i + 1, n)]
        inst = make_instance(
            n, K, conflicts,
            resources=[[1, 1, 0, 0.1]] * n,
            capacities=[[32, 128, 8, 6.0]] * K,
            windows=[(0, K - 1)] * n,
            weights=[1.0] * n,
        )
        result = solver(inst)
        assert result.feasible is False
        assert result.violation_reason != ""
        # TODO(you): assert the reason mentions conflicts / colorability
        # in whatever wording YOUR solver produces.


class TestZeroCapacitySlot:
    """One slot has zero capacity in every dimension. Any task with nonzero
    demand must not be placed there."""

    def test_avoids_dead_slot(self, solver):
        n, K = 3, 3
        inst = make_instance(
            n, K, conflicts=[],
            resources=[[2, 4, 0, 0.5]] * n,
            capacities=[[0, 0, 0, 0.0],          # slot 0 is dead
                        [32, 128, 8, 6.0],
                        [32, 128, 8, 6.0]],
            windows=[(0, K - 1)] * n,
            weights=[1.0] * n,
        )
        result = solver(inst)
        assert result.feasible is True
        assert 0 not in result.assignment.values()
        sigma = [result.assignment[f"T{i}"] for i in range(n)]
        ok, reason = check_feasibility(inst, sigma)
        assert ok, reason


class TestTightSLAWindows:
    """Every window is a single slot — the assignment is fully forced.
    Solver must produce exactly that forced assignment (if capacity/conflicts
    allow) or report infeasibility (if they don't)."""

    def test_forced_assignment_feasible(self, solver):
        n, K = 3, 3
        inst = make_instance(
            n, K, conflicts=[],
            resources=[[2, 4, 0, 0.5]] * n,
            capacities=[[32, 128, 8, 6.0]] * K,
            windows=[(0, 0), (1, 1), (2, 2)],   # forced: T0->0, T1->1, T2->2
            weights=[1.0] * n,
        )
        result = solver(inst)
        assert result.feasible is True
        assert result.assignment == {"T0": 0, "T1": 1, "T2": 2}

    def test_forced_conflict_infeasible(self, solver):
        n, K = 2, 3
        inst = make_instance(
            n, K,
            conflicts=[(0, 1)],
            resources=[[1, 1, 0, 0.1]] * n,
            capacities=[[32, 128, 8, 6.0]] * K,
            windows=[(1, 1), (1, 1)],           # both forced into slot 1, but conflict
            weights=[1.0] * n,
        )
        result = solver(inst)
        assert result.feasible is False
        assert result.violation_reason != ""


class TestSingleTask:
    def test_single_task(self, solver):
        inst = make_instance(
            1, 3, conflicts=[],
            resources=[[2, 4, 0, 0.5]],
            capacities=[[32, 128, 8, 6.0]] * 3,
            windows=[(0, 2)],
            weights=[5.0],
        )
        result = solver(inst)
        assert result.feasible is True
        assert result.assignment["T0"] in (0, 1, 2)
        # TODO(you): if your algorithm minimises delay, the single task
        # should land in its earliest window slot — assert that if so:
        # assert result.assignment["T0"] == 0
