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
