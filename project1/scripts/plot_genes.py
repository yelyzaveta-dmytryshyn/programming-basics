import pandas as pd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("results/genes.csv")
sorted_length = df.sort_values("length", ascending=False)

fig, ax = plt.subplots()
ax.bar(df["gene"], df["length"])
ax.set_xlabel("Gene")
ax.set_ylabel("Length (bp)")
ax.set_title("Length of 8 human genes")
fig.savefig("results/gene_lengths.png", dpi=150, bbox_inches="tight")

print("Plot gene_lengths.png saved to results")
