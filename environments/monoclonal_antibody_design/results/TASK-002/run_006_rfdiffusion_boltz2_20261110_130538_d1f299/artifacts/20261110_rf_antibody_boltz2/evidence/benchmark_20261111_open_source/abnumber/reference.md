# AbNumber/ANARCI reference and comparison basis

## Reference sequence

- Reference antibody: H5 from PDB 35TL.
- Numbering convention: IMGT.
- H5 VH and VL were extracted from the validated chain mapping and compared with the generated candidate VH/VL sequences.

## Tool versions

- AbNumber: `0.4.4`.
- ANARCI-compatible backend: `2026.2.13.2`.

## Executed comparison

- Extracted IMGT CDR regions from H5 and each generated candidate.
- Calculated full VH identity, full VL identity and CDR3-H identity against H5.
- Shortlist CDR3-H identity range: 6.9–27.6%.
- Full VH/VL identity range: approximately 76–80% because the candidates retain the common framework context while changing CDR sequence content.

## Evidence

- Numbering output: `../../open_source_cdr_numbering.json`.
- Novelty outputs: `../../raw/platform_outputs/novelty_recomputed.json` and `../../raw/platform_outputs/novelty.json`.
