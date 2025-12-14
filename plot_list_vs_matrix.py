import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("results.csv")    # результати

densities = sorted(df["density"].unique())    # усі щільності

for density_sel in densities:
    sub = df[df["density"] == density_sel]      # дані для поточної щільності
    n_values = sorted(sub["n"].unique())        # розміри графа

    means_list = sub.groupby("n")["time_list_ms"].mean().reindex(n_values, fill_value=0)  # для списку
    means_matrix = sub.groupby("n")["time_matrix_ms"].mean().reindex(n_values, fill_value=0)  # для матриці

    x = np.arange(len(n_values))
    width = 0.35  # ширина

    plt.figure(figsize=(13, 7))
    bars1 = plt.bar(x - width / 2, means_list, width=width, color='tab:blue', label='Adjacency List')      # список
    bars2 = plt.bar(x + width / 2, means_matrix, width=width, color='tab:orange', label='Adjacency Matrix') # матриця

    # числа над стовпчиками (для списку)
    for bar in bars1:
        height = bar.get_height()
        plt.annotate(f"{height:.3f}",
                     xy=(bar.get_x() + bar.get_width()/2, height),
                     xytext=(-7, 2), textcoords="offset points",
                     ha='center', va='bottom', fontsize=9, color='tab:blue', fontweight='bold')

    # числа над стовпчиками (для матриці)
    for bar in bars2:
        height = bar.get_height()
        plt.annotate(f"{height:.3f}",
                     xy=(bar.get_x() + bar.get_width()/2, height),
                     xytext=(7, 2), textcoords="offset points",
                     ha='center', va='bottom', fontsize=9, color='tab:orange', fontweight='bold')

    plt.xticks(x, n_values)   # підписи по X
    plt.xlabel("Number of vertices (n)", fontsize=13)  # X
    plt.ylabel("Avg. execution time [ms]", fontsize=13)  # Y
    plt.title(f"Bellman-Ford List vs. Matrix\nDensity δ = {density_sel}", fontsize=15, fontweight='bold')  # заголовок
    plt.legend()
    plt.grid(axis='y', linestyle=':', alpha=0.7)
    plt.tight_layout()

    fname = f"bars_list_vs_matrix_density_{density_sel}.png"
    plt.savefig(fname, dpi=210)   # зберегти
    plt.close()  # очистили

print("All density bar charts saved.")  # готово