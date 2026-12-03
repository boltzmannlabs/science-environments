# FreeSASA reference and comparison basis

## Reference structure

- Complex: experimental H5–PD-L1 complex from PDB 35TL.
- Chain mapping: A = PD-L1; B/C = H5 VH/VL.
- Separate component structures were generated from the same PDB without coordinate changes.

## Tool and protocol

- Tool: FreeSASA.
- Version: `2.2.1`.
- Quantity: total solvent-accessible surface area for the complex, antibody component and antigen component.
- Buried surface area definition:

```text
BSA = (SASA_antibody + SASA_antigen - SASA_complex) / 2
```

The same component separation and equation were applied to the five generated shortlist complexes.

## Native reference result

| Metric | H5/PD-L1 reference |
|---|---:|
| Complex SASA | 17,861.35 Å² |
| Antibody SASA | 12,373.10 Å² |
| PD-L1 SASA | 7,190.78 Å² |
| Buried surface area | 851.26 Å² |

## Evidence

- Parsed reference metrics: `../reference_metrics/reference_metrics.json`
- Candidate metrics: `../candidate_metrics.csv`
