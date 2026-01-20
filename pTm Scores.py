import matplotlib

matplotlib.use('TkAgg')  # Fix for PyCharm backend issues
import pandas as pd
import matplotlib.pyplot as plt

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Use first 5 sheets (adjust if needed)
sheets = xls.sheet_names[:5]

# Create subplots (1 row, 5 columns)
fig, axes = plt.subplots(1, len(sheets), figsize=(5 * len(sheets), 6), sharey=True)

# Loop through sheets and create violin plots
for ax, sheet in zip(axes, sheets):
    df = pd.read_excel(xls, sheet_name=sheet)

    # Set the subplot title (always)
    ax.set_title(sheet)

    # Ensure there is at least column N (index 13)
    if df.shape[1] >= 14:
        col_n = pd.to_numeric(df.iloc[:, 13], errors='coerce').dropna()

        if len(col_n) > 0:
            ax.violinplot(col_n, showmeans=True)
            ax.set_xticks([1])
            ax.set_xticklabels(['pTm Score'])
        else:
            # Empty data, show message
            ax.text(0.5, 0.5, 'No Data', ha='center', va='center', transform=ax.transAxes)
            ax.set_xticks([])

        # Always set y-axis limits
        ax.set_ylim(0, 1)
    else:
        # Column missing, show message
        ax.text(0.5, 0.5, 'No Data', ha='center', va='center', transform=ax.transAxes)
        ax.set_xticks([])
        ax.set_ylim(0, 1)

# Shared y-axis label
fig.supylabel("")

plt.tight_layout()
plt.show()