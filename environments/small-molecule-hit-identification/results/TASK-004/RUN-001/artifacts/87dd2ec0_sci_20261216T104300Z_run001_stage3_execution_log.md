# Stage 3 — Workflow Execution Log

## 1. Workspace & Structures
- Created `~/sci_eval_runs/syk_hdac6_leadopt_baseline/`
- Downloaded RCSB structures: `scripts/4PUZ.pdb` (SYK kinase, P43405) and `scripts/5EDU.pdb` (HDAC6-CD2, Q9UBN7)
- Computed SYK CG9 pocket centroid (x=-25.8913, y=7.9458, z=26.7290) and HDAC6 TSN pocket centroid (x=7.8697, y=-18.2144, z=54.3325) from HETATM records within ~8 Å

## 2. Candidate Generation
- 52 hand-designed candidates (CND001..CND052) across 6 modification classes:
  - C1_para_lip: para-lipophilic (CF3, Cl, phenyl, MOM, etc.)
  - C2_para_hetero: para-heteroaryl (phenol, pyridyl, oxazolyl, imidazolyl, quinoline)
  - C3_amine_cap: replace morpholine amine cap (piperazine, morpholine, tetrazole, etc.)
  - C4_meta_sub: meta-substitution on aniline ring
  - C5_linker_tail: para-linker-tail extension
  - C6_core_tune: biphenyl-type core rigidification
- All keep hinge H-bond (aniline N→hinge Ser557/Val560) intact; no hydroxamic acid/PAINS warheads
- Excluded duplicate morpholine lead; wrote `scripts/candidates.csv` (ID, class, name, SMILES, MW, LogP, TPSA, HBD, HBA)

## 3. Upload (best-effort, partial validation)
- Uploaded `4PUZ.pdb` and `5EDU.pdb` via `boltzmann_upload` (processed_pdb) with `allow_partial_validation=true` (logged in revisions.jsonl)
- Uploaded `dock_input.csv` (SMILES,NAMES; CTRL_LEAD + 52 candidates) and `top30_input.csv` (top-30 + CTRL_LEAD)

## 4. Docking — SYK (4PUZ)
- Job: `Vina_basic_docking`, doc_id `6b225ffa24533a9176b3916c`
- Config: exhaustivness=8, max_radius_size=20, upload_sdf=True, box center from SYK CG9 centroid
- Status: OK; result CSV `poses/6b225ffa24533a9176b3916c_docking_res.csv` (53 rows; one pose per candidate; CTRL_LEAD Score=63.793)
- SDF poses downloaded (53 ligands)

## 5. Docking — HDAC6 (5EDU)
- Job: `Vina_basic_docking`, doc_id `6b2264d89db08b22b4840849`
- Config: same; box center from HDAC6 TSN centroid
- Status: OK; result CSV `poses/6b2264d89db08b22b4840849_docking_res.csv` (53 rows; CTRL_LEAD Score=-7.121)
- SDF poses downloaded (53 ligands)

## 6. ADMET Property Prediction
- Top-30 composite candidates + CTRL_LEAD → `scripts/top30_input.csv`
- Job: `Property_Prediction`, doc_id `6b2268db47fa87734ddb7fb4`
- Models requested: CaCo2 permeability, Clearance, Half Life, Lipophilicity, Solubility, PAMPA, hERG, AMES, DILI, ClinTox, Bioavailability, HIA, BBB
- Status: OK; result CSV `poses/bpp_6b2268db47fa87734ddb7fb4.csv` (31 rows)
- Note: returned CSV contains many columns including molecular descriptors (MW, LogP, TPSA, HBD, HBA, QED, SA) as well as model outputs

## 7. Ranking
- ADMET gates: MW <= 500, AMES=0, DILI=0, hERG=0, HBA<=10, HBD<=5
- Composite: 0.30*SYK_norm + 0.30*HDAC6_norm + 0.15*ADMET_ok(1.0) + 0.05*novelty(1.0) + 0.05*feasibility
- Min-max normalization over candidates that pass the ADMET gate; syk_norm = (max - score)/(max - min) — i.e., lower Vina score = higher norm
- Top-10 by composite: see `final_shortlist.csv`

## 8. Pose File Extraction
- Extracted all 53 ligand SDF poses from both docking zips into `poses/<NAME>_SYK.sdf` and `poses/<NAME>_HDAC6.sdf`
- Lead poses: `poses/CTRL_LEAD_SYK.sdf` and `poses/CTRL_LEAD_HDAC6.sdf`

## Failures / Dead-ends
- TSN (HDAC6 reference ligand) SMILES could not be reproduced reliably — only CTRL_LEAD is included as a dock control
- Docking scores are worker-relative, not calibrated binding free energies; magnitudes differ between targets (e.g., SYK vina ~30-45 vs HDAC6 ~-7) — interpret as rank-ordering evidence, not absolute affinities
- ADMET models are global (fingerprint-based, not target-aware) — predictions are proxies, not measured values
- Off-target isoform selectivity: no off-target HDAC crystals (4/5/7/1/2/3) available; reported as honest proxy direction using LogP/TPSA/HBA/HBD vs lead

## Pending
(See `04_final_results.md` for quantitative comparison and limitations)
