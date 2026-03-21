import pandas as pd

# Path to your Excel file
excel_file = "Claude_grouped_orfs.xlsx"

# Load the Excel file
xls = pd.ExcelFile(excel_file)

# Dictionary to store row counts per sheet
row_counts = {}

# Loop through each sheet
for sheet_name in xls.sheet_names:
    df = pd.read_excel(xls, sheet_name=sheet_name)

    # Skip sheet if "ORF_Number" column has "None" in the first row
    if "ORF_Number" in df.columns and str(df["ORF_Number"].iloc[0]).strip().lower() == "none":
        continue

    # Exclude the first row from counting
    row_counts[sheet_name] = len(df) - 1

# Print row counts per sheet
print("Row counts per sheet (excluding first row):")
for sheet, count in row_counts.items():
    print(f"{sheet}: {count} rows")

# Total rows across all valid sheets
total_rows = sum(row_counts.values())
print(f"\nTotal rows across all valid sheets: {total_rows}")