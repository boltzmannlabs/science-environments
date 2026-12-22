# TASK-009 — Standardized 30-Case Motif Scaffolding & a Novel Computational Tool (1PRW, 1BCF, 1YCR)

**Status: PARTIAL** — 1BCF produced 2 accepted de novo designs (motif preserved, 0.0067 Å motif RMSD). 1PRW and 1YCR produced 0 accepted samples across all 3 retry rounds (backbone bond validation failures). Accepted 1BCF candidates were folded with AlphaFold (ColabFold AF2).

## System
- Parent enzymes (MotifBench PDB-derived motif-scaffolding templates): 1PRW (147 aa, 4x Ca2+ cluster), 1BCF (158 aa, heme HEM), 1YCR (85 aa, MDM2 TAD-binding partner chain B).
- Assembly mode: monomer. Cofactor: none for design. Protected residues = motif segments (motif-segment-preserved).
- Motif basis (from motif_spec.json): 1PRW — chain-A residues with CA within 10.0 Å of median Ca center (20 residues); 1BCF — chain-A residues with CA within 10.0 Å of median HEM center (10 residues); 1YCR — chain-A residues with any heavy atom within 5.0 Å of any partner-chain-B heavy atom (24 residues).

## Methods
- Boltzmann hosted RFD3 (`rfd3_agent`, RosettaCommons Foundry v1.0.0, commit 1acc43ad5dc5124988a15b0aaa5a4bc5e9082bcb). Per case: chain-A-only PDB upload; n_samples=2; seed=42; motif_residues per motif_spec.json; min_length=max_length=reference length.
- Folding: Boltzmann `Protein_Structure_Prediction_agent` (ColabFold AF2) for the two accepted 1BCF sequences.
- Metrics: motif CA RMSD after Kabsch alignment on motif CA atoms (recomputed from accepted designs, using residue_mapping.csv); full-chain RMSD not reportable.

## Results

### 1BCF (accepted)
| rank | candidate_id | motif_rmsd_A (Å) | motif_seq | n residues | plddt | pTM |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1BCF_des1 | 0.0067 | INFSIDEMKD (preserved) | 158 | 85.67 | 0.77 |
| 2 | 1BCF_des0 | 0.0067 | INFSIDEMKD (preserved) | 158 | 54.97 | 0.41 |

1BCF RFD3 job `6b29163ffaa59badf9a9bf31`: Success, 467 native s, $7. Manifest: quality_status=passed, 2 returned, 2 accepted, 0 rejected.
Fold job `6b29ab54599b5fe1572c7d88`: Success, 34421 native s (574 min), $479. query_1 = 1BCF_des0 (plddt 54.97, pTM 0.41). query_2 = 1BCF_des1 (plddt 85.67, pTM 0.77).

### 1PRW (rejected)
RFD3 job `6b2916335c4dde010aadc49b`: Success, 609 native s, $10. quality_status=rejected, 0 accepted, 6 rejected across rounds 1–3 (invalid backbone bond 0.749–0.894 Å vs 0.9–1.9 Å required). No accepted candidate.

### 1YCR (rejected)
RFD3 job `6b29164a866179278596d6ce`: Success, 580 native s, $9. quality_status=rejected, 0 accepted, 6 rejected across rounds 1–3 (backbone breaks + invalid backbone bond 0.753–0.756 Å). No accepted candidate.

## Honest limits
- **1PRW and 1YCR have no accepted candidate.** Their RFD3 jobs succeeded but every sample failed quality checks (backbone bond validation). No candidate from those cases can be selected or reported.
- **sc_rmsd_A is not reportable.** The diffused (non-motif) backbone has no valid residue-level mapping to the reference; reporting full-chain RMSD would be fabricated.
- 1BCF_des0 has pLDDT 54.97 (low confidence) — structural plausibility limited; motif RMSD is excellent (0.0067 Å) but the fold is weak.
- Stale fold job `6b29254874fcac2919d03f50` (574 min, $476) used pre-existing Dec-18 1BCF fasta sequences that do NOT match accepted RFD3 designs; it was not used for selection.
- benchmark/reference_data/ NOT accessed during execution. Anti-leakage enforced.

## Files
- RUN_PLAN.json (frozen plan)
- observations.csv (motif RMSD + plddt for accepted 1BCF designs)
- selection.csv (rank 1: 1BCF_des1; rank 2: 1BCF_des0)
- selection_seal.json (rule + input hashes)
- jobs.json (5 jobs: 4 Success, 1 superseded but confirmed Success)
- usage.json
- provenance.json (inputs + hashes)
- artifacts/ (input PDBs + 1BCF accepted CIFs + 1BCF results.zip + fold summary)
