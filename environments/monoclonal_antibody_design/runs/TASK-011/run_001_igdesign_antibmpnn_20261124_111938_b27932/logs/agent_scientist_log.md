# Chronological activity (task_011 run_001_full_stack)

- 11:19Z session start; task file, ENVIRONMENT_SPEC, READMEs, benchmark reference read; sibling family packages (013/014/015) studied.
- 11:55Z inputs downloaded and verified: Afasevikumab-IL17A.csv (SHA 71aeb844...), 6PPG.pdb.
- 12:0xZ PDB search verified 6PPG is the only deposited Afasevikumab complex (IL-17FF); contact analysis chose antigen chain F.
- 12:1xZ ledger initialized; tool catalog exported; research dispatch attempted -> provider rate limit.
- 14:2xZ complex_hlf_6ppg.pdb prepared (VH 1-123, VL 1-108, F 109 res) with sequence assertions; masks.json.
- 14:4xZ plan imported (10 stages, 5 endpoints); IgDesign HCDR3 stage executed under exclusive GPU lock (1-shot + 100 samples; released 14:47:44Z).
- 14:46-47Z AntiBMPNN HCDR3/HCDR123 submitted remotely (doc 6b05a35d..., 6b05a36d...); both succeeded; 40+40 sequences downloaded, mask-verified.
- 14:48-49Z IgDesign HCDR123 stage executed (1-shot + 100 samples).
- 14:5xZ AAR computed for both scopes; panel of 12 + native control assembled (loss/score-ordered).
- 14:58-15:05Z 13 Boltz2 jobs submitted; 4 attempts excluded (2 hand-typed payload transcription errors caught by sequence verification; 1 service-side empty PDB replaced; 1 duplicate native payload caught); corrected resubmissions verified.
- 15:5xZ all 13 structures downloaded and sequence-verified; scRMSD analysis. Native-control sanity check exposed a Kabsch rotation-order bug; corrected; all members re-scored (native control Fv 0.6316 A, consistent with family protocol scale).
- 15:5xZ benchmark_comparison.csv (41 rows), candidates/shortlist/sequences/metrics written.
- 16:0xZ ledger: remote stages validated; local generation stages remain scheduler-pending on RAM admission (blocker recorded); deliverables packaged per ENVIRONMENT_SPEC (configs/src/results).
- 16:0xZ specialist-hierarchy dispatch blocked by empty conversation snapshot (precise blocker recorded); review request packaged for next-process dispatch.
