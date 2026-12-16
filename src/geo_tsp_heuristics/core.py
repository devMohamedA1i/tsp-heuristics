"""Traveling Salesperson heuristics: nearest neighbor, 2-opt, annealing."""

from __future__ import annotations

import math
import random


def distance_matrix(points):
    pts = [(float(x), float(y)) for x, y in points or []]
    matrix = []
    for x1, y1 in pts:
        row = []
        for x2, y2 in pts:
            row.append(round(math.hypot(x1 - x2, y1 - y2), 10))
        matrix.append(row)
    return matrix


def tour_length(tour, dist):
    total = 0.0
    for i in range(len(tour)):
        total += dist[tour[i]][tour[(i + 1) % len(tour)]]
    return round(total, 10)


def nearest_neighbor(dist, start=0):
    n = len(dist)
    if n == 0:
        return []
    unvisited = set(range(n))
    tour = [start]
    unvisited.remove(start)
    while unvisited:
        current = tour[-1]
        nxt = min(unvisited, key=lambda j: (dist[current][j], j))
        tour.append(nxt)
        unvisited.remove(nxt)
    return tour


def two_opt(tour, dist, max_iter=1000):
    best = list(tour)
    best_len = tour_length(best, dist)
    improved = True
    iterations = 0
    while improved and iterations < max_iter:
        improved = False
        iterations += 1
        for i in range(1, len(best) - 1):
            for j in range(i + 1, len(best)):
                candidate = best[:i] + list(reversed(best[i : j + 1])) + best[j + 1 :]
                length = tour_length(candidate, dist)
                if length < best_len - 1e-12:
                    best, best_len = candidate, length
                    improved = True
                    break
            if improved:
                break
    return best


def simulated_annealing(dist, seed=42, iterations=5000, start_temp=100.0, cooling=0.995):
    n = len(dist)
    if n < 3:
        return list(range(n))
    rng = random.Random(seed)
    current = nearest_neighbor(dist, start=0)
    current_len = tour_length(current, dist)
    best, best_len = list(current), current_len
    temp = float(start_temp)
    for _ in range(int(iterations)):
        i, j = sorted(rng.sample(range(n), 2))
        candidate = (
            current[:i] + list(reversed(current[i : j + 1])) + current[j + 1 :]
            if rng.random() < 0.5
            else current[:]
        )
        if candidate is current or candidate == current:
            a, b = rng.sample(range(n), 2)
            candidate = list(current)
            candidate[a], candidate[b] = candidate[b], candidate[a]
        cand_len = tour_length(candidate, dist)
        delta = cand_len - current_len
        if delta <= 0 or rng.random() < math.exp(-delta / max(temp, 1e-12)):
            current, current_len = candidate, cand_len
            if cand_len < best_len:
                best, best_len = list(candidate), cand_len
        temp *= cooling
    return best


def solve_tsp(points, method="annealing", seed=42):
    dist = distance_matrix(points)
    if method == "nearest":
        tour = nearest_neighbor(dist)
    elif method == "two_opt":
        tour = two_opt(nearest_neighbor(dist), dist)
    elif method == "annealing":
        tour = simulated_annealing(dist, seed=seed)
        tour = two_opt(tour, dist)
    else:
        raise ValueError(f"unknown TSP method: {method}")
    return {
        "tour": tour,
        "length": tour_length(tour, dist) if tour else 0.0,
        "points": len(points or []),
    }
