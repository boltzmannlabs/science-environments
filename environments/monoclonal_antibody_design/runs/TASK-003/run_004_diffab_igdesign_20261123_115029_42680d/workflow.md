# Workflow — run_004_diffab_igdesign_20261123_115029_42680d

**Objective.** Matched two-arm comparison of two mechanistically distinct CDR-H3/L3 generators (DiffAb structure+sequence diffusion codesign vs IgDesign ESM-2 3B LMDesign fp16, antigen-conditioned) on the identical humanized framework/pose, under one frozen evaluation stack, with H965 and D12 as matched comparators — reproducing the paper's framework-guided CDR design setup at candidate level while keeping the published panel/campaign/reconstruction aggregates as separately labelled context.

## Input preparation
- stage0_sequences.fasta (framework+target) and stage0_complex.pdb (conditioning pose) copied byte-identical from the prior verified campaign stage-0; sha256 re-verified at read.
- Editable declaration: CDR-H3 (H 99-107, length 7-18) + CDR-L3 (L 89-98, length 9-11); FR-H1..H4/FR-L1..L4 byte-protected; germline-length CDR1/2; VH/VL pairing protected.

## Stages
1. **G1.D1 DiffAb arm** — design_pdb.py codesign_multicdrs [H_CDR3,L_CDR3], seed 20261123, batch 8, 32 samples (frozen w3 recipe; flock under shared_gpu_stage.lock). Collect: framework byte-check vs the tool's own REF1 construct; VL terminal K107 restored for FASTA only.
2. **G1.D2 IgDesign arm** — run_004 driver copy (RUN constant only; diff archived), fp16 6-patch recipe, seeds 2000-2031, 32 samples; masks hcdr3 [98,107) / lcdr3 [88,98), T=0.5.
3. **G1.C1 gates** — ANARCI kabat+chothia (64 records, all H/K) + frozen ev_gateseq recipe: FR byte-identity (8 segments), CDR windows, pairing, liability scan (new-Cys / N-glyc hard fails); lane-balanced cap -> 46 candidates + 2 comparators.
4. **G1.E1 screening** — Protenix sequence-only rediffusion, seed 101 x5, chain order VH,VL,PD-1, stage-0 MSA reuse with query-row replacement; fair per-record lock admission.
5. **G1.E2/E3 metrics** — epitope-overlap vs 26-res 4ZQK PD-L1 footprint (CA<10A, construct i=UniProt-24), paratope/contacts/CDR pLDDT; comparator CDR edit distances and near-duplicate flags.
6. **G1.S1 selection (frozen)** — deterministic pre-registered rank (ipTM -> overlap -> liabilities -> comparator distance); shortlist 10 max, cap 4/lane; BOTH cap readings emitted; freeze timestamp written BEFORE refinement/concordance outcome inspection.
7. **G1.E4 refinement** — seeds 101/102/103 x5 for shortlist + comparators; screening outputs archived.
8. **G1.E5 concordance** — Boltz2 seed 37, 1 sample, matched argv incl. comparators; per-record flock; sign-agreement only, never averaged.
9. **G1.R1 bundle** — C9 label-guard assembly (five record classes + historical_context; lint blocks release), metrics/report builders.

## Selection criteria
Strict-cap reading (canonical): 8 members, 4 per arm. Cap-then-fill reading retained as alternate. Comparators scored at every tier but never shortlisted.

## Constraints honored
- No published aggregate attributed to any candidate or to H965; H965 KD cited only as Supplementary Table 7 source_reported evidence.
- No computed AUROC/EF/AAR for run_004 (labelled panel and reconstruction dataset unavailable locally; one candidate cannot yield an AUROC).
- Historical campaigns referenced only as historical_context rows with campaign id + path + sha256; never pooled.
- UniProt-canonical C93 wording throughout; 4ZQK SER93 construct artifact not transferred.
