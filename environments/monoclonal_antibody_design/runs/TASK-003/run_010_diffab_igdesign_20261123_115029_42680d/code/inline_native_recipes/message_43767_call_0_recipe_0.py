import datetime
from pathlib import Path
BM = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_003_pd1_framework_guided_cdr_design')
s = (BM/'comparison.md').read_text()
add = '''
## run_004_diffab_igdesign_comparison — two-arm matched comparison (2026-11-24)

New generation route distinct from runs 001–003: both arms condition on the identical frozen stage-0 framework/PD-1 pose and are evaluated in one matched stack with H965 and D12 scored in-pipeline.

| Stage | Result |
| --- | --- |
| DiffAb codesign [H3,L3], seed 20261123 | 32/32 unique, framework byte-exact |
| IgDesign fp16, seeds 2000–2031 | 32→30 unique, framework byte-exact |
| Gates | 55/62 pass (7 DiffAb N-glyc hard-fails) |
| Evaluated pool | 48 records (25 W2 / 21 W3 + comparators) |
| Frozen selection (18:54:26Z, pre-outcome) | strict-cap 8 (4+4); cap-then-fill 10 |

Screening (Protenix seed 101 × 5): arm medians ipTM 0.6357 (DiffAb, n=21) vs 0.7046 (IgDesign, n=25); matched comparators H965 0.6501 / D12 0.6154; **33/46 evaluated candidates above H965 ipTM, 43/46 above D12**. Refinement (seeds 101/102/103 × 5): 10/10 records; shortlist best-of-15 0.65–0.8236. Boltz-2 concordance is **discordant** (global sign-agreement 12/28 = 0.43; ab-ag pair 14/28 = 0.50) and reorders the comparators (H965 0.7502 < D12 0.8512); the two predictors are never averaged, so cross-predictor ranking confidence is limited. 0 near-duplicates to either comparator.

Published panel/campaign/reconstruction aggregates remain separate source_reported records (benchmark_comparison.csv, 454 labelled rows); no computed AUROC/EF/AAR was produced for run_004.

![run_004 candidate and arm comparison](figures/results_comparison_run004.png)

**run_004 results chart.** Per-candidate screening-metric distributions by arm (ipTM, epitope-overlap, CDR pLDDT, paratope size) with matched H965 (dashed) and D12 (dotted) controls; stars mark the frozen strict-cap shortlist.

![run_004 executed workflow](figures/workflow_results_run004.png)

**run_004 workflow diagram.** Frozen stage-0 inputs feed the two design arms; shared gates pool 48 records into screening, sequence metrics and the pre-registered frozen selection, followed by refinement, Boltz-2 concordance and the label-guarded bundle.

Evidence: [run_004 report](../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/report.md) · [run_004 metrics](../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/metrics.csv) · [run_004 bundle benchmark rows](../../../results/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/benchmark_comparison.csv).
'''
(BM/'comparison.md').write_text(s.rstrip() + '\n' + add)
print('comparison.md updated', len((BM/'comparison.md').read_text()), 'chars')