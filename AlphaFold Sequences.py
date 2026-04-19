import pandas as pd
import os

# List your Excel files
excel_files = [
    "Claude_grouped_orfs.xlsx",
    "ChatGPT-24_grouped_orfs.xlsx",
    "Gemini_grouped_orfs.xlsx",
    "Meta_grouped_orfs.xlsx",
    "SMS_grouped_orfs.xlsx"
]

final_results = []

for file in excel_files:
    xls = pd.ExcelFile(file)

    file_sequences = []

    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)

        # Column E = index 4
        sequences = df.iloc[:, 4].dropna().astype(str)

        #  Remove "No ORFs found"
        sequences = sequences[sequences.str.strip() != "No ORFs found"]

        temp_df = pd.DataFrame({
            "Sequence": sequences,
            "Length": sequences.apply(len),
            "File": os.path.basename(file),
            "Sheet": sheet_name,
            "Row": sequences.index
        })

        file_sequences.append(temp_df)

    # Combine sheets for this file
    combined_file_df = pd.concat(file_sequences, ignore_index=True)

    # Get top 3 per file
    top3_file = combined_file_df.nlargest(3, "Length")

    final_results.append(top3_file)

    print(f"\nTop 3 sequences for file: {file}")
    print(top3_file)

# Combine all files' results
final_df = pd.concat(final_results, ignore_index=True)

# Save to Excel
final_df.to_excel("top_3_per_file_filtered.xlsx", index=False)

print("\nSaved results to 'top_3_per_file_filtered.xlsx'")