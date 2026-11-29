from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import matplotlib.pyplot as plt


# Read a FASTA file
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


# Actual FASTA files
files = [
    BASE_DIR / "data" / "ecoli_16S.fasta",
    BASE_DIR / "data" / "E_fergusonii_16S.fasta",
    BASE_DIR / "data" / "E_coli_NRBC_102203_16S.fasta"
]

organisms = []
adenine = []
thymine = []
guanine = []
cytosine = []
gc_contents = []

print("===== BACTERIAL 16S rRNA ANALYSIS =====")

for filename in files:

    header, dna = read_fasta(filename)
    # Validate DNA sequence
    valid_bases = set("ATGCN")
    invalid_bases = set(dna) - valid_bases

    if invalid_bases:
        print("Invalid characters in:", filename, invalid_bases)
        continue

    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")
    n = dna.count("N")

    # Exclude ambiguous N bases from GC calculation
    known_bases = a + t + g + c
    gc = ((g + c) / known_bases * 100) if known_bases else 0

    organisms.append(header)
    adenine.append(a)
    thymine.append(t)
    guanine.append(g)
    cytosine.append(c)
    gc_contents.append(gc)

    print("\nOrganism:", header)
    print("Sequence length:", len(dna))
    print("Adenine (A):", a)
    print("Thymine (T):", t)
    print("Guanine (G):", g)
    print("Cytosine (C):", c)
    print("Ambiguous bases (N):", n)
    print("GC Content:", round(gc, 2), "%")

# Plot actual nucleotide counts
x = range(len(organisms))
width = 0.2

plt.figure(figsize=(12, 6))

plt.bar([i - 1.5 * width for i in x], adenine,
        width, label="Adenine (A)")
plt.bar([i - 0.5 * width for i in x], thymine,
        width, label="Thymine (T)")
plt.bar([i + 0.5 * width for i in x], guanine,
        width, label="Guanine (G)")
plt.bar([i + 1.5 * width for i in x], cytosine,
        width, label="Cytosine (C)")

plt.title("Nucleotide Composition of Bacterial 16S rRNA")
plt.xlabel("Bacterial sequences")
plt.ylabel("Nucleotide count")
plt.xticks(list(x), organisms, rotation=20, ha="right")
plt.legend()
plt.tight_layout()
plt.savefig(BASE_DIR / "results" / "nucleotide_composition.png", dpi=300)
plt.show()

# Plot GC content comparison
plt.figure(figsize=(10, 5))

plt.bar(organisms, gc_contents)
plt.ylim(0, 60)
for i, value in enumerate(gc_contents):
    plt.text(i, value + 0.1, f"{value:.2f}%",
             ha="center", va="bottom")

plt.title("GC Content Comparison of Bacterial 16S rRNA")
plt.xlabel("Bacterial sequences")
plt.ylabel("GC Content (%)")

plt.xticks(rotation=20, ha="right")
plt.tight_layout()

plt.savefig(BASE_DIR / "results" / "gc_content_comparison.png", dpi=300)
plt.show()