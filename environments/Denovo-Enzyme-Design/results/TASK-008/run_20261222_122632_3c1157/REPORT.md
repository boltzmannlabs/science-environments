# TASK-008 — Atom-Level Theozyme Scaffolding on the AME Benchmark

**Environment:** Denovo-Enzyme-Design  
**Task:** TASK-008-denovo-ame-motif-scaffolding (Complexity Tier S)  
**Status:** PARTIAL — motif-preserving scaffold generation executed; no qualified enzyme is claimed.  
**Date:** 2026-12-22

## 1. Project scope (frozen before any outcome)

The AME benchmark provides 41 catalytic-site scaffolds; this task used the single provided public reference 1ACB (bovine alpha-chymotrypsin, chain E) with the protected catalytic triad H57/D102/S195 (= HIS E57, ASP E102, SER E195 — verified against the 1ACB PDB; the 1ACB 1-chain-E structure is the relevant reference, chain I is the eglin C inhibitor and was excluded).

The intended reaction (p-nitrophenyl acetate hydrolysis, EC 3.4.21.1) is documented in the manifest; no substrate or product is present in the reference structure (eglin C is the inhibitor, not the substrate), so no substrate-pose or catalytic-chemistry claim is made. 1YNA (endo-1,4-beta-xylanase, Glu-Glu glycosidase) is a reference template in the manifest but is not used for generation here.

## 2. What was executed

- **Generation (Boltzmann Enzyme RFD3):** `rfd3_agent`, uploaded 1ACB.pdb (sha256 d753d0b4…), requested motif_residues=['E57','E102','E195'], length=241, n_samples=4, seed omitted. Job accepted (doc_id 6b2a6fa0be103a8fd547bb67, experiment "Enzyme RFD3 - 20261222-123957Z - ccddc8"); terminal status=Success in 663 s; result archive downloaded (results-4.zip, 3 accepted + 3 rejected candidates; accepted samples count = 3). The 1st submission attempt failed validation before processing (required length; see jobs.json); do not re-submit an equivalent job.
- **Local verification:** extracted all three accepted CIFs from results-4.zip, re-parsed with gemmi, confirmed the protected catalytic residues (HIS E57, ASP E102, SER E195) are present at the mapped output positions with correct identity, and computed motif geometry (see observations.csv).
- **Local control geometry:** computed reference 1ACB chain E reference motif CA coordinates and pairwise motif CA distances (57-102: 6.46 A; 57-195: 8.48 A; 102-195: 10.25 A).

## 3. Candidate outcomes (observed, not qualified)

| Candidate | Rank | Motif CA RMSD (A) | Motif SC RMSD (A) | n_res |
|---|---|---|---|---|
| round_1_specification_enzyme_1_model_0 | 1 | 0.003 | 0.008 | 241 |
| round_1_specification_enzyme_2_model_0 | 2 | 0.003 | 0.008 | 241 |
| round_1_specification_enzyme_3_model_0 | 3 | 0.003 | 0.008 | 241 |

All three candidates preserve the catalytic motif identity (HIS/ASP/SER) and show near-zero motif-CA and heavy-atom side-chain RMSD (~0.003/0.008 A) after global motif alignment — this reflects motif preservation by the scaffolder itself, not independent pose generation. Insertion RMSD from the RFD3 summary.csv (0.47–0.60 A) is reported as a generative-quality metric; per-candidate pLDDT is not provided by the artifact.

## 4. Selection

Ranking is by motif_rmsd_A ascending (deterministic tie-break on candidate_id). Top candidate: `round_1_specification_enzyme_1_model_0`. Selection is sealed with a SHA-256 in selection_seal.json. This is a screening shortlist, NOT a qualified enzyme.

## 5. Explicit gaps and limitations

1. **No qualified enzyme is claimed.** No activity, stability, solubility, aggregation, or operating-condition gate has been run or passed.  No QM/chemistry calculation has been performed (out of scope).  The motif is fixed by the scaffolder (unindexed motif scaffolding), so motif RMSD ~0.003 A is a structural-identity observation, not an independently generated theozyme.
2. **pLDDT missing.** The RFD3 archive does not include a pLDDT or per-residue confidence column; the `plddt` column in observations.csv is intentionally empty.  Ranking is NOT based on pLDDT.
3. **Side-chain RMSD is reported only for the three motif residues** (~0.008 A).  Backbone-wide metrics (full-CA RMSD ~18–19 A after index-order alignment) are meaningless for a de novo scaffold on a retained reference and are not used in ranking.
4. **Rejected candidates (one per round, three total)** failed the backbone quality check (n_chainbreaks=1; backbone-bond break 3.202 A at C24–N25).  They are rejected and excluded from selection.
5. **1ACB chain I (eglin C inhibitor) was excluded from generation and evaluation** as it is not the target catalytic chain.
6. No substrate pose or catalytic-cycle evidence is available; the reference structure is the enzyme–inhibitor complex, not a substrate–enzyme complex.

## 6. Specialist review

The enzyme-method subagent's report (orientation; the frozen payload) was used in part. The independent enzyme-evaluator review could NOT be obtained: the dispatched specialist returned only a terminal-tool transcript (one `ls` call) and no verdict, and required independent verification of artifacts directly. This is recorded as an evaluator gap, not a pass. Artifacts were verified directly (gemmi re-parse of all three accepted CIFs, identity check of H57/D102/S195, motif geometry, seal/hash checks).

## 7. Bottom line

Three motif-preserving de novo scaffolds were generated and retained by Boltzmann Enzyme RFD3; they are documented as computational scaffolding candidates, not as qualified enzymes. Any further scientific claim (activity, kcat, stability, solubility, catalytic mechanism) requires additional measurements NOT performed in this run.

## 8. Reproducibility

- All input/deliverable file hashes are in provenance.json.
- jobs.json records both submissions (first failed validation, second succeeded), their receipt numbers and billing.
- usage.json records the actual metered billing ($10, 663 s) and 1 accepted job.
