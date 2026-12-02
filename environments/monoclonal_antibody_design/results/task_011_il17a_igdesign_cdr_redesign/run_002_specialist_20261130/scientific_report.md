# Task 11: specialist run run_002_specialist_20261130

**Task:** `task_011_il17a_igdesign_cdr_redesign`. **Scientific state:** `closed_with_exact_IL17A_objective_blocked`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: original candidate table. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

No earlier structured run explicitly marked use_subagent=false is present in either supplied checkout. Published context is separate; no missing base score is fabricated.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Exact IL-17A objective blocked; available structure6PPG contains IL-17F. Positive-control qualification is not a target-compliant candidate win.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261124_111938_b27932`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# Benchmark recovery report — task_011_il17a_igdesign_cdr_redesign

Run: `benchmark_recovery_20261126T050919Z` (new recovery ledger; the old completed ledger and `STATE.md` are NOT recovery completion).
Model/provider: hy4-flash-free / opencode-go.

## Recovery objective and outcome

Resolve the Task 11 benchmark issues (BM11-01/02/03) using primary sources, preserve prior validated science, and run only feasible target-compliant work. Four versioned workflows were researched and executed/recorded:

| Workflow | Status | Result |
| --- | --- | --- |
| WF-A1 scope erratum + benchmark-source reconciliation | COMPLETE | Input-identity gate, context-only released values, 20/20 CSV transcription verified |
| WF-B1 matched-predictor scRMSD (ABodyBuilder2, 6PPG/IL-17F antigen-free geometry) | COMPLETE | Native control recomputed in-run under frozen protocol |
| WF-C1 predicted IL-17A complex arm | NOT STARTED | Requires explicit owner authorization of a predicted-complex experiment |
| WF-D1 exact experimental IL-17A arm | BLOCKED | Precise missing input recorded (fail-closed); no target substitution |

## Identity gate (BM11-01/02)

The original task requires exact human IL-17A with a verified reference complex. Primary-source triangulation (phase1 identity gate + reconciliation v2 with positive/negative HTTP controls) establishes that the released `Afasevikumab-IL17A.csv` "IL17A" label is an assay label, not structural antigen verification; the only deposited Afasevikumab complex is 6PPG with IL-17F chains F/G (UniProt Q96PD4); no experimental IL-17A + Afasevikumab verified VH/VL complex (chain IDs, residue map, construct boundaries, isoform) is available in the declared inputs, PDB/RCSB/PDBe or SAbDab as of 2026-11-26. The prior run's IgDesign conditioning (chain F) and Boltz-2 antigen-free geometry remain legitimate under that actual scope and are NOT IL-17A binding evidence. See `scope_erratum_v1.md` and `il17a_target_blocker_v1.md`.

## Matched predictor measurement (BM11-03)

Predictor: ABodyBuilder2 (ImmuneBuilder 1.2) in `/home/boltzmann10/anaconda3/envs/rl_structure`, cached Zenodo 7258553 weights, GPU torch 2.10.0+cu128. GPU/RAM locks held with 2 GiB reserve; 13.6 GiB RAM and 24 GiB VRAM available at qualification. Protocol frozen in `predictor_qualification_v1.json` before inspecting outcomes: native VH/VL (123/108 aa, sequence identity verified against submitted chains), single Kabsch fit on framework excluding HCDR1/2/3 and VL 24-34/50-56/89-97, backbone N/CA/C/O, regions HCDR1/HCDR2/HCDR3/HCDR123/Fv, Å, lower better.

Native control recomputed in-run:

| Region | ABB2 executed (this recovery) | Released ABB2 (context only) |
| --- | --- | --- |
| HCDR1 | 0.5055 | 0.4138 |
| HCDR2 | 0.4190 | 0.4536 |
| HCDR3 | 0.4908 | 0.5041 |
| HCDR123 | 0.4777 | 0.4705 |
| Fv | 0.6553 | 0.4109 |

The executed values are on the expected ABB2 scale, supporting the matched protocol. Two implementation defects were found and corrected before accepting the measurement (additive errata, not relabeled science): IMGT insertion-code residue-ID lookup (fixed by sequential-index alignment) and an inverted Kabsch rotation (fixed to U@Vt, verified on synthetic data). Raw structure: `abb2_native_control.pdb`; numeric record: `matched_scrmsd_v1.json`; code: `code/compute_matched_scrmsd.py`.

Released ABB2/ABB3/ABB3-LM/ESMFold values remain source-reported context only and are never pooled or averaged with executed values. This is antigen-free 6PPG (IL-17F) Fv geometry — NOT the published benchmark reproduction, NOT IL-17A binding, and no affinity/activity was measured.

## Deliverables

- `scope_erratum_v1.md`, `context_only_values_v1.json`, `il17a_target_blocker_v1.md`
- `predictor_qualification_v1.json`, `abb2_native_control.pdb`, `matched_scrmsd_v1.json`
- `designed_sequences.fasta`, `candidates.csv`, `shortlist.csv`, `metrics.json`, `benchmark_comparison.csv`, `sequences.fasta` — reused by SHA-256 from the prior validated run (versioned copies; no new designs generated) with IL-17F/antigen-free scope labels.
- `research/` — five authentic phase-1 leaf returns with native run IDs.

## Conclusion

Benchmark source reconciliation and honest scope labeling are complete. A matched ABodyBuilder2 native control was executed and validated. The exact IL-17A objective remains blocked on a precise missing input; WF-C1 requires explicit owner authorization. No IL-17A binding, target-conditioned improvement, or paper-matched superiority is claimed.

