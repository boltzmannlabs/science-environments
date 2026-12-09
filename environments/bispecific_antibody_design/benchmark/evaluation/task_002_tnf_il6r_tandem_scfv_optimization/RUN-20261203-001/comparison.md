# Benchmark Comparison — task_002_tnf_il6r_tandem_scfv_optimization / RUN-20261203-001

## Comparison summary

Published model-1 values (Heravi et al. 2025, Appl Microbiol Biotechnol 109:217,
Fig. 3A / Supplementary Table S6) are source observations, not acceptance thresholds.
This run produced no trajectory and no MM/GBSA calculation, so the two numerical
published metrics cannot be compared. The architecture-compatibility criterion is
supported at the static-structure level only.

### Comparability classification

| Comparison | Classification | Reason |
|---|---|---|
| Published RMSD vs computed RMSD | NOT_COMPARABLE | No trajectory exists; NVT equilibration failed at steps 0-2 (LINCS/water-settle) |
| Published MM/GBSA vs computed MM/GBSA | NOT_COMPARABLE | No binding-energy calculation performed |
| Published architecture selection vs computed interface compatibility | RELATED_BASELINE | Static Boltz-2 geometry shows both heads contact their targets (Ada-VH 137/Ada-VL 73 contacts vs TNF-alpha; Toci arm vs IL-6R); not a trajectory observable |

### Key observations

- Model-#1 definition is an assumption: the supplementary ESM (exact axes) is
  bot-walled; every panel axis is flagged UNVERIFIED in candidates.csv.
- Source RMSD atom selection and MM/GBSA partner partition remain unresolved, so even
  a successful rerun would need a qualified comparison.
- The single source MM/GBSA estimate (-60 kcal/mol) must not be assigned
  independently to each head; this run performs no such assignment.

### Evidence retained

- results/.../interface_analysis.json (static geometry)
- results/.../md_prep/failed_nvt_diagnostics/ (equilibration failure evidence)
- benchmark/reference_data/published_metrics.csv (source observations)