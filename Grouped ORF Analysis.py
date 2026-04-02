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
    'ChatGPT-24_grouped_orfs.xlsx'
]

# Store results
all_data = []
labels = []
custom_labels = ["Claude", "Gemini", "Meta", "SMS", "ChatGPT-24"]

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
        labels.append(os.path.basename(file))

# --- Create ONE plot with only violins ---
fig, ax = plt.subplots(figsize=(10, 6))

positions = np.arange(1, len(all_data) + 1)

parts = ax.violinplot(
    all_data,
    positions=positions,
    widths=0.7,
    showmeans=True,     # optional
    showmedians=False,   # optional
    showextrema=True    # shows min/max lines
)

# Style violins (optional)
for pc in parts['bodies']:
    pc.set_alpha(0.7)

# --- Add min / median / max text annotations ---
for i, data in enumerate(all_data):
    min_val = np.min(data)
    mean_val = round(np.mean(data))
    max_val = np.max(data)

    x = positions[i]

    ax.text(x, min_val, f"{min_val}", ha='center', va='top', fontsize=8)
    ax.text(x, mean_val, f"{mean_val}", ha='center', va='bottom', fontsize=8)
    ax.text(x, max_val, f"{max_val}", ha='center', va='bottom', fontsize=8)

# Labels and formatting
ax.set_xticks(positions)
ax.set_xticklabels(custom_labels, rotation=30)
ax.set_ylabel("Protein Sequences Produced")
ax.set_xlabel("Generative AI / Program Used")

plt.tight_layout()
plt.show()