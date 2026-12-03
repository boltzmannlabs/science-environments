# Task 010 — Epitope-conditioned CDR-H3 design: results report

> **Ranking caveat:** This shortlist is a model-ranked reconstruction view at K=1. Because the composite score includes recovery metrics, 20 of 74 model-ranked top entries reproduce the native H3 sequence exactly; the first genuinely H3-altered design appears at rank 21. This ranking must not be read as a novelty ranking of designed mutations, nor as a retrospective best-of-K recovery summary. Candidate-level changes from reference are listed in `shortlist.csv`.

## Objective and scope
Design CDR-H3 sequence and loop conformation for paired antibodies against their supplied epitopes, preserving framework/light-chain residues, and rank candidates by sequence recovery, loop geometry and interface evidence. Work uses the Tier A 75-complex held-out subset of CHIMERA-Bench with the official pinned evaluator.

## Methods actually executed
- **W1 (DiffAb co-design):** sequence+structure co-design of CDR-H3 in bound antigen/framework context. Evaluated 74 complexes (one length-changing design excluded from structural metrics, sequence-only).
- **W2 (AntiBMPNN fixed backbone):** sequence-only design on the native backbone. Evaluated 75 complexes. Structural metrics (RMSD~0, Fnat/DockQ~0.92, epitope F1=1.0) follow by construction and are labelled as such — they are **not** independent structure-prediction evidence.
- **Positive control:** native reconstruction returned AAR=1.0, RMSD=0, epitope F1=1.0 on all 75 complexes, validating the converter and evaluator before candidate scoring.
- **Boltz-2 independent-structure arm:** bounded 3-complex pilot. The initial auto-MSA driver wrote rc=0/.done markers but produced **zero structures** (missing-MSA error). Those markers were retired as invalid; the corrected run uses explicit `msa: empty` (single-sequence mode) and writes a marker only after a real .cif and confidence JSON are confirmed on disk. Validated complexes: 2q8b_H_L_A, 2r0l_H_L_A, 2xwt_A_B_C.

## Computed findings (W1, genuine co-design arm)
- CDR-H3 AAR: 0.524 ± 0.312
- Contact-residue AAR (CAAR): 0.339 ± 0.428
- CA RMSD: 1.841 ± 1.428 Å
- Fnat: 0.595 ± 0.369
- DockQ: 0.674 ± 0.287
- Epitope F1: 0.660 ± 0.328

## Ranking and candidate evidence
74 model-ranked, nonduplicate candidates are in `shortlist.csv`; 0 records are excluded with stated reasons. The ranking uses a composite of computed recovery, interface and geometry metrics and is a **model-ranked top-1** view at K=1; it is not a retrospective best-of-K recovery summary. Full VH/VL sequences with IMGT edit annotations are in `designed_sequences.fasta`; per-candidate hashes and metric definitions are in `metrics.json`.

## Benchmark comparison and limitations
Executed results are on the Tier A 75-complex subset at K=1; published MEAN/RAAD rows are source-reported on the full 292-complex test set and were not locally re-executed. Every row in `benchmark_comparison.csv` is scope-labelled; differences in scope and K prevent a like-for-like numeric claim. Native recovery and pose agreement describe reconstruction quality only; they do not establish experimental affinity.

## Provenance
All values are read from verified stage outputs under `runs_w1_v2/`, `runs_w2/`, `prep/` and `work/`; no metric was synthesized. Source dataset: CHIMERA-Bench Zenodo release and pinned GitHub commit c0ada2ff045e.
