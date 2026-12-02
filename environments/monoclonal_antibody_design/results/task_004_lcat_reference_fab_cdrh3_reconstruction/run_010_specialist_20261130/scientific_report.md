# Task 4: specialist run run_010_specialist_20261130

**Task:** `task_004_lcat_reference_fab_cdrh3_reconstruction`. **Scientific state:** `closed_partial_invalid_structures`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved FASTA records; chain records are not treated as distinct paired designs. Shortlist: zero structure-eligible candidates: all newly evaluated H3-bearing complexes failed geometry; no passing row invented.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

Recovery adds failed full-atom qualification and explicit unavailable endpoints; collapsed structures are not benchmark wins.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

No win: AAR 0.2665 (max0.3158) below source aggregate0.4234; all new full-atom structures failed geometry. Aggregate not a matched per-case comparator.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261123_115029_bbbb5c`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task 4 benchmark recovery — run ID benchmark_recovery_4_5_10_11_20261126T050919Z / task4

## Authorization and scope
User-authorized reopening (2026-11-26) of task_004_lcat_reference_fab_cdrh3_reconstruction. Dedicated NEW ledger at `benchmark_recovery_20261126T050919Z/.execution/ledger.sqlite3` (plan sha 75778061...). Prior completed run and its ledger preserved intact; no old result relabeled. epitope_abgen remains user-excluded (6b044b2f failed, 6b053046 accepted/unknown preserved, never resubmitted or polled). Source exposure honest: PDB 5BV7 public; native H3/pose withheld from all generation inputs; prior-chat exposure recorded.

## Issues addressed
- BM04-01 (candidate structures/interface): WF4-A injected each of the 32 FROZEN H3 sequences into its own full-atom bridge complex (adapter verified: 32/32, 0 failures, only H3 residue names changed) and folded all 32 with AbFlow CSP under both shared locks. Geometric identity gate (reviewer rev.tr4.01) found ALL 32 folds physically invalid (7 CA-CA bonds <2.5 A per candidate, min 0.07 A). WF4-B co-design (paratope_centric_design.ckpt fcc614dc, struct_only=False, on the non-native bridge — distinct conditioning from run_001) also failed geometry (one bond 1.47 A, one 35.42 A). **No valid candidate-specific full-atom complex was obtained; EP3a-c/EP4/EP5-allatom/EP6-DockQ/EP7 contacts+clashes remain explicitly UNAVAILABLE, not zero.** This is a genuine capability/input blocker for the original full-atom objective, not a waiver.
- BM04-02 (agcdr gap negative): preserved as historical negative (job 6b056214... gap discarded, no H3). Not retried. Co-design/agcdr-complete-placeholder qualification recorded; agcdr never redesigns H3 (prior unmasked run AAR 1.0 passthrough), so not used as a generation arm.
- BM04-03 (poor reconstruction): preserved; no positivity shopping.
- BM04-04 (single-case vs aggregate): comparison.csv keeps 5BV7 numbers as context bands vs 60-case aggregates; no reproduction claim.

## Executed evidence
S0 intake (4 hashes verified); S1 injection (32 valid inputs); S2 CSP folds (3 min, 32 outputs, negative geometry); S3 identity/distinctness gate (negative, all excluded); WF4-B co-design (negative geometry); S4 endpoints with definitions frozen PRE-outcome (`endpoint_definitions.json`, radius 15 A, DockQ v1 only, clash 2.0 A). Per-candidate sequence endpoints: AAR mean 0.2665 max 0.3158; CAAR mean 0.1667 max 0.1667 (12 contact positions @6.6 A). 0 identity-to-native candidates. All structural/interface endpoints UNAVAILABLE with explicit geometric-failure reasons.

## Outcome
Sequence-recovery endpoints recovered; full-atom structure/interface criterion NOT satisfied — exact blocker: both qualified H3-bearing generation routes on this case produced collapsed H3 geometry; no physically valid candidate-specific complex exists for DockQ/contacts/all-atom lDDT. The prior shared-fold values (TM 0.109, lDDT-bb 0.667, EP3a 54.4 A) remain historical negative evidence only and are NOT presented as candidate-specific recovery. Fab1 (not 27C3) identity applies; no agonist claim.

## Deliverables
report_recovery.md (this file), benchmark_comparison_recovery.csv, runs/s9_eval/metrics.json + endpoint_definitions.json, runs/s8_fullatom_candidates/ (all negative raw outputs), runs/s10_codesign/ (co-design negative), review_manifest.sha256.

