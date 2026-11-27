import heapq


def build_adjacency(graph_dict, undirected=True):
    adj = {n: [] for n in graph_dict["nodes"]}
    for u, v, w in graph_dict["edges"]:
        adj[u].append((v, w))
        if undirected:
            adj[v].append((u, w))
    return adj


def dijkstra(adj, src):
    dist = {n: float("inf") for n in adj}
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def all_pairs_shortest(adj):
    return {src: dijkstra(adj, src) for src in adj}


def shortest_path_between(adj, src, dst):
    dist = {n: float("inf") for n in adj}
    prev = {n: None for n in adj}
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    if dist[dst] == float("inf"):
        return None, float("inf")
    path, cur = [], dst
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path, dist[dst]