# Workflow — run_001_igdesign_antibmpnn_cdr_redesign

**Task:** `task_012_acvr2b_igdesign_cdr_redesign`  
**Run:** `run_001_igdesign_antibmpnn_cdr_redesign`  
**Status:** completed

## Method

Reference-backbone-conditioned heavy-chain CDR redesign of Bimagrumab against human
ACVR2B (PDB 5NGV), executed as four parallel-where-feasible generator cells after a
research phase run through the antibody-specialist-v2 hierarchy (five approved workers;
consolidated return in `research/returns/research_return_2.json` at the task root).

| Stage | Tool and settings | Result |
| --- | --- | --- |
| Input integrity (SN0) | sha256 re-hash of 5ngv.pdb + released CSV | both match frozen identities |
| IgDesign qualification (SN1) | rev 70431eef; ckpt hashes; knob mapping derived from source | n=100 = 10 decoding orders x 10 pmpnn x 1 lm |
| Evaluation harness (SN3) | AAR/integrity/scRMSD modules + selftest | self-scRMSD ~1e-15 all regions |
| AntiBMPNN mask gate (SN2) | 3-sample probe job | mask = 1-based chain-seq index; frozen 96-103 / 25-32,50-57,96-103 |
| Boltz2 native control (SN4) | unmodified Fv, 3 replicate jobs | Fv scRMSD 0.264 +- 0.009 A (tripwire 2.25 A passed) |
| WF-A/WF-B generation | local IgDesign, GPU-exclusive via scheduler lock, seed 0 | HCDR3-only and HCDR123 pools, 1 + 100 each |
| WF-C/WF-D generation | remote AntiBMPNN, 4 jobs (gc 1/100 per scope) | exact counts, 100% mask-conformant |
| Evaluation (EVAL) | harness on all 8 cells | integrity pass 402/402; endpoints computed |
| Structural subset (STRUCT) | 9 candidates x 3 Boltz2 replicates (27 jobs) | Fv scRMSD 0.231-0.508 A |

## Inputs and constraints

HCDR3-only and HCDR123 scopes kept separately labelled; VL fully preserved (IgDesign
conditioning; AntiBMPNN fixed chains); framework byte-exact outside the declared masks
(verified on every sample); 1-shot and best-of-100 reported as separate endpoints with
oracle and model-score selection rules labelled.

See the [completed report](../../../results/task_012_acvr2b_igdesign_cdr_redesign/run_001_igdesign_antibmpnn_cdr_redesign/scientific_report.md)
for measured values and the [task benchmark](../../../benchmark/definitions/task_012_acvr2b_igdesign_cdr_redesign/reference.md)
for released reference values. No prediction was rerun during documentation preparation.
