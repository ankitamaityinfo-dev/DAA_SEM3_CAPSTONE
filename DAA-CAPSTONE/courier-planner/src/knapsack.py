def knapsack_01(parcels, capacity):
    n = len(parcels)
    weights = [int(round(p["weight"])) for p in parcels]
    values = [p["value"] for p in parcels]

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c and dp[i - 1][c - w] + v > dp[i][c]:
                dp[i][c] = dp[i - 1][c - w] + v
    selected = []
    c = capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            selected.append(parcels[i - 1])
            c -= weights[i - 1]
    selected.reverse()
    return dp[n][capacity], selected, dp


def pack_parcels(parcels, capacity=15):
    value, selected, dp = knapsack_01(parcels, capacity)
    total_weight = sum(p["weight"] for p in selected)
    plan = {
        "capacity": capacity,
        "best_value": value,
        "total_weight": round(total_weight, 2),
        "selected": selected,
    }
    return plan, dp
