import pandas as pd


def fasta_to_excel(fasta_file, output_excel):
    data = []

    with open(fasta_file, 'r') as file:
        title = ""
        sequence = ""

        for line in file:
            line = line.strip()

            if line.startswith(">"):
                # Save previous entry
                if title:
                    data.append([title, sequence])

                title = line[1:]  # Remove ">"
                sequence = ""
            else:
                sequence += line

        # Save last sequence
        if title:
            data.append([title, sequence])

    # Create DataFrame with only two columns
    df = pd.DataFrame(data, columns=["Title", "Sequence"])

    # Export to Excel
    df.to_excel(output_excel, index=False)
    print("Excel file created:", output_excel)


# Example usage
fasta_to_excel("Translated_ChatGPT_Sequences.fasta", "ChatGPT_Protein_Sequences.xlsx")