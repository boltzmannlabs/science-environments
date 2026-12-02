# SARS-CoV-2 Mpro hit prioritisation — RUN-20261113-92fadb

- Task ID `TASK-002`
- Run ID `RUN-20261113-92fadb`
- Execution status `completed`
- Configuration `CFG-TASK-002` version 1, documenting the published task inputs and output contract

## Execution and evidence

The agent reported the task complete with a shortlist, priorities, and gaps in the pose export. The [original agent report](agent-report.md) describes the method, ranking, and limitations. The [evaluator review](benchmark-review.md) records the historical comparison with the [benchmark criteria](../../../benchmark/definitions/BM-002/README.md).

The Vina CSV contains 3,876 rows: 3,869 successful pose-score rows and seven platform-recorded failure rows. 390 of 397 candidates and both controls scored; seven candidates failed. The failure rows use the platform markers `Score=100.0`, `Pose=-1`, and `Docking failed`. The SDF archive contains 392 files, covering the 390 scored candidates and both controls. One library entry was excluded before submission. [Per-entry coverage](../../../runs/TASK-002/RUN-20261113-92fadb/output-coverage.csv)

## Preserved files

- [assessment.json](assessment.json)
- [ranked_candidates.csv](artifacts/sha256-fedcfc8f089ad435715f5799e0a5d2ad92de64df19b674189fc84ed47174c72f-3f20d331_python_20261113T214920Z_92fadb_unreported_metadata.csv)
- [agent-report.md](agent-report.md)

## Reproducibility

- [Task definition](../../../tasks/TASK-002-sars-cov2-mpro-hit-prioritisation/task.md)
- [Task configuration](../../../config/tasks/TASK-002.json)
- [Run record](../../../runs/TASK-002/RUN-20261113-92fadb/run.json)
- [Source and submitted input manifest](../../../runs/TASK-002/RUN-20261113-92fadb/input/manifest.json)
- [Settings captured at submission](../../../runs/TASK-002/RUN-20261113-92fadb/submitted-settings.json)
- [Agent-side trace and workspace evidence checksums](../../../runs/TASK-002/RUN-20261113-92fadb/execution-trace.json)
- [Result provenance and original filenames](provenance.json)

Historical workspace paths in the original report and assessment identify files from the original execution. The provenance record lists the files available in this publication.
