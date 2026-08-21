"""Instance generator — PROVIDED BY SCOREME IN THE ASSIGNMENT (Section 5).

Do not modify (per assignment instructions). Copied verbatim, with a thin
JSON-export wrapper added below for convenience.
"""

import json
import random


def generate_instance(n, K, d=4, conflict_density=0.3, seed=42):
    """Generate a random MSME Credit Pipeline Scheduling instance."""
    random.seed(seed)
    tasks = [f'T{i}' for i in range(n)]
    conflicts = [(i, j) for i in range(n) for j in range(i + 1, n)
                 if random.random() < conflict_density]
    cap = [32, 128, 8, 6.0]  # CPU, RAM, GPU, Network
    resources = [[random.uniform(1, cap[d] // (n // K + 1))
                  for d in range(4)] for _ in range(n)]
    capacities = [cap[:] for _ in range(K)]
    windows = [(lo := random.randint(0, K - 2),
                random.randint(lo + 1, K - 1)) for _ in range(n)]
    weights = [random.uniform(1, 10) for _ in range(n)]
    return dict(tasks=tasks, conflicts=conflicts,
                resources=resources, capacities=capacities,
                windows=windows, weights=weights, K=K)


def save_instance(instance: dict, path: str) -> None:
    """Write a generated instance to a JSON file (I/O boilerplate)."""
    with open(path, "w") as f:
        json.dump(instance, f, indent=2)


def load_instance(path: str) -> dict:
    """Load an instance JSON file (I/O boilerplate)."""
    with open(path) as f:
        data = json.load(f)
    # JSON turns tuples into lists; normalise back to tuples where useful.
    data["conflicts"] = [tuple(c) for c in data["conflicts"]]
    data["windows"] = [tuple(w) for w in data["windows"]]
    return data
