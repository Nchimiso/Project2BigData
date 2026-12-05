from pathlib import Path
import csv
import numpy as np

# These are our project folders
PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORK_DIR = PROJECT_ROOT / "work"

# this extractes the R-tree output from the work directory
REFERENCE_FILE = WORK_DIR / "la_rtree.txt"

# these are the various LARGE outputs for each epsilon
LARGE_FILES = {
    0.05: WORK_DIR / "la_large_eps005.txt",
    0.10: WORK_DIR / "la_large_eps010.txt",
    0.15: WORK_DIR / "la_large_eps015.txt",
    0.20: WORK_DIR / "la_large_eps020.txt"
}

# Experiment settings
BANDWIDTH = 1000.0
NORMALIZATION_AREA = np.pi * BANDWIDTH**2

# CSV output for MATLAB
RESULTS_FILE = WORK_DIR / "la_mse_results.csv"


def load_output(filename):

    if not filename.exists():
        raise FileNotFoundError(f"Missing file: {filename}")

    data = np.loadtxt(filename)

    if data.ndim != 2 or data.shape[1] != 3:
        raise ValueError(f"Unexpected output format: {filename}")

    return data


def main():

    print("LARGE accuracy comparison against R-tree")
    print("----------------------------------------")

    # Load exact R-tree result
    reference = load_output(REFERENCE_FILE)

    # Convert accumulated segment lengths to line density
    reference_density = reference[:, 2] / NORMALIZATION_AREA

    results = []

    for epsilon, filename in LARGE_FILES.items():

        result = load_output(filename)

        # Check dimensions
        if result.shape != reference.shape:
            raise ValueError(
                f"Output dimensions do not match: {filename}"
            )

        # Check grid coordinates
        same_grid = np.allclose(
            reference[:, :2],
            result[:, :2],
            rtol=0,
            atol=1e-8
        )

        if not same_grid:
            raise ValueError(
                f"Grid coordinates do not match for epsilon {epsilon}"
            )

        # Normalize LARGE result
        result_density = result[:, 2] / NORMALIZATION_AREA

        # Calculate pixel-by-pixel error
        difference = reference_density - result_density

        # Mean Squared Error
        mse = np.mean(difference**2)

        # Additional error measurements
        rmse = np.sqrt(mse)
        max_absolute_error = np.max(np.abs(difference))

        results.append({
            "epsilon": epsilon,
            "mse": mse,
            "rmse": rmse,
            "max_absolute_error": max_absolute_error
        })

        print(f"\nEpsilon: {epsilon}")
        print(f"  Same grid: {same_grid}")
        print(f"  MSE: {mse:.10g}")
        print(f"  RMSE: {rmse:.10g}")
        print(f"  Maximum absolute error: {max_absolute_error:.10g}")

    # Save results for MATLAB
    with open(RESULTS_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "epsilon",
                "mse",
                "rmse",
                "max_absolute_error"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n----------------------------------------")
    print(f"Results saved to: {RESULTS_FILE}")


if __name__ == "__main__":
    main()

