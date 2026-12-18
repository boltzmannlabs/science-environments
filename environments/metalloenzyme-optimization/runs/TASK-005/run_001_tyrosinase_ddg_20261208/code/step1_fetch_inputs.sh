#!/bin/bash
# Step 1: fetch nucleotide + protein records from NCBI (network egress verified 2026-12-08)
set -e
RUN=runs/TASK-005/run_001_tyrosinase_ddg_20261208
mkdir -p $RUN/inputs/raw
curl -s --max-time 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=MF288894.1&rettype=gb&retmode=text" -o $RUN/inputs/raw/MF288894.1.gb
curl -s --max-time 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=ATX68182.1&rettype=fasta" -o $RUN/inputs/raw/ATX68182.1.fasta
curl -s --max-time 60 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=ATX68183.1&rettype=fasta" -o $RUN/inputs/raw/ATX68183.1.fasta
