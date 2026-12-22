# TASK-008 Scaffold Motif Results (RFD3 + LigandMPNN)

Run: run_001_ame_motif_scaffold
Reference: 1ACB (chain E, chymotrypsin-like AME triad H57/D102/S195)
Motif PDB: inputs/raw/motif_1ACB_H57_D102_S195.pdb (24 heavy atoms, 3 residues)

## Selection

Selected design: round_3_specification_enzyme_0_model_0.cif (best insertion RMSD among 4 accepted rounds)

- Length: 159 residues
- Motif retained: H9 (HIS), D87 (ASP), S36 (SER)
- Motif heavy-atom RMSD vs 1ACB motif: 0.009 A (Kabsch, 24 atoms)
- Insertion RMSD (RFD3): 0.597 A (reported 0.5965079367160797)
- Loop fraction: 0.39; helix fraction: 0.48; sheet fraction: 0.13
- n_chainbreaks: 0; interresidue clashes: 0
- Radius of gyration: 14.27 A

## Rejected

LigandMPNN 2 designs overwrite motif residues (SER -> VAL/MET at 36, ASP -> GLY at 87). Not selected.
Native RFD3 sequence keeps the motif as H9/D87/S36 and is the final sequence.

## Run registration

RFD3 job ID: 6b24d9d8bd844c3528dc06f2 (receipt 5e8a51febc060fada16dd4f4a14d2e1c1be6c15cd29653c838d73c41e47b80c8)
LigandMPNN job ID: 6b24e339bd5f553a21c18f5b (receipt 7795b899598e40a599810f93d4562398)

## Caveats

- Computational design only; no experimental catalysis claim.
- 1YNA carries no H/D/S triad (ALA/ALA/absent) and was used only as reference.
- No substrate-bound motif was provided; apo motif scaffolding was performed.
