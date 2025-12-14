import math
from typing import List, Tuple

INF = math.inf    # нескінченність (немає шляху)

def bellman_ford_list(n: int, edges: List[Tuple[int, int, float]], source: int):
    dist = [INF] * n        # поки нема шляху
    dist[source] = 0.0      # до себе 0

    for _ in range(n-1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break      # нічого не змінилося

    # перевіряємо, чи є негативний цикл
    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            return None, True   # є цикл

    return dist, False          # все добре

def edges_from_adj_list(adj_list):
    edges = []
    for u, nbrs in enumerate(adj_list):
        for v, w in nbrs:
            edges.append((u, v, w))
    return edges