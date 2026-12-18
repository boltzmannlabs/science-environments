# Result report — TASK-008 / RUN-20261116-002

## Execution identity
- Task: `TASK-008-dlpfc-spatial-domain-identification`
- Run: `RUN-20261116-002`
- Agent/model identity: DiscoveryRSI (user-confirmed)
- Configuration: `cfg-omics-08-run-2` (reconstructed)
- Execution status: unknown (historical import)
- Task prompt timestamp: 2026-11-16 11:38:16.381425 (UTC profile history; used for run ID date only)
- Actual start/end and code revision: not recorded

## Method
Raw UMI counts -> CPM (1e4) + log1p -> 3000 highly variable genes -> z-score -> PCA (50) -> three-pass Delaunay smoothing -> kNN (30) -> Leiden; resolution 0.3 selected by silhouette. Domain markers from t-test on log-normalized expression.

## Inputs and scripts
- Input manifest: [input_manifest.json](../../../runs/TASK-008-dlpfc-spatial-domain-identification/RUN-20261116-002/input_manifest.json)
- Script manifest: [script_manifest.json](../../../runs/TASK-008-dlpfc-spatial-domain-identification/RUN-20261116-002/script_manifest.json)

## Artifacts
See `provenance.json` for original source paths, normalized stored names, and SHA-256 checksums.

## Historical benchmark result
The original saved benchmark result reports a composite score of **0.4873** (shown as 0.487 in the environment comparison table). The benchmark JSON was preserved unchanged at [evaluation/historical_metrics.json](evaluation/historical_metrics.json); it was not recomputed during migration. Its former benchmark path and checksum are recorded in the environment migration map.

## Timestamp and provenance limits
The run date in the run ID comes from the task prompt timestamp. Actual execution start/end and code revision were not recorded.
No analysis was re-executed and no scientific revalidation was performed.

## Reproducibility
Configuration, input and script manifests are reconstructed and explicitly linked. Review the limitations in `run.json` and `provenance.json` before treating this as a reproducible execution.
