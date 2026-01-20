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

# Boxplot labels for columns E-H
box_labels = ['A', 'T', 'G', 'C']

# Create subplots (1 row, 5 columns)
fig, axes = plt.subplots(1, len(sheets), figsize=(5 * len(sheets), 6), sharey=True)

# Loop through sheets and plot columns E-H
for ax, sheet in zip(axes, sheets):
    df = pd.read_excel(xls, sheet_name=sheet)

    # Ensure there are at least columns E-H
    if df.shape[1] >= 12:
        cols = df.iloc[:, 8:12]  # Columns E=4, F=5, G=6, H=7
        # Convert to numeric and drop non-numeric values
        numeric_data = [pd.to_numeric(cols[col], errors='coerce').dropna() for col in cols.columns]

        ax.boxplot(numeric_data)
        ax.set_title(sheet)
        ax.set_xticklabels(box_labels)  # Use A, T, G, C as labels
    else:
        ax.set_visible(False)  # Hide subplot if not enough columns

# Shared y-axis label
fig.supylabel("")

plt.tight_layout()
plt.show()