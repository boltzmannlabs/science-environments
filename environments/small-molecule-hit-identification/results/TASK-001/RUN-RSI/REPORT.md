# D2R peripheral candidate prioritisation — RUN-RSI

- Task ID `TASK-001`
- Run ID `RUN-RSI`
- Execution status `completed`
- Configuration `CFG-TASK-001` version 1, documenting the published task inputs and output contract

## Execution and evidence

The agent delivered a shortlist and priorities. The submission records incomplete component outputs, and the evaluator found the brain-access selection claim unsupported. The [original agent report](agent-report.md) describes the method, ranking, and limitations. The [evaluator review](benchmark-review.md) records the historical comparison with the [benchmark criteria](../../../benchmark/definitions/BM-001/README.md).

The evaluator review flags the use of an inhibitor-probability endpoint to infer substrate efflux and the use of energy units for a unitless affinity score. Evidence is computational. Ten platform jobs have receipt-verified input files and recorded submission settings. The trace also records the DiffDock timeout and later successful status check. Inputs for the DiffDock and ADMETlab follow-ups are outside the receipt-verified snapshot.

## Preserved files

- [assessment.json](assessment.json)
- [diffdock_mapped.csv](artifacts/sha256-cfe89bfee5c2716a3fa281576c23934caad8bf3f61f3ce43f1b694d5cfa053da-ff9c6ddc_python_20261109T033504Z_rsi_unreported_metadata.csv)
- [integrated_raw.csv](artifacts/sha256-d1ad43792dcc742c38f9f0d08a30c99d6b05c5b8ff3c59644c78b53c31caf299-375f86dc_python_20261108T153956Z_rsi_unreported_metadata.csv)
- [pose_distances.json](artifacts/sha256-47836f8045db8df2da457cac157531827435a10003ffb2becf6b329ac84d36b2-0bb6929c_python_20261109T054510Z_rsi_unreported_metadata.json)
- [ranked_candidates.csv](artifacts/sha256-036396db6545d7aa96f2e8f804daab09d46563fa451fc953d0f92095940b1cd6-3b6c7d26_python_20261109T054649Z_rsi_unreported_metadata.csv)
- [agent-report.md](agent-report.md)
- [tiera_strict_audit.csv](artifacts/sha256-a055b74de61134297634b02fbe0f85aea72653761adaf907b4e9d0ffc9ca7e83-1c1c577a_python_20261109T035613Z_rsi_unreported_metadata.csv)
- [vina_ranking.csv](artifacts/sha256-e9b4fb3e2e46459b32e95ba1ac8c3583c8c48ba0ea2fe4347db2a1980d05178c-6b99c02d_python_20261109T012330Z_rsi_unreported_metadata.csv)

## Reproducibility

- [Task definition](../../../tasks/TASK-001-d2r-peripheral-candidate-prioritisation/task.md)
- [Task configuration](../../../config/tasks/TASK-001.json)
- [Run record](../../../runs/TASK-001/RUN-RSI/run.json)
- [Source and submitted input manifest](../../../runs/TASK-001/RUN-RSI/input/manifest.json)
- [Settings captured at submission](../../../runs/TASK-001/RUN-RSI/submitted-settings.json)
- [Agent-side trace and workspace evidence checksums](../../../runs/TASK-001/RUN-RSI/execution-trace.json)
- [Result provenance and original filenames](provenance.json)

Historical workspace paths in the original report and assessment identify files from the original execution. The provenance record lists the files available in this publication.
