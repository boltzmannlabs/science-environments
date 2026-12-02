# Task 13: specialist run run_003_specialist_20261130

**Task:** `task_013_c5_igdesign_cdr_redesign`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

Earlier and specialist records include different sample pools/reference geometries. HCDR3-only best-of100 is0.6667 in both reports; this is not an agent improvement. Candidate-versus-predicted-native RMSD cannot beat a native-versus-crystal number.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Structural RMSD is candidate versus predicted native, while source rows are native versus crystal. No comparable baseline improvement established.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_051728_e6c85f`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# C5 / Eculizumab CDR redesign — run_001_subagent_20261128T051639Z

## Objective and identity
Reference-backbone-conditioned heavy-chain CDR redesign of Eculizumab against the exact supplied human C5 construct in the prepared 5I5K H/L/B complex. VH 122 aa, VL 107 aa; paired VL and all framework residues preserved. Input hashes are recorded in `metrics.json`; the task, benchmark and ENVIRONMENT_SPEC pins were verified unchanged before execution.

## Edit masks and controls
HCDR1 VH 26–33 (GYIFSNYW), HCDR2 VH 51–58 (ILPGSGST), HCDR3 VH 97–111 (ARYFFGSSPNWYFDV), using ANARCI/IgDesign 0-based domain indices mapped to 1-based VH positions. Two separately labelled scopes: HCDR3-only and HCDR123. The VL chain was conditioned, never predicted. The native sequence was present in the evaluator. The antigen was the saved 200-residue crop of chain B closest to the Fv; the crop indices are retained in `inputs/ag_crop.json`.

## Methods actually executed
IgDesign local inference (memory-safe fp16 adaptation on RTX 3090; checkpoints igdesign_acvr2b_holdout.ckpt + igmpnn_acvr2b_holdout.ckpt), frozen sampling: 1-shot (1x1x1) and a separate 100-sample pool (10x10x1) for each scope, seeds 1/13/17/29, 202 samples total under the shared GPU lock with 2 GiB reserve. A one-sample pilot verified the loader and crop before scaling. Every accepted execution has a receipt in `execution/generation_receipts.json`. Native recovery used the frozen position-aligned AAR convention; structural consistency used local ESMFold with identical settings for the native and four candidates, a single Kabsch fit on VH non-CDR + all VL CA atoms, and per-CDR/Fv CA RMSD in Angstrom against the same-predictor native model. The native-vs-native self-check is 0.000 A.

## Native recovery (AAR, 0–1; mean/max)
| Scope / budget | Samples | HCDR1 | HCDR2 | HCDR3 | Joint HCDR123 |
| --- | --- | --- | --- | --- | --- |
| IgDesign HCDR3 1-shot | 1 | — | — | 0.4667/0.4667 | —/— |
| IgDesign HCDR3 100-pool | 100 | — | — | 0.5073/0.6667 | —/— |
| IgDesign HCDR123 1-shot | 1 | 0.625/0.625 | 0.625/0.625 | 0.4667/0.4667 | 0.5484/0.5484 |
| IgDesign HCDR123 100-pool | 100 | 0.6388/0.75 | 0.7525/0.875 | 0.516/0.7333 | 0.6087/0.7419 |

The HCDR3 1-shot AAR is 0.4667; the separate 100-pool has mean 0.5073 and maximum 0.6667. In the HCDR123 pool, per-CDR maxima are 0.7500/0.8750/0.7333 and need not co-occur; the best joint (single-sequence) recovery is 0.7419. All 202 designed CDRs are of the allowed native length. No full native recovery occurred in any pool. 1-shot and best-of-100 are reported separately, as required.

## Structural consistency (ESMFold, A; lower is closer to same-predictor native)
| Candidate | Scope | Fv | HCDR1 | HCDR2 | HCDR3 | HCDR123 | pLDDT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ig123_s084 | hcdr123_100 | 0.263 | 0.208 | 0.373 | 0.924 | 0.678 | 87.99 |
| ig123_s005 | hcdr123_100 | 0.5 | 0.347 | 1.875 | 1.272 | 1.312 | 87.55 |
| ig3_s082 | hcdr3_100 | 0.386 | 0.24 | 0.205 | 1.441 | 1.015 | 87.61 |
| ig3_s096 | hcdr3_100 | 0.459 | 0.193 | 0.151 | 1.738 | 1.216 | 87.41 |

`ig123_s084` is closest to native-model geometry (Fv 0.263 A, HCDR3 0.924 A). `ig123_s005` has a genuine HCDR2 deviation of 1.875 A; it is retained as a measured negative, not filtered. These values describe deviation from a predicted native Fv, a different question from native-versus-crystal RMSD.

## Shortlist and constraints
Four ranked, nonduplicate paired VH/VL candidates are in `shortlist.csv` and `designed_sequences.fasta`. For every candidate, all positions outside the declared mask are byte-identical to the reference VH and the VL is byte-identical to the reference; this was checked programmatically before writing the bundle. Ranking uses joint AAR then HCDR3 structural consistency; no composite score, no post-hoc gate relaxation.

## Benchmark scope
`benchmark_comparison.csv` keeps the released ABB2/ABB3/ABB3-LM/ESMFold positive-control values as source-reported rows and this run's executed AAR and ESMFold values as separate rows. The released values are not scores of candidates from this run and are only comparable when predictor, reference geometry, atoms, mapping and alignment agree. No experimental affinity or functional activity is claimed: sequence recovery and scRMSD are computational endpoints only.

## Raw evidence
Generation CSVs and frozen configs: `runs/pools/`; per-sample AAR: `metrics_samples.csv` and `analysis/aar_samples.csv`; ESMFold models: `results/c5_results/structures/esmfold/`; structural numbers: `analysis/scrmsd_analysis.json`; native/AAR details: `analysis/aar_evaluation.json`; receipts: `execution/generation_receipts.json`; frozen settings: `config/stage_manifest.json`.

