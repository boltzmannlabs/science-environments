# REPORT — RUN-20261208-001 · task_003_egfr_met_arm_optimization

Date: 2026-12-08 (UTC) · Status: completed · Prior run RUN-20261203-001 preserved untouched.

## 1. Task & target dossier (summary)
EGFR x MET bispecific C225 (tandem-scFv class); the engineering objective is deliberate
ATTENUATION of EGFR-recognition-arm affinity (selectivity/safety lever per Sellmann et al.,
JBC 2016, doi:10.1074/jbc.M116.753491 — affinity-attenuated EGFR x c-MET reduced
keratinocyte toxicity). Template 1yy9 (Fab–EGFR): chain D=VH (D53=S, D100=T), chain C=VL
(C92=N, C93=N, C96=T), chain A=EGFR ectodomain. Every WT residue at every panel site was
asserted programmatically before any computation (W0 gate passed).

Interface decomposition (4.5 A heavy-atom, ShrakeRupley level=A, per-atom summation):
- A-C (EGFR–VL): 17 contact pairs, BSA 370.3 A2 · A-D (EGFR–VH): 38 pairs, 601.9 A2
- C-D (VL–VH intra-Fab): 84 pairs, 1579.5 A2 · complex BSA 4916.1 A2
- 10 interface H-bonds, 0 salt bridges.
- Per-position antigen contacts: C92 = 4 partners (EGFR I466/S467/N468/G470), C93 = 3,
  C96 = 2 but BOTH intra-Fab (D W47, D Y104) — C96/T96 packs against the VH, not the
  antigen; mutations there are predicted to act via intra-Fab packing, not interface loss.
- Panel sites span CDR-L3 (92, 93, 96) and CDR-H1/H3 (53, 100) — the edit mask covers all
  five declared hotspot positions.

## 2. Primary mechanistic modeling (W1/W2 — local StaB-ddG)
Protocol: driver byte-identical to RUN-20261203-001 (sha256 asserted), mc_samples 20,
trials 1, seed 0, CUDA under exclusive GPU lock. Sign: pred_1 negative = STRONGER binding
(inherited x-1 convention; line 43 of driver).

Matched WT-anchor panel (6 constructs), reproduced with the identical recipe:
| Variant | Mutation | local ddG (kcal/mol) |
|---|---|---|
| C225-L | SD53R | +0.3004 |
| C225-M | NC92Y | -1.0376 |
| C225-H1 | TD100D | -0.7397 |
| C225-H2 | NC93E | -1.9876 |
| C225-H3 | TC96N | +0.6131 |
| C225-H | triple (TD100D+N93E+T96N) | -1.8312 |

Saturation scan: 95 unique singles (5 sites x 19 non-WT substitutions) in two batches
(44 + 57 rows incl. 6 anchors), all with pred_1; de-duplication asserted (n_dup=6 anchors).

## 3. Orthogonal cross-validation (W3)
- Remote stability-binding-ddg, pos-92 singles (job 6b1807fe041873deb9fa4ae4, n=19):
  local vs remote Pearson 0.948, Spearman 0.881, MAE 0.125, sign agreement 0.789.
  Flipping the local sign yields -0.948 -> both backends share the convention
  (negative = stronger). Empirically calibrated, not assumed (calibration.json).
- Remote stability-binding-ddg, CDR-L3 trio multistate (job 6b1807f78d17abb723d7dbc0,
  50 matched multi-mutation rows): Pearson 0.828 vs local additive prediction;
  mean epistasis residual (remote - additive) = -0.408 -> multi-state epistasis is
  systematic; additive single-mutation rankings are a first-order approximation.
- Prodigy on reused Boltz-2 panel models (job 6b180837bb060b9fb9af5ef0, 6 rows) ->
  inputs/prodigy_models_results/prodigy_boltz2_models.csv. Secondary structural baseline;
  classified NOT_COMPARABLE to the published crystal-based ddG labels.
- Prodigy on the 4-chain crystal (job 6b18082e041873deb9fa4b04) FAILED terminally
  ("job failed"); logged, not retried (fail-fast discipline).

## 4. Permitted extension with matched controls (W4)
New combinations (outside the published panel), all scored identically:
| Construct | Mutation | local ddG | vs additive from singles |
|---|---|---|---|
| COMB_A | NC93P + TD100R | +2.438 | +0.29 super-additive (additive 2.145) |
| COMB_B | NC93K + TD100K | +1.923 | ~additive (2.342 singles -> 1.923; K-K sub-additive) |
| COMB_C | NC93P + TC96R + TD100R | +3.680 | +0.18 super-additive (additive 3.498) |
| CTRL_NEG | SD53A | -0.174 | negative control: no unintended strong attenuation |

Strongest attenuation-direction singles from the scan: TC96R +1.353, NC93P +1.203,
NC93K +1.139, NC93R +1.132, TD100R +0.942 (positive = weaker EGFR binding).
Cys-introducing candidates are flagged and penalized in the shortlist (unpaired Cys risk);
position-96 candidates carry the intra-Fab caveat (T96 packs against VH W47/Y104 —
effect mechanism is packing, not direct antigen-contact loss).

## 5. Developability screening (W5)
Remote Antibody_Prediction job 6b184fbfbb060b9fb9af68e7 (tools: biophi_sapiens,
deepsp_descriptors; 5-tool request hit gateway HTTP 422 — reduced list accepted;
deepstabp/deepviscosity/polyxpert NOT run, recorded as a gap). All 11 constructs success
-> results/developability.csv. Highlights:
- Humanness: every construct requires heavy 13-14 / light 11 humanizing mutations
  (murine C225 scaffold); panel mutations do not affect humanness.
- SAP_pos_CDR: WT 44.27; range 43.53 (C225-H) to 46.53 (SINGLE_N93P); combos 44.50-46.50.
- SCM_neg_CDR: WT 373.9; charged designs lower it (C225-H 174.6, COMB_C 239.6,
  COMB_B 244.2, COMB_A 305.0, SINGLE_T96R 300.8) — reduced negative CDR charge patches.
- No construct introduces an unpaired cysteine; Cys scan candidates flagged upstream.
- Developability is a transparent flagging layer; it does not override binding/pairing.

## 6. Benchmark evaluation (W-eval, RELATED_BASELINE)
Frozen metrics (results/metrics_frozen.csv, frozen 2026-12-08T14:18:50Z) were written
BEFORE any published label was read; 03_benchmark.py performs the join afterwards and
keeps computed vs published values in separate columns/files.

Concordance vs published labels (negative ddG = stronger; assay: WT 0.0, L "Not
quantifiable", M +1.36, H1 -0.41, H2 -0.20, H3 -0.84, H -1.75):
| Comparison | n | Pearson | Spearman | MAE | sign agreement |
|---|---|---|---|---|---|
| maskA5: computed vs assay | 5 | 0.031 | -0.200 | 1.21 | 0.6 (3/5) |
| maskA5: Rosetta (published) vs assay | 5 | 0.676 | 0.800 | 1.03 | 0.8 (4/5) |
| maskA6: computed vs assay (incl. WT anchor) | 6 | 0.087 | -0.029 | 1.01 | 0.6 |
| all-7: computed vs Rosetta (published) | 6 | 0.370 | 0.018 | 1.04 | 0.667 (4/6) |
| panel vs scan draw (self-consistency) | 6 | 0.986 | 0.964 | 0.115 | 1.0 |

Honest interpretation:
- Local StaB-ddG is highly self-consistent across draws (0.986) and strongly agrees with
  the independent remote backend (0.948 on shared singles).
- Against the 5-mutant assay mask it does NOT beat the published Rosetta baseline
  (sign 0.6 vs 0.8; the known M sign-flip and L "Not quantifiable" dominate).
- This is therefore classified RELATED_BASELINE, not MATCHED_PROTOCOL: different force
  field/model class, no shared template or atom selection with the published numbers.
- C225-L is excluded from assay masks (unquantifiable) but retained everywhere with its
  explicit reason; no candidate was silently dropped.

## 7. Shortlist (top, candidate-minus-control deltas; flags preserved)
1. COMB_C NC93P+TC96R+TD100R — ddG +3.680 (adjusted 3.43; intraFab_interface_pos96)
2. COMB_A NC93P+TD100R — +2.438 (adjusted 2.44)
3. COMB_B NC93K+TD100K — +1.923 (adjusted 1.92)
4. S NC93P +1.203 · 5. S NC93K +1.139 · 6. S NC93R +1.132 · 7. S TC96R +1.353
   (adjusted 1.10; pos96 guard) · 8. S TD100R +0.942
All are attenuation-direction (positive ddG = weaker EGFR binding) per the task objective;
negative control SD53A (-0.174) confirms the panel does not drift into non-specific loss.

## 8. Limitations & unresolved evidence gaps
- No MD trajectories: none required by the frozen benchmark; all results are
  energetics/static and labeled non-matched to any trajectory observable.
- Remote 5-tool developability bundle rejected (422); 3 predictors not run.
- Prodigy on crystal failed; Prodigy-on-models baseline remains NOT_COMPARABLE.
- Published assay labels cover only 5 finite mutants (n=5 mask); correlations at this
  n carry large uncertainty and are reported with explicit masks.
- Epistasis residual (-0.408 mean) implies additive single-mutation ranking is
  first-order; combo scoring (W4) is the recommended refinement path.

## 9. Artifact inventory (verified, SHA-256 in provenance.json)
results/: REPORT.md, mutation_map.json, interface_decomposition.json, sequences.fasta,
metrics_frozen.csv, aggregation.json, calibration.json, predictions.csv, candidates.csv,
developability.csv, model_agreement.csv, benchmark_comparison.csv, concordance.json,
shortlist.csv, provenance.json.
runs/: code/{00_setup.py, 01_validate_decompose.py, run_stabddg_driver.py,
02_aggregate.py, 03_benchmark.py}, inputs/{pdb, stabddg, remote_ddg, prodigy_models,
prodigy_models_results, antibody_prediction}, logs/{w0_validation, w2_panel, w4_scan,
w1_w3_aggregate, w4_combos, w5_benchmark}.log, run.json, resolved_config.json,
input_manifest.json, workflow.md.
benchmark/evaluation/: benchmark_comparison.csv, agreement_statistics.json,
comparison.md, provenance.json.
config/tasks/task_003_egfr_met_arm_optimization/RUN-20261208-001.json: resolved config.
No git commit/push performed.
