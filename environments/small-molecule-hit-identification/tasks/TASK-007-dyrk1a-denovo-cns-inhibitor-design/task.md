# TASK-007 — De Novo CNS-Penetrant DYRK1A Inhibitor Design

## Objective
Design and rank a Top-10 shortlist of novel, synthetically tractable, CNS-penetrant, nontoxic small-molecule inhibitors of human **DYRK1A** (UniProt `Q13627`, PDB `4YLL` chain A) that avoid the β-carboline/MAO-A neurotoxicity liability of **Harmine** and minimize off-target kinase cross-reactivity against **CLK1** (`P49759`) and **DYRK1B** (`Q9Y463`).

## Acceptance criteria
- **Computational-only evidence boundary:** AutoDock Vina docking scores, `global_ic50` QSPR pIC50 surrogates, and `Property_Prediction` ADMET outputs are computational predictions, **not** experimental IC₅₀, selectivity, or target-engagement measurements.
- **Shortlist completeness & novelty:** 10 chemically valid, RDKit-sanitized, PAINS/BRENK-clean candidates with no ChEMBL-identical hits, pairwise Morgan Tanimoto ≤ 0.6, and ≥ 8 distinct Murcko scaffolds (avoiding β-carboline).
- **On-target & selectivity:** Calibrated against Harmine under identical docking and QSPR settings, targeting ≥ 5-fold (≥ +0.70 log) predicted DYRK1A selectivity over MAO-A, CLK1, and DYRK1B.
- **CNS & safety:** MW ≤ 420 Da, cLogP 1.5–4.5, TPSA ≤ 90 Å², HBD ≤ 3, RotB ≤ 7, zero AMES/hERG/DILI risk flags, and realistic 1–3 step synthetic feasibility.

See [execution-prompt.md](execution-prompt.md), [TASK-007.json](../../config/tasks/TASK-007.json), [BM-007](../../benchmark/definitions/BM-007/README.md), [REPORT.md](../../results/TASK-007/RUN-001/REPORT.md), and [evaluation.json](../../results/TASK-007/RUN-001/evaluation.json).
