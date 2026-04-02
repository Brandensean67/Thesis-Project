import matplotlib.pyplot as plt
from Bio import SeqIO
import pandas as pd

# ----------------------------
# FASTA files and labels
# ----------------------------
fasta_files = [
    "Claude_Sequences.fasta",
    "Gemini_Sequences.fasta",
    "Meta_Sequences.fasta",
    "SMS_Sequences.fasta",
    "ChatGPT-24_Sequences.fasta"
]

file_labels = ["Claude", "Gemini", "Meta", "SMS", "ChatGPT"]

# 10 4-mers
kmers = ["TTTG", "GTTC", "AGGG", "GTGG", "ATTT", "CTCT", "TTTA", "TCAG", "CCCG", "CTGT"]

# ----------------------------
# Function to count k-mers in a FASTA file
# ----------------------------
def count_kmers(fasta_path, kmers):
    counts = {kmer:0 for kmer in kmers}
    for record in SeqIO.parse(fasta_path, "fasta"):
        seq = str(record.seq).upper()
        for kmer in kmers:
            counts[kmer] += seq.count(kmer)
    return counts

# ----------------------------
# Collect counts
# ----------------------------
all_counts = [count_kmers(fasta, kmers) for fasta in fasta_files]

# ----------------------------
# Print counts as a table
# ----------------------------
df = pd.DataFrame(all_counts, index=file_labels)
print("4-mer counts across FASTA files:\n")
print(df)

# ----------------------------
# Plotting dot plot (without counts above dots)
# ----------------------------
fig, ax = plt.subplots(figsize=(14,6))

colors = plt.cm.tab10.colors  # 10 distinct colors for the files

for i, counts in enumerate(all_counts):
    x = list(range(len(kmers)))  # x = position of each 4-mer
    y = [counts[k] for k in kmers]  # y = count
    ax.scatter(x, y, s=100, color=colors[i], label=file_labels[i])

# Labels
ax.set_xticks(range(len(kmers)))
ax.set_xticklabels(kmers, rotation=45, ha='right')
ax.set_ylabel("Count")
ax.grid(axis='y', linestyle='--', alpha=0.5)
ax.legend(title="Program Name")

plt.tight_layout()
plt.show()