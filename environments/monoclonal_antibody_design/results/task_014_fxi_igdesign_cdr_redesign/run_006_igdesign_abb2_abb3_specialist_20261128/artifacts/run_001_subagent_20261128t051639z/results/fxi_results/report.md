# Task 014 — Factor XI / Osocimab heavy-chain CDR redesign

## Objective and scope
Reference-backbone-conditioned redesign of Osocimab HCDR3-only and HCDR123 while preserving
all framework and the paired VL. Two separately labelled edit masks: HCDR3 0-based 96-108 (13
positions) and HCDR123 25-32/50-57/96-108 (29 positions). Prepared Fv has A=VH(120)/B=VL(107)
(no FXI); raw remap has A=VL/B=VH/C=FXI. All predictions are Fv-only; no antigen binding claim.

## Executed workflows
- WF-A (primary): genuine local IgDesign @70431eef0afa, fp16 memory-safe loader, four frozen
  configs: HCDR3 and HCDR123 x 1-shot (n=1, seed 0) and best-of-100 (n=100, seed 1), 10x10x1
  grid, temperature 0.5, condition_on_light_chain/antigen=true. 202 samples, all QC-pass.
- WF-C: hosted AntiBMPNN, two accepted jobs (doc 6b0a69d8f6e78e99d59f77d2 HCDR3 97-109 and
  6b0a69e7a107027e78aba300 HCDR123 26-33,51-58,97-109; generation_count=20 each), 40 samples,
  all QC-pass; generator seed not exposed.
- WF-A native reconstruction control keeps the native CDR sequences as evaluator answer key.
- WF-B hosted igdesign retained as comparative-only arm; installed contract has no scope selector.

## Native recovery (AAR, executed)
HCDR3 1-shot 0.6923; best-of-100 0.8462.
HCDR123 1-shot 0.7241; best-of-100 0.7931.
AntiBMPNN best-of-20 HCDR3 0.6923; HCDR123 0.7241.
One-shot and best-of-100 are separate executions with stated n/seed; denominators 13/29 not pooled.

## Structural consistency — ABB3-local matched evaluation
Predictor: ABodyBuilder3 onehot plddt-loss single checkpoint (sha256 421aa6c5...), commit 18e4058,
Fv-only, no antigen. Frozen G1: native ABB3 prediction as scored reference; single Kabsch on 198
framework CA (VH non-CDR + all VL), no regional refit; regions HCDR1/HCDR2/HCDR3/HCDR123/Fv,
C-alpha, angstrom; native self-check 0.0 A on all five regions; 15/15 sequence echoes matched.
Best whole-Fv candidate: t014sub_ig_hcdr3_best100_s084 Fv 0.2496 A, HCDR3 0.3791 A,
designed-scope AAR 0.8462. Native reference is 0.0 A by construction.

These are ABB3-local computed values, NOT Boltz2 and NOT paper-equivalent. Published ABB2/ABB3/
ABB3-LM/ESMFold control values in reference.md are predictor-specific source-reported context only.

## Boltz2 pending branch (explicit)
15 Boltz2 jobs were accepted (IDs in inputs/execution_records/boltz2_doc_ids.json). The foreground
status wait was stopped after prolonged service pending. All jobs remain accepted/unknown; no
resubmission, cancellation or poll script was used. No Boltz2 structural values appear here.

## Candidate selection
15-member frozen panel (1 native control + 14 distinct candidates); QC passed all 242 generated
sequences; shortlist ranks distinct eligible candidates by ABB3-local whole-Fv scRMSD with changes
from reference, sequence hashes and an explicit native-control row. No affinity or function was measured.

## Limitations
Computational recovery and scRMSD do not establish experimental affinity/activity; FXI is absent
from prediction inputs; ABB3 is a different predictor from published references and from pending Boltz2.

## Provenance
Configs: inputs/*.yaml; raw samples: results/raw/*samples.csv; AntiBMPNN: results/raw/antibmpnn/*;
ABB3 structures: results/raw/abb3_structures/*.pdb; protocol: execution/G1_freeze_abb3_local.json;
full metrics: fxi_results/metrics.json; benchmark rows: fxi_results/benchmark_comparison.csv.
