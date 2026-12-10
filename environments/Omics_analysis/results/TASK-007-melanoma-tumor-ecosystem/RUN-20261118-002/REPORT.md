# Result report — TASK-007 / RUN-20261118-002

## Execution identity
- Task: `TASK-007-melanoma-tumor-ecosystem`
- Run: `RUN-20261118-002`
- Agent/model identity: DiscoveryRSI (user-confirmed)
- Configuration: `cfg-omics-07-run-2` (reconstructed)
- Execution status: unknown (historical import)
- Task prompt timestamp: 2026-11-18 11:19:59.426344 (UTC profile history; used for run ID date only)
- Actual start/end and code revision: not recorded

## Method
Per-gene z-score normalization of log-scaled expression; PCA/Leiden clustering (30 PCs, 20 neighbors, resolution 0.5); malignant clusters by melanocyte and pan-immune signatures; non-malignant type assignment by marker panel; Welch t-test with BH correction; L1-regularized NMF (k=4, l1_ratio=0.4).

## Inputs and scripts
- Input manifest: [input_manifest.json](../../../runs/TASK-007-melanoma-tumor-ecosystem/RUN-20261118-002/input_manifest.json)
- Script manifest: [script_manifest.json](../../../runs/TASK-007-melanoma-tumor-ecosystem/RUN-20261118-002/script_manifest.json)

## Artifacts
See `provenance.json` for original source paths, normalized stored names, and SHA-256 checksums.

## Historical benchmark result
The original saved benchmark result reports a composite score of **0.4225** (shown as 0.423 in the environment comparison table). The benchmark JSON was preserved unchanged at [evaluation/historical_metrics.json](evaluation/historical_metrics.json); it was not recomputed during migration. Its former benchmark path and checksum are recorded in the environment migration map.

## Timestamp and provenance limits
The run date in the run ID comes from the task prompt timestamp. Actual execution start/end and code revision were not recorded.
No analysis was re-executed and no scientific revalidation was performed.

## Reproducibility
Configuration, input and script manifests are reconstructed and explicitly linked. Review the limitations in `run.json` and `provenance.json` before treating this as a reproducible execution.
