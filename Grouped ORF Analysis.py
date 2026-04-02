import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np
import os

# List of Excel files
excel_files = [
    "Claude_grouped_orfs.xlsx",
    "Gemini_grouped_orfs.xlsx",
    "Meta_grouped_orfs.xlsx",
    "SMS_grouped_orfs.xlsx",
    "ChatGPT-24_grouped_orfs.xlsx"
]

# Labels for plot
custom_labels = ["Claude", "Gemini", "Meta", "SMS", "ChatGPT-24"]

# Store results
all_data = []

# --- Load data ---
for file in excel_files:
    xls = pd.ExcelFile(file)
    file_counts = []

    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)

        # Skip invalid sheets
        if "ORF_Number" in df.columns:
            first_val = str(df["ORF_Number"].iloc[0]).strip().lower()
            if first_val == "none":
                continue

        count = len(df) - 1

        if count > 0:
            file_counts.append(count)

    if file_counts:
        all_data.append(file_counts)

# --- Create violin plot ---
fig, ax = plt.subplots(figsize=(10, 6))
positions = np.arange(1, len(all_data) + 1)

parts = ax.violinplot(
    all_data,
    positions=positions,
    widths=0.7,
    showmeans=False,
    showmedians=True,   # ✅ THIS adds the median line
    showextrema=True
)

# Style violins
for pc in parts['bodies']:
    pc.set_alpha(0.7)

# Optional: make median lines more visible
if 'cmedians' in parts:
    parts['cmedians'].set_linewidth(2)

# --- Print descriptive statistics ---
print("\nDescriptive Statistics:\n" + "-"*40)

for i, data in enumerate(all_data):
    min_val = np.min(data)
    q1 = np.percentile(data, 25)
    median = np.median(data)
    q3 = np.percentile(data, 75)
    max_val = np.max(data)

    print(f"{custom_labels[i]}:")
    print(f"  Min    = {min_val}")
    print(f"  Q1     = {round(q1, 2)}")
    print(f"  Median = {round(median, 2)}")
    print(f"  Q3     = {round(q3, 2)}")
    print(f"  Max    = {max_val}")
    print("-"*40)

# --- Labels and formatting ---
ax.set_xticks(positions)
ax.set_xticklabels(custom_labels, rotation=30)
ax.set_ylabel("Protein Sequences Produced")
ax.set_xlabel("Generative AI / Program Used")

plt.tight_layout()
plt.show()