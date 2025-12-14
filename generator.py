import random
from graph import Graph

def generate_graph(n: int, density: float, weighted=True, w_min=-5, w_max=10, directed=True):
    g = Graph(n, directed=directed)  # новий граф

    if directed:
        # всі можливі орієнтовані ребра
        possible = [(u, v) for u in range(n) for v in range(n) if u != v]
    else:
        # всі можливі неорієнтовані ребра
        possible = [(u, v) for u in range(n) for v in range(u+1, n)]

    m_max = len(possible)
    m = int(round(density * m_max))  # скільки ребер беремо
    random.shuffle(possible)  # перемішали

    for (u, v) in possible[:m]:
        # вага ребра
        w = random.randint(w_min, w_max) if weighted else 1
        g.add_edge(u, v, w)

    return g  # граф готовий