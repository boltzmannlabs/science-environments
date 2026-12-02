# Source package — task_023_abagym_antibody_interface_mutation_scoring / run_001_subagent_20261129T105945Z

## Method

Assessment of the released 659-variant EGFR/cetuximab antibody-interface panel. No sequences were redesigned. Three pre-registered, scientifically distinct workflows were scored: WF1 ThermoMPNN single-site stability ddG, WF2 in-complex relative solvent accessibility, and WF3 equal-weight rank aggregation. Score direction, full panel, top-5% threshold/tie rule and parent controls were frozen before the evaluator-only label join (see `inputs/preregistration.json`).

## Input preparation

- Pinned `AbAgym_data_full_interface.csv` acquired from the AbAgym repository at commit `87af82ad68bb90921e15fb8b79c7bcb1d05b23d3` and verified against its git blob SHA (`116477ac…`); local sha256 `41685353264a838f9c3ecfa96bb567dd607d49142f1f4543a52b800ad058a959`.
- Prepared `Cetuximab_1yy9.pdb` extracted from the pinned `PDB_files.zip` (git blob `39a15287…`).
- 659 unique H/L mutations selected by exact `DMS_name`; metadata's 608 retained as discrepancy.
- ANARCI Kabat numbering + explicit WT-identity-verified CDR-H3 offset corrections; all 659 substitutions verified against the parent.
- Label columns were excluded from `inputs/scoring_panel.json` and all scoring code; joined only after the score-freeze hash check into `raw/evaluation_labels_isolated.csv`.

## Stages and resources

- Research: `antibody-specialist-v2` → `monoclonal-research-coordinator` → five approved workers (antigen-researcher-v2, antibody-tool-scout-v2, antibody-workflow-scientist-v2, monoclonal-benchmark-analyst, monoclonal-evidence-reviewer-v2); leaf records under `../../../../research/returns/`. Research/planning only; no scientific execution or label evaluation by workers.
- WF1: GPU under shared lock, 2026-11-29T12:01:20Z–12:01:29Z, exit 0, 659/659 scored; log `../../../../raw/WF1_thermompnn_run.log`.
- WF2: CPU FreeSASA, 8019 atoms, 1044 residues, 659/659 scored.
- WF3: deterministic rank aggregate; frozen bundle sha256 `3d4ac120…` at 12:04:34Z before label join.
- Evaluation: scipy spearmanr, sklearn roc_auc_score, 2000-resample bootstrap (seed 20261129); 33 positive / 626 negative.

## Selection criteria

Top-20 binding-retaining selected from frozen WF1 predicted ddG (lowest), with deterministic `mut_name` tie-break; no label used. Metrics use the frozen population and direction; negative results retained.
