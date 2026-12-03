# Frozen conventions — task_005 fresh campaign (MAIN, 2026-11-20)

## S3 E1 epitope definition (RESOLVED — paper exact, replaces E1approx 276-350)
Paper full-length numbering (verified 8/8 + Q292/V299 endpoints against AF-Q08380 A:1-585):
T220 F227 D254 S256 F257 M259 P260 Y264 Q292-V299.
Local mature numbering (ref_rank1_clean chain C, -18 offset, verified 8/8):
T202 F209 D236 S238 F239 M241 P242 Y246 Q274-V281.
E1-scoped metrics are now paper-anchored (published E1 dSASA 2.9 A^2 stays a paper-method value;
local occlusion convention below is compared only qualitatively, labeled per its own convention).

## S5 Numbering convention
Antigen: full-length UniProt = mature + 18 everywhere; local structures carry mature 1-567.
Antibody: local sequential (ref_rank1_clean A=VH 1-122, B=VL 1-106); paper contact numbering
verified identical on this scaffold (I103/R106/W109 VH; R54/S76/Y91/Y92 VL).

## S6 Mut1 (published control, never regenerated as a design)
BDBV-43 + L58D (CDR-H2) + Y91D (CDR-L3), Ab-SELDON mutagenesis, 2 mutations.
Published aggregates only: 161->165 unique interactions, ~67% H-bond share, no hMD replica >5 A iRMSD.
May be computed as a labeled published-control structure (same WT + 2 mutations) for context; it is
never ranked as a new candidate and never relabeled.

## S2 Glycan proxy (frozen)
7 mature N-glycosites verified Asn: 51/107/174/344/380/533/562 (full-length 69/125/192/362/398/551/580).
Proxy: static Man5GlcNAc2-scale occlusion spheres at glycosite ND2 atoms + paper-defined comparison;
convention = simplified local occlusion model (same family as prior run_001/run_002 for batch-comparability
of NEW results only; never compared numerically to paper 2.9/1299 A^2 which used GLYCAM06 hMD glycan ensembles).

## S1 Reference positive control
Fresh Boltz2 (Boltzmann platform) on unmodified BDBV-43 VH/VL + mature Gal-3BP in this campaign.
Required pass (interface recovered, ipTM recorded) before candidate-vs-anchor comparisons.
Prior run_001/run_002 values are never reused as this campaign's control.

## S7 Interpretation guards (standing)
ipTM/pAE = model confidence, not affinity; Prodigy dG = prediction with own error; contact counts !=
affinity; glycan occlusion proxy != paper dSASA; landscape minima never substitute binding free energy;
stability / binding / functional inhibition kept separate.

## Execution plan (reviewed portfolio)
1. WF1 AntiBMPNN CDR-only redesign on frozen reference frame (primary, remote).
2. S1 reference control + matched evaluation spine: Boltz2 (N>=5) -> ipsae-protein -> Prodigy ->
   stability-binding-ddg -> Antibody_Numbering -> Antibody_Prediction/Netsolp -> Mol_Probity -> tm_align
   -> S2 occlusion proxy (identical settings for reference, candidates, Mut1-control context).
3. WF2 IgDesign orthogonal designer (after chain-relabel prep + CDR-set verification), same spine.
4. WF3 agcdr_diff+AntiBMPNN bounded pilot only if WF1 done and diversity demonstrated.
GPU lock (.shared_gpu.lock, flock -n -E 75) held for any heavy local GPU stage; platform jobs are remote.
