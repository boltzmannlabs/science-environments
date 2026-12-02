# Review disposition addendum — run_001_subagent_20261128T051639Z

This documentation-only addendum closes the two non-blocking warnings from the final result review (leaf `sa-0-9ea5ffc5`, `phase=result_review`). No scientific value, stage output or frozen protocol is changed.

## EVR-RR-06 — comparison.md addendum availability

The reviewer reported the benchmark `comparison.md` addendum as missing at its read time; its native read grant was denied for task-owned paths. MAIN independently verifies on disk that the additive section "Campaign subagent run: run_001_subagent_20261128T051639Z" is present in `benchmark/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign/comparison.md` (size 8162 bytes), appended after the two earlier completed-run sections without replacing them. This is a reviewer visibility limitation, not an absent artifact or an overwrite defect. No source-reported positive-control value was altered.

## EVR-RR-07 — two pLDDT conventions

Both conventions reproduce from the saved PDB B-factor columns and are labelled by scope:

- `metrics.json` / `esmfold_predictions.json` `mean_plddt` (84.17–84.73) is the mean over all 244 residues of the VH–linker–VL construct, matching the predictor's own output array.
- `metrics.json` / `scrmsd_analysis.json` structural `mean_plddt` (87.41–87.99) and the report/comparison tables are the Fv-only mean over VH (1–122) plus VL (138–244), with the 15-residue linker excluded, matching the structural-evaluation atom scope.

These are distinct, correctly scoped descriptive values; neither enters AAR or scRMSD ranking. The headline numbers (HCDR3 1-shot AAR 0.4667, pool max 0.6667, `ig123_s084` Fv 0.263 Å) are unaffected.

All blocking findings: none. Artifact hashes were independently recomputed by MAIN and match the review leaf record hash `6b740be6b052158d62c04b0ea9e22703baa6fcab2bf3f29fe0feb3870daebecf`.
