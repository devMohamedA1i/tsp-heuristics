"""CLI for geo-tsp-heuristics."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import solve_tsp


def build_parser():
    p = argparse.ArgumentParser(
        prog="geo-tsp-heuristics", description="Solve TSP over points with heuristics."
    )
    p.add_argument("--method", choices=["nearest", "two_opt", "annealing"], default="annealing")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--points", default=None, help="JSON list of [x,y] points (demo if omitted)")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.points:
            points = json.loads(Path(args.points).read_text(encoding="utf-8"))
        else:
            points = [[0, 0], [1, 3], [4, 3], [5, 0], [2, 2]]
        result = solve_tsp(points, method=args.method, seed=args.seed)
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"tour={result['tour']} length={result['length']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
