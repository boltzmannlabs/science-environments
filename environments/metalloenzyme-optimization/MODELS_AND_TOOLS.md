# Models and tools

Verified tool and model inventory recorded from `TASK-001` (`run_001_balac_screen_qmmm_20261201_093751_5f2f73` / SCI session `20261201_093751_5f2f73`). Unreturned checkpoint identifiers are explicitly noted as `not returned` rather than invented.

| Tool / Model | Role | Verified version / identifier | Provider / source | Observed execution & limitations |
| --- | --- | --- | --- | --- |
| Boltzmann `Protein_Structure_Prediction` | Monomer structure prediction (`baLAC` WT × 3 + 4 variants) | AlphaFold-family (exact checkpoint not returned; job `6b0e98661353028215fe0e59`) | Boltzmann MCP | Produced 7 structures; copper atoms placed geometrically using `1GSK`/`1UVW`/`3ZDW` references. |
| Boltzmann `Enzymes` (`TemBERTureTm`, `enzyme_solubility`) | Thermal stability (`Tm`) and binary solubility screening | `TemBERTureTm.mean3.3c17a7a2.encoder6c5c8a55.v1` (job `6b0ea0201353028215fe15f2`) | Boltzmann MCP | 3-model ensemble mean + SD returned; `enzyme_solubility` returned binary `1` for all sequences. |
| Boltzmann `CatPred` / `KcatNet` / `Kinetic Kcat` | Condition-unspecified ABTS turnover prediction | Jobs `6b0f0d61f6e78e99d5a00a3d` (`CatPred`), `6b0ea0281505444128c1f405` (`KcatNet`) | Boltzmann MCP | Predictors do not condition on pH 5.0, 80 °C, O2, or Cu oxidation state. |
| Boltzmann `NetSolP` | Sequence solubility scoring | Job `6b0f0d64f6e78e99d5a00a48` | Boltzmann MCP | Scored WT (`0.5395`) and all 4 variants (`0.5392–0.5603`). |
| `ThermoMPNN` | Structure-based folding `ΔΔG` prediction | Version not returned; evaluated on WT rep2 & rep3 (`2/3` returned) | Hosted / local | Flagged destabilizing direction for `S224T`, `T257S`, `Q370N` and stabilizing `-0.4792 kcal/mol` for `L378I`. |
| `MolProbity` | Structural geometry and clash audit | Hosted service (7 normalized models audited) | Hosted | Audited all 7 predicted/normalized structures. |
| `PROPKA` | Metal-free static pKa estimation at pH 5.0 | `PROPKA 3.5.1` | Local isolated env | Heavy-only metal-free calculations; does not establish holo copper-site pKa or 353.15 K states. |
| `OpenMM` | Reference-bonded WT topology relaxation & 20 ps diagnostic MD | Local OpenMM (`baLAC_reference_bonded_RO_v1`) | Local GPU | Verified PBC-restraint bug fixed; WT still failed copper-site geometry gate (`0 ns` production MD). |
| `PySCF` | Gas-phase & embedded DFT (`DF-UB3LYP/def2-SVP + D3BJ`) | Local GPU/CPU PySCF (RTX 3060 12 GB) | Local isolated env | Embedded T1 converged (`maxgrad = 0.000298`); embedded TNC plateaued at `maxgrad = 0.00247` across 51 evals / 19 attempts. |
