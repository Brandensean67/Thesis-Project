import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Choose first 5 sheets
sheets = xls.sheet_names[:5]

# Create 2x3 grid
fig, axes = plt.subplots(2, 3, figsize=(15, 10), sharey=True)
axes = axes.flatten()

# Loop through sheets
for i, (ax, sheet) in enumerate(zip(axes, sheets)):
    df = pd.read_excel(xls, sheet_name=sheet)

    # Extract column D (4th column)
    col_d = pd.to_numeric(df.iloc[:, 3], errors="coerce").dropna()

    if len(col_d) > 0:
        ax.boxplot(col_d)

        # Compute stats
        min_val = np.min(col_d)
        median_val = np.median(col_d)
        max_val = np.max(col_d)

        # 🔹 Create stats text with Max on top, Min at bottom
        stats_text = f"Max: {max_val:.2f}\nMedian: {median_val:.2f}\nMin: {min_val:.2f}"

        # Place the stats box slightly to the right of the boxplot
        ax.text(
            x=1.15,  # 1 = box position; 1.15 = offset
            y=np.median([min_val, median_val, max_val]),  # vertically centered
            s=stats_text,
            fontsize=9,
            va='center',
            ha='left',
            bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgrey', alpha=0.4)
        )

    ax.set_title(sheet)
    ax.set_xticks([])  # Hide x-axis ticks
    ax.grid(True, linestyle='--', alpha=0.6)

# Hide unused subplot (6th)
for j in range(len(sheets), len(axes)):
    axes[j].set_visible(False)

# Shared y-axis label (moved left)
fig.supylabel("Sequence Length (Bp)", x=0.01)

# Apply layout first
plt.tight_layout()

# Center bottom row (for 5 plots)
if len(sheets) == 5:
    top_pos = axes[0].get_position()
    width = top_pos.width
    height = top_pos.height
    y_pos = axes[3].get_position().y0

    axes[3].set_position([0.25 - width/2, y_pos, width, height])
    axes[4].set_position([0.75 - width/2, y_pos, width, height])

plt.show()
