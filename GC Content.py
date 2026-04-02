import matplotlib
matplotlib.use('TkAgg')  # Fix for PyCharm or Tk backend issues

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Use first 5 sheets
sheets = xls.sheet_names[:5]

# Store data and labels
data = []
labels = []

# Loop through sheets and collect data from column M
for sheet in sheets:
    df = pd.read_excel(xls, sheet_name=sheet)
    if df.shape[1] >= 13:  # Ensure column M exists
        col_m = pd.to_numeric(df.iloc[:, 12], errors='coerce').dropna()
        if len(col_m) > 0:
            data.append(col_m)
            labels.append(sheet)
        else:
            print(f"{sheet}: No valid data in column M")
    else:
        print(f"{sheet}: Column M missing")

# --- Create violin plot ---
plt.figure(figsize=(10, 6))

parts = plt.violinplot(data, showmeans=False, showmedians=True)

# Optional: set violin colors
for pc in parts['bodies']:
    pc.set_facecolor('#82c4ff')  # Light blue fill
    pc.set_alpha(0.6)

# Set x-axis labels
plt.xticks(range(1, len(labels) + 1), labels, rotation=45, ha='right')
plt.ylabel("GC Percentage")
plt.xlabel("Generative AI Used")

# Add n= for each violin above the plot
for i, col in enumerate(data):
    plt.text(i + 1, col.max() + 0.01, f"n={len(col)}", ha='center')

# --- Print descriptive statistics: Min, Q1, Median, Q3, Max ---
print("\nDescriptive Statistics (GC Percentage):\n")
for sheet_name, col in zip(labels, data):
    print(f"Sheet: {sheet_name}")
    print(f"  Min    = {col.min():.3f}")
    print(f"  Q1     = {np.percentile(col, 25):.3f}")
    print(f"  Median = {np.median(col):.3f}")
    print(f"  Q3     = {np.percentile(col, 75):.3f}")
    print(f"  Max    = {col.max():.3f}")
    print("-" * 40)

plt.tight_layout()
plt.show()

