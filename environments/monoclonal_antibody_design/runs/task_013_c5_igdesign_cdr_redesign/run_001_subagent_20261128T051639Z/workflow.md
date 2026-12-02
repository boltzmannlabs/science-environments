# C5 IgDesign reference-backbone CDR reconstruction (campaign run)

**Task:** `task_013_c5_igdesign_cdr_redesign`
**Run:** `run_001_subagent_20261128T051639Z`
**Status:** completed

## Inputs and constraints

Eculizumab paired VH (122 aa) / VL (107 aa) from the prepared 5I5K H/L/B complex; exact supplied human C5 construct with the saved 200-residue antigen crop. Heavy CDR masks were frozen before generation: HCDR1 VH 26–33, HCDR2 VH 51–58, HCDR3 VH 97–111 (1-based VH). Two separately labelled scopes: HCDR3-only and HCDR123. The entire VL and all framework/junction residues are protected; allowed loop lengths are retained. The native editable sequence was present in the evaluator.

## Workflow stages

| Stage | Tool and settings | Recorded result |
| --- | --- | --- |
| Freeze manifest | Sampling budgets 1-shot (1x1x1) and 100-pool (10x10x1), seeds 1/13/17/29, masks, crop, comparator | Frozen before any generation |
| Pilot | One HCDR3 sample; loader and 200-residue custom crop | 1 genuine sample, valid CDR |
| HCDR3 reconstruction | IgDesign local fp16 wrapper, 1-shot + 100-pool | 101 samples |
| HCDR123 reconstruction | IgDesign local fp16 wrapper, 1-shot + 100-pool | 101 samples |
| Native recovery | Position-aligned per-CDR AAR; length mismatch = 0 | 202 sample-level AAR rows |
| Candidate selection | Joint AAR then HCDR3 consistency; distinct HCDR3; protected-region check | 4 paired VH/VL candidates |
| Structural consistency | ESMFold esmfold_v1, identical settings for native + 4 candidates; CA Kabsch framework fit | 5 accepted models, native self-check 0.000 Å |

## Outcome

HCDR3 1-shot AAR is 0.4667; the separate 100-pool has mean 0.5073 and maximum 0.6667. HCDR123 pool per-CDR maxima are 0.7500/0.8750/0.7333, best joint single-sequence recovery 0.7419. The closest candidate to same-predictor native geometry is `ig123_s084` (Fv 0.263 Å, HCDR3 0.924 Å). Released ABB2/ABB3/ESMFold control scores remain source-reported and separately scoped. These are computational endpoints; no experimental affinity or function is claimed.

See `../../../results/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/report.md` and the task benchmark `comparison.md` addendum for numerical tables.
