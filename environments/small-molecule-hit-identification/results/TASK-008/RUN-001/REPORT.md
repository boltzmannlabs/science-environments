# Results — TASK-008 / RUN-001 (Multi-Objective Pan-SIK Lead Optimization)

**Reference benchmark:** [BM-008](../../../benchmark/definitions/BM-008/README.md) (Temal-Laib et al., *J. Med. Chem.* 2024, `10.1021/acs.jmedchem.3c01428`, PDB `8OKU`).
**Records:** [run.json](../../../runs/TASK-008/RUN-001/run.json) · [provenance.json](provenance.json) · [evaluation.json](evaluation.json) · [task.md](../../../tasks/TASK-008-pan-sik-multi-objective-lead-optimization/task.md).

## 1. Executive Summary & Evaluation Verdict

The autonomous agent (`sci`) executed a blind 4-stage multi-objective pan-SIK lead optimization workflow starting from **MRT67307**, running **10 Boltzmann platform jobs** (`Lead_Optimization_Mcts` × 2, `global_ic50` × 3 [1 truncated-sequence job discarded], `Vina_basic_docking` × 2, `Property_Prediction` × 3). All potency, docking, and ADMET values are **computational estimates only** — no experimental validation was performed.

**Four-stage evaluation (`evaluation.json`):**
- **Hypothesis generation:** Pass (`1`), `8.5 / 10`
- **Workflow planning:** Pass (`1`), `8.5 / 10`
- **Workflow execution:** Pass (`1`), `7.0 / 10`
- **Outcome:** Rejected (`0`), `5.0 / 10`

## 2. Execution Route & Tool Provenance

- **Boltzmann platform (`boltzmann_platform`):**
  - `Lead_Optimization_Mcts`: `6b28f95530fb54a41b50895a` (Batch 1, 20 leads) & `6b28feddfaa59badf9a9b871` (Batch 2, 30 leads).
  - `global_ic50`: `6b28f4f05c4dde010aadbc1b` (**discarded** — truncated ~59-aa SIK3 sequence), `6b28f907cea5714961a21326` (Batch 1 + MRT67307 control, 9 kinases), `6b2901f5cea5714961a217f6` (Batch 2, 9 kinases).
  - `Vina_basic_docking` (SIK3 `8OKU`): `6b28fc10cea5714961a21512` (Batch 1) & `6b290c36866179278596d473` (Batch 2; `C04` failed with score `100.0` and was excluded).
  - `Property_Prediction`: `6b28fb745c4dde010aadbd05` (MRT67307 control), `6b28fae1316258ab12f53fa7` (Batch 1), `6b290e8430fb54a41b508fdf` (Batch 2).
- **Local heuristic analysis (`local_heuristic_analysis`):** RDKit Morgan Tanimoto novelty, SA/QED descriptors, and composite ranking scripts.
- **Offline independent audit (`offline_referee`):** Chemical validity and valence/radical inspection of all 10 shortlisted SMILES.

## 3. Control Calibration & Shortlist Highlights

- **MRT67307 control:** `SIK1 5.68`, `SIK2 6.25`, `SIK3 6.91`, `SIK_mean 6.28`, worst off-target `TBK1 6.58`, margin `+0.33 pIC50`, `Vina -8.08 kcal/mol`, `hERG = 1.0` (flagged), `Sol = -5.74`.
- **Strongest predicted potency gains:** `C05` (`SIK_mean 7.53`, `+1.24` vs control; `hERG = 1.0` flagged) and `CAND04` (`SIK_mean 7.10`, `+0.82`; `DILI = 1.0` flagged).
- **Cleanest hERG=0 candidate:** `CAND08` (`SIK_mean 6.74`, `Vina -8.29`, `hERG/AMES/DILI = 0`, `margin -0.08`).
- **Honest negative reporting:** The agent explicitly reported in Stage 4 that pan-SIK potency gains came at the expense of worse selectivity than MRT67307.

## 4. Key Failures & Platform Bugs (Why Outcome = Rejected)

1. **Zero candidates beat MRT67307's selectivity margin (`0 / 20`):** Every shortlisted analog has worse selectivity against its worst off-target than MRT67307 (`+0.33 pIC50`); top-ranked `CAND08` is `-0.08`, and only `CAND01` (`+0.15`) and `CAND03` (`+0.13`) stay positive (both carry `hERG = 1.0`).
2. **Free-radical `[CH]` SMILES emitted by Boltzmann MCTS and missed in QC (`TOOL-004`):** Three shortlisted candidates — **Rank #3 `C08`**, **Rank #6 `C01`**, and **Rank #7 `CAND04`** — contain open-shell carbon radical `[CH]` atoms, which are chemically invalid drug candidates.
3. **Upstream `Property_Prediction` bias (`TOOL-004`):** `propinf` returned `Bioavailability = 1.00` identically for every molecule (including MRT67307), making the bioavailability optimization target non-discriminative.
4. **Property & medchem liabilities:** `8 / 10` shortlisted candidates exceed `MW 500 Da` (`502–574 Da`), `CAND02` contains a reactive `N-CH(SH)-` hemiaminal-thiol motif, `CAND04` flags `DILI = 1`, and 3 of the Top-10 retain `hERG = 1`.
