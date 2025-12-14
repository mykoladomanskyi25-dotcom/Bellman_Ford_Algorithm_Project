import time
import csv
import math
from generator import generate_graph
from bellman_ford import bellman_ford_list, edges_from_adj_list

INF = math.inf  # нескінченність

def matrix_to_edges(mat):
    n = len(mat)
    edges = []
    for u in range(n):
        for v in range(n):
            # якщо є ребро
            if u != v and mat[u][v] != INF:
                edges.append((u, v, mat[u][v]))
    return edges

def run_experiments(ns, densities, runs_per_point=30, directed=True, do_matrix=True):
    rows = []
    for n in ns:
        for d in densities:
            for rep in range(runs_per_point):
                g = generate_graph(n, d, directed=directed, weighted=True)  # робимо граф

                # список суміжності
                edges = edges_from_adj_list(g.to_list())
                t0 = time.perf_counter()
                dist, neg_cycle = bellman_ford_list(g.n, edges, source=0)
                t1 = time.perf_counter()
                time_list_ms = (t1 - t0) * 1000

                row = {
                    "n": n,
                    "density": d,
                    "rep": rep,
                    "time_list_ms": time_list_ms,
                    "neg_cycle": neg_cycle,
                }

                # матриця суміжності
                if do_matrix:
                    mat = g.to_matrix()
                    t_conv0 = time.perf_counter()
                    edges_m = matrix_to_edges(mat)
                    t_conv1 = time.perf_counter()
                    t_bf0 = time.perf_counter()
                    dist_m, neg_cycle_m = bellman_ford_list(g.n, edges_m, source=0)
                    t_bf1 = time.perf_counter()

                    row.update({
                        "time_conv_ms": (t_conv1 - t_conv0) * 1000,
                        "time_bf_ms": (t_bf1 - t_bf0) * 1000,
                        "time_matrix_ms": ((t_conv1 - t_conv0) + (t_bf1 - t_bf0)) * 1000,
                        "neg_cycle_matrix": neg_cycle_m,
                    })

                rows.append(row)  # додаємо результат

    # зберігаємо в файл
    with open("results.csv", "w", newline="") as f:
        fieldnames = rows[0].keys()
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print("Saved results.csv")

if __name__ == "__main__":
    ns = [20, 40, 60, 80, 100, 120, 140, 160, 180, 200]
    densities = [0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1]
    run_experiments(ns, densities, runs_per_point=30, directed=True, do_matrix=True)