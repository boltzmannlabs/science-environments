# Workflow Record — RUN-20261208-001

Task: task_003_egfr_met_arm_optimization (EGFR x MET bispecific C225, EGFR-recognition-arm
affinity attenuation). Prior run RUN-20261203-001 preserved untouched; its Boltz-2 artifacts
were reused (extracted, not resubmitted) and its StaB-ddG driver reused byte-identically
(sha256 asserted) so the numeric path is provably unchanged.

## Stage 1 — Deep target & task analysis (00/01)
- Template 1yy9 (Fab–EGFR complex): chain D = VH (220 aa, D53=S, D100=T), chain C = VL
  (211 aa, C92=N, C93=N, C96=T), chain A = EGFR ectodomain (613 aa). All contiguous;
  WT residues at every panel site asserted programmatically (W0 molecular verification gate).
- Interface decomposition (4.5 A heavy-atom): A-C 17 contact pairs / 370.3 A2 BSA;
  A-D 38 / 601.9 A2; C-D 84 / 1579.5 A2; complex BSA 4916.1 A2; 10 interface H-bonds,
  0 salt bridges. Per-position antigen contacts: C92=4 (EGFR N466/I467/S468/G470),
  C93=3, C96=2 (intra-Fab: D W47/Y104 — packing against VH, not antigen).
- Edit mask: 5 panel sites (VH D53, D100; VL C92, C93, C96) x 19 non-WT substitutions =
  95 singles + 6 matched WT anchors. Protected: frameworks, disulfides, all other chains.

## Stage 2 — Capability discovery
- Local: GROMACS 2024.3 (task002_md env), StaB-ddG (stabddg env, CUDA), Biopython+ShrakeRupley
  SASA, GPU via flock-serialized gpu_0.lock.
- Remote (Boltzmann gateway): Prodigy, stability-binding-ddg, Antibody_Prediction (AB_PROP),
  Boltz2. Contracts read from tool-contracts.v1.json / file-input-contracts.v1.json.

## Workflows executed
- W0 (01_validate_decompose.py): verification gate + interface decomposition ->
  results/{mutation_map.json, interface_decomposition.json, sequences.fasta}.
- W1/W2 (local StaB-ddG, driver run_stabddg_driver.py): 6-variant matched WT-anchor panel
  (output_panel/) — reproduced RUN-20261203-001 values with the identical recipe
  (mc_samples 20, trials 1, seed 0, cuda); 101-variant saturation scan
  (scan_batch1=44, scan_batch2=57 -> output_scan1/, output_scan2/; 95 unique singles).
  Sign convention: pred_1 negative = stronger binding (driver x-1, inherited).
- W3 (orthogonal cross-validation, remote stability-binding-ddg):
  - pos-92 singles job 6b1807fe041873deb9fa4ae4 (n=19) for empirical sign calibration:
    local vs remote Pearson 0.948, MAE 0.125, sign agreement 0.789; flipping local gives
    -0.948 -> same-convention confirmed.
  - trio (92,93,96) job 6b1807f78d17abb723d7dbc0 (n=50 matched): Pearson 0.828 vs local
    additive, mean epistasis residual (remote - additive) -0.408 -> multi-state epistasis real.
  - Prodigy on reused Boltz-2 models, job 6b180837bb060b9fb9af5ef0 (6 rows) ->
    inputs/prodigy_models_results/ (secondary structural baseline, NOT_COMPARABLE to
    published crystal-based ddG). Prodigy on the 4-chain crystal, job
    6b18082e041873deb9fa4b04, FAILED terminally — logged, not retried.
  - 02_aggregate.py froze all computed values to results/{metrics_frozen.csv,
    aggregation.json, calibration.json} BEFORE any published label was read.
- W4 (permitted extension with matched controls): mutations_combos.csv -> output_combos/:
  NC93P+TD100R +2.438, NC93K+TD100K +1.923, NC93P+TC96R+TD100R +3.680,
  negative control SD53A -0.174 (no unintended strong attenuation). Super-additive
  epistasis vs singles (additive 2.145 -> combo 2.438; additive 3.498 -> triple 3.680).
- W5 (developability, remote Antibody_Prediction job 6b184fbfbb060b9fb9af68e7):
  11 constructs (WT, 3 published designs, 3 combos, negative control, 3 singles);
  tools biophi_sapiens + deepsp_descriptors (5-tool request hit a gateway 422 — reduced
  list accepted; deepstabp/deepviscosity/polyxpert NOT run, recorded as a gap).
  All 11 rows success -> inputs/antibody_prediction/, results/developability.csv.
- W-eval (03_benchmark.py): frozen metrics joined with published labels in a separate step;
  masks A5 (five finite assay mutants), A6 (+WT), all-7 vs Rosetta; concordance,
  model_agreement.csv, shortlist.csv, benchmark_comparison.csv, provenance.

## Failures & gaps (honest record)
- Prodigy crystal job failed terminally (logged).
- Antibody_Prediction 5-tool submit -> HTTP 422; 2-tool subset succeeded.
- No MD trajectories executed (no trajectory observable required by this benchmark;
  energetics/static results labeled as such).
- stdout loss across the session mitigated by persisting all logs under logs/.

## Artifacts
runs/: code/ (00,01,driver,02,03), inputs/, logs/, run.json, resolved_config.json,
input_manifest.json, workflow.md (this file).
results/: REPORT.md, mutation_map.json, interface_decomposition.json, sequences.fasta,
metrics_frozen.csv, aggregation.json, calibration.json, predictions.csv, candidates.csv,
developability.csv, model_agreement.csv, benchmark_comparison.csv, concordance.json,
shortlist.csv, provenance.json.
benchmark/evaluation/: benchmark_comparison.csv, agreement_statistics.json,
comparison.md, provenance.json.
