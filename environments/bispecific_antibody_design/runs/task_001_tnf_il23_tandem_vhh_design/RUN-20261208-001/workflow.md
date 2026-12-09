# Workflow — task_001_tnf_il23_tandem_vhh_design / RUN-20261208-001

## Objective
End-to-end tandem-VHH bispecific design run: reconstruct the published benchmark
panel (Bai et al. 2022, Table 4 architectures; Table 5 ΔGbind values as source
observations), model construct–antigen complexes, decompose interfaces, extend with
permitted new linker/architecture designs against matched controls, and screen
developability.

## Stage 1 — Target & task dossier (completed earlier in this run)
- Antigens: TNF-alpha (5M2J chain A monomer; VHH2 chain D reference paratope) and
  IL-23 heterodimer p19/p40 (4GRW chains A/B; 37D5 chain F reference paratope).
- Constructs: single chain = VHH + linker + VHH (tandem). Reference VHH2
  (E50M/T53F) and 37D5 (Y31W/Y108W) recognition domains are protected regions,
  byte-identical across all constructs (verified programmatically by
  code/verify_and_build.py -> verification_report.json).
- Permitted edit mask: linker sequence and domain order only.
- Benchmark scope: 9 published construct–antigen pairs; IL-23 combinations limited
  to those reported in Table 5 (Bsn1, Bsn3-1).
- New designs (4): ND1-G4, ND2-E3, ND3-V2E3, ND4-V2G2E2G2 — architecture variants
  with recognition domains unchanged; each assessed against BOTH targets
  (8 additional predictions), with recalculated matched controls (Bsn3-1 reference).

## Stage 2 — Capability discovery (completed)
- Structure prediction: local Boltz-2 2.2.1 (env `mosaic-local`, cached weights in
  ~/.boltz, RTX 3090), MSA via `--use_msa_server`, seed 20261208. Protenix
  (env `protenix_fresh`) available as orthogonal predictor if needed.
- Structure analysis: gemmi + freesasa (env `mosaic-local`); MD stack (env
  `task002_md`: GROMACS 2024.3) available but MD not required for the matched
  structural comparison and not executed (documented limitation).
- Developability: sequence-level heuristics (no external predictors available).

## Stage 3 — Execution
1. `code/verify_and_build.py` -> `verification_report.json` (11 constructs pass).
2. `code/run_boltz2.py` -> 17 Boltz-2 predictions (9 benchmark + 8 new-design),
   resumable, manifest at `boltz2_predictions/driver_manifest.json`.
   NOTE: two concurrent driver processes were detected and killed mid-run
   (duplicate log/manifest writes); a single clean driver was relaunched and
   resumed from completed pairs.
3. `code/analyze_predictions.py` -> per-pair `analysis.json` + aggregate
   `results/.../metrics.csv`: global confidence (score/iPTM/PTM/pLDDT),
   per-region pLDDT (N-domain/linker/C-domain), 4.5 A heavy-atom contacts per
   region x antigen chain, <2.5 A clashes, freesasa BSA (heavy atoms, default
   algorithm), head->target mapping, intra-tandem N–C connectivity (6.0 A).
4. `code/developability.py` -> `results/.../developability.{csv,json}` (Workflow 5).
5. Ranking/shortlist + benchmark join -> `benchmark/evaluation/.../RUN-20261208-001/`
   with strict provenance separation (published values never copied into computed
   fields) and MATCHED_PROTOCOL / RELATED_BASELINE / NOT_COMPARABLE tags.

## Cross-validation policy
Boltz-2 confidence + interface geometry + SASA decomposition are computed on
identical constructs for controls and new designs (matched protocol). Published
ΔGbind values are RELATED_BASELINE only; no matched umbrella-sampling
recomputation is claimed. Structural prediction confidence is explicitly not
interpreted as binding affinity.