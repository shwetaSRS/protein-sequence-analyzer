from collections import Counter

# Amino acid molecular weights (in Daltons)
aa_weights = {
    'A': 89.1, 'R': 174.2, 'N': 132.1, 'D': 133.1, 'C': 121.2,
    'E': 147.1, 'Q': 146.2, 'G': 75.1, 'H': 155.2, 'I': 131.2,
    'L': 131.2, 'K': 146.2, 'M': 149.2, 'F': 165.2, 'P': 115.1,
    'S': 105.1, 'T': 119.1, 'W': 204.2, 'Y': 181.2, 'V': 117.1
}

# Hydrophobic residues
hydrophobic_residues = set(['A', 'V', 'I', 'L', 'M', 'F', 'Y', 'W'])

def read_fasta(filename):
    """Reads a protein FASTA file and returns sequence as string"""
    sequence = ""
    with open(filename, "r") as file:
        for line in file:
            if not line.startswith(">"):
                sequence += line.strip().upper()
    return sequence

def amino_acid_composition(sequence):
    """Returns percentage composition of each amino acid"""
    total = len(sequence)
    counts = Counter(sequence)
    composition = {aa: round((count / total) * 100, 2) for aa, count in counts.items()}
    return composition

def molecular_weight(sequence):
    """Estimates molecular weight of protein"""
    return round(sum(aa_weights.get(aa, 0) for aa in sequence), 2)

def hydrophobic_content(sequence):
    """Calculates % of hydrophobic residues"""
    total = len(sequence)
    hydrophobic_count = sum(1 for aa in sequence if aa in hydrophobic_residues)
    return round((hydrophobic_count / total) * 100, 2)

if __name__ == "__main__":
    seq = read_fasta("data/example_protein.fasta")
    print("Amino Acid Composition (%):")
    print(amino_acid_composition(seq))
    print(f"Molecular Weight: {molecular_weight(seq)} Da")
    print(f"Hydrophobic Content: {hydrophobic_content(seq)}%")
