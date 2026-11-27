import argparse
import json
import os
import sys
from src.sorting import sort_parcels
from src.knapsack import pack_parcels
from src.graph import build_adjacency, all_pairs_shortest, shortest_path_between
from src.tsp import build_route
from src.benchmark import benchmark_case, plot_runtime_chart

DATASETS = [
    ("data/parcels_small.json", 18),
    ("data/parcels_medium.json", 25),
    ("data/parcels_large.json", 50),
]
DEFAULT_GRAPH = "data/graph.json"
DEFAULT_DEPOT = "Depot"


def _load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _print_header(title):
    bar = "=" * 68
    print(f"\n{bar}\n{title}\n{bar}")


def run_pipeline(parcels, graph_dict, capacity, depot=DEFAULT_DEPOT, verbose=True):
    # ---- Phase 2a: Sorting
    sorted_parcels = sort_parcels(parcels)
    if verbose:
        _print_header("PHASE 2 — SORTED PARCELS (priority ↓, deadline ↑)")
        print(f"{'id':6} {'priority':>8} {'deadline':>20} {'weight':>7} {'value':>7} {'dest':>6}")
        for p in sorted_parcels:
            print(f"{p['id']:6} {p['priority']:>8} {p['deadline']:>20} "
                  f"{p['weight']:>7} {p['value']:>7} {p['destination']:>6}")

    # ---- Phase 2b: Knapsack
    plan, dp_table = pack_parcels(sorted_parcels, capacity)
    if verbose:
        _print_header(f"PHASE 2 — 0/1 KNAPSACK (capacity = {capacity} kg)")
        print(f"Best total value : {plan['best_value']}")
        print(f"Total weight     : {plan['total_weight']} kg")
        print(f"Selected {len(plan['selected'])} parcels:")
        for p in plan["selected"]:
            print(f"  - {p['id']}  weight={p['weight']:>4}  value={p['value']:>3}  dest={p['destination']}")

    # ---- Phase 3a: Graph + Dijkstra
    adj = build_adjacency(graph_dict)
    dist_matrix = all_pairs_shortest(adj)

    if verbose:
        _print_header("PHASE 3 — DIJKSTRA FROM DEPOT")
        for node, d in dist_matrix[depot].items():
            print(f"  Depot -> {node:<6} : {d}")

    # ---- Phase 3b: TSP route
    stops = {p["destination"] for p in plan["selected"]}
    route, length = build_route(dist_matrix, depot, stops)
    if verbose:
        _print_header("PHASE 3 — NEAREST-NEIGHBOR TSP ROUTE (+2-opt)")
        print("Route: " + " -> ".join(route))
        print(f"Total route length: {length}")

    return {
        "sorted": sorted_parcels,
        "plan": plan,
        "dist_matrix": dist_matrix,
        "route": route,
        "route_length": length,
    }


def main():
    parser = argparse.ArgumentParser(description="Courier Planning System")
    parser.add_argument("--data", default=None, help="Path to a single parcels JSON file")
    parser.add_argument("--graph", default=DEFAULT_GRAPH)
    parser.add_argument("--capacity", type=int, default=15)
    parser.add_argument("--all", action="store_true", help="Run the full 3-dataset benchmark")
    args = parser.parse_args()

    if not os.path.exists(args.graph):
        sys.exit(f"Graph file not found: {args.graph}")
    graph_dict = _load_json(args.graph)

    if args.data:
        parcels = _load_json(args.data)
        run_pipeline(parcels, graph_dict, args.capacity)
        return

    # Default: run all three datasets and produce a benchmark chart
    results = []
    for path, cap in DATASETS:
        if not os.path.exists(path):
            print(f"[skip] missing dataset {path}")
            continue
        parcels = _load_json(path)
        print(f"\n\n########## DATASET: {path}  (capacity={cap} kg) ##########")
        run_pipeline(parcels, graph_dict, cap)
        results.append(benchmark_case(parcels, graph_dict, cap))

    _print_header("PHASE 4 — BENCHMARK SUMMARY")
    print(f"{'dataset':<28}{'sort(ms)':>10}{'dp(ms)':>10}{'dijk(ms)':>10}"
          f"{'tsp(ms)':>10}{'total(ms)':>12}")
    for r in results:
        t = r["timings"]
        print(f"{str(r['n_parcels']) + ' parcels':<28}"
              f"{t['sort']*1000:>10.3f}{t['knapsack']*1000:>10.3f}"
              f"{t['dijkstra_all_pairs']*1000:>10.3f}{t['tsp']*1000:>10.3f}"
              f"{t['total']*1000:>12.3f}")

    if results:
        path = plot_runtime_chart(results, "screenshots/runtime_chart.png")
        print(f"\nRuntime chart saved to: {path}")


if __name__ == "__main__":
    main()