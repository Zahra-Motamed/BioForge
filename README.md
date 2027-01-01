# BioForge

A small Python data pipeline that reads one DNA record in FASTA format, cleans it, finds protein-coding regions and produces a readable report. No external libraries or biology background are needed.

## Pipeline

1. **Parse and validate**: reads the FASTA text and keeps only `A`, `T`, `C`, `G`.
2. **Strand generator**: builds the reverse complement.
3. **ORF finder**: searches all three reading frames of both strands and translates them.
4. **Weight calculator**: computes protein length and molecular weight (Da).
5. **Filter and annotator**: keeps proteins with length ≥ 4 and weight 500–200,000 Da, and assigns IDs.
6. **Report generator**: sorts proteins by weight and builds the report (kDa).

## How to run

Requires Python 3.

```bash
git clone https://github.com/Zahra-Motamed/BioForge.git
cd BioForge
python main.py
```

## Example

Input:

```text
>demo
AGCT NNN ATGAAA GCATTTGGGTAG GTC
```

Output:

```text
======= BioForge Analysis Report =======
ID | Length | MW (kDa) | Strand
BFG_001 | 5 | 0.55 | forward
```

If the input is invalid, the program prints `Invalid FASTA input.` If no protein passes the filter, it prints `No valid proteins found.`

## Flowcharts

- `flowchart-pipeline.png`: overall program flow
- `flowchart-orf.png`: ORF finder algorithm