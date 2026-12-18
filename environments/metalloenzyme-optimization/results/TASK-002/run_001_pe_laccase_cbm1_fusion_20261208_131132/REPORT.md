# TASK-002 Report: Polyethylene-Relevant Laccase x CBM1 Fusion Optimization

Run: run_001_pe_laccase_cbm1_fusion_20261208_131132
Completed: 2026-12-10 (UTC)

## Objective
Design and in-silico evaluate fusion constructs pairing laccase catalytic cores with
cellulose-binding module 1 (CBM1) domains, to give the enzyme a binding domain for
cellulose/lignocellulosic substrates in polyethylene-composite biodegradation workflows.

## Design (75 constructs = 3 controls + 72 fusions)
- Laccase cores (NCBI protein): CEI66207.1 (672 aa, Puticola sp. laccase, has signal peptide),
  WP_182335395.1 (617 aa, laccase-family), WP_078579868.1 (276 aa, bacterial oxidoreductase fragment).
- CBM1 domains (UniProt, exact inclusive coordinates, 37 aa each):
  A2R5N0 (373-409), A1C4H2 (315-351), B8NIV9 (19-54), Q5BCX8 (319-355),
  A0A1D8EJG8 (20-55), P62694 (477-513).
- Linkers: LS = GGGGS (5-mer); LL = GGGGSx2 (10-mer).
- Full factorial: 3 cores x 6 CBMs x 2 orientations (N-term / C-term) x 2 linkers = 72, plus 3 core controls.
- All sequences written to inputs/processed/all_constructs.fasta and variant_manifest.csv.

## Execution (Boltzmann platform; local GPU not used - platform jobs, no local VRAM contention)
| Step | Job | doc_id | Result |
|---|---|---|---|
| Structure batch 1 (39) | Protein_Structure_Prediction | 6b1802dfe3ec92d9de0fefd3 | Success |
| Structure batch 2 (36) | Protein_Structure_Prediction | 6b1a5e264f4a80ef1c5bd7e2 | Success |
| Solubility (75) | Enzymes/enzyme_solubility | 6b1ad472c302d1fc208290da | Success |
| Substrate pred guaiacol (75) | Enzymes/substrate_pred | 6b1ad570e3ec92d9de104bdd | Success |
| Function + pHPred (75) | Enzymes/function_prediction,pHPred | 6b1ad5cec302d1fc20829107 | Success |
| Tm WP_078 set (25) | Enzymes/tmPred_enzymes | 6b1ad639bb060b9fb9afba2e | Success |

Coverage: 75/75 structures returned (verified by merging batch summaries; unique IDs = 75).

Failure handled: first Enzymes submission (6b1ad3b1bb060b9fb9afb9d5) failed because tmPred_enzymes
caps at 510 residues and CEI/WP_182 fusions exceed it. Fix: tmPred run only on the 25 WP_078579868.1
constructs (276-323 aa); other properties run on all 75. No silent truncation was accepted.

## Key results
Controls:
- CEI66207.1: function 1.10.3.2 (laccase, correct), soluble, mean pLDDT 86.7, pTM 0.848.
- WP_182335395.1: predicted 1.16.3.4 (ferroxidase-like, NOT laccase), insoluble - poor core.
- WP_078579868.1: predicted 3.5.4.4 (hydrolase-like), insoluble - not a laccase; kept only as
  tmPred thermal baseline.
=> CEI66207.1 is the only viable laccase core; all 24 qualifying laccase+soluble fusions are CEI-based.

Linker effect (24 qualifying fusions): LL (10-mer) mean CBM pLDDT 88.3 vs LS (5-mer) 86.4 -> longer linker preferred.

Top 5 candidates (ranked: 0.30*CBM-region pLDDT + 0.20*pLDDT + 0.20*pTM + 0.15*substrate_pred + 0.15*LL):
1. CEI66207.1_P62694_Cterm_LL  (score 0.784; CBM pLDDT 93.6, pLDDT 86.0, pTM 0.845, soluble, 1.10.3.2, pH* 7.00)
2. CEI66207.1_A1C4H2_Cterm_LL  (0.664; CBM 91.8, pLDDT 85.2, pTM 0.843)
3. CEI66207.1_Q5BCX8_Nterm_LS  (0.648; CBM 89.3, pLDDT 86.4, pTM 0.851)
4. CEI66207.1_Q5BCX8_Cterm_LL  (0.589; CBM 88.4, pLDDT 85.1, pTM 0.839)
5. CEI66207.1_A0A1D8EJG8_Nterm_LL (0.543; CBM 88.8, pLDDT 85.2, pTM 0.835)

Thermal (tmPred, WP_078 backbone only - relative comparison within set):
best fusions A0A1D8EJG8_Nterm_LL 54.8 C and B8NIV9_Nterm_LL 54.2 C vs control 50.8 C (+3-4 C);
C-terminal fusions consistently lower (-2 C). N-terminal CBM placement preserves thermal stability better.

pHPred: all fusions ~7.0 (neutral optimum predicted); noted as a limitation - native laccases are
acid-optimal, so pHPred is not discriminative here. substrate_pred (guaiacol SMILES COc1ccccc1O):
all ~6.0-6.1, weakly discriminative; CEI-family slightly above WP_182 (~6.09 vs 6.03).

## Recommendation
Primary candidate: CEI66207.1_P62694_Cterm_LL - laccase-confirmed (EC 1.10.3.2), soluble,
best CBM1 structural confidence (93.6 pLDDT), long flexible linker.
Secondary (N-terminal placement for thermal stability): CEI66207.1_Q5BCX8_Nterm_LS.
Sequences: results/final_candidates.fasta (top 5). Full table: results/task002_all_results.csv.
Ranking: results/fusion_ranking.json. Provenance/hashes: results/provenance.json.

## Limitations
- In-silico only; no wet-lab validation. CBM-mediated binding of fused constructs to
  crystalline cellulose/PE-composite surfaces is inferred from domain integrity (pLDDT), not measured.
- tmPred available only for the 276-aa core subset (>510 aa cap); CEI fusion Tm not predicted.
- pHPred and substrate_pred are weakly discriminative across this family (ranges <0.4 units).
- Resource-gating note: all compute ran on the Boltzmann platform; local CPU/GPU/VRAM monitoring
  (nvidia-smi sampled at start and between submissions) showed no local job contention at any point,
  so no pause/resume events were triggered.
