# Task 5: specialist run run_004_specialist_20261130

**Task:** `task_005_gal3bp_glycan_aware_interface_refinement`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

The recovery adds matched OASis measurements and comparability repairs. Older base runs did not measure the same OASis endpoint, so no base-run humanness delta exists.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Same OASis execution/database and parent CTRL-REF. Humanness descriptor only; paper MD/glycan quantities are non-comparable.

Numerical example: **OASis conservative min chain percentile**, matched reference **0.2905614035087721** → candidate **0.4868596491228068 0-1**, `G3BP-F1-15`; higher is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261123_115030_a92171`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task005 benchmark recovery - run_001 (2026-11-26)

Scope: BM05-01/02 humanness endpoint on the frozen 7-arm panel; BM05-03/04 comparability label repairs. No E2 scope creep. No MD/SASA/generation re-run. Mut1 never regenerated or ranked.

## Executed
- BioPhi OASis 1.0.11, kabat/kabat, min-percent-subjects=10 (tool label 'relaxed'), DB gzip md5 28fa18135b3ef1710970f72b5953cbc5 reverified, 14 chain records / 7 arms, rc=0 under shared RAM lock. Output results/oasis_humanness.xlsx sha256 201476e683a6c4b8699bc22a2b63b3480ece5f53039b7b9941b2e718380803d7.
- Per-chain percentiles retained; conservative min of VH/VL used; paired delta vs CTRL-REF same run. See results/humanness_panel.csv.

## Comparability repairs
- BM05-03: paper L58D-Lys187 salt bridge = 50% GaMD occupancy; local Mut1 pose has A58(D)-C169(K) at 44.89 A (nearest Lys NZ 19.6 A). Study coordinates not deposited. Paper values source-reported only; local within-panel matched comparison preserved. not_comparable.
- BM05-04: local GBn2 300K short MD vs paper heated hMD 310-390K; local Man5GlcNAc2 proxy vs paper GlycoSHIELD poly-LacNAc. not_comparable_to_paper; 0.0 A2 E1 dSASA is a proxy-floor artifact, not biology.

## Boundaries
OASis percentile is a sequence-population descriptor, not experimental immunogenicity. Germline identity is orthogonal, not humanness. No paper reproduction claimed. Prior validated metrics preserved by hash reference.

Artifacts: results/{benchmark_comparison.csv, metrics.json, shortlist.csv, oasis_humanness.xlsx, oasis_receipt.json, humanness_panel.csv, comparability_labels.json}.

