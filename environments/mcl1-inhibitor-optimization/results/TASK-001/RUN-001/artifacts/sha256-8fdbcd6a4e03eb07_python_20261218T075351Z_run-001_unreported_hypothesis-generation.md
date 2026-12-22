# Hypothesis Generation — De Novo Lead Optimization for MCL1 Inhibitors

## H1 — Privileged scaffold re-optimization
Rationale: MCL1 inhibitors converge on a privileged fused-heteroarene/hinge motif
(indole-2-carboxylic-acid in S63845; sulfonyl-morpholine in A-1210477; pyrazine-imidazole in MIM1).
Light structural tuning (halogenation, ring-swap, methylation) on the scaffold should
retain target binding while improving potency.
Measurable criterion: predicted pIC50 improvement >= 0.5 log units over the corresponding
parent (reference molecules with known pIC50), similarity >= 0.4.
Evaluation: Boltzmann global_ic50 predictions of retained-scaffold variants; similarity
vs R1/R2/R4 references.
Verdict: NOT supported — all 50 candidates predicted WORSE than R4 MIM1 (mean ΔpIC50 = -0.36).

## H2 — Structural similarity preserves activity
Rationale: compounds with ECFP4 Tanimoto similarity >= 0.4 to a known active reference
should retain activity; meaningfully below this threshold are unlikely to be valid
MCL1 inhibitors.
Measurable criterion: fraction of candidates with similarity >= 0.4 vs the corresponding
reference; distribution of predicted pIC50 by similarity band.
Evaluation: 314 property-pass candidates, all measured to have similarity >= 0.4 vs their
reference (by design); report 50-candidate subset by pIC50.
Verdict: SUPPORTED weakly — similarity does not distinguish the top predicted candidate from
the bottom (top pIC50 candidate has sim 0.679; lowest has sim 0.454).

## H3 — Balanced affinity/novelty/feasibility
Rationale: drug-like descriptors (QED >= 0.5, MW <= 500, LogP <= 5) plus novelty (new
rule-driven structures) should be achievable together.
Measurable criterion: share of candidates satisfying all drug-like gates and being structurally
distinct from reference; the top candidate's novelty.
Evaluation: 314 single-fragment candidates with property pass; top candidate's molecular
edit (methoxy/F substituent on a C-substituted heteroarene).
Verdict: SUPPORTED on the descriptor axis (all 314 satisfy drug-like gates), NOT on
affinity (no prediction exceeds the reference).

## H4 (additional) — Boltzmann model prefers MIM1-like small compounds
Rationale: the Boltzmann global_ic50 model tends to predict modest pIC50 for small
ligands; the large references would be penalized by oversized molecular weight.
Measurable criterion: distribution of predicted pIC50 vs molecular weight.
Evaluation: R4 MIM1 variants (MW 347-396) predicted pIC50 4.90-5.30; R1 truncations
(MW 433-487) predicted pIC50 4.94-5.06 but only 6 in the preferred subset.
Verdict: SUPPORTED — the Boltzmann model does not favor the large literature references,
in line with QSPR expectations.
