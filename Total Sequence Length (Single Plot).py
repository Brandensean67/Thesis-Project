import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Choose sheets (first 5 sheets)
sheets = xls.sheet_names[:5]

# Store data and labels
data = []
labels = []

# Loop through sheets and collect data
for sheet in sheets:
    df = pd.read_excel(xls, sheet_name=sheet)

    # Extract column D (4th column)
    col_d = pd.to_numeric(df.iloc[:, 3], errors="coerce").dropna()

    if len(col_d) > 0:
        data.append(col_d)
        labels.append(sheet)
    else:
        print(f"{sheet}: No valid data in column D")

# -------------------------
# PRINT FIVE-NUMBER SUMMARY
# -------------------------
print("\nFive-number summary (per sheet):\n")

for label, dataset in zip(labels, data):
    min_val = np.min(dataset)
    q1 = np.percentile(dataset, 25)
    median = np.median(dataset)
    q3 = np.percentile(dataset, 75)
    max_val = np.max(dataset)

    print(f"{label}:")
    print(f"  Min     = {min_val:.2f}")
    print(f"  Q1      = {q1:.2f}")
    print(f"  Median  = {median:.2f}")
    print(f"  Q3      = {q3:.2f}")
    print(f"  Max     = {max_val:.2f}")
    print()

# -------------------------
# CREATE BOXPLOT
# -------------------------
plt.figure(figsize=(10, 6))

box = plt.boxplot(
    data,
    patch_artist=True,
    showmeans=False  # ensure no mean markers
)

# Apply grayscale colors (your preferred palette)
colors = ['#f7f7f7', '#cccccc', '#969696', '#525252', '#bdbdbd']
for patch, color in zip(box['boxes'], colors):
    patch.set_facecolor(color)

# Axis labels and ticks
plt.xticks(range(1, len(data) + 1), labels, rotation=45)
plt.ylabel("Sequence Length (Bp)")
plt.xlabel("Program Name")

# -------------------------
# ADD n= datapoints
# -------------------------
for i, dataset in enumerate(data):
    n = len(dataset)
    # place text slightly above the top whisker
    top = max(dataset)
    plt.text(i + 1, top + (0.05 * top), f"n={n}",
             ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.show()