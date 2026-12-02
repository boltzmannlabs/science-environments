# Post-repair result-review disposition addendum — run_001_subagent_20261128T051639Z

Versioned documentation-only addendum closing the two non-blocking warnings from the fresh post-validation review (leaf `sa-0-d91a91f4`, `phase=result_review`, started 1795874490 > stage validation 1795874335). No scientific value, metric, endpoint, protocol or frozen artifact is changed.

## rr-evidence-008 — pLDDT averaging conventions

Two pLDDT descriptors in `metrics.json` use different, valid averaging scopes and are labelled here:

- `structural_consistency.models[].mean_plddt` (84.17–84.73) = mean CA pLDDT over all 244 residues of the VH–linker15–VL construct, matching the predictor's own output array.
- `structural_consistency.values[].mean_plddt` and `analysis/scrmsd_analysis.json` (87.41–87.99) = Fv-only mean over VH (1–122) plus VL (138–244), with the 15-residue linker excluded, matching the structural-evaluation atom scope and reported in `report.md`/`benchmark_comparison.csv`.

Both reproduce from PDB B-factor columns with their stated masks. Neither enters AAR or scRMSD ranking; no endpoint is affected.

## rr-evidence-009 — scfv_sha256 descriptor

`metrics.json structural_consistency.models[].scfv_sha256` is a derived descriptor hashing the normalized scFv sequence/construct representation, NOT the raw ESMFold PDB file bytes; the two are not expected to match. The authoritative structural file hashes are those in `configs/stage_manifest.json`, which verify byte-for-byte against the on-disk PDBs and were validated in stage `R4_struct`. The structural artifacts are intact; the descriptor is documentation only and no endpoint is blocked.

## Overall

All 9 fresh review findings are verified. Seven are positive audit confirmations (rr-evidence-001..007); the two warnings above are closed by this addendum with no scientific change. The corrected antigen reaffirmation `sa-0-41d1507e` is present with literal canonical fields, and the prior corrupt leaf/ledger are preserved as historical in `execution/ledger_backups/repair_20261128T134526Z`.
