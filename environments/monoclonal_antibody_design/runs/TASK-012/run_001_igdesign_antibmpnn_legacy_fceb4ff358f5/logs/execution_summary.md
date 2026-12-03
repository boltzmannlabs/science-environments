# Execution summary

Preparation: inputs sha256-verified (5ngv.pdb c3ad6c80..., Bimagrumab-ACVR2B.csv 5775fdfa...);
CDR masks verified in-chain (HCDR1 24-31, HCDR2 49-56, HCDR3 95-102, 0-based VH index);
AntiBMPNN mask semantics resolved empirically (1-based chain-seq index).

Tools: IgDesign rev 70431eef (ACVR2B holdout ckpts), AntiBMPNN (Boltzmann, antibmpnn_020,
backend seed 37/T 0.1), Boltz2 (Boltzmann, Fv-only, 3 replicates per construct).

Outputs: 402 generated samples across 8 cells (1+100 x 2 scopes x 2 generators);
87 distinct candidates; 12-candidate shortlist; 27 Boltz2 predictions; 108 benchmark-comparison rows.

Decisions: directory stage output replaced by content-hashed manifest (runtime file-hash
contract); v2/v3 stage versions record authoring fixes only; no scientific rerun.
Known limitations: backend-fixed AntiBMPNN sampling; holdout-split provenance unverified;
computational endpoints only.
