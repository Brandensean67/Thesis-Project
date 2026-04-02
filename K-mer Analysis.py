from collections import Counter
import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt


def read_fasta(file_path):
    sequences = []
    with open(file_path, 'r') as f:
        seq = ""
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if seq:
                    sequences.append(seq.upper())
                    seq = ""
            else:
                seq += line
        if seq:
            sequences.append(seq.upper())
    return sequences


def get_kmers(sequence, k=4):
    return [sequence[i:i+k] for i in range(len(sequence) - k + 1)]


def count_kmers(sequences, k=4):
    kmer_counts = Counter()
    for seq in sequences:
        kmer_counts.update(get_kmers(seq, k))
    return kmer_counts


if __name__ == "__main__":
    fasta_file = "Claude_Sequences.fasta"  # <-- change this

    sequences = read_fasta(fasta_file)
    kmer_counts = count_kmers(sequences, k=4)

    # Get top 4 most common 4-mers
    top_kmers = kmer_counts.most_common(4)

    # Build stacked dot positions
    x_vals = []
    y_vals = []

    for i, (kmer, count) in enumerate(top_kmers):
        x_vals.extend([kmer] * count)      # same x position
        y_vals.extend(range(1, count + 1)) # stack vertically

    # Plot
    plt.figure(figsize=(6, 4))
    plt.scatter(x_vals, y_vals, s=40)

    # Labels
    plt.xlabel("Common 4-mers")
    plt.ylabel("Frequency")
    plt.title("")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()