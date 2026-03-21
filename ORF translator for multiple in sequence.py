from Bio import SeqIO
import pandas as pd

input_fasta = "ChatGPT-24_Sequences.fasta"
output_excel = "ChatGPT-24_grouped_orfs.xlsx"

genetic_code = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L',
    'CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M',
    'GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S',
    'CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T',
    'GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*',
    'CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K',
    'GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W',
    'CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R',
    'GGT':'G','GGC':'G','GGA':'G','GGG':'G'
}

stop_codons = {"TAA", "TAG", "TGA"}

# Dictionary to store ORFs by sequence
grouped_orfs = {}

for record in SeqIO.parse(input_fasta, "fasta"):
    dna_seq = str(record.seq).upper()
    seq_id = record.id
    orf_count = 0
    sequence_results = []

    for i in range(len(dna_seq) - 2):
        if dna_seq[i:i+3] == "ATG":
            protein = ""
            for j in range(i, len(dna_seq) - 2, 3):
                codon = dna_seq[j:j+3]

                if codon in stop_codons:
                    orf_count += 1
                    sequence_results.append({
                        "ORF_Number": orf_count,
                        "Start_Position": i + 1,
                        "End_Position": j + 3,
                        "Protein_Length": len(protein),
                        "Protein_Sequence": protein
                    })
                    break

                protein += genetic_code.get(codon, "X")

    # If no ORFs found, still create sheet
    if not sequence_results:
        sequence_results.append({
            "ORF_Number": "None",
            "Start_Position": "N/A",
            "End_Position": "N/A",
            "Protein_Length": 0,
            "Protein_Sequence": "No ORFs found"
        })

    grouped_orfs[seq_id] = pd.DataFrame(sequence_results)

# Write to Excel with separate sheets
with pd.ExcelWriter(output_excel, engine="openpyxl") as writer:
    for seq_id, df in grouped_orfs.items():
        # Excel sheet names max length = 31 characters
        sheet_name = seq_id[:31]
        df.to_excel(writer, sheet_name=sheet_name, index=False)

print("ORFs grouped by sequence and saved to:", output_excel)