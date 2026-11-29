#16S rRNA Sequene Analyzer
# version 1.0

# bBiological information
organism = "Escherichia coli"
dna_sequence = "ATGCGTACGCTA"

# Clean the sequence 
dna_sequence = dna_sequence.upper()

# Calculate sequence length 
sequence_length = len(dna_sequence)

# Count nuleotides
a_count = dna_sequence.count("A")
t_count = dna_sequence.count("T")
g_count = dna_sequence.count("G")
c_count = dna_sequence.count("C")

# Calculate GC and AT content
gc_count = g_count + c_count
at_count = a_count + t_count

gc_percentage = (gc_count / sequence_length) *100
at_percentage = (at_count / sequence_length) *100

# Display results
print("================================")
print("     16S rRNA SEQUENCE ANALYZER")
print("================================")

print("Organism:", organism)
print(" DNA Sequence:", dna_sequence)
print("Sequence Length:", sequence_length)

print("---------------------------------")
print("BASE COMPOSITION")
print("---------------------------------")

print("GC Content:", round(gc_percentage, 2), "%")
print("AT Content:", round(at_percentage, 2), "%")

print("=================================")