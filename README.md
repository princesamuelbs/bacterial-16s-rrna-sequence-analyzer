# Bacterial 16S rRNA Sequence Analyzer

A beginner bioinformatics project that uses Python to analyze bacterial 16S ribosomal RNA (rRNA) sequences.

## Project Overview

This project analyzes real bacterial 16S rRNA nucleotide sequences in FASTA format.

It calculates nucleotide composition, determines GC content, compares sequences, and generates graphical visualizations and CSV reports.

The project uses Python programming and biological sequence data to demonstrate basic bioinformatics analysis.

## Project Objectives

1. Read bacterial 16S rRNA sequences from FASTA files.
2. Identify and count the four DNA nucleotides (A, T, G and C).
3. Calculate the GC content of each sequence.
4. Compare nucleotide composition among bacterial sequences.
5. Generate graphical representations using Matplotlib.
6. Export sequence analysis results into a CSV file.
7. Practice applying Python programming to biological data analysis.

## Dataset Description

This project uses three bacterial 16S ribosomal RNA (rRNA) sequences obtained from the NCBI Nucleotide database.

| Organism | Accession Number | Sequence Type |
|---|---|---|
| Escherichia coli | J01859.1 | Complete |
| Escherichia fergusonii | NR_074902.1 | Complete |
| Escherichia coli strain NBRC 102203 | NR_114042.1 | Partial |

The sequences were downloaded in FASTA format and used for nucleotide composition and GC content analysis.

## Project Workflow

The project follows these steps:

1. Collect bacterial 16S rRNA sequences from NCBI.
2. Store the sequences in FASTA format.
3. Read and extract DNA sequences using Python.
4. Calculate nucleotide composition (A, T, G and C).
5. Calculate GC content while excluding ambiguous N bases.
6. Compare nucleotide composition between sequences.
7. Generate visualizations using Matplotlib.
8. Export the results into a CSV file.

## Results and Visualizations

The Python program generates two graphical outputs:

1. **Nucleotide Composition:** Compares the counts of adenine (A), thymine (T), guanine (G), and cytosine (C) across the three bacterial sequences.

2. **GC Content Comparison:** Compares the percentage of guanine (G) and cytosine (C) in each sequence.

The analysis results are also exported as a CSV file for further examination.
### Nucleotide Composition

![Nucleotide Composition](results/nucleotide_composition.png)

### GC Content Comparison

![GC Content Comparison](results/gc_content_comparison.png)
## Key Findings

- Guanine (G) is the most abundant nucleotide in the three analyzed sequences.
- GC content differs between the analyzed sequences.
- The third sequence contains 3 ambiguous N bases.
- Ambiguous N bases are excluded from the GC content calculation.


## Technologies Used

- **Python:** Core programming language.
- **Matplotlib:** Data visualization and graph generation.
- **CSV:** Storage and organization of analysis results.
- **FASTA:** Format used to store DNA sequences.
- **NCBI Nucleotide:** Source of bacterial 16S rRNA sequences.
- **Visual Studio Code:** Development environment.

## Installation and Requirements

### Requirements

- Python 3.x
- Matplotlib

### Install Dependencies

Run this command in the terminal:

```bash
pip install matplotlib
```

### Run the Project

Clone or download this repository, open the project folder in VS Code, and run:

```bash
python visualize_sequences.py
```

Make sure the FASTA files are available in the `data` folder.

## Project Structure

```text
16s-rRNA-sequence-analyzer/
│
├── data/
│   ├── ecoli_16S.fasta
│   ├── E_fergusonii_16S.fasta
│   ├── E_coli_NBRC_102203_16S.fasta
│   ├── multiple_sequences.fasta
│   └── practice_sequence.fasta
│
├── results/
│   ├── nucleotide_composition.png
│   ├── gc_content_comparison.png
│   └── sequence_summary.csv
│
├── fasta_reader.py
├── multi_fasta_reader.py
├── sequence_analyzer.py
├── visualize_sequences.py
├── export_results.py
└── README.md
```

## Limitations

1. The project currently analyzes only three bacterial 16S rRNA sequences.
2. It focuses mainly on nucleotide composition and GC content.
3. It does not currently perform automated sequence alignment.
4. It does not construct or validate evolutionary phylogenetic trees.
5. The analysis depends on the quality and completeness of the input FASTA sequences.

## Future Improvements

1. Add support for analyzing larger numbers of bacterial sequences.
2. Integrate Biopython for advanced sequence analysis.
3. Automate sequence retrieval from NCBI.
4. Add multiple sequence alignment.
5. Include phylogenetic tree construction with statistical support.
6. Develop an interactive dashboard for visualizing results.

## References and Data Sources

1. NCBI Nucleotide Database – https://www.ncbi.nlm.nih.gov/nuccore/
2. NCBI BLAST – https://blast.ncbi.nlm.nih.gov/Blast.cgi
3. Matplotlib Documentation – https://matplotlib.org/
4. Python Documentation – https://docs.python.org/3/

## Author

Developed as a beginner bioinformatics project to explore bacterial 16S rRNA sequences using Python.
## Running the Analysis Scripts

Run these commands from the project folder in the VS Code terminal:

```bash
# 1. Analyze a single FASTA sequence
python sequence_analyzer.py

# 2. Analyze multiple FASTA sequences
python multi_fasta_reader.py

# 3. Generate visualizations
python visualize_sequences.py

# 4. Export results to CSV
python export_results.py