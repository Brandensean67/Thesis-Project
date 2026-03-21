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

# Store data and labels
data = []
labels = []

# Loop through sheets and collect data
for sheet in sheets:
    df = pd.read_excel(xls, sheet_name=sheet)

    # Extract column D (4th column)
    col_d = pd.to_numeric(df.iloc[:, 3], errors="coerce").dropna()

    if len(col_d) > 0:
        data.append(col_d)
        labels.append(sheet)
    else:
        print(f"{sheet}: No valid data in column D")

# Create single boxplot
plt.figure(figsize=(10, 6))

plt.boxplot(data)

# X-axis labels = sheet names
plt.xticks(range(1, len(labels) + 1), labels, rotation=45)

# Labels
plt.ylabel("Sequence Length (Bp)")
plt.xlabel("Generative AI Used")

plt.tight_layout()
plt.show()