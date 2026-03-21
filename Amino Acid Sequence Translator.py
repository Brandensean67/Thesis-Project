from Bio.Seq import Seq
from Bio import SeqIO
import pandas as pd

# Input and output files
input_fasta = "SMS_Sequences.fasta"
output_excel = "SMS_translated_sequences.xlsx"

results = []

for record in SeqIO.parse(input_fasta, "fasta"):
    dna_seq = str(record.seq).upper()

    # Find first start codon
    start_index = dna_seq.find("ATG")

    if start_index == -1:
        protein = "No start codon found"
    else:
        coding_seq = dna_seq[start_index:]

        # Trim sequence to multiple of 3
        trim_length = len(coding_seq) - (len(coding_seq) % 3)
        coding_seq = coding_seq[:trim_length]

        # Translate
        protein_seq = str(Seq(coding_seq).translate(to_stop=True))

        if protein_seq:
            protein = protein_seq
        else:
            protein = "No valid ORF found"

    results.append({
        "Sequence_ID": record.id,
        "Protein_Sequence": protein
    })

# Convert to DataFrame and export
df = pd.DataFrame(results)
df.to_excel(output_excel, index=False)

print("Translation complete. Results saved to:", output_excel)