"""CLI runner matching the Task 6 benchmark command format:

    python run.py --n 50 --K 8 --density 0.25 --seed 10

Generates the instance, runs the candidate's solver (src/solver.py),
optionally runs the brute-force baseline (--brute, small n only), and
writes the required output JSON.

I/O and argument plumbing only — no algorithmic logic (AI-permitted
boilerplate per the assignment policy).
"""

import argparse
import json
import sys
from pathlib import Path

from src.generator import generate_instance, save_instance
from src.models import Instance
from src.brute_force import solve_optimal


def main() -> int:
    ap = argparse.ArgumentParser(description="MSME Pipeline Scheduler runner")
    ap.add_argument("--n", type=int, required=True, help="number of tasks")
    ap.add_argument("--K", type=int, required=True, help="number of slots")
    ap.add_argument("--density", type=float, default=0.3, help="conflict density")
    ap.add_argument("--seed", type=int, default=42, help="random seed")
    ap.add_argument("--input", type=str, default=None,
                    help="optional: load instance from JSON instead of generating")
    ap.add_argument("--out", type=str, default=None,
                    help="output JSON path (default: benchmarks/results/...)")
    ap.add_argument("--brute", action="store_true",
                    help="also run brute-force optimal (small n only!)")
    args = ap.parse_args()

    if args.input:
        from src.generator import load_instance
        data = load_instance(args.input)
    else:
        data = generate_instance(args.n, args.K,
                                 conflict_density=args.density, seed=args.seed)
        inst_path = Path("benchmarks") / f"instance_n{args.n}_K{args.K}_d{args.density}_s{args.seed}.json"
        inst_path.parent.mkdir(parents=True, exist_ok=True)
        save_instance(data, str(inst_path))
        print(f"[gen] instance written to {inst_path}")

    inst = Instance.from_dict(data)

    # --- Candidate's solver ---
    try:
        from src.solver import solve
        result = solve(inst)
    except NotImplementedError as e:
        print(f"[!] solver not implemented yet: {e}", file=sys.stderr)
        print("    Write your algorithm in src/solver.py (Task 3/5).", file=sys.stderr)
        return 1

    out_path = args.out or (
        f"benchmarks/results/result_n{args.n}_K{args.K}_d{args.density}_s{args.seed}.json"
    )
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(result.to_dict(), f, indent=2)
    print(f"[solver] feasible={result.feasible} penalty={result.penalty:.2f} "
          f"runtime={result.runtime_ms}ms -> {out_path}")

    # --- Optional brute-force comparison (Task 6, small instances) ---
    if args.brute:
        if inst.n > 14:
            print("[brute] refused: n > 14 would take forever (K^n).", file=sys.stderr)
        else:
            from src.solver import penalty as my_penalty
            try:
                opt = solve_optimal(inst, penalty_fn=my_penalty)
            except NotImplementedError:
                from src.models import p_base
                print("[brute] your penalty() not implemented; comparing on P_base.")
                opt = solve_optimal(inst, penalty_fn=p_base)
            if opt.feasible and result.feasible and opt.penalty > 0:
                ratio = result.penalty / opt.penalty
                print(f"[brute] optimal penalty={opt.penalty:.2f} "
                      f"({opt.runtime_ms}ms) | empirical ratio={ratio:.4f}")
            else:
                print(f"[brute] feasible={opt.feasible} "
                      f"reason='{opt.violation_reason}'")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
