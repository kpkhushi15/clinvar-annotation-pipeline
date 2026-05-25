import gzip
import pandas as pd
import argparse

def parse_clinvar(vcf_file, output_file, clinsig_filter=None):
    records = []
    
    with gzip.open(vcf_file, 'rt') as f:
        for line in f:
            # skip header lines
            if line.startswith('#'):
                continue
            
            fields = line.strip().split('\t')
            chrom  = fields[0]
            pos    = fields[1]
            ref    = fields[3]
            alt    = fields[4]
            info   = fields[7]
            
            # parse INFO field into a dictionary
            info_dict = {}
            for item in info.split(';'):
                if '=' in item:
                    key, value = item.split('=', 1)
                    info_dict[key] = value
            
            clinsig  = info_dict.get('CLNSIG', 'Unknown')
            gene     = info_dict.get('GENEINFO', 'Unknown').split(':')[0]
            vartype  = info_dict.get('CLNVC', 'Unknown')
            condition = info_dict.get('CLNDN', 'Unknown')
            review   = info_dict.get('CLNREVSTAT', 'Unknown')
            
            # apply filter if given
            if clinsig_filter:
                filters = [f.strip() for f in clinsig_filter.split(',')]
                if not any(f in clinsig for f in filters):
                    continue
            
            records.append({
                'chromosome': chrom,
                'position':   pos,
                'ref':        ref,
                'alt':        alt,
                'gene':       gene,
                'clinical_significance': clinsig,
                'variant_type': vartype,
                'condition':  condition,
                'review_status': review
            })
    
    df = pd.DataFrame(records)
    df.to_csv(output_file, index=False)
    print(f"Done! {len(df)} variants written to {output_file}")
    return df

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--vcf',    required=True, help='ClinVar VCF gz file')
    parser.add_argument('--output', required=True, help='Output CSV file')
    parser.add_argument('--filter', required=False, help='Filter by clinical significance e.g. Pathogenic,Benign')
    args = parser.parse_args()
    
    parse_clinvar(args.vcf, args.output, args.filter)