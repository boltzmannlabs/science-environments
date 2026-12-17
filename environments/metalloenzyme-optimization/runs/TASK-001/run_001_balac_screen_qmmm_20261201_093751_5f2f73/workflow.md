# Workflow — TASK-001 / run_001_balac_screen_qmmm_20261201_093751_5f2f73

- **Task ID:** `TASK-001` (Multicopper laccase `baLAC` TCCC11368 ABTS turnover optimization)
- **Run ID:** `run_001_balac_screen_qmmm_20261201_093751_5f2f73` (`previous_run_id`: `TASK-001_20261201T095010Z`; SCI session `20261201_093751_5f2f73` / `metalloenz_1`)
- **Final status:** `partial` (stopped cleanly at WT copper-parameter preparation gate; `0` background jobs running)

## Executed Stages

| Stage | Tools / Models | Status | Key Observed Result |
| --- | --- | --- | --- |
| S1 — Sequence & structure screening | Boltzmann `Protein_Structure_Prediction`, `Enzymes` (`TemBERTureTm`), `Kinetic Kcat`, `CatPred`, `KcatNet`, `NetSolP`, `ThermoMPNN`, `MolProbity` | Completed | Evaluated canonical WT (`498 aa`, 3 replicates) and 4 single substitutions (`S224T`, `T257S`, `Q370N`, `L378I`); built 7 holo geometric models (`4 Cu` each). |
| S2 — Static protonation (pH 5.0) | PROPKA `3.5.1` (heavy-only, metal-free) | Completed | Completed 5 matched metal-free pKa predictions; recorded copper-donor tautomer and thiolate hypotheses without fabricating holo pKa. |
| S3 — Bonded WT MD preparation gate | OpenMM (`baLAC_reference_bonded_RO_v1`) | Failed gate | Fixed verified PBC-restraint bug and ran 20 ps diagnostic MD; model still failed WT copper-site geometry checks (`WT_preparation_pass = false`). |
| S4 — T1 copper-site QM optimization | PySCF DF-UB3LYP/def2-SVP + D3BJ (`T1_quantum_v1`, `T1_context_v2`, `T1_embedded_v3`) | Completed (T1 gate passed) | 42-atom gas-phase model converged; embedded T1 model **passed** stationarity gates (`maxgrad = 0.000298`, `rms = 0.000137` Eh/Bohr). |
| S5 — Embedded TNC QM optimization | PySCF DF-UB3LYP/def2-SVP + D3BJ (`TNC_embedded_v2`) | Blocked at physical floor | Ran 51 evaluations across 19 attempts / 3 independent restarts; confirmed convergence plateau at `maxgrad = 0.00245–0.00247` Eh/Bohr vs `0.00045` gate (5.5× gap) in frozen 8,022-atom environment. |
| S6 — WT reference export | `WT_reference_v4` | Exported (unvalidated) | Exported 498-aa / 4-Cu candidate PDB marked `parameter_set_ready = false`; blocked whole-WT MD (`0 ns`), mutant preparation (`0`), and pilot/production MD (`0 ns`). |
