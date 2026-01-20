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

    # Ensure there is at least column M
    if df.shape[1] >= 13:
        col_m = pd.to_numeric(df.iloc[:, 12], errors='coerce').dropna()  # Column M
        ax.violinplot(col_m, showmeans=True)
        ax.set_title(sheet)
        ax.set_xticks([1])
        ax.set_xticklabels(['GC Percentage'])
    else:
        ax.set_visible(False)  # Hide subplot if column M is missing

# Shared y-axis label
fig.supylabel("")

plt.tight_layout()
plt.show()
