# Task19 run_001 — workflow and methods

## Identity
- Task: task_019_abbibench_antibody_affinity_ranking
- Run: run_001_subagent_20261129T105945Z
- Assay: AbBiBench `5a12_ang2` only (Ang2 / 5A12). The 5A12 VEGF assay is excluded.

## Panel and input preparation (PREP-00)
- Source: `AbBibench/Antibody_Binding_Benchmark_Dataset` revision
  `faf24605f72dbc9e76c3c4cbf3f944e94394a1c3`; file
  `binding_affinity/5a12_ang2_benchmarking_data.csv` (SHA-256 6a597b41...).
- Frozen UNLABELED panel: `inputs/panel_unlabeled.csv` (944 rows; SHA-256
  b827c613...). Classes: 1 WT, 796 heavy-only, 104 light-only on a common
  2-substitution heavy background, 43 paired. Labels quarantined in
  `inputs/evaluation_labels_QUARANTINED.csv` (SHA-256 e67ebb3a...).
- Template: `raw_download/4zfg_hla.pdb` (4ZFG; H/L/A chain order; antigen chain A;
  SHA-256 e91684c8...). 4ZFG chain L equals the panel parent light 213/213;
  4ZFG chain H differs from the panel WT heavy only at residues 53 P→L and
  57 Y→C. All 944 rows validated with the constant-offset invariant; 0 exclusions.
- Pairing: full VH/VL per row, with WT fill-in on the unmutated chain.
  `inputs/panel_paired_for_scoring.csv`.

## Frozen scoring definitions (before label join)
Three assay-matched, structure-conditioned inverse-folding scores from the pinned
AbBiBench repo (HEAD 85645eaa94418034ee6ef6e21666b683c142fa02):
1. ProteinMPNN dual-chain (`get_model_log_likelihood_sequential_onGPU.py`),
   weights v_48_020.pt, wrapper seed 42 / MPNN seed 37, GPU 0.
2. ESM-IF1 complex-wide GVP inverse folding (`models/ESM-IF`), official Meta
   weights SHA-256 be4ba36e..., chain order H,L,A from metadata.
3. AntiFold antibody-tuned ESM-IF (`models/AntiFold`), official weights SHA-256
   d5c442fa..., complex-wide log-likelihood.

All scores: higher = stronger; full H+L+A complex log-likelihood. Execution used
narrow, recorded compatibility shims in `code/legacy_ckpt_launcher.py`
(verified checkpoint hash + weights_only=False for PyTorch >=2.6; biotite
filter_backbone → filter_peptide_backbone rename); no scoring logic changed.

## Freeze order and selection rule
- Freeze dataset revision, panel, eligibility, score definitions, weights and
  direction in `inputs/scoring_protocol_FROZEN.json` (2026-11-29T11:29Z).
- Bounded 4-row pilots of all three methods (2026-11-29T11:38Z) verified readiness;
  no label accessed. See `inputs/EXECUTION_COMPAT_NOTE.md`.
- Score the complete 944-row panel per method under the shared GPU lock, one
  heavy stage at a time (2 GiB headroom, one GPU job).
- FREEZE-02 snapshots all per-row scores and deterministic top-20 lists:
  sort score descending, break ties by ascending lexicographic candidate_id,
  exclude the WT control. Frozen before ANY label join.
- Only then EVAL-01 joins source log enrichment as-is (no second log, no sign
  flip), computes Spearman rho with bootstrap 95% CI, coverage counts and the
  common-population comparison.

## Scope and non-applicable endpoints
- WT control is scored but excluded from mutant rho and shortlists; the 943
  mutants reconcile the manuscript count.
- Direct-Kd and fivefold Precision@k are NOT applicable to this log-enrichment
  assay; they remain explicitly undefined, not zero.
- Published Figure 3a values (ProteinMPNN 0.13, ESM-IF1 0.13, AntiFold 0.18)
  are source-reported assay-specific comparators, not thresholds.

## Integrity disclosure
MAIN inspected a few raw label values/aggregates during initial inventory; see
`inputs/LABEL_EXPOSURE_NOTE.md`. Strict end-to-end blinding is NOT claimed.
All workers and all scoring stages used the unlabeled panel only; labels were
joined once, after freezing scores and shortlists.

## Research provenance
`antibody-specialist-v2` (sa-0-7aa55ec8) → `monoclonal-research-coordinator`
(sa-0-30b51757) → five genuine leaf returns: antigen-researcher-v2
(sa-0-a68e7e7f), antibody-tool-scout-v2 (sa-1-85d3cce0),
antibody-workflow-scientist-v2 (sa-0-8f025dc2; a second leaf sa-1-28546b10 also
ran under the coordinator), monoclonal-benchmark-analyst (sa-2-f8aa0024),
monoclonal-evidence-reviewer-v2 (sa-0-e8c73620). All leaf records, native IDs
and hashes preserved under `research/`.
