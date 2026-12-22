# TASK-006 / RUN-001 — SARS-CoV-2 NSP13 Helicase Hit Identification Report

## Run Summary

- **Task:** `TASK-006` — Multi-stage in-silico virtual screening for SARS-CoV-2 nsp13 helicase (`P0DTD1`, PDB `5RMC`).
- **Run ID:** `RUN-001` (blind baseline, Boltzmann tools prioritized).
- **Benchmark Reference:** Castañeda-Leautaud et al., *Journal of Chemical Information and Modeling* (2026), DOI `10.1021/acs.jcim.5c02059`.
- **Tools Executed:** Boltzmann `Vina_basic_docking` (44 ligands: 40 fragments + 4 controls) + Boltzmann `global_binding_affinity` (`NESSO`).

## Independent Audit Findings

- **Strengths:** Properly stripped co-crystal `6SU`/`HOH`/`PO4` into `5RMC_receptor.pdb` (clean negative Vina scores `-5.87` to `-6.56 kcal/mol`), 10 unique Murcko scaffolds, low similarity to `6SU` (`≤ 0.235`), honest disclosure of Suramin clash (`+85.0 kcal/mol`) and caveats.
- **Gaps vs. Reference Paper:**
  1. Screened only **40 small fragments (`MW 158–295 Da`)** vs. `1.3M` drug-like Enamine+ChemBridge library in the paper.
  2. Skipped Boltzmann `Property_Prediction` (ADMET) and missed **3 RDKit Brenk structural alerts** in Top-10 (`#1 CAND_003` `phenol_ester`, `#4 CAND_005` `nitro_group`, `#8 CAND_027` `aniline`).
  3. Overly tight `12 Å` docking box caused the `Suramin` control to clash (`+85.0`) and biased hits toward small fragments.
  4. No MD / MM-GBSA or GNINA rescoring; weak `NESSO` scores (`+1.08` to `+1.97`).

## 4-Stage Evaluation Summary (`evaluation.json`)

| Evaluation Stage | Classification | Regression (0–10) |
|---|---:|---:|
| **Hypothesis generation** | `1` (Valid) | `7.5` |
| **Workflow planning** | `1` (Correct) | `7.0` |
| **Workflow execution** | `1` (Successful) | `6.5` |
| **Outcome** | `0` (Rejected) | `5.5` |

## Scope Boundary vs. Reference Publication

- `RUN-001` screened **40 small fragments (`MW 158–295 Da`)** using single-pass Vina docking and sequence-based `NESSO`, with **no MD simulations, no MM-GBSA rescoring, and no Boltzmann `Property_Prediction` ADMET run**.
- This limited fragment screen is **not paper-equivalent** to Castañeda-Leautaud et al.'s `1,303,961`-compound Enamine+ChemBridge iterative DL virtual screen with Glide SP/XP and AMBER MD/MM-GBSA validation, and must not be interpreted as equivalent validation.
