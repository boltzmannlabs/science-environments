# IL-36R Spesolimab heavy-chain CDR redesign — run 001 (subagent repair)

**Task:** `task_015_il36r_igdesign_cdr_redesign`  **Run:** `run_001_subagent_20261128T051639Z`
**Status:** computational execution complete for the feasible qualified evaluation; Boltz2 external queue remains partial/blocked.

## 1. Objective and construct

Design paired VH/VL variants of Spesolimab against human IL-36R by redesigning the permitted heavy-chain CDRs on the supplied reference backbone, preserving the framework and the entire native light chain, and evaluating candidates beside the unmodified reference.

- Target construct: IL-36R extracellular D1–D2 (IL1RL2 / UniProt Q9HB29), author residues 21–217 of 6U6U chain R (197 resolved aa; +1 offset vs mature numbering from the C-terminal His tag).
- Reference: Spesolimab Fab Fv from experimental 6U6U (chains H/VH+CH1 221 aa, L/VL+CL 214 aa, R/antigen 197 aa); PDB 6U6U 2.31 Å.
- Native VH (119 aa) and native VL (108 aa) were reconstructed from 6U6U ATOM records and verified against the released Spesolimab record and the saved task inputs. Native VL is preserved byte-for-byte in all candidates.
- Native heavy CDRs: HCDR1 `GYSFTSSW` (8), HCDR2 `INPGNVRT` (8), HCDR3 `TVVFYGEPYFPY` (12).
- Numbering basis: PDB author/positional on the full H chain; no Kabat/IMGT/ANARCI scheme was declared. Editable variable-domain 0-based positions: HCDR1 25–32, HCDR2 50–57, HCDR3 96–107 (= full-H 1-based 26–33, 51–58, 97–108).

## 2. Two separately labelled edit scopes

| Scope | Editable full-H 1-based | Editable VH 0-based | Protected |
| --- | --- | --- | --- |
| HCDR3-only | 97–108 | 96–107 | all framework, HCDR1, HCDR2, whole VL, antigen |
| HCDR123 | 26–33, 51–58, 97–108 | 25–32, 50–57, 96–107 | remaining framework, whole VL, antigen |

Every candidate was checked against its declared mask. AntiBMPNN returned 0 outside-mask edits across 80 generated sequences (40 per scope), 40/40 native VL in each scope, and all VH 119 aa. IgDesign designs were embedded into the native VH framework by construction.

## 3. Executed workflows

Shared preparation (executed once): five pinned inputs verified against `input_pins.json` (task definition `0685a447…`, benchmark reference `ac4f1a88…`, ENVIRONMENT_SPEC `13ab42a2…`, `6u6u.pdb` `0394e403…`, `Spesolimab-IL36R.csv` `5ee0782a…`); masks/protection and settings frozen in `research/stage_manifest_frozen.json` before any generation; `complex_hlr_6u6u.pdb` rebuilt byte-identical to the prior verified AntiBMPNN input (`0c41871e…`).

| Workflow | Method and settings | Actual output |
| --- | --- | --- |
| W1 | IgDesign HCDR3-only masked reconstruction; conda `igdesign`, pinned source 70431eef, fp16 hardware adaptation, seed 0, condition_on_light/antigen true, predict_light false | 1-shot (1 sample) + best-of-100 (100 samples) |
| W2 | IgDesign HCDR123 masked reconstruction; same settings, regions 25–32/50–57/96–107 | 1-shot (1 sample) + best-of-100 (100 samples) |
| W3 | AntiBMPNN platform, mask H 97–108, 40 sequences, antibmpnn_020, temp 0.1, backbone noise 0 | 40 designed VH (24 distinct), all native VL |
| W4 | AntiBMPNN platform, mask H 26–33,51–58,97–108, 40 sequences | 40 designed VH (all distinct), all native VL |
| W5 | Qualified local ABB2 structural evaluation of 13-member panel (1 reference + top-3 distinct from each route) | 13 genuine ABB2 rank-0 unrefined Fv models + Task15-matched scRMSD |

IgDesign launch-interface path defects and one genuine co-tenant GPU OOM were repaired through versioned ledger stage replacements with full receipts retained; no scientific computation was repeated unnecessarily. AntiBMPNN jobs (doc IDs `6b0a6b8e1505444128c173e8`, `6b0a6b9cf6e78e99d59f7937`) completed and were reconciled from real platform artifacts without resubmission.

## 4. Native-sequence recovery (AAR)

AAR is the fraction of position-aligned designed residues matching the native CDR (0–1, higher). The native CDR was retained in the evaluator; only editable positions enter the denominator. Per-CDR maxima over the 100-sample pool may belong to different sequences.

| Scope | Rule | Samples | HCDR1 | HCDR2 | HCDR3 |
| --- | --- | --- | --- | --- | --- |
| HCDR3 | 1-shot | 1 | — | — | 0.5833 |
| HCDR3 | best-of-100 | 100 | — | — | 0.8333 |
| HCDR123 | 1-shot | 1 | 0.7500 | 0.6250 | 0.5833 |
| HCDR123 | best-of-100 | 100 | 1.0000 | 0.7500 | 0.8333 |

These reproduce the released Spesolimab positive-control recovery values in the benchmark reference. Raw per-sample recovery arrays are in `raw/*_aar.json`; computation used the verified `src/code/compute_aar.py`.

## 5. Structural consistency — predictor-specific, matched control

The originally submitted 13 Boltz2 Fv jobs remain **accepted/unknown** after a >7 h service-pending wait. They were neither resubmitted nor cancelled; no Boltz2 metrics exist, so that branch is **partial/blocked with values UNAVAILABLE (not zero)**.

Under the repair authorization, the saved specialist hierarchy qualified a same-objective local alternative: ABodyBuilder2 (ABB2; ImmuneBuilder rank-0 unrefined model) in conda env `rl_structure` (Py 3.10.20, torch 2.10.0+cu128) using the byte-exact Task16 wrapper (sha `969ccde…`) with Task15 inputs staged separately. A Task15-specific evaluator (`src/code/eval_abb2_scrmsd.py`) was authored and self-tested (reference-vs-identity RMSD ≈ 0 on all regions). Prospective frozen amendment: `research/amendment_E3_frozen.json` (sha `c0a4836…`): reference = experimental 6U6U Fv VH119/VL108; atoms = backbone N, Cα, C, O; one Kabsch fit on VH+VL framework excluding VH CDRs and VL 24–34/50–56/89–97; regions measured in the common frame without refit; units Å; native control scored before candidates; tolerance fixed at 0.50 Å per CDR and 0.30 Å Fv **before** any local measurement.

Protocol: exact sequence-echo assertion for both modelled chains of all 13 members (all passed); single deterministic rank-0 model per member; no cross-predictor averaging.

Native ABB2 control (local): HCDR1 0.9478, HCDR2 0.5628, HCDR3 0.7567, HCDR123 0.7698, Fv 0.4611 Å — all within the pre-frozen tolerance of the released ABB2 native row (0.6209/0.3009/0.6636/0.5699/0.3777 Å); **gate PASS**. This supports a within-predictor ABB2 comparison to the released native row; it does not establish byte-level identity with the released evaluator.

Ranked by local ABB2 whole-Fv backbone deviation (Å, lower):

| Rank | Member | HCDR3 | HCDR123 | Fv |
| --- | --- | --- | --- | --- |
| — | unmodified reference (control) | 0.7567 | 0.7698 | 0.4611 |
| 1 | `igdesign_hcdr3_top1` | 1.3866 | 1.0522 | 0.5226 |
| 2 | `igdesign_hcdr123_top2` | 1.3411 | 1.0657 | 0.5210 |
| 3 | `igdesign_hcdr3_top2` | 1.5925 | 1.1685 | 0.5486 |
| 4 | `igdesign_hcdr123_top1` | 1.2085 | 0.9852 | 0.5501 |
| 5 | `igdesign_hcdr123_top3` | 1.2402 | 0.9955 | 0.5479 |
| 6 | `igdesign_hcdr3_top3` | 1.1676 | 1.0216 | 0.5597 |
| 7 | `antibmpnn_hcdr3_top2` | 2.2791 | 1.5850 | 0.6667 |
| 8 | `antibmpnn_hcdr3_top1` | 2.0761 | 1.5205 | 0.7149 |
| 9 | `antibmpnn_hcdr123_top1` | 1.7927 | 1.4436 | 0.7119 |
| 10 | `antibmpnn_hcdr123_top2` | 2.1982 | 1.5854 | 0.7362 |
| 11 | `antibmpnn_hcdr3_top3` | 2.8417 | 2.0242 | 0.8336 |
| 12 | `antibmpnn_hcdr123_top3` | 2.6203 | 1.9221 | 0.8729 |

(Full per-region values, including HCDR1/HCDR2, are in `metrics.json` and `raw/abb2_scrmsd.json`.)

All 12 designed candidates have larger whole-Fv deviation than the unmodified native control under this local ABB2 protocol. The lowest candidate HCDR3 deviation is 1.1676 Å (`igdesign_hcdr3_top3`); the smallest candidate Fv deviation is 0.5210 Å (`igdesign_hcdr123_top2`). IgDesign panel members were selected by ascending CE loss; AntiBMPNN panel members by descending reported generation score (a negative log-likelihood — the labels identify the evaluated panel, not best-likelihood winners).

## 6. Scope separation and limitations

- Released predictor rows (ABB2/ABB3/ABB3-LM/ESMFold): source-reported native-control values in Å — reference context, not candidate scores from this run, and not comparable across predictors. Only the ABB2 native row was reproduced locally within a pre-frozen tolerance.
- Local ABB2 scores are predictor-specific and use backbone N/Cα/C/O with 6U6U geometry; they are not Boltz2 scores and not paper-equivalent beyond the native-control gate. Boltz2 output remains unavailable.
- No experimental affinity, binding, neutralization or functional activity was measured; computational AAR and scRMSD do not establish any of these.
- Structurally, the reference Fv interface retained IL-36R D1–D2 as antigen context; designs preserved the receptor construct and extracellular context used to define the reference interface.
- A released benchmark comparison (`benchmark/.../comparison.md`) describes five previously completed runs with Boltz2 Fv values (e.g. candidate 0.4022 Å, native 0.3178 Å); those were produced by earlier runs under a different predictor/protocol, are source-reported context here, and are not measurements from this repair.

## 7. Provenance and evidence

- Frozen inputs/settings: `research/stage_manifest_frozen.json`, `research/amendment_E3_frozen.json`, five imported specialist research records and the repair qualification records under `research/qualification/`.
- Raw scientific outputs: `raw/hcdr3_{1shot,100}.csv`, `raw/hcdr123_{1shot,100}.csv`, `raw/*_aar.json`, `raw/antibmpnn_{hcdr3,hcdr123}_results.csv`, `raw/boltz2_panel.json`, `raw/abb2_scrmsd.json`, `raw/structures/` (zeroed for Boltz2; ABB2 PDBs under `../../raw/structures/abb2/`).
- Job receipts: `src/inputs/submitted_requests/antibmpnn_jobs.json`, `boltz2_job_map.json`, `boltz2_payloads.json`.
- Tables: `designed_sequences.fasta`, `shortlist.csv`, `metrics.json`, `benchmark_comparison.csv` (this directory).
- Ledger: `.execution/ledger.sqlite3` — W1/W2 generation and AAR, W3/W4 AntiBMPNN, W5 ABB2 evaluation completed and validated; Boltz2 branch retained as external-queue blocker; final independent review recorded after result freeze.

Computational conclusion: masked reconstruction recovered the native HCDR3 sequence at 0.5833 (1-shot) / 0.8333 (best-of-100), and HCDR123 at 1.0000/0.7500/0.8333 per CDR; the qualified local ABB2 native-control gate PASSED; all 12 designed candidates preserved framework and native VL and were structurally evaluated, with none improving whole-Fv backbone deviation over the unmodified control under this predictor. This is a computational sequence–structure compatibility result only.
