# Prodigy reference and comparison basis

## Reference structure

- Complex: H5 anti-PD-L1 scFv bound to the PD-L1 V-like domain.
- Experimental structure: PDB 35TL.
- Chain mapping used for the benchmark: chain A = PD-L1; chains B and C = H5 VH and VL.
- Prodigy selection: antibody chains `B,C` against antigen chain `A`.
- Input used: `../reference_metrics/h5_native_35TL_complex.pdb`.

## Tool and protocol

- Tool: Prodigy protein–protein interface affinity estimator.
- Version: `prodigy-prot 2.4.0`.
- Execution mode: existing assembled PDB complex; no docking or structure modification.
- Command pattern: `prodigy <complex.pdb> --selection B,C A`.
- Reported quantities: intermolecular contacts, estimated binding affinity and estimated dissociation constant.

## Native reference result

| Metric | H5/PD-L1 reference |
|---|---:|
| Intermolecular contacts | 55 |
| Predicted affinity | -8.6 kcal/mol |
| Predicted Kd | 4.6 × 10^-7 M |

The generated candidates were scored with the same tool and chain-selection convention. Prodigy values are computational estimates on a common scale and are used as supporting interface evidence, not as experimental affinity measurements.

## Evidence

- Raw output: `../reference_metrics/h5_native_35TL_prodigy.stdout.txt`.
- Parsed reference metrics: `../reference_metrics/reference_metrics.json`.
- Candidate metrics: `../candidate_metrics.csv`
