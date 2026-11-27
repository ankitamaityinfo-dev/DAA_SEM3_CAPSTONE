# 📦 Courier Planning System

An integrated Python prototype that simulates an intelligent courier planning system by combining **merge sort**, **0/1 knapsack dynamic programming**, **Dijkstra's shortest path**, and **Nearest-Neighbor TSP (with 2-opt refinement)**.

**Mapped COs:** CO1, CO2, CO3, CO4
**Total Marks:** 100 → scaled to 10
**Submission Mode:** File upload / GitHub link

---

## 📑 Table of Contents

1. [Features](#-features)
2. [Quick Start](#-quick-start)
3. [Run Options](#-run-options)
4. [Project Layout](#-project-layout)
5. [Pipeline Flow](#-pipeline-flow)
6. [Data Formats](#-data-formats)
7. [Algorithm Details](#-algorithm-details)
8. [Complexity Analysis](#-complexity-analysis)
9. [Sample Output](#-sample-output)
10. [Benchmark & Runtime Chart](#-benchmark--runtime-chart)
11. [Phase-by-Phase Mapping](#-phase-by-phase-mapping)

---

## ✨ Features

- **Merge-sort prioritisation** of parcels by priority (descending), then deadline (ascending), then ID.
- **0/1 knapsack DP** that selects the optimal parcel set for a single trip under a vehicle capacity constraint.
- **All-pairs Dijkstra** to build a complete shortest-path distance matrix from the depot.
- **Nearest-Neighbor TSP** route construction with **2-opt local improvement**.
- **Runtime benchmarking** across three dataset sizes with an auto-generated bar chart.
- **Zero-config demo** — runs immediately after `pip install -r requirements.txt`.

---

## ⚡ Quick Start

```bash
# 1. install dependencies
pip install -r requirements.txt

# 2. run the full pipeline + benchmark
python main.py
```

You will see Phase 2 (sort + knapsack), Phase 3 (Dijkstra + route), Phase 4 (benchmark table) output, and a chart at `docs/runtime_chart.png`.

---

## 🚀 Run Options

| Command | Description |
|---|---|
| `python main.py` | Runs all three datasets and generates the benchmark chart |
| `python main.py --data data/parcels_small.json` | Run a single dataset |
| `python main.py --capacity 20` | Custom knapsack capacity (kg) |
| `python main.py --graph data/graph.json` | Custom graph file |
| `python main.py --all` | Explicit benchmark mode (same as default) |

**Full flag reference:**

| Flag | Type | Default | Description |
|---|---|---|---|
| `--data` | path | *(all 3 datasets)* | Parcels JSON file |
| `--graph` | path | `data/graph.json` | Graph JSON file |
| `--capacity` | int | `15` | Knapsack capacity (kg) |
| `--all` | flag | off | Benchmark all datasets |

---

## 📂 Project Layout

```
courier-planner/
├── main.py                  # Entry point
├── requirements.txt         # matplotlib>=3.5
├── README.md                # This file
├── PROJECT_GUIDE.md         # Full submission report
├── src/
│   ├── __init__.py          # Makes 'src' a package (REQUIRED)
│   ├── sorting.py           # Merge sort
│   ├── knapsack.py          # 0/1 DP knapsack
│   ├── graph.py             # Dijkstra + adjacency
│   ├── tsp.py               # NN-TSP + 2-opt
│   └── benchmark.py         # Timing + chart generation
├── data/
│   ├── graph.json           # 8 nodes, 15 edges
│   ├── parcels_small.json   # 7 parcels
│   ├── parcels_medium.json  # 20 parcels
│   └── parcels_large.json   # 40 parcels
├── docs/
│   ├── design.md            # Design document
│   └── runtime_chart.png    # Auto-generated
└── screenshots/             # Console traces + evidence
```

> ⚠️ **`src/__init__.py` is mandatory** — create it as an empty file so `from src.xxx import yyy` works.

---

## 🔄 Pipeline Flow

```
┌─────────────┐
│ Parcels     │
└──────┬──────┘
       │
       ▼
┌──────────────────┐
│ Merge Sort       │  priority ↓, deadline ↑, id ↑
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ 0/1 Knapsack DP  │  capacity = vehicle kg
└──────┬───────────┘
       │ selected parcels
       ▼
┌──────────────────┐
│ Dijkstra All-Pairs│  distance matrix
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ NN-TSP + 2-opt   │  ordered route
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Route + Length   │  Depot → … → Depot
└──────────────────┘
```

---

## 📊 Data Formats

### Parcels (`data/parcels_*.json`)

```json
[
  {
    "id": "P001",
    "weight": 2.0,
    "value": 40,
    "priority": 5,
    "deadline": "2026-11-24 09:00",
    "destination": "A"
  }
]
```

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Unique parcel identifier |
| `weight` | float (kg) | Knapsack cost |
| `value` | int | Profit / priority score |
| `priority` | int (1–5) | Higher = more urgent |
| `deadline` | string | `YYYY-MM-DD HH:MM` |
| `destination` | string | Graph node |

### Graph (`data/graph.json`)

```json
{
  "nodes": ["Depot", "A", "B", "C", "D", "E", "F", "G"],
  "edges": [
    ["Depot", "A", 4],
    ["Depot", "B", 3],
    ["Depot", "C", 7]
  ]
}
```

Undirected, positive integer weights, `[u, v, w]` triple format.

---

## 🧠 Algorithm Details

### 1. Merge Sort (`src/sorting.py`)
- **Key:** `(-priority, deadline, id)`
- **Stable**, guarantees parcels with equal priority/deadline keep input order.
- Recursive divide-and-conquer.

### 2. 0/1 Knapsack DP (`src/knapsack.py`)
- Weights rounded to integers via `int(round(w))`.
- DP table `dp[i][c]` = best value using first `i` parcels with capacity `c`.
- Backtrack recovers the **selected parcel list**.

### 3. Dijkstra All-Pairs (`src/graph.py`)
- Binary-heap implementation via `heapq`.
- Runs from every node in the graph to fill a `dist_matrix` for the TSP step.

### 4. Nearest-Neighbor TSP (`src/tsp.py`)
- Starts at depot, repeatedly visits the closest unvisited stop.
- Returns to depot at the end.
- **2-opt** refinement reverses segments whenever it strictly shortens the route.

---

## ⏱ Complexity Analysis

| Step | Complexity | Notes |
|---|---|---|
| Merge sort | `O(n log n)` | Stable |
| Knapsack DP | `O(n · W)` | Pseudo-polynomial |
| Dijkstra (single) | `O((V + E) log V)` | Binary heap |
| All-pairs Dijkstra | `O(V · (V + E) log V)` | V source runs |
| NN-TSP | `O(k²)` | k = stops |
| 2-opt | `O(k²)` per pass | ≤ 50 passes |

---

## 📋 Sample Output

```
########## DATASET: data/parcels_small.json  (capacity=10 kg) ##########

====================================================================
PHASE 2 — SORTED PARCELS (priority ↓, deadline ↑)
====================================================================
id     priority             deadline  weight   value   dest
P004          5  2026-11-24 08:00      4.0      70      D
P001          5  2026-11-24 09:00      2.0      40      A
P002          4  2026-11-24 12:00      3.5      55      B
...

====================================================================
PHASE 2 — 0/1 KNAPSACK (capacity = 10 kg)
====================================================================
Best total value : 225
Total weight     : 10.0 kg
Selected 4 parcels:
  - P004  weight= 4.0  value= 70  dest=D
  - P001  weight= 2.0  value= 40  dest=A
  ...

====================================================================
PHASE 3 — DIJKSTRA FROM DEPOT
====================================================================
  Depot -> Depot  : 0
  Depot -> A      : 4
  Depot -> B      : 3
  Depot -> C      : 6
  ...

====================================================================
PHASE 3 — NEAREST-NEIGHBOR TSP ROUTE (+2-opt)
====================================================================
Route: Depot -> B -> A -> D -> F -> Depot
Total route length: 26
```

> Save your own run's console output to `screenshots/console_output.txt` as Phase 5 evidence.

---

## 📈 Benchmark & Runtime Chart

After `python main.py`:

```
====================================================================
PHASE 4 — BENCHMARK SUMMARY
====================================================================
dataset                       sort(ms)    dp(ms)  dijk(ms)   tsp(ms)   total(ms)
7 parcels                        0.041     0.118     0.065     0.022       0.246
20 parcels                       0.132     0.498     0.074     0.029       0.733
40 parcels                       0.281     1.867     0.079     0.038       2.265

Runtime chart saved to: docs/runtime_chart.png
```

**Interpretation:**
- **Sort** → `O(n log n)` scaling visible.
- **DP** → dominant cost as `n · W` grows.
- **Dijkstra** → flat across datasets (graph size is fixed).
- **TSP** → grows slowly, bounded by unique destinations.
- **Total** → dominated by DP at larger `n`.

Chart saved to `docs/runtime_chart.png`.

---

## 🎯 Phase-by-Phase Mapping

| Phase | Title | Evidence |
|---|---|---|
| **1** | Problem Design & Planning | `docs/design.md`, Section “Pipeline Flow” in this README |
| **2** | Package Prioritisation & Box Filling | `src/sorting.py`, `src/knapsack.py`, console Phase 2 output |
| **3** | Route Maker & Graph Processing | `src/graph.py`, `src/tsp.py`, console Phase 3 output |
| **4** | Performance Testing & Optimization | `src/benchmark.py`, `docs/runtime_chart.png`, benchmark table |
| **5** | Final Report & Demonstration | `README.md`, `PROJECT_GUIDE.md`, `screenshots/` |

---