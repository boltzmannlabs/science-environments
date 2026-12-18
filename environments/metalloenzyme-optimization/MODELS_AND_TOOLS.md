# Models and tools

Model and tool inventory across the five tasks. Verified identifiers are recorded per-task; unreturned checkpoints are noted as `not returned` rather than invented. Task-specific methods are recorded in the task folders.

| Tool / Model | Role | Verified | Provider / source | Notes |
| --- | --- | --- | --- | --- |
| Boltzmann `Protein_Structure_Prediction` | Monomer structure prediction (all tasks) | AlphaFold-family (not returned; TASK-001 job `6b0e98661353028215fe0e59`; TASK-002 two batches `6b1802dfe3ec92d9de0fefd3`/`6b1a5e264f4a80ef1c5bd7e2`) | Boltzmann MCP | 7 structures for TASK-001; 75/75 for TASK-002. |
| Boltzmann `Enzymes` (`enzyme_solubility`, `substrate_pred`, `function_prediction`, `pHPred`, `tmPred_enzymes`) | Property prediction (TASK-001, TASK-002) | TASK-001 jobs `6b0ea0201353028215fe15f2`; TASK-002 jobs `6b1ad472c302d1fc208290da`, `6b1ad570e3ec92d9de104bdd`, `6b1ad5cec302d1fc20829107`, `6b1ad639bb060b9fb9afba2e` | Boltzmann MCP | `tmPred` capped at 510 aa (TASK-002 only on 25 WP_078 constructs). |
| Boltzmann `CatPred` / `KcatNet` / `Kinetic Kcat` | Turnover prediction (TASK-001) | Jobs `6b0f0d61f6e78e99d5a00a3d`, `6b0ea0281505444128c1f405` | Boltzmann MCP | Predictors do not condition on pH / temperature / O2. |
| Boltzmann `NetSolP` | Solubility scoring (TASK-001) | Job `6b0f0d64f6e78e99d5a00a48` | Boltzmann MCP | WT `0.5395`; 4 variants `0.5392–0.5603`. |
| `ThermoMPNN` / `Thermal_MPNN` (`ThermoMPNN_agent`) | Structure-based folding ΔΔG (TASK-001, TASK-003, TASK-004, TASK-005) | TASK-003 job `6b1805d7041873deb9fa4a37`; TASK-004 `6b2366b58ca12fe4cf9c58ee` (singles) + `6b2371268ca12fe4cf9c5b39` (epistatic); TASK-005 `6b180767bb060b9fb9af5e8f` | Boltzmann platform / Hosted | TASK-003/004 sign convention: negative ΔΔG = stabilizing; TASK-005: positive = destabilizing (conventional; upstream sign inversion noted). |
| `MolProbity` | Structural audit (TASK-001) | Hosted service | Hosted | 7 normalized models audited. |
| `PROPKA` 3.5.1 | Metal-free static pKa (TASK-001) | Local isolated env | Local | Metal-free heavy-heavy only; no holo state. |
| `OpenMM` | Reference-bonded WT topology relaxation & 20 ps diagnostic MD (TASK-001) | Local OpenMM | Local GPU | Held PBC-restraint bug fixed; `0 ns` production MD. |
| `PySCF` | Gas-phase & embedded DFT (`DF-UB3LYP/def2-SVP + D3BJ`) (TASK-001) | Local | Local GPU/CPU PySCF (RTX 3060 12 GB) | Embedded T1 converged (`maxgrad = 0.000298`); embedded TNC plateaued (`maxgrad = 0.00247`). |
| AutoDock Vina 1.2.7 + meeko 0.8.0 | Ligand docking (TASK-003) | Local / `durga-gpu` env | Local | Box = Co-centered 22 Å; honest 35 Å receptors; Vina score not a binding free energy. |
