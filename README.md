# ClinVar Annotation Pipeline

A Nextflow pipeline for parsing, filtering, and summarizing ClinVar genetic variants.

## What it does
- Downloads and parses ClinVar VCF data
- Filters variants by clinical significance (e.g. Pathogenic, Likely_pathogenic)
- Generates summary statistics and a human-readable report

## Tools Used
- Nextflow
- Python (pandas)
- ClinVar public database

## How to Run

```bash
nextflow run main.nf
```

Filter by different significance:
```bash
nextflow run main.nf --filter "Benign"
```

## Output
- `results/clinvar_parsed.csv` — filtered variants
- `results/summary_stats.csv` — counts by clinical significance  
- `results/clinvar_report.txt` — summary report

## Project Structure
```
├── main.nf               # Nextflow pipeline
├── nextflow.config       # pipeline configuration
├── bin/
│   ├── parse_clinvar.py  # VCF parsing script
│   └── summary_stats.py  # summary statistics script
└── data/                 # input data (not tracked in git)
```
