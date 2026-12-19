# Basic eDNA Analysis Toolkit

A beginner-friendly Python toolkit for environmental DNA (eDNA) sequence analysis, designed to demonstrate fundamental bioinformatics concepts such as nucleotide composition, GC content estimation, and sequence similarity assessment.

## Features
- **Input Validation:** Verifies that input sequences contain only standard DNA bases (`A`, `T`, `G`, `C`).
- **Nucleotide Composition:** Counts the frequency of Adenine, Thymine, Guanine, and Cytosine.
- **GC Content Calculation:** Computes GC% using:
  `GC% = ((G + C) / Total Bases) × 100`
- **Sequence Similarity:** Performs a base-by-base comparison between two sequences to determine the match percentage.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** Built-in string methods, Matplotlib (for visualization)

## How to Run
1. Clone this repository or download `edna_toolkit.py`:
   ```bash
   git clone [https://github.com/lhsisequaltorhs/eDNA-Analysis-Toolkit.git](https://github.com/lhsisequaltorhs/eDNA-Analysis-Toolkit.git)
