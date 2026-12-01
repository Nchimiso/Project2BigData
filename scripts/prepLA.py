import pandas as pd
import numpy as np

cols = ["start_lat", "start_lon", "end_lat", "end_lon"]
files = [f"data/rawdata/LA/metro-trips-2023-q{q}.csv" for q in [1, 2, 3, 4]]

tables = [pd.read_csv(f, usecols=cols) for f in files]   # read only the 4 columns from each file
df = pd.concat(tables, ignore_index=True)                # stack the 4 tables into one
print("raw rows:", len(df))

df = df.dropna()                                         # drop rows with a missing value
print("after dropping missing:", len(df))
inside = (
    df["start_lat"].between(33.5, 34.5) & df["end_lat"].between(33.5, 34.5) &
    df["start_lon"].between(-118.8, -117.9) & df["end_lon"].between(-118.8, -117.9)
)
print("outside the LA box:", (~inside).sum())
df = df[inside]
print("after box filter:", len(df))

# drop trips that start and end at exactly the same point (no length, so no line segment)
same = (df["start_lat"] == df["end_lat"]) & (df["start_lon"] == df["end_lon"])
print("zero-length trips:", same.sum())
df = df[~same]
print("after dropping zero-length:", len(df))

R = 6371008.8   # Earth radius in meters
lat0 = pd.concat([df["start_lat"], df["end_lat"]]).mean()   # center point
lon0 = pd.concat([df["start_lon"], df["end_lon"]]).mean()
k = R * np.cos(np.radians(lat0))                             # meters per radian of longitude here

seg = pd.DataFrame({
    "x1": k * np.radians(df["start_lon"] - lon0),
    "y1": R * np.radians(df["start_lat"] - lat0),
    "x2": k * np.radians(df["end_lon"] - lon0),
    "y2": R * np.radians(df["end_lat"] - lat0),
})

# shift everything so the smallest x and y are 0
xmin = min(seg["x1"].min(), seg["x2"].min())
ymin = min(seg["y1"].min(), seg["y2"].min())
seg[["x1", "x2"]] -= xmin
seg[["y1", "y2"]] -= ymin

# sanity checks
print("width (m):", max(seg["x1"].max(), seg["x2"].max()))
print("height (m):", max(seg["y1"].max(), seg["y2"].max()))
length = np.hypot(seg["x2"] - seg["x1"], seg["y2"] - seg["y1"])
print("segment length (m): min", length.min(), "median", length.median(), "max", length.max())
print("x_start > x_end:", (seg["x1"] > seg["x2"]).sum())
print("exactly vertical (dx == 0):", ((seg["x2"] - seg["x1"]) == 0).sum())

swap = seg["x1"] > seg["x2"]
seg.loc[swap, ["x1", "y1", "x2", "y2"]] = seg.loc[swap, ["x2", "y2", "x1", "y1"]].to_numpy()
print("still x_start > x_end:", (seg["x1"] > seg["x2"]).sum())   # expect 0

def write_segments(seg, path):
    with open(path, "w") as f:
        f.write(f"{len(seg)}\n")                                   # line 1: number of segments
        seg.to_csv(f, sep=" ", header=False, index=False, float_format="%.2f")   # x1 y1 x2 y2, 2 decimals

write_segments(seg, "data/la_nofix.txt")        # as-is, still has 47 exactly vertical segments

fixed = seg.copy()
tiny = (fixed["x2"] - fixed["x1"]) < 0.05       # vertical or nearly vertical
print("widened:", tiny.sum())                    # expect 47
fixed.loc[tiny, "x2"] = fixed.loc[tiny, "x1"] + 0.05    # widen by 5 cm
write_segments(fixed, "data/la.txt")