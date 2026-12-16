import json

from geo_tsp_heuristics import distance_matrix, nearest_neighbor, solve_tsp, tour_length, two_opt
from geo_tsp_heuristics.cli import main

POINTS = [(0, 0), (1, 0), (2, 0), (10, 0), (10, 1), (0, 1)]


def test_tour_validity_and_improvement():
    dist = distance_matrix(POINTS)
    nn = nearest_neighbor(dist)
    assert sorted(nn) == list(range(len(POINTS)))
    improved = two_opt(nn, dist)
    assert sorted(improved) == list(range(len(POINTS)))
    assert tour_length(improved, dist) <= tour_length(nn, dist)
    solved = solve_tsp(POINTS, method="annealing", seed=1)
    assert solved["length"] <= tour_length(nn, dist) + 1e-9
    assert sorted(solved["tour"]) == list(range(len(POINTS)))


def test_cli(capsys):
    assert main(["--method", "two_opt", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["points"] == 5
