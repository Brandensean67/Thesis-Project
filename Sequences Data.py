import pandas as pd

def analyze_dna_sequence(sequence):
    """
    Analyze a single DNA sequence.
    Returns: total letters, ATGC counts, other letters, symbols
    """
    seq = "".join(sequence.split()).upper()
    valid_bases = {"A", "T", "G", "C"}

    total_letters = 0
    base_counts = {base: 0 for base in valid_bases}
    other_letter_counts = {}
    symbol_counts = {}

    for char in seq:
        if char.isalpha():
            total_letters += 1
            if char in valid_bases:
                base_counts[char] += 1
            else:
                other_letter_counts[char] = other_letter_counts.get(char, 0) + 1
        else:
            symbol_counts[char] = symbol_counts.get(char, 0) + 1

    return total_letters, base_counts, other_letter_counts, symbol_counts


def analyze_fasta_file(file_path):
    """
    Analyze all sequences in a FASTA file.
    Returns a dictionary keyed by sequence ID.
    """
    results = {}
    with open(file_path, "r") as f:
        seq_id = None
        seq_lines = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if seq_id is not None:
                    sequence = "".join(seq_lines)
                    results[seq_id] = analyze_dna_sequence(sequence)
                seq_id = line[1:]
                seq_lines = []
            else:
                seq_lines.append(line)
        # Last sequence
        if seq_id is not None and seq_lines:
            sequence = "".join(seq_lines)
            results[seq_id] = analyze_dna_sequence(sequence)
    return results


def export_to_excel(results, output_file="ChatGPT-24_analysis.xlsx"):
    """
    Export the FASTA analysis results to Excel.
    """
    rows = []
    for seq_id, (total, atgc_counts, other_letters, symbols) in results.items():
        rows.append({
            "Sequence ID": seq_id,
            "Total Letters": total,
            "A": atgc_counts.get("A", 0),
            "T": atgc_counts.get("T", 0),
            "G": atgc_counts.get("G", 0),
            "C": atgc_counts.get("C", 0),
            "Other Letters": ", ".join(f"{k}:{v}" for k, v in other_letters.items()) if other_letters else "",
            "Symbols": ", ".join(f"{k}:{v}" for k, v in symbols.items()) if symbols else ""
        })

    df = pd.DataFrame(rows)
    df.to_excel(output_file, index=False)
    print(f"\nResults exported to {output_file}")


if __name__ == "__main__":
    fasta_file = "ChatGPT-24_Sequences.fasta"  # replace with your FASTA file

    results = analyze_fasta_file(fasta_file)
    export_to_excel(results)
