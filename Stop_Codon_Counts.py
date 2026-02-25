import pandas as pd

def count_stars_in_fasta(fasta_file, output_excel):
    results = []

    with open(fasta_file, 'r') as file:
        sequence_id = None
        sequence = ""

        for line in file:
            line = line.strip()

            if line.startswith(">"):
                # Save previous sequence before starting new one
                if sequence_id is not None:
                    star_count = sequence.count("*")
                    seq_length = len(sequence)
                    results.append([sequence_id, seq_length, star_count])

                sequence_id = line[1:]  # Remove ">"
                sequence = ""
            else:
                sequence += line

        # Save the last sequence
        if sequence_id is not None:
            star_count = sequence.count("*")
            seq_length = len(sequence)
            results.append([sequence_id, seq_length, star_count])

    # Create DataFrame
    df = pd.DataFrame(results, columns=["Sequence_ID", "Sequence_Length", "Star_Count"])

    # Save to Excel
    df.to_excel(output_excel, index=False)

    print(f"Excel file saved as: {output_excel}")


# ----------- EDIT THESE -----------
fasta_file = "Translated_ChatGPT_Sequences.fasta"      # Path to your FASTA file
output_excel = "Stop_Codons_ChatGPT.xlsx"  # Output Excel filename
# ----------------------------------

count_stars_in_fasta(fasta_file, output_excel)