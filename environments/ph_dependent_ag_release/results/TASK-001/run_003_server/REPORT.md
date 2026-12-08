# Results — TASK-001 / run_003_server

Proxy fixed-charge miniature run (`previous_run_id: run_20261123T2112Z`). Lightweight deliverable outputs are preserved in `artifacts/`; raw GROMACS trajectories remain gitignored under `runs/TASK-001/run_003_server/`.

## Execution summary
- **Task ID:** `TASK-001`
- **Run ID:** `run_003_server` (previous ID: `run_20261123T2112Z`)
- **Status:** `partial` (`INCOMPLETE` — method substitution; fixed-charge ~20 ps proxy)
- **Evaluation:** [`evaluation.json`](evaluation.json) (`completed`: hypothesis `0`/`2.0`, planning `0`/`3.0`, execution `0`/`3.0`, outcome `0`/`2.0`)

## Actual outputs
- `basin_summary.csv` → [`art001_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_basin_summary.csv`](artifacts/art001_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_basin_summary.csv)
- `conformational_landscape.csv` → [`art002_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_conformational_landscape.csv`](artifacts/art002_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_conformational_landscape.csv)
- `conventional_comparison.csv` → [`art003_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_conventional_comparison.csv`](artifacts/art003_gromacs-proxy_20261125T113634Z_r003-t1_fixed-charge-20ps_conventional_comparison.csv)
- `coordinate_timeseries.csv` → [`art004_gromacs-proxy_20261125T113353Z_r003-t1_fixed-charge-20ps_coordinate_timeseries.csv`](artifacts/art004_gromacs-proxy_20261125T113353Z_r003-t1_fixed-charge-20ps_coordinate_timeseries.csv)
- `report.md` → [`art005_gromacs-proxy_20261125T113635Z_r003-t1_fixed-charge-20ps_report.md`](artifacts/art005_gromacs-proxy_20261125T113635Z_r003-t1_fixed-charge-20ps_report.md)
- Summary metrics: [`metrics.json`](metrics.json)

## Limitations
Fixed-charge proxy, not the required constant-pH/GaMD method; ~20 ps sampling cannot support pH-dependence conclusions. No landscape claim is made.

## Reproducibility
- [Run configuration](../../../config/tasks/TASK-001/run_003_server.json)
- [Run record](../../../runs/TASK-001/run_003_server/run.json)
- [Input manifest](../../../runs/TASK-001/run_003_server/input_manifest.json)
- [Provenance](provenance.json)
