from collections import Counter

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
    fasta_file = "SMS_Sequences.fasta"
    sequences = read_fasta(fasta_file)
    kmer_counts = count_kmers(sequences, k=4)

    # Get top 10 4-mers
    top_10 = kmer_counts.most_common(10)

    print("Top 10 4-mers:")
    print("----------------")
    for kmer, count in top_10:
        print(f"{kmer}\t{count}")