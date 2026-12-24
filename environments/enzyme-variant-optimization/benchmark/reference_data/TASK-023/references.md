# Reference Data (Evaluator-Only): task_023_ephod_enzyme_metric_prediction_shift_ranki

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Gado, J. E., Knotts, M., Shaw, A. Y., Marks, D., Gauthier, N. P., Sander, C., & Beckham, G. T. (2025). *Machine learning prediction of enzyme optimum pH*. *Nature Machine Intelligence*, 7, 716–729. DOI: [10.1038/s42256-025-01026-6](https://doi.org/10.1038/s42256-025-01026-6)
- **Target / Dataset:** EpHod curated $\text{pH}_{\text{opt}}$ test split + hydrolase/cellulase pH-shift variant panel.
- **In Silico Metrics & Acceptance Thresholds:** - Test-set $\text{pH}_{\text{opt}}$ RMSE $\le 1.30$ pH units and Spearman $\rho \ge 0.65$; for target alkaline shift, top-5 variants achieve predicted $\Delta\text{pH}_{\text{opt}} \ge +0.8$ pH units while conserving catalytic residues.
