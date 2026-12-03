# Execution summary — Task19 run_001_subagent_20261129T105945Z

## Preparation
- Exact task/benchmark/spec hashes verified against `input_pins.json`.
- Pinned AbBiBench dataset revision `faf24605f72dbc9e76c3c4cbf3f944e94394a1c3`
  downloaded: `5a12_ang2` panel (944 rows = 943 mutants + 1 WT control),
  `5a12_vegf` panel retained only as a separate-scope input (never scored here),
  4ZFG template `4zfg_hla.pdb`.
- Unlabeled panel frozen at 2026-11-29T11:07:08Z; labels quarantined. Limited
  prior label inspection disclosed honestly; strict end-to-end blinding not claimed.
- AbBiBench evaluation code pinned at commit `85645eaa94418034ee6ef6e21666b683c142fa02`.
- ESM-IF1 and AntiFold checkpoints obtained from their official sources and hashed.

## Research and plan
- `antibody-specialist-v2` research hierarchy completed with five genuine named
  leaves and an independent preflight verdict (ready-with-gates). All 50 findings
  were imported to the ledger and resolved as incorporated.
- Ledger plan frozen (sha256 699d1085...): 7 stages across 4 workflows; three
  assay-matched inverse-folding scorers plus label-isolated evaluation and packaging.

## Tools and execution
- ProteinMPNN dual-chain scorer (v_48_020.pt), ESM-IF1 official checkpoint, and
  AntiFold official checkpoint, all using pinned AbBiBench scoring code.
- Bounded 4-row pilots for all three passed before full-panel launches. Narrow
  recorded compatibility shims only (PyTorch weights_only and biotite rename).
- Full panel: 944 scheduled rows per model, GPU 0, serialized under the shared
  lock with 2 GiB headroom; one heavy GPU job at a time.

## Outputs and counts
- Final counts, Spearman rho, bootstrap CIs and top-20 shortlists are written to
  `results/task_019_abbibench_antibody_affinity_ranking/run_001_subagent_20261129T105945Z/`
  (`metrics.csv`, `benchmark_comparison.csv`, `report.md`, `shortlist.csv`).

## Decisions
- WT control scored but excluded from mutant rho and top-20.
- No second logarithm of source log-enrichment labels; no sign flipping.
- Spearman rho computed on eligible matched mutants only; negative results retained.
- Source Figure 3a values recorded as source-reported, conditionally comparable.
- Direct-Kd Precision@k remains not applicable, not zero.
