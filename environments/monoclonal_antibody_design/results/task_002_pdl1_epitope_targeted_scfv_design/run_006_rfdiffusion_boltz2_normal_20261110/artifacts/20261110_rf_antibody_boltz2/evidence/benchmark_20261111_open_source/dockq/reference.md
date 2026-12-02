# DockQ reference and comparison basis

## Reference structure

- Native reference: PDB 35TL.
- Predicted reference model: `reference/task002_h5_pdl1_model_0.pdb`.
- Chain mapping for both structures: A = PD-L1; B = H5 VH; C = H5 VL.

## Tool and protocol

- Tool: DockQ.
- Source version: `DockQ-2.1.3`.
- Mapping: `ABC:ABC`.
- Comparison: Boltz-2 H5 prediction against experimental 35TL coordinates.
- DockQ was used for native-vs-predicted reference validation. It was not used as a substitute for the Germinal iAlign interface-similarity metric.

## H5 reference validation result

| Interface | DockQ | iRMSD (Å) | LRMSD (Å) | fnat | Clashes |
|---|---:|---:|---:|---:|---:|
| AB | 0.714 | 1.746 | 3.266 | 0.846 | 0 |
| AC | 0.768 | 1.298 | 3.226 | 0.857 | 0 |
| BC | 0.692 | 1.781 | 2.827 | 0.762 | 1 |
| **Total over 3 interfaces** | **0.725** | — | — | — | — |

## Evidence

- Raw output: `../raw/h5_dockq.stdout.txt`
- Parsed result: `../open_source_benchmark.json` under `h5_dockq`.
