# Task 14: specialist run run_003_specialist_20261130

**Task:** `task_014_fxi_igdesign_cdr_redesign`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

Earlier packaged geometry uses Boltz2 against predicted native; current alternatives use ABB2/ABB3 against experimental6HHC. Native-control gains are valid within the new protocol, not an old-run harness win.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Same experimental 6HHC and framework alignment. Reselected existing-pool variant; current ABB3 panel does not improve native whole-Fv RMSD.

Numerical example: **ABB2 Fv scRMSD**, matched reference **0.5626661011471331** → candidate **0.5272084178024968 angstrom**, `altA_hcdr3_r080`; lower is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261128_051818_156064`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Task14 alternatives_20261128T170632Z — corrected final (v2)

## Matched local evaluation: ABB3 AND ABB2 vs experimental 6HHC
Same frozen panel (20 variants + native), same experimental 6HHC Fv geometry, same chain mapping,
198 framework CA Kabsch, five regions, CA angstrom, native first. Predictors kept separate.

- ABB3: native Fv 0.8405 A; best design altA_hcdr3_r065 0.8643 A — NO variant beats native (valid negative).
- ABB2 rank0 unrefined: native Fv 0.5627 A; best design altA_hcdr3_r080 0.5272 A;
  2 variants beat native (altA_hcdr3_r022, altA_hcdr3_r080). Predictor-dependent outcome; no averaging.
- Prior genuine ABB3 structures (15) rescored on the same experimental protocol; prior predicted-self numbers are context only.

## Calculator controls (before all measurements)
Rigid max 8.80e-15 A ~0; single-CA perturb observed
1.941451 vs expected
1.941451 A; framework ~0; sequence/chain echo pass.

## Counts (audited)
Arm A REUSE: 0 new draws, 200 source rows inspected, 12 selected. Arm B: 12 draws, 9 distinct HCDR3,
8 selected after documented dedup/native/QC exclusions. Panel: 20 variants + native = 21 models per predictor.

## Scope and limitations
ALT_B uses lower parent Hamming explicitly as PARENT-AWARE OPTIMIZATION, not blind reconstruction; its AAR is never compared to blind budgets.
ABB2/ABB3 published reference values are source-reported/non-comparable. 15 original Boltz2 jobs remain accepted/unknown; no values.
Fv-only: no antigen binding, affinity or function claim. Timestamp errata preserve real receipt times.

