
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Find the project folder
PROJECT_ROOT = Path(__file__).resolve().parent

# Load the experiment results
results_file = PROJECT_ROOT / "work" / "la_mse_results.csv"


results = pd.read_csv(results_file)

# Sort results by epsilon
results = results.sort_values("epsilon")

# Plot
plt.figure(figsize=(9, 6))

# Exact R-tree reference
plt.plot(
    results["epsilon"],
    [0] * len(results),
    marker="x",
    linestyle="-",
    label="Exact (R-tree)"
)

# LARGE approximate results
plt.plot(
    results["epsilon"],
    results["mse"],

    marker="v",
    linestyle="-",
    label="LARGE"
)

# Labels and formatting
plt.xlabel("Relative error (epsilon)")
plt.ylabel("Mean squared error (MSE)")
plt.title("Los Angeles: Accuracy vs. Relative Error")

plt.xticks([0.05, 0.10, 0.15, 0.20])

plt.legend()

plt.grid(True)
plt.tight_layout()

#Save graph
output_file = PROJECT_ROOT / "work" / "la_figure21_LA.png"

plt.savefig(output_file, dpi=300)
#plt.show()

print(f"Graph saved to: {output_file}")

