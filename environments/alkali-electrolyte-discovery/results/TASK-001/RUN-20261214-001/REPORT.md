# Results — TASK-001 / RUN-20261214-001

The reference run is `independent_alkali_metal_electrolyte_discovery` (source identifier) with repository-assigned `TASK-001` / `RUN-20261214-001`. The frozen-threshold, three-criterion primary screen was applied to 1,080,843 structurally valid molecules drawn from four public datasets. 1,695 passed all three criteria (all pool A, all with actual source data); 131,515 failed; 947,633 were unevaluated (missing source data). High-accuracy QC validation (CCSD(T)/cc-pVDZ atomization-energy route + B3LYP/6-31G(d) RRHO thermal corrections, a documented G4MP2 substitute) was completed for 5 original and 6 extended candidates — 11 total, all with negative ΔHf. ML surrogates (HistGradientBoosting + Ridge) were trained on pool A with held-out validation and used only as a Tier-2 extension.

See the [run record](../../../runs/TASK-001/RUN-20261214-001/run.json), [benchmark review](benchmark-review.md), [provenance](provenance.json), and [evaluation record](evaluation.json). The source investigation's comprehensive final report is preserved as a byte-matched artifact; this REPORT.md synthesizes its key findings.

## Source investigation — key findings

### Hypothesis

The working hypothesis was that the conjunction of strict screens (ΔHf < 0 kcal/mol, GW LUMO > −2.00 eV, GW HOMO < −6.65 eV) is NOT empty within the QM9/GDB-11 chemical space, and that qualifying molecules are preferentially those with strongly electron-withdrawing, conjugated, or strained motifs that deepen the HOMO, polar aprotic donor sites, and moderate size/flexibility. HOMO/LUMO and ΔHf are molecular-level electronic/thermodynamic descriptors and do NOT by themselves establish practical electrolyte suitability (conductivity, salt solubility, SEI formation, cycling stability, safety).

### Frozen screen results (verified against raw data)

| Outcome | Count |
| --- | --- |
| Passed all three screens (pool A, actual source data) | 1,695 |
| Failed primary screen | 131,515 |
| Unevaluated (missing source data) | 947,633 |
| **Total structural-valid molecules** | **1,080,843** |

Thresholds never modified: ΔHf < 0 kcal/mol; GW LUMO > −2.00 eV; GW HOMO < −6.65 eV. Strict inequalities, no rounding, missing values classified as unevaluated.

### ML surrogates (Tier 2, not the primary screen)

- ΔHf test MAE 4.385 kcal/mol (R² 0.989)
- GW HOMO test MAE 0.141 eV (R² 0.868)
- GW LUMO test MAE 0.129 eV (R² 0.949)

Models trained on pool A with held-out validation; ML predictions are labeled ML-predicted and never entered the frozen primary screen. Post-rerun prediction coverage: 947,045/947,045 (100%).

### High-accuracy validation (E9 / N3)

Method: CCSD(T)/cc-pVDZ atomization-energy route (documented G4MP2 substitute, deviation D1) + B3LYP/6-31G(d) RRHO ZPE/thermal corrections to 298.15 K. Benchmarked against 7 experimental references (cc-pVTZ authoritative): MAE +7.33 kcal/mol (systematic, disclosed, not silently corrected).

Original 5 (AME-029569, AME-093859, AME-093908, AME-093922, AME-107098) + extended 6 (AME-085966, AME-128072, AME-116751, AME-122524, AME-130076, AME-029875) — all negative ΔHf. QC details in the [verification record](artifacts/) and the byte-matched `G4MP2_validation_results.csv` and `extended_qc_validation_results.csv`.

### Secondary assessments (next stage N1–N5)

- SMD solvation: 40/40 rows computed (5 solvents × 8 candidates); water g_solv validated against literature.
- Ion coordination: B3LYP-D3(BJ)/6-31+G(d) rigid scan + counterpoise; Li+ > Na+ > K+ binding trend confirmed.
- GW spot-check: G0W0/6-31G(d) for 6 computed candidates (H2CO test failed on odd-electron geometry, disclosed).
- DFT IP/EA: B3LYP/6-31G(d) vertical, gas phase (DFT estimate, not GW, not experimental).

### Integrated ranking (N5)

Evidence completeness (of 5 dimensions: QC, solvation, coordination, electrochem, GW): AME-107098 and AME-029569 are 5/5; AME-093859 and AME-024876 are 4/5; AME-093908, AME-093922 and AME-081904 are 3/5; remainder 1–3/5. The two 5/5 candidates are the most defensible by combined evidence but are NOT declared practical electrolytes.

See the [benchmark review](benchmark-review.md) for the evidence-graph comparison and [evaluation record](evaluation.json) for the structured evaluation.

## Verification and limitations

See [VERIFICATION.md](VERIFICATION.md) for the original verification evidence and the repository-side read-only checks. Limitations are set out in the source investigation's report: chemical-space proxy (QM9/GDB-11, not real electrolyte solvents); method substitution (CCSD(T)/cc-pVDZ, not G4MP2); source ΔHf dataset scale (atomic C = −17.6 vs experimental +171 kcal/mol); T1 diagnostics null; ~11 of 1,695 passers QC-validated; no explicit-solvent MD, viscosity, conductivity, salt solubility, SEI, cycling, or safety computed.
