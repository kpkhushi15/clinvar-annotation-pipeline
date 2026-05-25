#!/bin/bash -ue
python3 /Users/khushboo/Desktop/cv/exercise/cv/bin/parse_clinvar.py         --vcf clinvar.vcf.gz         --output clinvar_parsed.csv         --filter "Pathogenic,Likely_pathogenic"
