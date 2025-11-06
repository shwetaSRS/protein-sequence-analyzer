# 🧬 Protein Sequence Analyzer

A simple Python project that analyzes protein sequences from FASTA files.  
It calculates amino acid composition, molecular weight, and hydrophobic content — useful for beginners learning **bioinformatics** and **protein biochemistry**.

---

## ⚙️ Features
- Reads protein FASTA files  
- Calculates amino acid composition (%)  
- Estimates molecular weight  
- Computes hydrophobic residue content (A, V, I, L, M, F, Y, W)

---

## 🧪 Example Usage

```bash
python protein_analyzer.py

Amino Acid Composition (%):
{'M': 2.0, 'V': 6.0, 'L': 10.0, 'S': 3.0, 'E': 8.0, 'G': 9.0, ...}
Molecular Weight: 17238.4 Da
Hydrophobic Content: 46.2%
protein-sequence-analyzer/
├── data/
│   └── example_protein.fasta
├── protein_analyzer.py
└── README.md
