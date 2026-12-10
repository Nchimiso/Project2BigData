# Reproducing LARGE: Big Data Visualization

## Project Overview

This project reproduces an experiment from the research paper on **LARGE**, a method for efficient visualization of large-scale trajectory datasets.

The goal is to investigate the trade-off between visualization accuracy and execution time by comparing an exact R-tree method against LARGE's approximate visualization method.

For this reproduction, we focus on Los Angeles bike-share trip data from 2023 Q1-Q4. Link: https://bikeshare.metro.net/about/data/ 

This project was recreated by Smitha and Nchimi with assistance from LLMs (Claude).

## Dataset

**Source:** LA Metro Bike Share

The dataset combines all four quarters of 2023:

- Q1 2023
- Q2 2023
- Q3 2023
- Q4 2023

The four quarterly CSV files are combined and preprocessed into a single trajectory dataset.

### Data Preprocessing

The preprocessing script (`scripts/prepLA.py`) performs the following operations:

1. Combines the four quarterly datasets.
2. Removes records with missing values.
3. Filters trips outside the Los Angeles geographical boundaries.
4. Removes zero-length trips.
5. Converts latitude and longitude into projected coordinates measured in metres.
6. Shifts coordinates to nonnegative values.
7. Adjusts vertical or nearly vertical segments for compatibility with the implementation.

**Final dataset:** 358,572 bike trips after preprocessing.

Each trip is represented as a line segment connecting its starting and ending coordinates.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- C++
- Git and GitHub
- Ubuntu on Windows Subsystem for Linux (WSL)

## Project Structure

```text
Project2BigData/
│
├── data/
│   ├── rawdata/
│   │   └── LA/
│   │       ├── metro-trips-2023-q1.csv
│   │       ├── metro-trips-2023-q2.csv
│   │       ├── metro-trips-2023-q3.csv
│   │       └── metro-trips-2023-q4.csv
│   └── la.txt
│
├── scripts/
│   ├── prepLA.py
│   ├── diffcheck.py
│   └── graphmaker.py
│
├── third_party/
│   └── LARGE/
│       └── Code/
│
├── build/
│   └── main
│
├── work/
│   ├── la_rtree.txt
│   ├── la_large_eps005.txt
│   ├── la_large_eps010.txt
│   ├── la_large_eps015.txt
│   ├── la_large_eps020.txt
│   ├── la_mse_results.csv
│   └── la_figure21_LA.png
│
└── README.md
```

## Setup Instructions

The following instructions assume Ubuntu running through WSL.

### 1. Clone the repository

```bash
git clone https://github.com/Nchimiso/Project2BigData.git
cd Project2BigData
```

### 2. Create and activate a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install numpy pandas matplotlib
```

### 4. Prepare the dataset

Place the four LA Metro Bike Share quarterly CSV files inside:

```text
data/rawdata/LA/
```

Then run:

```bash
python scripts/prepLA.py
```

This generates the processed dataset:

```text
data/la.txt
```

## Running the Experiments

### 1. Compile LARGE

From the project root, compile the C++ implementation:

```bash
g++ -O3 -w third_party/LARGE/Code/*.cpp -o build/main
```

### 2. Generate the exact reference visualization

The R-tree method is used as the exact reference for comparison.

```bash
./build/main data/la.txt work/la_rtree.txt 3 320 240 1000 0.1
```

### 3. Run LARGE with different epsilon values

The approximate LARGE method is executed using four epsilon values:

**Epsilon = 0.05**

```bash
./build/main data/la.txt work/la_large_eps005.txt 4 320 240 1000 0.05
```

**Epsilon = 0.10**

```bash
./build/main data/la.txt work/la_large_eps010.txt 4 320 240 1000 0.10
```

**Epsilon = 0.15**

```bash
./build/main data/la.txt work/la_large_eps015.txt 4 320 240 1000 0.15
```

**Epsilon = 0.20**

```bash
./build/main data/la.txt work/la_large_eps020.txt 4 320 240 1000 0.20
```

The experiments use a 320 × 240 canvas and a bandwidth of 1000 metres.

## Accuracy Evaluation

The script `scripts/diffcheck.py` compares the approximate LARGE outputs against the exact R-tree reference.

The evaluation performs the following operations:

1. Loads the exact R-tree output.
2. Loads each LARGE output.
3. Checks that both outputs use the same grid coordinates.
4. Compares the corresponding pixel values.
5. Calculates Mean Squared Error (MSE), RMSE, and maximum absolute error.
6. Saves the comparison results to a CSV file.

Run:

```bash
python scripts/diffcheck.py
```

Output:

```text
work/la_mse_results.csv
```

A lower MSE indicates that the approximate visualization is closer to the exact reference.

## Visualization

The script `graphmaker.py` uses Pandas and Matplotlib to visualize the accuracy results.

Run:

```bash
python graphmaker.py
```

The generated graph compares epsilon against Mean Squared Error.

Output:

```text
work/la_figure21_LA.png
```

The graph can be opened directly from VS Code or Windows Explorer.

## Experimental Results

The following execution times were observed during the experiments:

| Epsilon | Execution Time (seconds) |
|---:|---:|
| 0.05 | 20.92 |
| 0.10 | 18.43 |
| 0.15 | 9.77 |
| 0.20 | 4.43 |

The results show that increasing epsilon generally reduces execution time while increasing the difference between the approximate LARGE output and the exact R-tree reference.

This demonstrates the trade-off between visualization accuracy and performance.

## Comparison with the Original Paper

The original LARGE paper evaluates its approach using trajectory datasets from four cities:

- Los Angeles
- San Francisco
- Chicago
- Beijing

This reproduction focuses on one dataset: LA Metro Bike Share trips from all four quarters of 2023.

Although both experiments use Los Angeles trajectory data, this project uses an independently sourced dataset rather than the authors' original Los Angeles dataset.

Therefore, this project reproduces the experimental approach on a different dataset rather than reproducing all of the original paper's datasets and results.

## Future Work

- Evaluate LARGE using additional trajectory datasets.
- Compare results across different canvas sizes and bandwidth values.
- Investigate additional accuracy and performance metrics.
- Compare the reproduced results with the original paper's reported results.

## References

Original research paper:

**LARGE – Efficient Visualization of Large-Scale Trajectory Data.**

Implementation repository:

[Project2BigData – GitHub](https://github.com/Nchimiso/Project2BigData)
