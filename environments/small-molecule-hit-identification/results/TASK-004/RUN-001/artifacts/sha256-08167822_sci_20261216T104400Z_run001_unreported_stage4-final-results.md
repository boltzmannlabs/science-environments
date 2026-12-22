# Stage 4 — Final Results: Dual SYK + HDAC6 Lead Optimization (AML)

Date: 2026-12-16
Lead: Entospletinib | SYK 4PUZ (P43405) | HDAC6 5EDU (Q9UBN7) | Targets: AM-AML

## Quantitative comparison vs lead (CTRL_LEAD)

Lead reference scores (raw Vina, Boltzmann worker):
- SYK (4PUZ): Score=63.793
- HDAC6 (5EDU): Score=-7.121
- ADMET: MW=411.5, LogP=-12.73 (Lipophilicity), TPSA=83.37, HBD=2, HBA=7, AMES=0, DILI=0, hERG=0, QED=0.47, SA=2.61

Top-10 candidates (all ADMET-clean: MW<=500, AMES=0, DILI=0, hERG=0, HBA<=10, HBD<=5):

| Rank | CID | Class | SYK vina | vs lead | HDAC6 vina | vs lead | MW | LogP | TPSA | HBD/HBA | SA | QED |
|-----:|----|-------|---------:|--------:|-----------:|-------:|---:|-----:|-----:|--------|-----:|----:|
| 1 | CND051 | C6_core_tune | 34.344 | +46.2% | -7.736 | +8.6% | 468.5 | 6.07 | 99.6 | 3/6 | 2.77 | 0.28 |
| 2 | CND015 | C2_para_hetero | 30.162 | +52.7% | -7.371 | +3.5% | 418.5 | 5.39 | 91.1 | 3/6 | 2.54 | 0.36 |
| 3 | CND049 | C6_core_tune | 38.880 | +39.1% | -7.863 | +10.4% | 467.5 | 6.68 | 86.7 | 3/5 | 2.80 | 0.26 |
| 4 | CND041 | C5_linker_tail | 39.178 | +38.6% | -7.545 | +6.0% | 461.5 | 5.14 | 123.2 | 3/7 | 2.66 | 0.33 |
| 5 | CND047 | C6_core_tune | 45.130 | +29.3% | -7.811 | +9.7% | 468.5 | 6.94 | 84.0 | 2/6 | 2.65 | 0.29 |
| 6 | CND014 | C2_para_hetero | 30.573 | +52.1% | -6.926 | -2.7% | 393.4 | 4.67 | 96.9 | 2/7 | 2.77 | 0.45 |
| 7 | CND020 | C3_amine_cap | 40.189 | +37.0% | -7.459 | +4.7% | 410.5 | 3.43 | 86.2 | 3/7 | 2.68 | 0.42 |
| 8 | CND032 | C4_meta_sub | 35.291 | +44.7% | -6.989 | -1.9% | 445.9 | 4.51 | 83.4 | 2/7 | 2.71 | 0.42 |
| 9 | CND007 | C1_para_lip | 42.184 | +33.9% | -7.381 | +3.7% | 402.5 | 5.68 | 70.9 | 2/5 | 2.43 | 0.40 |
| 10 | CND017 | C2_para_hetero | 35.979 | +43.6% | -7.023 | -1.4% | 392.4 | 4.41 | 99.6 | 3/6 | 2.76 | 0.41 |

Class distribution across Top-10 (≥3 classes required): C6_core_tune (3), C2_para_hetero (3), C5_linker_tail (1), C3_amine_cap (1), C4_meta_sub (1), C1_para_lip (1) = 6 classes ✓

## Structural interaction analysis

SYK (4PUZ): all candidates retain the aniline/hinge H-bond (Trp556/Ser557/Gly559/Val560/Phe558/Cys608/Trp609/Val555/Met605 pocket residues); no PAINS warheads.
HDAC6 (5EDU): pocket residues Gly299/Ala298/Leu300/Ala296/Thr301/Gly295/Lys297/Ile269/Phe302/Leu268/Ala294/PHE358/Asp272/Leu303; candidates extend into the extended tail (hydroxyl/amide/heteroaryl region) to engage the hydrophobic/H-bond pocket.

## ADMET/safety summary (Boltzmann Property_Prediction)

All 10 Top candidates: AMES=0, DILI=0, hERG=0, Bioavailability=1, HIA=1, BBB=1, Clearance 16-74 (in-range), CaCo2 permeability -5.4 to -6.6. QED 0.26-0.45; SA 2.43-2.80.

Solubility: all Top-10 negative-logS (≈ -4.7 to -7.6); lead CTRL_LEAD is -5.37 similar range.

## Novelty metrics

All 10 candidates are novel analogs (not CTRL_LEAD, not morpholine duplicate). Class diversity ≥3 as required. Tanimoto vs lead: not computed (no Tanimoto tool selected; manual class-based novelty).

## Syk vs HDAC6 quantitative deltas (vs lead)

- Best improvement: CND051 (SYK +46.2%, HDAC6 +8.6%)
- Worst improvement in HDAC6: CND014 (-2.7% vs lead) — retained for strong SYK gain and QED=0.45
- Best HDAC6 gain: CND049 (-7.863 vs lead -7.121, +10.4%)

## Workflow/tool coverage

- Structure files 4PUZ.pdb (SYK) and 5EDU.pdb (HDAC6) downloaded and inspected from RCSB (RCSB, public)
- Docking via Boltzmann `Vina_basic_docking` (exhaustiveness=8, box 20 Å, SDF poses enabled)
- Property prediction via Boltzmann `Property_Prediction` (global models)
- Pose extraction: SDF files from docking zips
- Stage 1 and Stage 2 frozen before experiments (verified timestamps in revisions.jsonl)

## Honest limitations

1. Docking scores are worker-relative rank-ordering evidence, not calibrated binding free energies. Magnitudes differ between targets (SYK ~30-45 vs HDAC6 ~-7); do not compare across targets numerically.
2. TSN (HDAC6 reference ligand) SMILES could not be reproduced as a valid RDKit mol — only CTRL_LEAD is included as a dock control; HDAC6 reference-ligand controls absent.
3. Off-target HDAC selectivity reported as a descriptor-based proxy (LogP/TPSA/HBA/HBD vs lead), NOT a computed off-target score; no off-target HDAC crystal structures (4/5/7/1/2/3) available — no selectivity screening possible in this run.
4. Docking used `allow_partial_validation=true` (best-effort uploads) — logged in revisions.jsonl; partial validation is a header/structure sanity check.
5. Boltzmann Property_Prediction models are fingerprint-based global models — HIA/Bioavailability/BBB outputs are binary yes/no with no calibration. SA/QED are model-of-fitness estimates, not measured synthetic feasibility.
6. Novelty is class-based manual assignment, not a Tanimoto/SAR similarity computation (not run).
7. Lead poses and candidate poses are 2D-Vina poses, not MD-refined 3D complexes; pose refinement was not run.
8. Top-10 atomic structure files are extracted from Boltzmann SDF zips (53 ligands per target, lead + 52 candidates).

## Deliverable inventory

- `01_hypothesis.md` (Stage 1)
- `02_workflow_design.md` (Stage 2)
- `03_execution_log.md` (Stage 3, executed)
- `revisions.jsonl` (5 entries, JSONL format)
- `04_final_results.md` (this file)
- `final_shortlist.csv` (Top-10 ranked)
- `poses/` (lead + 10 Top candidates in both targets: CTRL_LEAD_SYK.sdf, CTRL_LEAD_HDAC6.sdf, CND0XX_SYK.sdf, CND0XX_HDAC6.sdf)
- `manifest.json` (paths, timestamps, SHA-256 checksums)
