# Boltz-2 reference and comparison basis

## Reference benchmark

- Published study: Germinal PD-L1/H5 benchmark.
- Experimental reference: PDB 35TL; EMDB EMD-77181.
- Published H5 predicted-versus-experimental global Cα RMSD: 1.25 Å.
- Local reference reconstruction: Boltz-2 prediction of the fixed H5 VH/VL and PD-L1 sequences, followed by Cα comparison with 35TL.

## Executed workflow

1. Generate 20 RF-Antibody candidates.
2. Select 10 candidates for local structure prediction.
3. Predict candidate–PD-L1 complexes sequentially with open-source Boltz-2.
4. Calculate confidence and interface metrics.
5. Select four epitope-engaged candidates and retain one off-epitope contrast control.

## Local H5 reconstruction

| Metric | Result |
|---|---:|
| Global H5 antibody Cα RMSD | 14.94 Å |
| H5 VH Cα RMSD | 19.11 Å |
| H5 VL Cα RMSD | 8.23 Å |
| Whole-complex Cα RMSD | 12.72 Å |
| Boltz-2 pTM | 0.944 |
| Boltz-2 ipTM | 0.926 |

The published 1.25 Å value and the local 14.94 Å value are retained as separate results because they come from different model roles and protocols.

## Evidence

- H5 comparison: `../../task002_h5_rmsd.json`.
- Candidate metrics: `../candidate_metrics.csv`.
- Candidate structures: `../../../structures/`.
