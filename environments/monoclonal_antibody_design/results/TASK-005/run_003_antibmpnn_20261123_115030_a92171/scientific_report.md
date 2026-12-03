# task_005 run_003_antibmpnn_20261123_115030_a92171 - Gal-3BP glycan-aware interface refinement

## What was done
WF-A (AntiBMPNN fixed-backbone CDR-only redesign; 40-candidate library reused by scientific identity from terminal-Success job 6b001b888113790ff9a8b5d5, masks A:26-34,52-59,98-112; B:27-32,50-52,89-97, 0 framework edits) evaluated on a matched paper-exact-E1 spine for 7 arms: CTRL-REF (WT), CTRL-MUT1 (published control L58D/Y91D, never ranked) and 5 candidates (G3BP-F1-02/15/33/34/37; selection fixed before any predictor output of this run). All arms built with full side chains (graft + PDBFixer + GBn2 minimization; E1 RMSD vs reference 0.40-0.60 A; 0 severe clashes; 0 framework edits).

## Key results (all values in metrics.json / benchmark_comparison.csv)
- Interface chemistry (template frame): CTRL-REF 838 contacts / 6 H-bonds; CTRL-MUT1 760 / 6; candidates 628-680 contacts. H-bond counts vary with hydrogen-placement stochasticity across reruns (disclosed; contacts/clashes deterministic). Salt bridges 0 on every arm: in this template pose VH D58 and antigen K169 (FL K187) are ~45 A apart, so the paper's L58D-K187 bridge is geometrically absent here - a disclosed template-vs-study difference, not evidence against the published bridge.
- De novo AFM (5 models/arm, E1 always retained, full 567-residue antigen): CTRL-REF rank-1 ipTM 0.3 with 5/5 models on the E1/template interface (CTRL-S1 PASS); CTRL-MUT1 rank-1 ipTM 0.72 but 0/5 on-E1 (off-E1 high-confidence mode, consistent with the prior campaign; flagged, never pooled); candidates 0.28-0.32, only G3BP-F1-34 places 2/5 models (incl. rank-1) on-E1/template.
- Prodigy predicted dG (prodigy_prot 2.4.0): CTRL-REF -17.2 kcal/mol; CTRL-MUT1 -17.4; candidates -15.8 to -17.0 (G3BP-F1-33 most favorable). Prediction with own error; not a measurement.
- Glycan proxy: E1 dSASA = 0.0 on every arm (core conformers >= 16.9 A from E1 - expected); per-site global occlusion sums 188-192 A^2; 0 glycan-antibody clashes everywhere. Never numerically compared to paper 2.9/~1299 A^2.
- Sequence quality: 0 framework edits all arms; 0 unpaired Cys / deamidation / glycosylation motifs in CDRs; NetsolP solubility recorded; germline calls (ANARCI 1.b, IMGT, human): all arms IGHV1-69*02 heavy / IGKV3-15*01 light, V-identity 0.82-0.95; humanness NOT COVERED (BioPhi unavailable; germline identity is not a humanness score).
- MD stability (3 seeds x (0.5+1.0 ns) GBn2 per arm; 21/21 replicas; per-replica values retained): worst-replica max iRMSD CTRL-REF 5.86 A (all<=5A: False); CTRL-MUT1 4.83 A (all<=5A: True); candidates 3.37-6.95 A with G3BP-F1-34 best (3.37 A, persistence 0.644, all replicas <=5 A). In-house 1 ns boundary label only.
- Structural QC: local severe-clash gate = 0 on every arm; MolProbity geometry measured on all 7 built complexes (job 6b05554a274b4c9537b25ec1, terminal Success after transient non-JSON status responses): clashscore 0.16-0.99, Ramachandran favored ~97-99%.

## Evaluation scope and limits
- Antigen coordinates are predicted (AF model / Boltz2 rank-1); no experimental Gal-3BP-antibody complex exists; comparisons are reference-anchored, not study reproductions.
- ipTM = confidence, not affinity; Prodigy = prediction; contact counts are not affinity; model agreement is not stability; local H-bond share uses a contacts denominator (qualitative-only vs the paper's ~67% unique-interaction share).
- Germline calls: ANARCI 1.b (IMGT, human); humanness (EP-SEQ-04) NOT COVERED - BioPhi/OASis-class scanner unavailable; germline identity not substituted.
- The paper's heated-hMD stability protocol was not reproduced (1 ns GBn2 boundary outcomes are protocol-incomparable); the optional StaB-ddG tier was dropped after a checked trial (tool selects its own replacement amino acids: L58Y returned, not Mut1's L58D).
- Monomeric antigen; oligomeric accessibility not assessed. E2 endpoints blocked (paper numbering conflict).
- Ledger runtime edge case: canonical deliverable registration blocked for a never-validated blocked stage (details + hashes in raw/ledger_edge_case_canonical_deliverables.json); files exist and are content-verified.

## Provenance
All job IDs, hashes and conventions in metrics.json; task ledger at .execution/ledger.sqlite3; every number read programmatically from the raw artifacts. Independent result review: monoclonal-evidence-reviewer-v2 run sa-0-1e00cc79 (pass-with-corrections; corrections applied, hashes re-recorded).
