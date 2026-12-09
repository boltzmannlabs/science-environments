# Execution Log — TASK-001 RUN-20261208-001 (2026-12-08, UTC)

## Chronology

1. **Resume decision.** Prior partial attempt at RUN-20261208-001 had passed construct verification
   (11 constructs) but stopped. Resumed rather than restarted; run ID and verification reused.
2. **Capability discovery.** Local Boltz-2 CLI (conda env `mosaic-local`, weights cached in
   `~/.boltz`, RTX 3090), GROMACS (`task002_md`), Protenix (`protenix_fresh`, subcommand `pred`),
   analysis stack gemmi/biotite/freesasa/numpy in `mosaic-local`.
3. **Run-record config.** `resolved_config.json` + `input_manifest.json` written with SHA-256 of
   5M2J.pdb, 4GRW.pdb, verify_and_build.py, constructs.json.
4. **Boltz-2 driver (`code/run_boltz2.py`).** 17 pairs asserted (9 published + 8 new designs).
   Flags: `--use_msa_server --recycling_steps 3 --sampling_steps 100 --accelerator gpu`.
   - Two duplicate concurrent driver processes were found via `ps` after an interrupted launch;
     all were killed, the partial `Bsn3-1__IL23/results` dir removed, manifest renamed
     `driver_manifest_partial_superseded.json`, and ONE clean resumable driver relaunched
     (completion detection via `rglob("*_model_0.cif")`).
   - All 17 pairs completed rc=0 (manifest: 9 ok + 8 cached-skip; logs/boltz2_driver.log).
     Final background-process confirmation: "driver finished: 17/17 ok" (proc_9272401b72b7,
     exit 0, 13:27–13:55 UTC). The killed duplicate drivers' partial outputs (proc_54f4ecca5431
     exit 1 KeyError on old schema; proc_aa8e12150614 SIGTERM mid-Bsn3-1__IL23) were cleaned up
     before the relaunch; Bsn3-1__IL23 was re-predicted fresh by the clean driver (DONE rc=0).
5. **Interface analysis (`code/analyze_predictions.py`).** freesasa API resolved during run:
   `freesasa.calc(freesasa.Structure(pdb)).totalArea()` (no `calcSasa`; `ShrakeRupley` is a string
   constant). SASA computed by filtering written PDB text (chain col 21, resSeq 22:26, H excluded).
   17/17 pairs `ok` → `metrics.csv`, `pair_analysis.json` (logs/analyzer.log).
6. **Developability (`code/developability.py`).** Heuristic sequence screen; explicit
   `linker`/`linker_length` annotations from constructs.json used instead of a length heuristic.
   All 11 constructs risk=low.
7. **Orthogonal cross-validation (`code/cross_validate_protenix.py`).** Protenix base v1.0.0,
   seed 101, cycle 10, step 200, sample 1, on 4 pivotal pairs (Bsn3-1 × both targets,
   ND4-V2G2E2G2 × both targets). 4/4 ok. Disagreements recorded explicitly in
   `cross_validation_protenix.csv` (Protenix looser/more-clashing IL-23 ternary interfaces).
8. **Freeze → rank → join (`code/rank_and_evaluate.py`).** Fixes applied during run:
   confidence key names (`conf_confidence_score`, `conf_complex_plddt`), target normalization
   (IL23 → IL-23), pLDDT gate on 0–1 scale, clash penalty instead of hard exclusion.
   Outputs: `shortlist.csv` (22 rows, 17 rankable), `delta_vs_control.csv` (8 rows),
   `model_agreement.csv` (21 rows), `benchmark_comparison.csv` (17 rows).
9. **Deliverables.** `predictions.csv`, `provenance.json` (118 artifacts checksummed),
   `REPORT.md` (results), `comparison.md` (benchmark/evaluation). run.json lifecycle → completed.

## Failures / anomalies retained

- `nohup &` background launch returned exit −1 → switched to background-process tool.
- Duplicate driver processes (manifest race) → killed, cleaned, single relaunch.
- freesasa/gemmi API mismatches (3 rounds) → resolved by direct API probing; see step 5.
- Protenix transient `results/ERR` dir during ND4-V2G2G2__TNF run cleared on retry-completion
  (rc=0, cif present).
- First rank script run crashed on missing `linker_key` column and empty agree table → patched.

## Not executed (declared)

- MD simulation (`md/RUN-20261208-001.json` present as plan; task002 NVT-failure diagnostics
  document the equilibration risk). No free-energy recomputation of published ΔGbind.
- No git commit/push (per instruction). Previous runs untouched.