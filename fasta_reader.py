# Reading and analyzing a FASTA file 
with open("data/ecoli_16S.fasta", "r") as file:

    lines = file.readlines()

header = lines[0].strip()

dna_sequence = ""
valid_bases = "ATGCRYSWKMBDHVN"

# Combine all sequence lines
for line in lines[1:]:
    dna_sequence = dna_sequence + line.strip()

# Convert sequence to uppercase
dna_sequence = dna_sequence.upper()

# Check for invalid characters
invalid_bases = set(dna_sequence) - set(valid_bases)

print("Invalid Bases:", invalid_bases)
if invalid_bases:
    print("ERROR: Invalid characters found in DNA sequence!")
else:
    print("Sequence Validation: PASSED")
    

    # Display biological information 

print("\n===== SEQUENCE INFORMATION =====")

print("FASTA Header:", header)
print("DNA Sequence:", dna_sequence)

sequence_length = len(dna_sequence)

print("Sequence Length:", sequence_length)

    # Nucleotide counting 
a_count = dna_sequence.count("A")
t_count = dna_sequence.count("T")
g_count = dna_sequence.count("G")
c_count = dna_sequence.count("C")

print("\n===== NUCLEOTIDE COUNTS =====")

print("Adenine (A):", a_count)
print("Thymine (T):", t_count)
print("Guanine (G):", g_count)
print("Cytosine (C):", c_count)

print("Total Count:", a_count + t_count + g_count + c_count)
total_count = a_count + t_count + g_count + c_count

if total_count == sequence_length: print("Validation: PASSED")
else:
    print("Validation: FAILED")

# GC and AT caalculations 

gc_percentage = ((g_count + c_count) / sequence_length) *100
at_percentage = ((a_count + t_count) / sequence_length)*100


print("\n===== BASE COMPOSITION ======")

print("GC Content:", round(gc_percentage, 2), "%")
print("AT Content:", round(at_percentage, 2), "%")