from typing import List, Tuple
import math

INF = math.inf  # нескінченність

class Graph:
    def __init__(self, n: int, directed: bool = True):
        self.n = n
        self.directed = directed
        self.adj_list: List[List[Tuple[int, float]]] = [[] for _ in range(n)]  # список суміжності
        self.adj_matrix: List[List[float]] = [[INF]*n for _ in range(n)]  # матриця суміжності
        for i in range(n):
            self.adj_matrix[i][i] = 0.0   # петля = 0

    def add_edge(self, u: int, v: int, w: float):
        if u == v:
            return  # не додаємо петлі
        self.adj_list[u].append((v, w))
        self.adj_matrix[u][v] = min(self.adj_matrix[u][v], w)
        if not self.directed:
            self.adj_list[v].append((u, w))
            self.adj_matrix[v][u] = min(self.adj_matrix[v][u], w)

    def to_matrix(self):
        return self.adj_matrix  # повертає матрицю

    def to_list(self):
        return self.adj_list  # повертає список