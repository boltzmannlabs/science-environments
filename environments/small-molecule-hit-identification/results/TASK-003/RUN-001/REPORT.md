# TASK-003 / RUN-001 — hA2AAR De Novo Antagonist Design Report

## Run Summary

- **Task:** `TASK-003` — De novo design of novel, CNS-penetrant, subtype-selective human A2A adenosine receptor (`hA2AAR`, PDB `4EIY`) antagonists.
- **Run ID:** `RUN-001` (blind baseline, zero spoon-feeding, Boltzmann tools prioritized).
- **Benchmark Reference:** Persico et al. (Evotec), *Journal of Medicinal Chemistry* (2026), DOI `10.1021/acs.jmedchem.6c00231`.
- **Boltzmann Tools Executed:** `Structure_Based_Generator` (936 generated) → `global_binding_affinity` (`NESSO`, 4 subtypes `P29274`/`P30542`/`P29275`/`P0DMS8`) → `Property_Prediction` → `Novelty` (ChEMBL) → `Vina_basic_docking` (+ local RDKit).

## Independent Referee Calibration

Evaluated identically across all 23 compounds (`ZM-241385` control + 12 HRMS-verified Persico et al. compounds + 10 `RUN-001` candidates) on prepared `PDB 4EIY`:

- **Boltzmann `NESSO` achieved `1.00 ROC-AUC`** separating Persico et al.'s wet-lab actives (`#14` `691 nM` = `-0.204`, `#13` `6,071 nM` = `-0.022`) from all 10 wet-lab inactives (`>30,000 nM` = `+0.449` to `+1.096`), including the ester-to-acid activity cliff (`#14` vs `#15`).

## Head-to-Head Results (Paper-Aligned In-Silico Metrics)

| Paper Criterion | Control (`ZM-241385`) | Paper (`n = 12`) | `RUN-001` (`n = 10`) |
|---|---:|---:|---:|
| **1. Predicted hA2AAR Affinity (`NESSO`)** *(lower = stronger)* | `-2.412` | Best **`-0.204`** (`#14`, 691 nM) | Best `+0.008` (`A2A-020`) |
| **2. Subtype Selectivity** *(`hA2A` stronger than `hA1`, `hA2B`, `hA3`)* | Yes (`-1.724`) | `2 / 12` (17%) | **`6 / 10` (60%)** |
| **3. CNS Profile** (`CNS-MPO`, `MW`, `LogP`, `tPSA`) | `CNS-MPO 5`, `tPSA 127.4` | `CNS-MPO 4–6`, `MW 301–446`, `tPSA 69–107` | **`CNS-MPO 6/6` (10/10)**, `MW 302–348`, `tPSA 50–89` |
| **4. Novelty & Scaffold Diversity** (`Tanimoto vs ZM`) | `1.00` | `0.09–0.14` | `0.08–0.20`, `10/10` unique scaffolds |
| **5. 3D Docking on `PDB 4EIY`** (`Vina` / `GNINA`, `kcal/mol`) | `-9.07` / `-8.04` | `1/12` beat ZM on Vina (best `-10.08` / `-13.29`) | **`6/10` beat ZM on Vina** (best **`-10.38`** / `-11.20`) |
| **6. 3D Pharmacophore Contacts** (`Asn253 ≤ 3.5 Å` & `Phe168 ≤ 4.2 Å`) | **Pass** (`2.96 Å` / `3.98 Å`) | `0 / 12` (`Asn253 3.63–7.12 Å`) | `0 / 10` (`Asn253 4.05–8.05 Å`) |
| **7. Synthetic Feasibility (`SA` score)** *(1–10, lower = easier)* | `2.57` | **`2.21–2.70`** | `2.16–3.68` |

## 4-Stage Evaluation Summary (`evaluation.json`)

| Evaluation Stage | Classification | Regression (0–10) | Basis |
|---|---:|---:|---|
| **Hypothesis generation** | `1` (Valid) | `8.5` | Accurate GPCR/subtype/CNS framing & falsifiable controls vs. `ZM-241385`, frozen before Stage 3; minor deduction for omitting explicit `Asn253`/`Phe168` anchor residues and receptor-prep risks. |
| **Workflow planning** | `1` (Correct) | `8.0` | Coherent 5-tool Boltzmann pipeline + RDKit diversity/controls, frozen before execution; single-pass open-loop design without receptor-repair or 3D contact QC gates. |
| **Workflow execution** | `1` (Successful) | `6.5` | All 5 Boltzmann tools executed end-to-end with zero fabrication and honest revision logs; deductions for unrepaired `4EIY` missing heavy atoms, premature `936→20` throttle before `NESSO`, selectivity sign-inversion on 4/10 finalists, and unflagged `propinf` Lipophilicity scaling anomaly. |
| **Outcome** | `0` (Rejected) | `6.5` | Strong exploratory multi-parameter profile (beat paper on selectivity `60%` vs `17%`, `CNS-MPO 6/6`, and Vina `6/10`), but rejected as lead-ready under strict 3D `Asn253` anchor (`0/10`) and control potency gates. |

## Evidence Provenance & Distinction

- **Paper-reported experimental data (Persico et al., *J. Med. Chem.* 2026):** Measured radioligand `Ki` values for the 12 synthesized reference compounds (`#14` `691 nM`, `#13` `6,071 nM`, `#4–#12` & `#15` `>30,000 nM`) and `ZM-241385` (`~1 nM`).
- **Independently verified paper structures (HRMS check):** Formula/MW verification of the 12 extracted Persico et al. SMILES against paper HRMS confirms the accuracy of the reference set used to calibrate the offline referee — **it does NOT constitute experimental validation of `RUN-001`'s new de novo candidates**.
- **Computational predictions only (`RUN-001`):** All scores for `RUN-001`'s 10 de novo candidates (`NESSO`, `Vina`, `GNINA`, `CNS-MPO`, `SA`, 3D contacts) are purely in-silico predictions; no new candidate has been synthesized or experimentally assayed.
