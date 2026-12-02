# Task 16: specialist run run_001_specialist_20261130

**Task:** `task_016_tslp_igdesign_cdr_redesign`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Matched local ESMFold control. Candidate Fv is 0.58815 vs native 1.29199. Gains are predictor-specific, not supported by ABB2 whole-Fv comparisons. Published native rows are protocol-qualification context.

Numerical example: **ESMFold HCDR3 scRMSD**, matched reference **4.60706853292231** → candidate **1.4249628798078344 angstrom**, `hcdr3_04`; lower is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_051959_29cc97`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# TSLP / Tezepelumab IgDesign CDR redesign — run_001_subagent_20261128T051639Z

## Objective
Reference-backbone-conditioned heavy-chain CDR redesign of Tezepelumab against human TSLP (PDB 5J13).

## Inputs and frozen settings
- Reference: 5J13 chain A=TSLP antigen, B=VL lambda, C=VH. Native HCDR1 GFTFRTYG (pos 25-32), HCDR2 IWYDGSNK (50-57), HCDR3 ARAPQWELVHEAFDI (96-110).
- Generator: IgDesign @70431eef LM-Design + IgMPNN, ACVR2B-holdout checkpoints, 10x10x1=100 samples per scope, seed 0, temperature 0.5/0.5, light chain + antigen conditioned.
- Two separately labelled scopes: HCDR3-only and HCDR123. Framework, entire VL and antigen protected.
- Structural consistency: ABB2/ABB3/ABB3-LM/ESMFold; Kabsch CA over 230 Fv atoms vs 5J13 crystal; region CA RMSD in Angstrom; native control re-evaluated under identical protocol.

## Results
- HCDR123 AAR: 1-shot mean 0.761; best-of-100 per-CDR max hcdr1 0.875, hcdr2 1.000, hcdr3 0.667.
- HCDR3 AAR: 1-shot 0.533; best-of-100 max 0.667.
- Per-predictor native-control scRMSD and published values: see benchmark_comparison.csv.
- Ranked candidates: see shortlist.csv (rank by mean HCDR123 scRMSD across four predictors; CE, AAR and diversity reported separately).

## Interpretation
Computational sequence-structure compatibility only. No experimental affinity or function was measured. Released positive-control values remain source-reported context; new values are this run’s computations. Predictor discordance is preserved, not averaged away.

## Artifacts
designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, raw/, structures/.
See inputs/execution_records/stage_manifest.json for the frozen protocol and inputs/execution_records/plan.json for stage definitions.

