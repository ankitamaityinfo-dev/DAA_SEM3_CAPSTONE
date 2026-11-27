import time
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .sorting import sort_parcels
from .knapsack import pack_parcels
from .graph import build_adjacency, all_pairs_shortest
from .tsp import build_route


def _time(fn, *args, **kwargs):
    start = time.perf_counter()
    result = fn(*args, **kwargs)
    return time.perf_counter() - start, result

def benchmark_case(parcels, graph_dict, capacity=15, depot="Depot"):
    timings = {}
    t, sorted_parcels = _time(sort_parcels, parcels)
    timings["sort"] = t
    t, (plan, _dp) = _time(pack_parcels, sorted_parcels, capacity)
    timings["knapsack"] = t
    selected = plan["selected"]
    adj = build_adjacency(graph_dict)
    t, dist_matrix = _time(all_pairs_shortest, adj)
    timings["dijkstra_all_pairs"] = t
    stops = {p["destination"] for p in selected} | {depot}
    t, (route, length) = _time(build_route, dist_matrix, depot, stops - {depot})
    timings["tsp"] = t
    timings["total"] = sum(timings.values())
    return {
        "timings": timings,
        "n_parcels": len(parcels),
        "n_selected": len(selected),
        "route": route,
        "route_length": length,
        "plan": plan,
    }

def plot_runtime_chart(results, out_path="docs/runtime_chart.png"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    labels = [f"{r['n_parcels']} parcels" for r in results]
    steps = ["sort", "knapsack", "dijkstra_all_pairs", "tsp"]
    x = range(len(results))
    bar_w = 0.8 / (len(steps) + 1)
    fig, ax = plt.subplots(figsize=(9, 5))
    for i, step in enumerate(steps):
        vals = [r["timings"][step] * 1000 for r in results] 
        ax.bar([xi + i * bar_w for xi in x], vals, width=bar_w, label=step)

    totals = [r["timings"]["total"] * 1000 for r in results]
    ax.bar([xi + len(steps) * bar_w for xi in x], totals,
           width=bar_w, label="total", color="black", alpha=0.6)

    ax.set_xticks([xi + 2 * bar_w for xi in x])
    ax.set_xticklabels(labels)
    ax.set_ylabel("Runtime (ms)")
    ax.set_title("Courier Planner — Runtime by Pipeline Step")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_path, dpi=140)
    plt.close(fig)
    return out_path