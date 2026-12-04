# Task 04 — Hypothesis generation

**Target:** Suzuki–Miyaura coupling, aryl chloride + boronic acid
**Phase status:** **Completed (computational)**

## Hypothesis

A multi-tool blind workflow — retrosynthesis, forward prediction, condition
recommendation, impurity prediction, Parrot external inference, local Pd-NHC
design and loading-aware frozen-yield modeling — can recover the correct product,
provide a chemically plausible Pd-NHC-constrained condition set, and rank
catalyst-loading trade-offs, without accessing withheld experimental answers.

## Objective

Evaluate an autonomous multi-tool workflow for a blind Suzuki–Miyaura
cross-coupling; distinguish tool predictions from design hypotheses at every stage.

## Inputs

- Reactant 1: 4-chloroanisole, `COc1ccc(Cl)cc1`
- Reactant 2: 4-(trifluoromethyl)phenylboronic acid, `OB(O)c1ccc(C(F)(F)F)cc1`
- Target: `COc1ccc(-c2ccc(C(F)(F)F)cc2)cc1`
- Catalyst constraint: Pd-NHC precatalyst
- Configuration: `top_k_routes: 5`, `top_k_conditions: 10`, `blind_mode: true`

## What was NOT established

- No measured yields.
- No exact-pair experimental match.
- No loading-retention validation.
