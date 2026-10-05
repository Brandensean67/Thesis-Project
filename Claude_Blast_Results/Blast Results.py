import pandas as pd
import os

# List your files
files = [
    "Claude Trial #3 Alignment Descriptions.xlsx",
    "Claude Trial #4 Alignment Descriptions.xlsx",
    "Claude Trial #8 Alignment Descriptions.xlsx",
    "Claude Trial #10 Alignment Descriptions.xlsx",
    "Claude Trial #20 Alignment Descriptions.xlsx",
    "Claude Trial #27 Alignment Descriptions.xlsx",
    "Claude Trial #50 Alignment Descriptions.csv"
]

# Lists to collect all values
all_F = []
all_G = []

for file in files:
    try:
        # Choose reader based on file type
        if file.endswith(".csv"):
            df = pd.read_csv(file)
        elif file.endswith(".xlsx"):
            df = pd.read_excel(file)
        else:
            print(f"Skipping unsupported file: {file}")
            continue

        # Select columns F and G, skip first row
        data = df.iloc[1:, [5, 6]]

        # Convert to numeric (VERY important if Excel has strings)
        col_F = pd.to_numeric(data.iloc[:, 0], errors='coerce')
        col_G = pd.to_numeric(data.iloc[:, 1], errors='coerce')

        # Append cleaned values
        all_F.extend(col_F.dropna().tolist())
        all_G.extend(col_G.dropna().tolist())

    except Exception as e:
        print(f"Error processing {file}: {e}")

# Convert to Series
series_F = pd.Series(all_F)
series_G = pd.Series(all_G)

# Compute statistics
avg_F = series_F.mean()
std_F = series_F.std()

avg_G = series_G.mean()
std_G = series_G.std()

# Print results
print("Combined Results Across All Files")
print(f"  Average E-Value: {avg_F} ± {std_F}")
print(f"  Average Percent Identity: {avg_G} ± {std_G}")
print("-" * 40)