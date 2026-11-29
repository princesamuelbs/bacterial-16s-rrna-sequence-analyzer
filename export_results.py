import csv
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

# FASTA files
files = [
    DATA_DIR / "ecoli_16S.fasta",
    DATA_DIR / "E_fergusonii_16S.fasta",
    DATA_DIR / "E_coli_NRBC_102203_16S.fasta"
]

def read_fasta(filename):
    header = ""
    sequence = ""

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith(">"):
                header = line[1:]
            else:
                sequence += line.upper()

    return header, sequence

RESULTS_DIR.mkdir(exist_ok=True)

with open(RESULTS_DIR / "sequence_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Organism",
        "Sequence Length",
        "Adenine",
        "Thymine",
        "Guanine",
        "Cytosine",
        "Ambiguous N",
        "GC Content (%)"
    ])

    for fasta_file in files:
        header, dna = read_fasta(fasta_file)

        a = dna.count("A")
        t = dna.count("T")
        g = dna.count("G")
        c = dna.count("C")
        n = dna.count("N")

        known_bases = a + t + g + c
        gc = ((g + c) / known_bases * 100) if known_bases else 0

        writer.writerow([
            header, len(dna), a, t, g, c, n, round(gc, 2)
        ])

print("CSV file created successfully!")