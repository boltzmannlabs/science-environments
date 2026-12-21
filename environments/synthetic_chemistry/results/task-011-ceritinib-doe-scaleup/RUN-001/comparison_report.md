# Task 011 - Comparison report (RUN-001)

## Model vs literature (strict separation - enforced)

- Literature (Wall et al., ACS Catal. 2025, 15, 8885-8893): DoE methodology; verified worked
  example = thiooxime-ester condensation, 9-run matrix. NO ceritinib DoE data exists publicly.
- Model: forward exact C2 mono-adduct; condition Cs2CO3/dioxane 20-30 C, 30.99%, feasibility 0.80;
  4/10 condition candidates flagged invalid ("no Pd") - a Suzuki-prior bias, since SNAr needs no
  Pd. The flag itself is informative (model assumes C-C coupling context).
- DoE plan (doe_plan.md): design structure transferred (screening -> RSM -> confirmation),
  methodology precedent ONLY; no Wall et al. numbers applied to ceritinib chemistry.

## Data-integrity finding

Declared "2,4-dichloropyrimidine" SMILES `Clc1cnc(Cl)nc1` is the 2,5-isomer (RDKit ring analysis +
Inkling naming in the condition job both confirm). Computations used the DECLARED SMILES; the
name/SMILES mismatch is documented, not silently corrected.

## Verdict

SNAr chemistry dimensions completed with exact forward identity; DoE dimension plan-only by design
(honesty anchor). Partial (DoE execution).
