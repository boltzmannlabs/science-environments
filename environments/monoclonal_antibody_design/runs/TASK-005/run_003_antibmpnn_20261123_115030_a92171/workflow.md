# run_003_antibmpnn_20261123_115030_a92171 — workflow

WF-A: reference-derived fixed-backbone CDR refinement on the BDBV-43/Gal-3BP reference frame.

1. Generation: AntiBMPNN 40-candidate library adopted by scientific identity from terminal-Success platform job 6b001b888113790ff9a8b5d5 (identical input hash ref_rank1_clean.pdb 9c304752..., frozen masks A:26-34,52-59,98-112; B:27-32,50-52,89-97; 0 off-mask). No resubmission.
2. Arms (7): CTRL-REF (WT), CTRL-MUT1 (published control VH L58D + VL Y91D; never ranked), G3BP-F1-02/15/33/34/37 (static-composite selection fixed before any predictor output of this run).
3. Build: graft + PDBFixer full side chains + amber14 GBn2 OpenCL minimization (identical for all arms; E1 RMSD vs reference 0.40-0.60 A; 0 framework edits; 0 severe clashes).
4. Matched evaluation spine (identical operations, arms differ only in antibody sequence):
   - TC-01 fresh Multimer_Structure_Prediction 5-model ensembles (E1 retained 16/16, full 567 antigen on every arm; off-E1 modes flagged never pooled)
   - TC-02 interface chemistry (explicit-H D-H...A >=120 deg; side-chain+backbone donors/acceptors)
   - TC-03 freesasa 1.4 A + frozen Man5GlcNAc2-scale glycan proxy (chain Z element radii)
   - TC-05 Prodigy dG on the identical structure set
   - TC-04 local OpenMM 3 seeds x (0.5+1.0 ns) GBn2 per arm (21/21 replicas)
   - TC-10 local clash gate + model-agreement matrices + MolProbity measurement_only
   - TC-06/07/08 anarcii IMGT numbering, liabilities, NetsolP solubility; humanness disclosed NOT COVERED
   - optional StaB-ddG dropped with reason (tool selects its own replacement amino acids)
5. Bundle to the frozen 13-column benchmark contract; nine published anchors carried source-reported, never merged with in-house rows.

Conventions frozen in inputs/numbering_map.json and inputs/glycan_convention_v2.json (E1 = mature 202-281 paper-exact; FL = mature + 18; >=16.9 A glycan ND2-E1 heavy-atom floor).
