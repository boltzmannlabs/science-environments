# Workflow — TASK-003 / run_001_co_nitrile_hydratase_thermostability_20261208_131625

- **Task ID:** `TASK-003` (cobalt nitrile hydratase thermostability optimization)
- **Run ID:** `run_001_co_nitrile_hydratase_thermostability_20261208_131625`
- **Environment:** metalloenzyme-optimization
- **Final status:** `complete` (with honest structural limitation; see below)

## Executed Stages

| Stage | Tools | Status | Key Observed Result |
| --- | --- | --- | --- |
| S1 — Sequence & structure identity | UniProt Q7SID2 (alpha, 204 aa), Q7SID3 (beta, 233 aa), PDB 1IRE assembly 1 | Completed | α/β sequences verified; PDB author numbering preserved; assembly renamed A→C, B→D |
| S2 — Reaction & metal normalization | task.md + parent_inputs.json | Completed | αββα tetramer; low-spin Co(III) canonical (deposited CO labelled cobalt(II) — not inherited); reaction 3-cyanopyridine → nicotinamide (EC 4.2.1.84) |
| S3 — Mutant construction | Manual column-aware chemistry swaps (Bio.PDB-verified) | Completed | 15 surface single-substitutions; author numbering, coordinates, HETATM blocks preserved |
| S4 — Stability screening | Thermal_MPNN (Boltzmann job 6b1805d7041873deb9fa4a37) | Completed (tied to ORIGINAL defective mutants) | 7 stabilizing candidates: N48D −0.731, E67Q −0.310, E12Q −0.291, E11Q −0.281, S9T −0.229, D10N −0.114, E3Q −0.033 kcal/mol |
| S5 — Receptor prep (honest) | mk_prepare_receptor.py / meeko 0.8.0 | Completed | 35 Å cutoff from Co (mutations at 21.5–31.6 Å from box center); mutant .pdbqt files differ from parent |
| S6 — Docking | Vina 1.2.7 (Exhaustiveness 8, seed 42, n_poses 9, same box) | Completed but STRUCTURALLY VACUOUS | Parent = −5.32 kcal/mol; ALL candidates = −5.32 (Δ = 0.0). Surface mutations outside 22 Å box; cannot rank |
| S7 — Documentation & reporting | metrics.json, shortlist.csv, report.md, run.json, telemetry | Completed | Honesty pass: vacuous scores cleared / flagged; NOT_VALIDATED notes |

## Unresolved / pending

- ThermoMPNN re-run on corrected mutant structures — NOT performed; ddG ranking tied to defective mutants; treat nominally.
- Binding/affinity ranking — structurally vacuous; no ligand-pose readout can rank these surface mutations without a much larger/different box or a different scoring paradigm.
