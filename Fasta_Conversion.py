import pandas as pd

# ---- User Input ----
excel_file = input("Enter the path to your Excel file (e.g., sequences.xlsx): ")
sheet_name = input("Enter the sheet name (or leave blank for the first sheet): ") or 0
fasta_file = input("Enter the output FASTA file name (e.g., output.fasta): ")

# ---- Read Excel ----
try:
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
except Exception as e:
    print(f"Error reading Excel file: {e}")
    exit()

# Check if there are at least two columns
if df.shape[1] < 2:
    print("Error: Excel file must have at least two columns: ID and Sequence.")
    exit()

# Assume first column is ID, second column is sequence
ids = df.iloc[:, 0].astype(str)
sequences = df.iloc[:, 1].astype(str)

# ---- Write FASTA ----
with open(fasta_file, "w") as f:
    for seq_id, seq in zip(ids, sequences):
        # Remove any spaces or unwanted characters from sequence
        clean_seq = "".join(seq.split())
        f.write(f">{seq_id}\n{clean_seq}\n")

print(f"FASTA file '{fasta_file}' created successfully!")
