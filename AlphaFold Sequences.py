import pandas as pd
import os

# Excel files
excel_files = [
    "Claude_grouped_orfs.xlsx",
    "ChatGPT-24_grouped_orfs.xlsx",
    "Gemini_grouped_orfs.xlsx",
    "Meta_grouped_orfs.xlsx",
    "SMS_grouped_orfs.xlsx"
]

final_results = []

for file in excel_files:
    print(f"\nProcessing file: {file}")
    xls = pd.ExcelFile(file)
    file_sequences = []

    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)

        # Extract column E (index 4)
        sequences = df.iloc[:, 4].dropna().astype(str)

        # Remove "No ORFs found"
        sequences = sequences[
            ~sequences.str.strip().str.lower().str.contains("no orfs found", na=False)
        ]

        #  Clean whitespace
        sequences = sequences.str.strip()

        # Skip empty sheets after filtering
        if sequences.empty:
            print(f"  Sheet '{sheet_name}': no valid sequences")
            continue

        # Build DataFrame
        temp_df = pd.DataFrame({
            "Sequence": sequences,
            "Length": sequences.str.len(),
            "File": os.path.basename(file),
            "Sheet": sheet_name,
            "Row": sequences.index
        })

        # Ensure numeric type
        temp_df["Length"] = pd.to_numeric(temp_df["Length"], errors="coerce")

        # Drop any problematic rows
        temp_df = temp_df.dropna(subset=["Length"])

        print(f"  Sheet '{sheet_name}': {len(temp_df)} valid sequences")

        file_sequences.append(temp_df)

    # If no valid sequences in entire file
    if not file_sequences:
        print(f"File: {file} → No valid protein sequences found.")
        continue

    # Combine all sheets for this file
    combined_file_df = pd.concat(file_sequences, ignore_index=True)

    n_sequences = len(combined_file_df)

    # Handle small datasets
    if n_sequences < 3:
        print(f"File: {file} → Only {n_sequences} valid sequence(s). Returning all.")
        top_sequences = combined_file_df.sort_values(by="Length", ascending=False)
    else:
        top_sequences = combined_file_df.nlargest(3, "Length")

    final_results.append(top_sequences)

    print(f"\nTop sequences for file: {file}")
    print(top_sequences[["Length", "Sheet", "Row"]])  # cleaner print

# Combine results across files
if final_results:
    final_df = pd.concat(final_results, ignore_index=True)

    # sort nicely
    final_df = final_df.sort_values(by=["File", "Length"], ascending=[True, False])

    # Save to Excel
    output_file = "top_sequences_per_file_filtered.xlsx"
    final_df.to_excel(output_file, index=False)

    print(f"\nSaved results to '{output_file}'")
else:
    print("\nNo valid sequences found in any files.")