# TSLP / Tezepelumab IgDesign CDR redesign — run_001_subagent_20261128T051639Z

## Objective
Reference-backbone-conditioned heavy-chain CDR redesign of Tezepelumab against human TSLP (PDB 5J13).

## Inputs and frozen settings
- Reference: 5J13 chain A=TSLP antigen, B=VL lambda, C=VH. Native HCDR1 GFTFRTYG (pos 25-32), HCDR2 IWYDGSNK (50-57), HCDR3 ARAPQWELVHEAFDI (96-110).
- Generator: IgDesign @70431eef LM-Design + IgMPNN, ACVR2B-holdout checkpoints, 10x10x1=100 samples per scope, seed 0, temperature 0.5/0.5, light chain + antigen conditioned.
- Two separately labelled scopes: HCDR3-only and HCDR123. Framework, entire VL and antigen protected.
- Structural consistency: ABB2/ABB3/ABB3-LM/ESMFold; Kabsch CA over 230 Fv atoms vs 5J13 crystal; region CA RMSD in Angstrom; native control re-evaluated under identical protocol.

## Results
- HCDR123 AAR: 1-shot mean 0.761; best-of-100 per-CDR max hcdr1 0.875, hcdr2 1.000, hcdr3 0.667.
- HCDR3 AAR: 1-shot 0.533; best-of-100 max 0.667.
- Per-predictor native-control scRMSD and published values: see benchmark_comparison.csv.
- Ranked candidates: see shortlist.csv (rank by mean HCDR123 scRMSD across four predictors; CE, AAR and diversity reported separately).

## Interpretation
Computational sequence-structure compatibility only. No experimental affinity or function was measured. Released positive-control values remain source-reported context; new values are this run’s computations. Predictor discordance is preserved, not averaged away.

## Artifacts
designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, raw/, structures/.
See inputs/execution_records/stage_manifest.json for the frozen protocol and inputs/execution_records/plan.json for stage definitions.
