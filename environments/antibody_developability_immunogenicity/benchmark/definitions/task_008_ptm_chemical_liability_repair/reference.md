# Benchmark: Structure-Aware PTM Chemical Liability Scanning and Repair

**Task ID:** `task_008_ptm_chemical_liability_repair`

**Task:** [Structure-Aware PTM Chemical Liability Scanning and Repair](../../../tasks/task_008_ptm_chemical_liability_repair/task.md)

## Target and Published Comparison Scope

**Domain context:** CMC chemical stability and shelf-life engineering for therapeutic mAbs. **Endpoint:** Solvent-exposed PTM liability elimination + interface ddG & CDR RMSD retention.

**Published dataset / anchor scope:** Curated therapeutic mAb PTM liability complexes from Thera-SAbDab / SAbDab.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Sydow et al. (*PLOS ONE* 2014) Asn deamidation/Asp isomerization; Lu et al. (*mAbs* 2019) clinical mAb PTM survey.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Sydow et al. (2014) | Structural risk rule | Solvent accessibility + loop flexibility govern actual CDR deamidation/isomerization rates |
| Lu et al. (2019) | Clinical mAb PTM survey | Reference prevalence of NG/DG/N-X-S/T liabilities across 131 clinical mAbs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_008_ptm_chemical_liability_repair/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report motif removal and predicted binding retention separately; never trade away epitope contact without flagging.
