import matplotlib
matplotlib.use('TkAgg')

import pandas as pd
import matplotlib.pyplot as plt

# Path to Excel file
excel_file = "Generative AI Results (Test).xlsx"

# Load Excel file
xls = pd.ExcelFile(excel_file)

# Use first 5 sheets
sheets = xls.sheet_names[:5]

# Store data and labels
data = []
labels = []

# Loop through sheets and collect data
for sheet in sheets:
    df = pd.read_excel(xls, sheet_name=sheet)

    if df.shape[1] >= 13:
        col_m = pd.to_numeric(df.iloc[:, 12], errors='coerce').dropna()

        if len(col_m) > 0:
            data.append(col_m)
            labels.append(sheet)
        else:
            print(f"{sheet}: No valid data in column M")
    else:
        print(f"{sheet}: Column M missing")

# Create single violin plot
plt.figure(figsize=(10, 6))

plt.violinplot(data, showmeans=True)

# Set x-axis labels to sheet names
plt.xticks(range(1, len(labels) + 1), labels, rotation=45)

# Labels
plt.ylabel("GC Percentage")
plt.xlabel("Generative AI Used")

plt.tight_layout()
plt.show()
