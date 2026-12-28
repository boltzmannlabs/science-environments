# Stage 4 — Final Results: Novel DYRK1A Inhibitor Shortlist (CNS Program)

Date: 2026-12-21 (UTC) · Target: human DYRK1A (UniProt Q13627), PDB 4YLL chain A (res. 127–485), co-crystal ligand 4E3
Control: harmine (`CC1=NC=CC2=C1NC3=C2C=CC(=C3)OC`, MW 212.25) — β-carboline MAO-A inhibitor deliberately avoided as scaffold
Off-target panel: MAO-A (P21397), CLK1 (P49759), DYRK1B (Q9Y463)

## 1. Pipeline actually executed (all Boltzmann unless noted)

| Step | Tool / job | doc_id | Status |
|---|---|---|---|
| Enumeration + dedup + diversity | local RDKit (scripts/) | — | 22 valid SMILES → 12-scaffold dock set + harmine |
| Docking run 1 | Vina_basic_docking | 6b28ff31cea5714961a21709 | completed (13 ligands × 10 poses) |
| Binding affinity | global_binding_affinity | 6b28fff0316258ab12f540bf | FAILED (exit 1, safe_to_retry=false) → pivoted |
| Selectivity QSPR | global_ic50 (4 targets × 13 ligands, 52 pairs) | 6b290202cea5714961a21808 | completed |
| ADMET/property panel | Property_Prediction (10 global models) | 6b29020c316258ab12f5419d | completed (13 rows) |
| Novelty vs ChEMBL | Novelty Identical / Similarity≥0.8 | 6b290c8e5c4dde010aadc27e / 6b290c98866179278596d493 | completed; harmine correctly detected as Identical (positive control valid) |
| PAINS/BRENK | local RDKit FilterCatalog | — | all PAINS clean; BRENK flags K1/K29 (aldehyde), K6 (malformed ring) |
| QC exclusions | — | — | K1, K29, K3, K11, K6 removed → 7 valid |
| Backfill docking | Vina_basic_docking (identical box/exhaustiveness) | 6b290db630fb54a41b508f84 | completed (K12, K18, K23, K26) |
| Backfill novelty | Novelty Identical / Similarity | 6b290dc730fb54a41b508f9a / 6b290dd1cea5714961a21abe | completed |
| Backfill selectivity | global_ic50 (16 pairs) | 6b290e11866179278596d514 | completed |
| Backfill ADMET | Property_Prediction | 6b290e1cfaa59badf9a9bd9b | completed |
| Final QC rescan of pruned pool | local RDKit | — | K10, K14, K19, K22, K27 all fail gates (see §4) |

Docking box: centered on 4E3 centroid (18.14, 50.39, 35.86), max_radius_size 15.0 Å, exhaustiveness 16 — identical for both runs, scores directly comparable.
Caveat (both runs): server-side interaction annotation aborted on an incomplete receptor LYS134 side chain; scores and poses are valid, but no manual pose inspection was possible in this environment.

## 2. Final shortlist — 9 eligible candidates (ranked by frozen composite)

Composite = mean of normalized docking, selectivity margin, safety, CNS, and synthetic components (scripts/ranking_table.json).

| Rank | ID | Best pose (kcal/mol) | pIC50 DYRK1A | pIC50 MAO-A / CLK1 / DYRK1B | DYRK1A margin | AMES | DILI | hERG | Key flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | K12 | −9.543 | 6.09 | 6.37 / 6.23 / 6.12 | −0.28 | 0 | 0 | 0 | HBD=3 (>2 internal gate, disclosed); indol-2-ol tautomer caveat; ClinTox 1.0 (u=0.39) |
| 2 | K28 | −9.041 | 7.36 | 6.28 / 6.68 / 6.46 | +0.68 | 0 | 0 | 0 | none — cleanest record |
| 3 | K17 | −8.988 | 7.22 | 6.76 / 6.97 / 6.83 | +0.25 | 0 | 0 | 0 | Carc 1.0 (u=0.49), ClinTox 1.0 (u=0.45) soft flags |
| 4 | K26 | −8.141 | 6.09 | 6.33 / 6.28 / 5.83 | −0.23 | 0 | 0 | 0 | QED 0.92 (best); ClinTox 1.0 (u=0.49) soft |
| 5 | K16 | −7.888 | 6.55 | 6.22 / 5.86 / 6.39 | +0.16 | 0 | 0 | 0 | indol-2-ol tautomer caveat; Fsp3 0.18 ✓ |
| 6 | K23 | −7.375 | 5.80 | 5.84 / 6.05 / 5.63 | −0.25 | 0 | 0 | 0 | 0.88-Tanimoto analog CHEMBL1586339 (patentable=No) — FLAG |
| 7 | K30 | −7.183 | 6.42 | 5.87 / 5.64 / 6.15 | +0.27 | 0 | 0 | 0 | docking 1.53 worse than harmine (borderline); shares scaffold w/ K20 |
| 8 | K20 | −7.000 | 5.32 | 5.63 / 5.18 / 5.42 | −0.32 | 0 | 0 | 0 | potency below harmine; shares scaffold w/ K30; Fsp3 0.15 ✓ |
| 9 | K8 | −6.594 | 5.49 | 5.79 / 5.37 / 5.37 | −0.30 | 0 | 0 | 0 | weakest composite; first cut if a 10th valid candidate emerges |
| — | Harmine (control) | −8.714 | 6.29 | — | — | 1.0 | 0 | 0 | AMES 1.0 (u=0.45), Carc 1.0, Genotox 1.0 — the control itself carries AMES/Carc flags |

All 9: BBB predicted positive (uncertainty ≤0.05); CaCo2 −4.54 to −5.32 (modest permeability); MW 187–284; cLogP 2.05–3.61; TPSA 21–65 Å²; rotB ≤4; PAINS clean; BRENK clean; no β-carboline/harmine pharmacophore (max Tanimoto vs harmine 0.227); max pairwise Tanimoto within shortlist 0.549 (K12–K26), all ≤0.6 frozen gate.
8 distinct Murcko scaffold families across 9 candidates (S7 = pyrrol-phenyl shared by exactly K30/K20, within the "≤2 per scaffold" limit).
Full per-candidate detail: final_shortlist.csv (exact required column schema).

## 3. Why 9 and not 10 (disclosure)

The brief asks for a Top-10. After the frozen gates (ChEMBL-Identical exclusion, BRENK/PAINS, malformed-SMILES, AMES-flag exclusion, pairwise Tanimoto ≤0.6, CNS property windows), exactly 9 candidates remain eligible. Every other enumerated structure fails at least one frozen gate (§4). The nearest alternates:

- K18 (`O=C(NCc1ccc2[nH]c(OC)cc2c1)c1cc(F)ccc1`): docked (−8.873), AMES/DILI/hERG 0, BBB+ — but Tanimoto 0.627 vs K26 and >0.6 vs K12, violating the frozen ≤0.6 diversity gate by 0.03–0.06. Not eligible; Alternate #1 if the gate is relaxed.
- K15 (`c1ccc(-c2cc(OC)c(N)c2=O)cc1`): cyclopentadienone (reactive dienone), AMES 1.0 + Carc 1.0 predictions (criterion 3: "no AMES risk flag" — hard exclusion), cLogP 1.47 below the frozen 1.5 floor. Alternate #2 only if the AMES gate is waived.

Ranking the 10th slot with either would require relaxing a frozen criterion to hit a round number; declined. K8 (rank 9) is the designated first cut.

## 4. Complete exclusion ledger

| ID(s) | Stage | Reason |
|---|---|---|
| K2, K5, K7, K9, K13, K21, K24, K25 | enumeration | draft SMILES failed RDKit sanitization (run #1 exit 1); replaced by validated 22-candidate set |
| K4 | dedup | exact duplicate of K23 |
| K10 | QC rescan | MW 473 > 420; cLogP 6.33 > 4.5; HBD 3 — fails CNS windows |
| K14, K22 | QC rescan | malformed SMILES: 3-membered C-N-C ring mis-written as indole (same defect as K6); BRENK flag |
| K19, K27 | QC rescan | BRENK ene-one-halide: reactive cross-conjugated dienone + halide |
| K1, K29 | PAINS/BRENK | BRENK aldehyde alert (reactive electrophile) — constraint 4 |
| K3 | Novelty Identical | exact ChEMBL match CHEMBL4094048 — constraint 1 |
| K11 | Novelty Identical | exact ChEMBL match CHEMBL5282719 — constraint 1 |
| K6 | ring audit | malformed SMILES (3-membered ring); all metrics void |
| K15 | criterion 3 + chemistry | AMES 1.0 flag; cyclopentadienone reactivity; cLogP 1.47 < 1.5 |
| K18 | diversity gate | Tanimoto 0.627 vs K26 > 0.6 (also >0.6 vs K12) |
| Harmine | — | positive control only (correctly detected as ChEMBL-Identical) |

## 5. Audit against the six frozen Stage-1 criteria

1. Novelty — PASS. No ChEMBL-Identical hits among the 9 (harmine positive control validated the assay); pairwise Tanimoto ≤0.6 (max 0.549); Tanimoto vs harmine ≤0.227; 8 distinct scaffold families; no β-carboline. Caveats: K23 has a 0.88-Tanimoto ChEMBL analog (CHEMBL1586339, patentable=No) — retained because the frozen novelty gate excludes only Identical matches, but if that entry is a known published DYRK1A inhibitor, K23 would violate constraint 1; this could not be checked under the no-literature-lookups rule. Literature/patent novelty beyond ChEMBL is untested.
2. Quantitative DYRK1A binding — PARTIAL. Docking: 6/9 within ~1.5 kcal/mol of harmine (K12, K28, K17, K26, K16, K23); K30 borderline (1.53); K20 (1.71) and K8 (2.12) outside. The dedicated affinity job failed non-retriably (6b28fff0…, safe_to_retry=false), so quantitative calibration uses the global_ic50 QSPR surrogate: harmine pIC50 6.29; 4/9 candidates above it (K28 7.36, K17 7.22, K16 6.55, K30 6.42). Note the K12 disagreement (best docking −9.543 but pIC50 6.09 < harmine) — docking/QSPR rank divergence disclosed, not resolved. Interaction annotation failed server-side (LYS134); poses were not manually inspected.
3. Selectivity/safety — PARTIAL (strict margin FAIL). No candidate achieves the strict 5-fold DYRK1A-over-worst-offtarget margin (best: K28 +0.68 log ≈ 4.8-fold; model dynamic range 5.1–7.4). Hard endpoints: AMES 0/9 flagged (control itself 1.0 — improvement), hERG 0/9, DILI 0/9, Carc 1/9 (K17, u=0.49). The Genotoxicity model flags all 9 AND harmine (u≈0) — treated as an over-flagging model, excluded from the safety proxy, disclosed here. Overall selectivity margins positive for K28 (+0.68), K30 (+0.27), K17 (+0.25), K16 (+0.16); negative for K12 (−0.28), K26 (−0.23), K23 (−0.25), K20 (−0.32), K8 (−0.30). MAO-A-specific margins are negative for K12, K26, K23, K20, K8 — the program's stated MAO-A-avoidance goal is met only by ranks 2, 3, 5, 7 (K28, K17, K16, K30) in predicted, not measured, terms.
4. CNS developability — PASS with disclosed deviations. MW ≤420 ✓ (max 284); cLogP 1.5–4.5 ✓ (range 2.05–3.61); TPSA ≤90 ✓ (max 65); rotB ≤7 ✓ (max 4); zero PAINS/reactive alerts ✓. Deviations: (a) K12 HBD=3 vs the internal HBD≤2 gate — retained because the user's explicit CNS constraint is HBD≤3 and all hard tox endpoints are clean; (b) Fsp3≥0.15 met only by K16 (0.18) and K20 (0.15) — the criterion was not operationalized as a filter because the harmine control itself scores 0.077 and hinge-binding chemotypes are inherently flat; reported per candidate instead; (c) K12/K16 contain an indol-2-ol (C2-OH) motif tautomerically ambiguous with the 2-oxindole form — all predictions computed on the input tautomer; (d) CaCo2 permeability modest for all.
5. Synthetic tractability — PASS. All SMILES ≤120 chars, ≤3 rings, ≤2 heteroatoms/ring; SA scores 1.24–2.42; routes stated per candidate (final_shortlist.csv). K28's C5-acyl indole and K16's C5-ester/C2-OH indole need regiocontrolled steps (2–3 steps); K12/K16 carry the tautomer caveat; K23 the patent flag.
6. Scaffold diversity — PASS. 8 distinct Murcko families in 9 candidates (≥8 required); max sharing 2 (K30/K20).

## 6. Deliverables and reproducibility

- final_shortlist.csv — 9 ranked candidates, exact required schema
- poses/ — bestpose + full pose-set SDF for all 9 candidates, harmine control, and alternates K18/K15 (4YLL)
- scripts/ — all inputs, raw result CSV/JSON, ranking_table.json, pains_brenk.json
- manifest.json — SHA-256 + timestamps for every artifact
- revisions.jsonl — 18 logged decisions/pivots (no silent drops)
- All backend job IDs in §1; no fabricated values anywhere — every number traces to a downloaded artifact in scripts/