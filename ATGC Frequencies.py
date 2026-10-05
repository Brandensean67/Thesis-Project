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

for i, (ax, sheet) in enumerate(zip(axes, sheets)):
    df = pd.read_excel(xls, sheet_name=sheet)

    if df.shape[1] >= 12:
        cols = df.iloc[:, 8:12]

        numeric_data = []
        valid_labels = []

        # Rows that have at least one valid number
        rows_with_data_mask = cols.apply(lambda row: row.apply(pd.to_numeric, errors='coerce').notna().any(), axis=1)
        n_rows_with_data = rows_with_data_mask.sum()

        for col, label in zip(cols.columns, box_labels):
            data = pd.to_numeric(cols[col], errors='coerce').dropna()
            if len(data) > 0:
                numeric_data.append(data)
                valid_labels.append(label)

        if numeric_data:
            # Boxplot
            ax.boxplot(numeric_data)
            ax.set_xticklabels(valid_labels)

            # Print summary statistics
            print(f"\nSheet: {sheet}")
            for label, data in zip(valid_labels, numeric_data):
                q1 = np.percentile(data, 25)
                median = np.median(data)
                q3 = np.percentile(data, 75)
                minimum = np.min(data)
                maximum = np.max(data)
                mean = np.mean(data)
                std_dev = np.std(data, ddof=1)
                n_points = len(data)

                print(
                    f"{label}: "
                    f"Min={minimum:.2f}, Q1={q1:.2f}, Median={median:.2f}, "
                    f"Q3={q3:.2f}, Max={maximum:.2f}, "
                    f"Mean={mean:.2f}, SD={std_dev:.2f}, n={n_points}"
                )

            # Ensure space below x-axis
            y_min = min([np.min(d) for d in numeric_data])
            y_max = max([np.max(d) for d in numeric_data])
            buffer = 0.1 * (y_max - y_min)
            ax.set_ylim(y_min - 2*buffer, y_max + buffer)

            # Place n= at bottom center of subplot
            ax.text(0.5*(len(numeric_data)+1), y_min - buffer, f"n={n_rows_with_data}",
                    fontsize=10, ha='center', va='top', fontweight='bold')

        ax.set_title(sheet)
        ax.grid(True, linestyle='--', alpha=0.6)
    else:
        ax.set_visible(False)

# Hide unused subplot
for j in range(len(sheets), len(axes)):
    axes[j].set_visible(False)

# Shared Y label
fig.supylabel("ATGC Percentage", x=0.01)

# Tight layout
plt.tight_layout()

# Center bottom row
if len(sheets) == 5:
    top_pos = axes[0].get_position()
    width = top_pos.width
    height = top_pos.height
    y_pos = axes[3].get_position().y0

    axes[3].set_position([0.25 - width/2, y_pos, width, height])
    axes[4].set_position([0.75 - width/2, y_pos, width, height])

plt.show()