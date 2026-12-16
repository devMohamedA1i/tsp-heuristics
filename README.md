# geo-tsp-heuristics

Traveling Salesperson solver using nearest-neighbor construction, 2-opt improvement, and seeded simulated annealing. A Python package for geospatial geometry, spatial indexing, and routing that runs locally, with a test suite designed to pass completely offline.

## Problem

Exact TSP explodes combinatorially. Heuristics — greedy construction, 2-opt polishing, annealing escape — get near-optimal tours fast and reproducibly.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Solve with annealing + 2-opt:

```bash
geo-tsp-heuristics --method annealing --seed 42 --json
```

3. Nearest neighbor only:

```bash
geo-tsp-heuristics --method nearest --json
```

## Architecture

Distances are Euclidean over the supplied points. Annealing proposes segment reversals (and swaps) under a cooling schedule from a seeded RNG, then 2-opt polishes the incumbent; lengths report the closed tour.

## Usage

```python
from geo_tsp_heuristics import solve_tsp

result = solve_tsp(points, method="annealing")
print(result["tour"], result["length"])
```

CLI flags: `--method {nearest,two_opt,annealing}`, `--seed`, `--points PATH`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
