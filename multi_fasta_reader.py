# Reading multiple sequences from a FASTA file

sequences = {}

with open("data/multiple_sequences.fasta", "r") as file:
    for line in file:
        line = line.strip()

        if line.startswith(">"):
            header = line[1:]
            sequences[header] = ""

        else:
            sequences[header] += line

# Display all sequences

sequence_stats = {}

for header, dna_sequence in sequences.items():

    dna_sequence = dna_sequence.upper().strip()

    # Validate DNA sequence
    valid_bases = set("ACGTRYSWKMBDHVN")
    invalid_bases = set(dna_sequence) - valid_bases

    print("\nOrganism:", header)

    if invalid_bases:
        print("ERROR: Invalid DNA sequence:", invalid_bases)
        continue

    print("Sequence Validation: PASSED")

    # Nucleotide counting
    a_count = dna_sequence.count("A")
    t_count = dna_sequence.count("T")
    g_count = dna_sequence.count("G")
    c_count = dna_sequence.count("C")

    valid_length = a_count + t_count + g_count + c_count

    # GC content
    gc_percentage = (
        ((g_count + c_count) / valid_length) * 100
        if valid_length > 0 else 0
    )

    # Store results
    sequence_stats[header] = {
        "length": len(dna_sequence),
        "A": a_count,
        "T": t_count,
        "G": g_count,
        "C": c_count,
        "gc": gc_percentage
    }

# Display stored results
print("\n===== DEBUG CHECK =====")
print("Total sequences stored:", len(sequence_stats))
print("Sequence names:", list(sequence_stats.keys()))

for organism, stats in sequence_stats.items():
    print("\nOrganism:", organism)
    print("Length:", stats["length"])
    print("A:", stats["A"])
    print("T:", stats["T"])
    print("G:", stats["G"])
    print("C:", stats["C"])
    print("GC Content:", round(stats["gc"], 2), "%")
print("\n===== STORED SEQUENCE RESULTS =====")

for organism, stats in sequence_stats.items():
    print("Organism:", organism)
    print("Length:", stats["length"])
    print("Adenine:", stats["A"])
    print("Thymine:", stats["T"])
    print("Guanine:", stats["G"])
    print("Cytosine:", stats["C"])
    print("GC Content:", round(stats["gc"], 2), "%")
    print("----------------")
    # Compare GC content

print("\n===== GC CONTENT RANKING =====")

ranked_sequences = sorted(
    sequence_stats.items(),
    key=lambda item: item[1]["gc"],
    reverse=True
)

for rank, (organism, stats) in enumerate(ranked_sequences, start=1):
    print(
        rank,
        organism,
        round(stats["gc"], 2),
        "%"
    )