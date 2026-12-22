# Hypothesis Evaluation — Independent AKT1 De Novo Discovery (Updated 2026-12-15)

**H1 (generation quality): SUPPORTED.** 127,910 unique valid; 80,597 pass
constraints; 12,000 final sampled; 100% Lipinski/Veber; 5,746 Murcko scaffolds.

**H2 (target-specific enrichment): SUPPORTED.** Calibrated classifier
(Random Forest) achieves AUC 0.9169 / AP 0.9658 / Brier 0.088 / accuracy
0.882 (CV on 2,823 actives + 868 negatives). Top 20 composite candidates
mean predicted prob 0.75, mean QED 0.86, max Tanimoto 0.28.

**H3 (target interaction): PARTIAL.** Redocking control (0.91 Å RMSD)
validated the pipeline. Candidate docking ran for all 20 top candidates:
12/20 ≤ -8.0 kcal/mol (vina score, not a proof of inhibition). Best:
rank 16 (-8.556), rank 7 (-8.531). H-bond/pose interaction analysis NOT
performed; vina binding energies are approximate and not experimental.

**H4 (novelty): SUPPORTED.** Zero exact matches vs 2,823 actives (100%);
99.9% of candidates ≤ 0.4 Tanimoto; max 0.466; mean 0.216; zero ≥ 0.6.

**H4-sub (scaffold diversity): SUPPORTED.** 5,746 unique scaffolds in full
library (47.9%); 18 unique in top 20.

**H5 (redocking control): SUPPORTED.** Redocking RMSD vs native 0XZ pose:
0.91 Å (rigid-body aligned, 30 heavy atoms) — below the 2.0 Å acceptance threshold.
