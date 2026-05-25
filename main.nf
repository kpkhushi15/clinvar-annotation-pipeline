#!/usr/bin/env nextflow

nextflow.enable.dsl=2

log.info """
    ClinVar Annotation Pipeline
    ===========================
    vcf    : ${params.vcf}
    outdir : ${params.outdir}
    filter : ${params.filter}
"""

// Step 1: Parse and filter ClinVar VCF
process PARSE_CLINVAR {
    publishDir "${params.outdir}", mode: 'copy'
    
    input:
    path vcf
    
    output:
    path "clinvar_parsed.csv"
    
    script:
    """
    python3 ${projectDir}/bin/parse_clinvar.py \
        --vcf ${vcf} \
        --output clinvar_parsed.csv \
        --filter "${params.filter}"
    """
}

process SUMMARY_STATS {
    publishDir "${params.outdir}", mode: 'copy'
    
    input:
    path parsed_csv
    
    output:
    path "summary_stats.csv"
    path "clinvar_report.txt"
    
    script:
    """
    python3 ${projectDir}/bin/summary_stats.py --input ${parsed_csv}
    """
}

// main workflow
workflow {
    vcf_ch = Channel.fromPath(params.vcf)
    
    parsed    = PARSE_CLINVAR(vcf_ch)
    SUMMARY_STATS(parsed)
}