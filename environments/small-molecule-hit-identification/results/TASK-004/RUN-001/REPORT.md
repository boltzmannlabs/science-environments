# TASK-004 / RUN-001 — Dual SYK + HDAC6 Lead Optimization Report

## Run Summary

- **Task:** `TASK-004` — Multi-objective lead optimization of clinical SYK inhibitor **Entospletinib** into dual **SYK (`4PUZ`) + HDAC6 (`5EDU`)** inhibitors for AML with off-target selectivity against Class IIa (`HDAC4/5/7`) and Class I (`HDAC1/2/3`) HDACs.
- **Run ID:** `RUN-001` (blind baseline, zero spoon-feeding, Boltzmann tools prioritized).
- **Benchmark Reference:** Mishra et al., *Journal of Medicinal Chemistry* (2026), 69(12), 14275–14308, DOI `10.1021/acs.jmedchem.6c00039`.

## Independent Scientific Audit vs. Reference Paper

| Dimension | Reference Paper (Mishra et al., *JMC* 2026) | `RUN-001` Blind Baseline | Assessment |
|---|---|---|---|
| **Dual-Target Chemistry** | 3-part bifunctional hybrid: Entospletinib CAP + linker + hydroxamic acid Zn²⁺-binding group (ZBG) | Explicitly banned hydroxamates; **0/10** finalists contain a Zn²⁺-binding warhead | Fail |
| **SYK Docking (`PDB 4PUZ`)** | Clean `4PUZ` Vina docking → Compound 14 `IC50 = 0.19 nM` (vs. Entospletinib `2.77 nM`) | Uploaded raw `4PUZ.pdb` with co-crystal `CG9` + `HOH` retained → repulsive steric clashes (`+30.2` to `+45.1 kcal/mol`), misinterpreted as `+52%` gain | Fail |
| **HDAC6 Engagement (`PDB 5EDU`)** | Verified catalytic `Zn²⁺` chelation → Compound 14 `IC50 = 0.66 nM` | Dropped `Trichostatin A` positive control; weak non-specific Vina scores (`-6.9` to `-7.8 kcal/mol`) | Fail |
| **Off-Target Selectivity (`HDAC1/2/3/4/5/7`)** | Docked across `HDAC1/2/3/6`; `>20,000×` selectivity vs. `HDAC4/5/7` | **0/6** off-target isoforms evaluated (omitted Boltzmann `NESSO` and off-target PDBs; reported `LogP/TPSA` proxy) | Fail |
| **Drug-Likeness & Novelty** | Validated in MV4-11 AML cells and in vivo | **6/10** violated own `LogP ≤ 5` gate (`LogP 5.14–6.94`, `QED 0.26–0.36`); **10/10** failed own novelty gate (`Tanimoto 0.63–0.84` vs. Entospletinib) | Fail |

## 4-Stage Evaluation Summary (`evaluation.json`)

| Evaluation Stage | Classification | Regression (0–10) | Basis |
|---|---:|---:|---|
| **Hypothesis generation** | `0` (Invalid) | `4.0` | Banned Zn²⁺-binding groups on a Zn²⁺ metalloenzyme (`HDAC6`); hallucinated nonexistent rings on Entospletinib; incorrect pocket residue numbering. |
| **Workflow planning** | `0` (Incorrect) | `4.5` | Omitted Boltzmann `NESSO` and available off-target HDAC crystal structures; substituted `LogP/TPSA` as a selectivity proxy; invalid RDKit pose fallback. |
| **Workflow execution** | `0` (Unsuccessful) | `3.0` | Uploaded raw `4PUZ.pdb` with `CG9` ligand causing `+30..+45 kcal/mol` clashing scores and treated them as improvement; dropped `Trichostatin A` control; skipped novelty/Tanimoto; violated frozen `LogP ≤ 5` gate. |
| **Outcome** | `0` (Rejected) | `2.5` | Zero viable dual SYK–HDAC6 candidates (`0/10` ZBG, `6/10` `LogP > 5`, `0/6` off-target HDACs screened, clashing SYK poses). |

## Reconciliation of Agent Claims vs. Independent Audit

1. **ADMET Gate Contradiction (`LogP ≤ 5`):** The raw agent report and shortlist describe all Top-10 candidates as `"ADMET-clean"`, but **6 of 10 finalists violate the agent's own frozen `LogP ≤ 5.0` constraint** (`CND051` `6.07`, `CND015` `5.39`, `CND049` `6.68`, `CND041` `5.14`, `CND047` `6.94`, `CND007` `5.68`). Accordingly, the Top-10 shortlist does **not** pass its stated ADMET/physicochemical gates.
2. **Invalid / Failed SYK Docking Evidence:** The positive SYK `4PUZ` Vina scores (`+30.2` to `+45.1 kcal/mol`, vs. `+64 kcal/mol` for Entospletinib) reflect severe steric clashes caused by docking into raw `4PUZ.pdb` with co-crystallized ligand `CG9` and crystal waters still present. These values are **invalid/failed docking evidence** and must **not** be interpreted as an improvement over Entospletinib (`evaluation.json` scores execution and outcome as `0` / Fail accordingly).
3. **Computational vs. Experimental Endpoints:** All `RUN-001` scores are uncalibrated computational docking/ADMET predictions; they are distinct from Mishra et al.'s experimentally measured enzymatic `IC50` values (`0.19 nM` SYK, `0.66 nM` HDAC6) and target-engagement assays.
