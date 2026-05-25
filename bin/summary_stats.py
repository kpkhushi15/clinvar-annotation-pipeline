import pandas as pd
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--input', required=True)
args = parser.parse_args()

df = pd.read_csv(args.input, low_memory=False)

# summary by clinical significance
sig_summary = df['clinical_significance'].value_counts().reset_index()
sig_summary.columns = ['clinical_significance', 'count']
sig_summary.to_csv('summary_stats.csv', index=False)

# report
with open('clinvar_report.txt', 'w') as f:
    f.write('ClinVar Variant Report\n')
    f.write('======================\n\n')
    f.write(f'Total variants: {len(df)}\n')
    f.write(f'Unique genes: {df["gene"].nunique()}\n')
    f.write(f'Unique conditions: {df["condition"].nunique()}\n\n')
    f.write('Top 10 genes by variant count:\n')
    top_genes = df['gene'].value_counts().head(10)
    for gene, count in top_genes.items():
        f.write(f'  {gene}: {count}\n')
    f.write('\nVariant types:\n')
    for vtype, count in df['variant_type'].value_counts().items():
        f.write(f'  {vtype}: {count}\n')

print('Report generated!')
