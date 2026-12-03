# Task 002 benchmark workflow

## Objective

Compare the Germinal H5/PD-L1 reference complex with the retained RF-Antibody-generated PD-L1 scFv candidates using one documented structural protocol and clearly separated predictor-specific metrics.

## Workflow

1. Use PDB 35TL as the experimental H5/PD-L1 reference.
2. Preserve the chain convention A = PD-L1, B = VH and C = VL.
3. Convert the five candidate mmCIF complexes into standardized PDB files with the same chain convention.
4. Evaluate the experimental reference, local Boltz-2 H5 reconstruction and five shortlisted candidates with the same contact and FreeSASA definitions.
5. Run Prodigy on antibody chains B,C against PD-L1 chain A.
6. Run DockQ only for native-vs-predicted H5 reference validation.
7. Run Foldseek as a supplementary structural-similarity analysis.
8. Compare the candidate-level values with the published Germinal values while preserving metric scope and predictor identity.
9. Keep `rf0_d0` as an off-epitope contrast and do not rank it as an epitope-targeted success.

## Common definitions

- Heavy-atom interface contact: distance ≤5.0 Å between antibody chains B/C and antigen chain A.
- Hotspot set: PD-L1 residues 37, 39, 41, 96 and 98.
- Buried surface area: `(SASA_antibody + SASA_antigen - SASA_complex) / 2` from FreeSASA.
- Prodigy selection: `B,C` versus `A`.
- DockQ mapping: `ABC:ABC` for the H5 predicted/native comparison.

## Outputs

- Candidate-level metrics: `candidate_metrics.csv`.
- Reference-level metrics: `reference_metrics/reference_metrics.json`.
- Consolidated comparison: `../benchmark_comparison.md`.
- Tool reference documents: `prodigy/reference.md`, `freesasa/reference.md`, `dockq/reference.md`, `foldseek/reference.md`, `boltz2/reference.md` and `abnumber/reference.md`.
