# Execution summary — run_004_diffab_igdesign_comparison

## Preparation
- Inputs frozen byte-identical: stage0_sequences.fasta aa5b18a9..., stage0_complex.pdb acf76ca9... (prior campaign stage-0, Protenix seed_101/sample_0 pose).
- Editable scope: CDR-H3 H99-107 (7-18) + CDR-L3 L89-98 (9-11); 8 FR segments byte-protected; pairing protected; comparators H965/D12 never candidates.

## Tools
- DiffAb codesign_multicdrs.pt (692113b6...), env diffab, seed 20261123, batch 8, 32 samples.
- IgDesign ESM-2 3B LMDesign fp16, ckpt igdesign_acvr2b_holdout.ckpt (7aa89778...), seeds 2000-2031, 32 samples.
- Protenix protenix_base_default_v1.0.0 (2b7d5a8b...): screening seed 101 x5; refinement 101/102/103 x5.
- Boltz2 boltz2_conf.ckpt (090e82ac...), seed 37, 1 sample, layout A=VH B=VL C=PD-1.
- ANARCI kabat+chothia; gemmi+numpy interface metrics; shared lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock.

## Outputs
- 62 unique paired candidates (32 DiffAb + 30 IgDesign); 55 gate-pass; 46 evaluated + 2 comparators.
- Strict-cap shortlist 8 (4+4), frozen 2026-11-23T18:54:26Z; cap-then-fill reading 10.
- 33/46 evaluated candidates above matched H965 ipTM 0.6501; 43/46 above D12 0.6154.
- Refinement 10/10 (15 poses each); Boltz2 concordance discordant (global 12/28 = 0.4286; ab-ag 14/28 = 0.5), preserved not averaged.
- Deliverables: pd1_results/ five files + shortlist variants; benchmark_comparison.csv 454 rows in 6 labelled classes.

## Decisions
- Single defensible graph G1 (two-arm matched comparison); G2 not executed (no declared reconstruction dataset); G3 infeasible (no labelled panel) — both framing-only.
- S1 invalidate->v2 after E5's frozen collector annotated shortlist.csv (membership/ranks/freeze-ts unchanged); runtime-sanctioned replacements with archived old bytes.
- Receipt back-fills annotated (direct terminal/setsid launches; frozen plan lacks gpu_mb for the runtime scheduler).
- Known formal ledger defect: required_outputs registered as directory literal pd1_results/; runtime gate accepts regular files only; all five deliverable files carry active validated evidence.

Generated 2026-11-24T05:50:19Z.
