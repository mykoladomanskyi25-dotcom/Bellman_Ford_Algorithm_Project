# Bellman–Ford on random directed graphs

How much time goes into finding shortest paths, and how much goes into preparing the edges? This Python project measures both on graphs of different sizes and densities. It also detects negative cycles reachable from vertex 0.

## Reading the results

Both runs use the same Bellman–Ford implementation on a list of edges. The timing boundaries differ, so the bars in the comparison plots need some context.

| Column in `results.csv` | What the timer covers |
| --- | --- |
| `time_list_ms` | Bellman–Ford after the adjacency list has been converted to edges |
| `time_conv_ms` | Scanning the adjacency matrix to extract edges |
| `time_bf_ms` | Bellman–Ford on the edges extracted from the matrix |
| `time_matrix_ms` | Matrix conversion plus the algorithm |

Compare `time_list_ms` with `time_bf_ms` to focus on algorithm runtime. Edge order can still affect the number of passes before early stopping. The bar charts compare `time_list_ms` with `time_matrix_ms`, so only the matrix bar includes conversion. A fair comparison of total runtime would also require timing the conversion from the adjacency list.

## Run the experiments

Use Python 3 in the repository root. The first script overwrites `results.csv`. Save a copy first if you want to keep earlier measurements.

```bash
python -m pip install numpy pandas matplotlib
python experiments.py
python plot.py
python plot_list_vs_matrix.py
```

To preview the plots with existing results, skip `python experiments.py` if `results.csv` is already present and includes the matrix timings.

The default run generates 2,100 graphs across 10 sizes (20 to 200 vertices), 7 densities (0.05 to 1.0), and 30 trials per combination. Each graph is shared by the two runs. Edge weights are random integers from −5 to 10. Graph generation is outside the timers. The generator has no fixed random seed, so new runs use different graphs.

## Files

- [graph.py](graph.py) stores both graph representations.
- [generator.py](generator.py) samples a fixed number of edges for each density.
- [bellman_ford.py](bellman_ford.py) computes distances and checks for reachable negative cycles.
- [experiments.py](experiments.py) controls the experiment settings and writes timings and cycle flags to `results.csv`.
- [plot.py](plot.py) plots mean runtime against graph size in `plot.png`.
- [plot_list_vs_matrix.py](plot_list_vs_matrix.py) saves a comparison chart for each density.

## AI assistance

AI tools helped with the code and plotting scaffolding. The original project report was written manually. This English README was prepared with AI assistance.
