import matplotlib
matplotlib.use('TkAgg')

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Use first 5 sheets
sheets = xls.sheet_names[:5]

# Labels for columns I-L
box_labels = ['A', 'T', 'G', 'C']

# Create 2x3 grid
fig, axes = plt.subplots(2, 3, figsize=(15, 10), sharey=True)
axes = axes.flatten()

# Plot each sheet
for i, (ax, sheet) in enumerate(zip(axes, sheets)):
    df = pd.read_excel(xls, sheet_name=sheet)

    if df.shape[1] >= 12:
        cols = df.iloc[:, 8:12]

        numeric_data = []
        valid_labels = []

        for col, label in zip(cols.columns, box_labels):
            data = pd.to_numeric(cols[col], errors='coerce').dropna()
            if len(data) > 0:
                numeric_data.append(data)
                valid_labels.append(label)

        if numeric_data:
            ax.boxplot(numeric_data)
            ax.set_xticklabels(valid_labels)

            # 🔹 Add min / median / max at correct positions
            for j, data in enumerate(numeric_data):
                x_pos = j + 1

                min_val = np.min(data)
                median_val = np.median(data)
                max_val = np.max(data)

                offset = 0.25

                ax.text(x_pos + offset, min_val, f"{min_val:.2f}", fontsize=8, va='center')
                ax.text(x_pos + offset, median_val, f"{median_val:.2f}", fontsize=8, va='center')
                ax.text(x_pos + offset, max_val, f"{max_val:.2f}", fontsize=8, va='center')

        ax.set_title(sheet)
        ax.grid(True, linestyle='--', alpha=0.6)
    else:
        ax.set_visible(False)

# Hide unused subplot (6th position)
for j in range(len(sheets), len(axes)):
    axes[j].set_visible(False)

# Shared Y label (moved left)
fig.supylabel("ATGC Percentage", x=0.01)

# Tight layout first
plt.tight_layout()

# 🔹 Center bottom row (ONLY if 5 plots)
if len(sheets) == 5:
    top_pos = axes[0].get_position()
    width = top_pos.width
    height = top_pos.height
    y_pos = axes[3].get_position().y0

    axes[3].set_position([0.25 - width/2, y_pos, width, height])
    axes[4].set_position([0.75 - width/2, y_pos, width, height])

# Show plot
plt.show()