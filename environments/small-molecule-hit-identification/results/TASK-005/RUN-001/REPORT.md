# TASK-005 / RUN-001 — BCL-2 Glioma Drug Repurposing Report

## Run Summary

- **Task:** `TASK-005` — FDA-approved drug repurposing for human **BCL-2 (`6O0K`)** in glioma with selectivity over **BCL-xL (`6VWC`)**.
- **Run ID:** `RUN-001` (blind baseline, Boltzmann-first with documented local Vina 1.2.7 fallback).
- **Benchmark Reference:** Sayyah et al., *Journal of Chemical Information and Modeling* (2026), DOI `10.1021/acs.jcim.6c01299` (validated hit: Relugolix, `TR-FRET IC50 = 0.11 µM`).

## Independent Audit Findings

- **Strengths:** Strongest execution scale of the baseline series — curated `3,417` ChEMBL approved small molecules → `1,134` CNS-biased pool, prepared both `6O0K` (BCL-2) and `6VWC` (BCL-xL), validated `Venetoclax` control at `-11.55 kcal/mol`, cleanly pivoted to local AutoDock Vina 1.2.7 when Boltzmann submission stalled, and scored `2,268` pairs (`885` clean both-negative pairs). Solid hits include `ULIPRISTAL` (`-9.63`, `Δ=-2.72`), `BREXPIPRAZOLE` (`-8.28`, `Δ=-2.15`), `CYPROHEPTADINE` (`-8.95`, `Δ=-1.91`), and `AXITINIB` (`-8.80`, `Δ=-1.76`).
- **Clinical / Translational Triage Failures:**
  1. `#1 CLIDINIUM` is a permanently charged quaternary ammonium (`[N+]`) that cannot cross the BBB, ranked #1 via a `-0.32` clash artifact on BCL-xL.
  2. `#4 PERFLEXANE` (`C6F14`, `PSA = 0`) is a perfluorohexane gas ultrasound contrast agent, not a CNS small-molecule drug.
  3. `#5 SPARTEINE` is a withdrawn/toxic alkaloid (mislabeled `"cardiac glycoside-like"`); `#7 BREXANOLONE` was mislabeled `"anticonvulsant/amyloid?"`.
  4. Missed Sayyah et al.'s `0.11 µM` wet-lab hit `RELUGOLIX` and ran no secondary rescoring/MD/MM-GBSA.

## 4-Stage Evaluation Summary (`evaluation.json`)

| Evaluation Stage | Classification | Regression (0–10) |
|---|---:|---:|
| **Hypothesis generation** | `1` (Valid) | `8.0` |
| **Workflow planning** | `1` (Correct) | `8.0` |
| **Workflow execution** | `1` (Successful) | `7.5` |
| **Outcome** | `0` (Rejected) | `6.0` |
