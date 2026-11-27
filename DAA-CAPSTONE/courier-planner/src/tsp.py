def nearest_neighbor(dist_matrix, start, stops):
    unvisited = set(stops) - {start}
    route = [start]
    total = 0.0
    cur = start
    while unvisited:
        nxt = min(unvisited, key=lambda v: dist_matrix[cur][v])
        total += dist_matrix[cur][nxt]
        route.append(nxt)
        unvisited.remove(nxt)
        cur = nxt
    if route[-1] != start:
        total += dist_matrix[route[-1]][start]
        route.append(start)
    return route, total

def two_opt(route, dist_matrix, max_passes=50):
    if len(route) < 4:
        return route, sum(dist_matrix[route[i]][route[i + 1]] for i in range(len(route) - 1))
    best = route[:]
    improved = True
    passes = 0
    while improved and passes < max_passes:
        improved = False
        passes += 1
        for i in range(1, len(best) - 2):
            for j in range(i + 1, len(best) - 1):
                a, b = best[i - 1], best[i]
                c, d = best[j], best[j + 1] if j + 1 < len(best) else best[0]
                delta = (dist_matrix[a][c] + dist_matrix[b][d]) - (dist_matrix[a][b] + dist_matrix[c][d])
                if delta < -1e-9:
                    best[i:j + 1] = reversed(best[i:j + 1])
                    improved = True
    total = sum(dist_matrix[best[i]][best[i + 1]] for i in range(len(best) - 1))
    return best, total


def build_route(dist_matrix, depot, stops, use_2opt=True):
    route, total = nearest_neighbor(dist_matrix, depot, stops)
    if use_2opt and len(route) > 3:
        route, total = two_opt(route, dist_matrix)
    return route, total