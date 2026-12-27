
import re
import gzip
import os
import pandas as pd
from bisect import bisect_right

lib_path = "/content/sky130.lib"
gz_path = "/content/sky130_fd_sc_hd__tt_025C_1v80.lib.gz"

if not os.path.exists(lib_path):
    with gzip.open(gz_path, "rt") as f:
        lib = f.read()
else:
    with open(lib_path, "r") as f:
        lib = f.read()

cell_matches = list(re.finditer(
    r'\bcell\s*\("([^"]+)"\)\s*\{', lib
))

cell_positions = [m.start() for m in cell_matches]
all_rows = []

table_pattern = re.compile(
    r'cell_(rise|fall)\s*\("([^"]+)"\)\s*\{(.*?)\}',
    re.DOTALL
)

for match in table_pattern.finditer(lib):
    table = match.group(3)

    pos = bisect_right(cell_positions, match.start()) - 1
    if pos < 0:
        continue

    cell_name = cell_matches[pos].group(1)

    i1 = re.search(r'index_1\s*\("([^"]+)"\)', table)
    i2 = re.search(r'index_2\s*\("([^"]+)"\)', table)
    val_match = re.search(
        r'values\s*\((.*?)\)\s*;',
        table,
        re.DOTALL
    )

    if not (i1 and i2 and val_match):
        continue

    slews = [float(x) for x in i1.group(1).split(",")]
    loads = [float(x) for x in i2.group(1).split(",")]
    delay_rows = re.findall(r'"([^"]+)"', val_match.group(1))

    for i, row in enumerate(delay_rows):
        delays = [float(x) for x in row.split(",")]

        for j, delay in enumerate(delays):
            if i < len(slews) and j < len(loads):
                all_rows.append({
                    "cell": cell_name,
                    "slew": slews[i],
                    "load": loads[j],
                    "timing_type": match.group(1),
                    "delay": delay
                })

df = pd.DataFrame(all_rows)

df[["cell_type", "drive_strength"]] = (
    df["cell"].str.split("__", n=1).str[1]
    .str.rsplit("_", n=1, expand=True)
)

df.to_csv("/content/dataset.csv", index=False)

print("Dataset created successfully!")
print("Rows:", len(df))
print("Unique cells:", df["cell"].nunique())
print("Missing values:", df.isnull().sum().sum())
print(df["timing_type"].value_counts())
