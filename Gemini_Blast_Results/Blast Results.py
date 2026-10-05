import pandas as pd
import os

# List your files here
csv_files = [
    "Sequence 4 Blast.csv",
    "Sequence 6 Blast.csv",
    "Sequence 15 Blast.csv",
    "Sequence 17 Blast.csv",
    "Sequence 20 Blast.csv",
    "Sequence 23 Blast.csv",
    "Sequence 33 Blast.csv",
    "Sequence 39 Blast.csv",
    "Sequence 46 Blast.csv"
]

# Lists to collect all values
all_F = []
all_G = []

for file in csv_files:
    try:
        df = pd.read_csv(file)

        # Select columns F and G, skip first row
        data = df.iloc[1:, [5, 6]]

        # Append values (drop NaNs just in case)
        all_F.extend(data.iloc[:, 0].dropna().tolist())
        all_G.extend(data.iloc[:, 1].dropna().tolist())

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