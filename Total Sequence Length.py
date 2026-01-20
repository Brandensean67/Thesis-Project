import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt


# Path to Excel file
excel_file = "Generative AI Results.xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Choose sheets (first 5 sheets)
sheets = xls.sheet_names[:5]

# Create subplots (1 row, 5 columns)
fig, axes = plt.subplots(1, len(sheets), figsize=(4 * len(sheets), 5), sharey=True)

# Loop through sheets and plot
for ax, sheet in zip(axes, sheets):
    df = pd.read_excel(xls, sheet_name=sheet)

    # Extract column D (4th column)
    col_d = pd.to_numeric(df.iloc[:, 3], errors="coerce").dropna()

    ax.boxplot(col_d)
    ax.set_title(sheet)
    ax.set_xticks([])  # Hide x-axis ticks

# Shared y-axis label
fig.supylabel("")

plt.tight_layout()
plt.show()
