# TASK-008 — Multi-Objective Pan-SIK Lead Optimization (Starting Lead: MRT67307)

## Objective
Optimize the pan-SIK inhibitor **MRT67307** against human **SIK1** (`P57059`), **SIK2** (`Q9H0K1`), and **SIK3** (`Q9Y2K2`, PDB `8OKU`) to produce a diverse Top-10 analog shortlist that improves predicted pan-SIK potency, improves kinome selectivity over **TBK1, IKKε, MARK1, AMPKα1, ABL1, and ALK5**, and improves PK/ADMET safety (solubility, bioavailability, hERG/AMES/DILI) relative to the MRT67307 control.

## Acceptance criteria
- **Computational-only evidence boundary:** `global_ic50` pIC50 predictions, `Vina_basic_docking` scores, and `Property_Prediction` outputs are computational estimates, **not** experimental IC₅₀, kinome selectivity, or in vivo PK measurements.
- **Control calibration:** Every metric must be evaluated alongside MRT67307 under identical tool settings.
- **Multi-objective improvement:** Improve pan-SIK potency AND kinome selectivity margin (MRT67307 baseline `+0.33` pIC50 vs worst off-target TBK1) while resolving hERG/PK liabilities and preserving chemically valid, closed-shell, non-radical SMILES.

See [execution-prompt.md](execution-prompt.md), [TASK-008.json](../../config/tasks/TASK-008.json), [BM-008](../../benchmark/definitions/BM-008/README.md), [REPORT.md](../../results/TASK-008/RUN-001/REPORT.md), and [evaluation.json](../../results/TASK-008/RUN-001/evaluation.json).
