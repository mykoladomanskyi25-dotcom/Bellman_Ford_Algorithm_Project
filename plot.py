import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")  # читаємо результати

has_matrix = "time_matrix_ms" in df.columns  # є матриця?

for d in sorted(df["density"].unique()):
    sub = df[df["density"] == d]  # беремо поточну щільність

    agg_list = sub.groupby("n")["time_list_ms"].mean().reset_index()  # середній час для списку
    plt.plot(agg_list["n"], agg_list["time_list_ms"], label=f"list, δ={d}")

    if has_matrix:
        agg_mat = sub.groupby("n")["time_matrix_ms"].mean().reset_index()  # середній час для матриці
        plt.plot(agg_mat["n"], agg_mat["time_matrix_ms"], linestyle="--", label=f"matrix, δ={d}")

plt.xlabel("n")  # кількість вершин
plt.ylabel("time (ms), Bellman-Ford")  # час
plt.legend()  # легенда
plt.grid(True)  # сітка
plt.tight_layout()  # все вміщується гарно
plt.savefig("plot.png", dpi=200)  # зберігаємо
plt.show()  # показати