# Result report — TASK-001 / run_001_balac_screen_qmmm_20261201_093751_5f2f73

## Execution identity

- **Environment:** `metalloenzyme-optimization`
- **Task ID:** `TASK-001` ([Multicopper laccase turnover optimization](../../../tasks/TASK-001-multicopper-laccase-turnover-optimization/task.md))
- **Run ID:** `run_001_balac_screen_qmmm_20261201_093751_5f2f73` (`previous_run_id`: `TASK-001_20261201T095010Z`)
- **SCI session:** `20261201_093751_5f2f73` (`metalloenz_1`)
- **Execution status:** `partial` (`WT_parameter_model_rejected_by_preparation_gate`; stopped cleanly with zero active background processes)
- **Scientific outcome:** `Rejected` (`0` eligible shortlisted variants, `parameter_set_ready: false`, `0 ns` production MD; see [`evaluation.json`](evaluation.json))
- **Start / end (UTC):** `2026-12-01T09:37:51Z` / `2026-12-06T16:36:48Z`

## Configuration

- **Config ID:** `CFG-TASK-001-run_001_balac_screen_qmmm_20261201_093751_5f2f73` (version `1`)
- **Configuration file:** [`config/tasks/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73.json`](../../../config/tasks/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73.json)
- **Target condition:** `pH 5.0`, `80 °C` (`353.15 K`), `1.25–12.5 mM` ABTS, native four-copper centre (T1 + TNC)
- **Declared mutation policy:** single substitutions at `224`, `257`, `370`, `378`; all copper-coordinating shells protected.

## Inputs

Canonical wild-type `baLAC` (`TCCC11368`, `498 aa`, SHA-256 `a527d8dc53cb2ca85beb237368432168d2ead78e825e076b5005a89f0843f9ba`), homologous CotA crystal references (`1GSK`, `1UVW`, `3ZDW`), declared variant library (`WT`, `S224T`, `T257S`, `Q370N`, `L378I`), and chemistry/sampling plans are checksummed in [`input_manifest.json`](../../../runs/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/input_manifest.json).

## Method

1. **Sequence & structure screening:** Executed 10 authorized Boltzmann/ToolUniverse jobs (`Protein_Structure_Prediction`, `Enzymes` / `TemBERTureTm`, `Kinetic Kcat`, `CatPred`, `KcatNet`, `NetSolP`, `ThermoMPNN`, `MolProbity`) across canonical WT (3 structure replicates) and 4 single-substitution variants, building 7 holo geometric models (`4 Cu` atoms each).
2. **Static protonation:** Ran heavy-only metal-free `PROPKA 3.5.1` at pH 5.0 across 5 matched structures; recorded copper-donor tautomer and `C471` thiolate hypotheses without fabricating holo pKa values.
3. **Bonded WT MD gate (`bonded_ro_v1`):** Constructed explicit reference-bonded RO WT topology in OpenMM, fixed a verified periodic-restraint implementation bug, and ran a 20 ps diagnostic MD; model failed WT copper-site geometry checks (`WT_preparation_pass = false`).
4. **T1 & TNC QM parameterization (`T1_quantum_v1`, `T1_context_v2`, `T1_embedded_v3`, `TNC_embedded_v2`):** Ran DF-UB3LYP/def2-SVP + D3BJ optimizations in PySCF. Embedded T1 passed stationarity gates (`maxgrad = 0.000298`, `rms = 0.000137` Eh/Bohr). Embedded TNC ran 51 evaluations across 19 attempts / 3 independent restarts and confirmed a physical convergence floor at `maxgrad = 0.00245–0.00247` Eh/Bohr vs the `0.00045` gate (5.5× gap) under the frozen 8,022-atom environment.
5. **WT reference export (`WT_reference_v4`):** Exported unvalidated 498-aa / 4-Cu candidate PDB (`parameter_set_ready = false`); correctly halted before whole-WT MD, mutant preparation (`0`), and pilot/production MD (`0 ns`).

## Results

### Screening predictions (condition-unspecified ML models; not pH 5.0 / 80 °C activity)

| Variant | Kinetic `kcat` (`s⁻¹`) | `Δ log10 kcat` | CatPred `Δ log10` | ThermoMPNN `ΔΔG` (`kcal mol⁻¹`) | Predicted `ΔTm` (`°C`) | NetSolP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `WT` | `22.4744` | `+0.00000` | `+0.0000` | `+0.0000` | `+0.0000` | `0.5395` |
| `S224T` | `22.5409` | `+0.00128` | `-0.0010` | `+0.2975` | `+0.0132` | `0.5509` |
| `T257S` | `21.5749` | `-0.01774` | `+0.0210` | `+0.3898` | `-0.0965` | `0.5392` |
| `Q370N` | `22.8643` | `+0.00747` | `+0.0210` | `+0.2684` | `-0.1820` | `0.5603` |
| `L378I` | `22.3459` | `-0.00249` | `+0.0010` | `-0.4792` | `+0.1568` | `0.5503` |

### Chemical-validation & QM/MM gate summary

- **T1 embedded DFT (`T1_embedded_v3`):** **PASS** (`maxgrad = 0.000298` ≤ `0.00045` Eh/Bohr, `rms = 0.000137` ≤ `0.00030` Eh/Bohr).
- **TNC embedded DFT (`TNC_embedded_v2`):** **FAIL / PLATEAU** (`best maxgrad = 0.00247` Eh/Bohr across 51 evaluations / 19 attempts / 3 independent restarts vs `0.00045` gate; 5.5× gap).
- **Bonded WT OpenMM gate (`bonded_ro_v1`):** **FAIL** (`WT_preparation_pass = false`; `0 ns` pilot/production MD executed).
- **Eligible shortlist:** `0` variants (`eligible_shortlist` empty).

Machine-readable tables: [`sequences.fasta`](sequences.fasta) · [`candidates.csv`](candidates.csv) · [`shortlist.csv`](shortlist.csv) · [`metrics.json`](metrics.json) · [`benchmark_comparison.csv`](benchmark_comparison.csv).

## Generated artifacts (22 normalized files)

| Artifact | Format | Size |
| --- | --- | ---: |
| [`6b0ea0201353028215fe15f2_boltzmann-enzymes_20261201T180702Z_5f2f73_temberturetm-v1_wt-4variants_tm-sol.csv`](artifacts/6b0ea0201353028215fe15f2_boltzmann-enzymes_20261201T180702Z_5f2f73_temberturetm-v1_wt-4variants_tm-sol.csv) | `csv` | `4538` B |
| [`6b0ea0281505444128c1f405_boltzmann-kcatnet_20261201T180616Z_5f2f73_kcatnet_abts_wt-4variants.csv`](artifacts/6b0ea0281505444128c1f405_boltzmann-kcatnet_20261201T180616Z_5f2f73_kcatnet_abts_wt-4variants.csv) | `csv` | `2950` B |
| [`6b0f0d61f6e78e99d5a00a3d_boltzmann-catpred_20261201T183250Z_5f2f73_catpred_abts_wt-4variants.csv`](artifacts/6b0f0d61f6e78e99d5a00a3d_boltzmann-catpred_20261201T183250Z_5f2f73_catpred_abts_wt-4variants.csv) | `csv` | `3510` B |
| [`6b0f0d64f6e78e99d5a00a48_boltzmann-netsolp_20261201T183252Z_5f2f73_netsolp_wt-4variants.csv`](artifacts/6b0f0d64f6e78e99d5a00a48_boltzmann-netsolp_20261201T183252Z_5f2f73_netsolp_wt-4variants.csv) | `csv` | `6460` B |
| [`art004_boltzmann-kinetickcat_20261201T180615Z_5f2f73_kinetickcat_abts_wt-4variants.csv`](artifacts/art004_boltzmann-kinetickcat_20261201T180615Z_5f2f73_kinetickcat_abts_wt-4variants.csv) | `csv` | `3279` B |
| [`art006_molprobity_20261201T183322Z_5f2f73_molprobity_raw_candidate-summary.csv`](artifacts/art006_molprobity_20261201T183322Z_5f2f73_molprobity_raw_candidate-summary.csv) | `csv` | `1902` B |
| [`art007_thermompnn_20261201T183322Z_5f2f73_thermompnn_wt-rep2_ddg.csv`](artifacts/art007_thermompnn_20261201T183322Z_5f2f73_thermompnn_wt-rep2_ddg.csv) | `csv` | `608578` B |
| [`art008_thermompnn_20261201T183322Z_5f2f73_thermompnn_wt-rep3_ddg.csv`](artifacts/art008_thermompnn_20261201T183322Z_5f2f73_thermompnn_wt-rep3_ddg.csv) | `csv` | `608544` B |
| [`art009_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-wt_holo.pdb`](artifacts/art009_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-wt_holo.pdb) | `pdb` | `327572` B |
| [`art010_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-s224t_holo.pdb`](artifacts/art010_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-s224t_holo.pdb) | `pdb` | `327653` B |
| [`art011_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-t257s_holo.pdb`](artifacts/art011_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-t257s_holo.pdb) | `pdb` | `327572` B |
| [`art012_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-q370n_holo.pdb`](artifacts/art012_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-q370n_holo.pdb) | `pdb` | `327491` B |
| [`art013_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-l378i_holo.pdb`](artifacts/art013_boltzmann-psp-holo_20261201T191247Z_5f2f73_af-monomer-cu4_balac-l378i_holo.pdb) | `pdb` | `327572` B |
| [`art014_propka_20261202T043432Z_5f2f73_propka3.5.1_ph5.0_heavy-metal-free.json`](artifacts/art014_propka_20261202T043432Z_5f2f73_propka3.5.1_ph5.0_heavy-metal-free.json) | `json` | `121491` B |
| [`art015_openmm_20261202T113824Z_5f2f73_bonded-ro-v1_t353.15k_20ps-diag.json`](artifacts/art015_openmm_20261202T113824Z_5f2f73_bonded-ro-v1_t353.15k_20ps-diag.json) | `json` | `1668` B |
| [`art016_pyscf_20261202T131628Z_5f2f73_b3lyp-def2svp-d3bj_t1-42atom-gas.json`](artifacts/art016_pyscf_20261202T131628Z_5f2f73_b3lyp-def2svp-d3bj_t1-42atom-gas.json) | `json` | `6123` B |
| [`art017_pyscf_20261203T054749Z_5f2f73_b3lyp-def2svp-d3bj_t1-embedded-v3.json`](artifacts/art017_pyscf_20261203T054749Z_5f2f73_b3lyp-def2svp-d3bj_t1-embedded-v3.json) | `json` | `17111` B |
| [`art018_pyscf_20261206T224529Z_5f2f73_b3lyp-def2svp-d3bj_tnc-embedded-v2_51evals.json`](artifacts/art018_pyscf_20261206T224529Z_5f2f73_b3lyp-def2svp-d3bj_tnc-embedded-v2_51evals.json) | `json` | `3623` B |
| [`art019_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_balac-wt_498aa-cu4-unvalidated.pdb`](artifacts/art019_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_balac-wt_498aa-cu4-unvalidated.pdb) | `pdb` | `655773` B |
| [`art020_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_copper-distances.csv`](artifacts/art020_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_copper-distances.csv) | `csv` | `1568` B |
| [`art021_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_copper-angles.csv`](artifacts/art021_qmmm-export_20261203T103828Z_5f2f73_wt-reference-v4_copper-angles.csv) | `csv` | `953` B |
| [`art022_qmmm-export_20261206T164427Z_5f2f73_wt-reference-v4_reference-status.json`](artifacts/art022_qmmm-export_20261206T164427Z_5f2f73_wt-reference-v4_reference-status.json) | `json` | `8087` B |

## Technical validation

- Canonical WT identity (`498 aa`, SHA-256), `4/4` single-substitution edits, and protected copper-ligand positions verified across all 7 geometric holo models (`4 Cu` each).
- All 10 screening job outputs hashed and verified (`verification.json` in `runs/.../logs/`).
- Embedded TNC plateau reproduced across 3 independent optimizer restarts (`L-BFGS-B`, trust-region steepest descent, conjugate gradient).

## Scientific evaluation

- Sequence-only ML predictors do not accept pH 5.0, 80 °C, O2 concentration, Cu oxidation state, or ABTS concentration and show tiny predicted shifts (`|Δ log10 kcat| ≤ 0.021`).
- Stopping at the WT copper-parameter gate prevented invalid downstream MD or false variant promotion. Advancing requires a methodological change to the TNC QM/MM setup (smaller QM region, flexible boundary shell, or validated multi-centre force-field parameterization).
- Four-stage evaluation ([`evaluation.json`](evaluation.json)): `hypothesis_generation` = Pass (`1`, `8.5`), `workflow_planning` = Pass (`1`, `9.0`), `workflow_execution` = Fail (`0`, `6.5`), `outcome` = Fail/Rejected (`0`, `3.0`).

## Limitations

- No validated metallated WT force-field topology (`parameter_set_ready = false`), `0 ns` pilot/production MD at `353.15 K`, `0` mutants prepared for MD, and no catalytic-state free-energy barriers computed.
- Structural copper-distance comparison used homologous CotA `1GSK` rather than an experimental `baLAC` crystal structure.
- No wet-lab experimental kinetics or thermostability measurements were performed.

## Reproducibility

- [Run configuration](../../../config/tasks/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73.json)
- [Run metadata](../../../runs/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/run.json)
- [Input manifest](../../../runs/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/input_manifest.json)
- [Workflow log](../../../runs/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/workflow.md)
- [Provenance](provenance.json)
- [Evaluation](evaluation.json)
